---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: templated
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: full
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 326
  human_in_the_loop: 2
  name: BigCommerce Agentic Access
  operation_count: 534
  slug: bigcommerce-agentic-access
  summary_line: 534 operations · 326 acting · 2 human-in-the-loop
api_count: 59
apis:
- description: BigCommerce Inventory API exposes location-aware, item-level inventory data to API consumers. You can get inventory levels at all locations or specific locations and update inventory levels at a speci
  name: Big Commerce Inventory
  slug: bigcommerce-inventory
- description: 'BigCommerce Locations API allows merchants to create, read, update, and delete inventory locations for their store. All BigCommerce stores have at least one default location, and additional locations '
  name: Big Commerce Locations
  slug: bigcommerce-locations
- description: BigCommerce Customer Segmentation API enables the creation of externally defined customer segments that can be targeted within promotions and other customized shopping experiences. The API allows merc
  name: Big Commerce Customer Segmentation
  slug: bigcommerce-customer-segmentation
- description: BigCommerce Promotions API allows merchants to create, manage, and delete promotional campaigns and discount codes for their online store. A promotion is composed of a condition that a customer can sa
  name: Big Commerce Promotions
  slug: bigcommerce-promotions
- description: 'BigCommerce Promotion Settings API enables merchants to configure and manage global promotion settings for their online store. This API provides control over how promotions are applied and displayed, '
  name: Big Commerce Promotion Settings
  slug: bigcommerce-promotion-settings
- description: BigCommerce Pickup Methods API allows merchants to manage pickup methods for their buy online, pick up in store (BOPIS) fulfillment strategy. This REST Management API enables the creation and configur
  name: Big Commerce Pickup Methods
  slug: bigcommerce-pickup-methods
- description: BigCommerce Storefront Pickup Options API returns up to 10 available pickup options for requested items around a radius of provided search coordinates. The pickup options returned only include options
  name: Big Commerce Storefront Pickup Options
  slug: bigcommerce-storefront-pickup-options
- description: 'BigCommerce Transactions API provides access to order transaction data and payment actions. The API returns transaction details for orders, including payment method information and fraud details when '
  name: Big Commerce Transactions
  slug: bigcommerce-transactions
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Abandoned Cart Emails API from BigCommerce — 3 operation(s) for abandoned cart emails.
  name: BigCommerce Abandoned Cart Emails API
  phrasing_intents:
  - id: getAbandonedCartEmailTemplates
    intent: List abandoned cart email templates
    question: Which abandoned cart emails are set up for my store?
  - id: createAbandonedCartEmailTemplate
    intent: Create an abandoned cart email template
    question: How do I send a discount coupon to shoppers who left items in their cart?
  - id: getAbandonedCartEmailTemplate
    intent: Get an abandoned cart email template
    question: What does a specific abandoned cart email template contain?
  - id: updateAbandonedCartEmailTemplate
    intent: Update an abandoned cart email template
    question: Can I change the coupon code on an existing abandoned cart email?
  - id: deleteAbandonedCartEmailTemplate
    intent: Delete an abandoned cart email template
    question: How do I remove an abandoned cart email template?
  - id: getDefaultAbandonedCartEmailTemplate
    intent: Get the default abandoned cart email template
    question: What is the default abandoned cart email template?
  phrasing_ops: 6
  slug: bigcommerce-abandoned-cart-emails-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Abandoned Cart Settings API from BigCommerce — 1 operation(s) for abandoned cart settings.
  name: BigCommerce Abandoned Cart Settings API
  phrasing_intents:
  - id: getGlobalAbandonedCartSettings
    intent: Get global abandoned cart settings
    question: What abandoned cart settings are enabled on my store?
  phrasing_ops: 1
  slug: bigcommerce-abandoned-cart-settings-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Abandoned Carts API from BigCommerce — 1 operation(s) for abandoned carts.
  name: BigCommerce Abandoned Carts API
  phrasing_intents:
  - id: getAbandonedCarts
    intent: Get an abandoned cart from its token
    question: How do I find the cart ID behind an abandoned cart email link?
  phrasing_ops: 1
  slug: bigcommerce-abandoned-carts-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Abandoned Carts Settings API from BigCommerce — 2 operation(s) for abandoned carts settings.
  name: BigCommerce Abandoned Carts Settings API
  phrasing_intents:
  - id: updateGlobalAbandonedCartSettings
    intent: Update store-wide abandoned cart settings
    question: How do I turn on abandoned cart emails for the whole store?
  - id: getChannelAbandonedCartSettings
    intent: Get a channel's abandoned cart settings
    question: What abandoned cart settings are overridden for one sales channel?
  - id: updateChannelAbandonedCartSettings
    intent: Update a channel's abandoned cart settings
    question: How do I turn off abandoned cart emails for just one channel?
  phrasing_ops: 3
  slug: bigcommerce-abandoned-carts-settings-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Active Theme API from BigCommerce — 1 operation(s) for active theme.
  name: BigCommerce Active Theme API
  phrasing_intents:
  - id: getChannelActiveTheme
    intent: Get the theme active on a channel
    question: Which theme is currently active on a store channel?
  phrasing_ops: 1
  slug: bigcommerce-active-theme-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Addresses API from BigCommerce — 1 operation(s) for addresses.
  name: BigCommerce Addresses API
  phrasing_intents:
  - id: getCustomersAddresses
    intent: List customer addresses
    question: Which addresses are on file for my customers?
  - id: createCustomersAddresses
    intent: Add customer addresses
    question: How do I add a new address to a customer?
  - id: updateCustomersAddresses
    intent: Update customer addresses
    question: Can I update several customer addresses in one call?
  - id: deleteCustomersAddresses
    intent: Delete customer addresses
    question: How do I remove an address from a customer?
  phrasing_ops: 4
  slug: bigcommerce-addresses-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Analytics API from BigCommerce — 2 operation(s) for analytics.
  name: BigCommerce Analytics API
  phrasing_intents:
  - id: getAnalyticsProviders
    intent: List web analytics providers
    question: Which web analytics providers are available for my store?
  - id: getAnalyticsProvider
    intent: Get a web analytics provider
    question: How do I look up one analytics provider by ID?
  - id: updateAnalyticsProvider
    intent: Update a web analytics provider
    question: How do I turn on or off an analytics provider?
  phrasing_ops: 3
  slug: bigcommerce-analytics-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The API Token API from BigCommerce — 1 operation(s) for api token.
  name: BigCommerce API Token API
  phrasing_intents:
  - id: createToken
    intent: Create a Storefront API token
    question: How do I get a token to call the Storefront GraphQL API from a browser?
  - id: revokeToken
    intent: Revoke a Storefront API token
    question: Can I revoke a Storefront API token that was leaked?
  phrasing_ops: 2
  slug: bigcommerce-api-token-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Attribute Values API from BigCommerce — 1 operation(s) for attribute values.
  name: BigCommerce Attribute Values API
  phrasing_intents:
  - id: getCustomersAttributeValues
    intent: List customer attribute values
    question: What attribute values are stored on my customers?
  - id: upsertCustomersAttributeValues
    intent: Set or update customer attribute values
    question: How do I set a custom attribute value on a customer?
  - id: deleteCustomersAttributeValues
    intent: Delete customer attribute values
    question: How do I remove an attribute value from a customer?
  phrasing_ops: 3
  slug: bigcommerce-attribute-values-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Attributes API from BigCommerce — 1 operation(s) for attributes.
  name: BigCommerce Attributes API
  phrasing_intents:
  - id: getCustomersAttributes
    intent: List customer attributes
    question: What custom attributes are defined on my customers?
  - id: createCustomersAttributes
    intent: Create customer attributes
    question: How do I add a custom attribute to customers?
  - id: updateCustomersAttributes
    intent: Update customer attributes
    question: How do I change an existing customer attribute?
  - id: deleteCustomersAttributes
    intent: Delete customer attributes
    question: How do I remove a customer attribute?
  phrasing_ops: 4
  slug: bigcommerce-attributes-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v2
  baseurl_source: declared
  description: The Banners API from BigCommerce — 3 operation(s) for banners.
  name: BigCommerce Banners API
  phrasing_intents:
  - id: getBanners
    intent: List store banners
    question: Which banners are showing on my store?
  - id: createBanner
    intent: Create a store banner
    question: How do I add a banner to a product or category page?
  - id: deleteBanners
    intent: Delete all banners
    question: Can I remove every banner from the store at once?
  - id: getBanner
    intent: Get one banner
    question: What content and dates does a specific banner have?
  - id: updateBanner
    intent: Update a banner
    question: Can I change the text or dates of an existing banner?
  - id: deleteBanner
    intent: Delete one banner
    question: How do I remove a single banner?
  - id: getBannersCount
    intent: Count store banners
    question: How many banners does my store have?
  phrasing_ops: 7
  slug: bigcommerce-banners-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Batch Metafields API from BigCommerce — 7 operation(s) for batch metafields.
  name: BigCommerce Batch Metafields API
  phrasing_intents:
  - id: getCartsMetafields
    intent: List cart metafields
    question: What metafields are stored on my shopping carts?
  - id: createCartsMetafields
    intent: Create metafields on shopping carts
    question: Can I add new metafields to my shopping carts?
  - id: updateCartsMetafields
    intent: Update cart metafields in bulk
    question: How do I update several metafields on my shopping carts at once?
  - id: deleteCartsMetafields
    intent: Delete all cart metafields
    question: Can I wipe every metafield off my shopping carts?
  - id: getBrandsMetafields
    intent: List brand metafields
    question: What metafields are stored on my product brands?
  - id: createBrandsMetafields
    intent: Create metafields on brands
    question: Can I add new metafields to my product brands?
  - id: updateBrandsMetafields
    intent: Update brand metafields in bulk
    question: How do I update several metafields on my brands at once?
  - id: deleteBrandsMetafields
    intent: Delete all brand metafields
    question: Can I wipe every metafield off my brands?
  phrasing_ops: 28
  slug: bigcommerce-batch-metafields-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v2
  baseurl_source: declared
  description: The Blog Posts API from BigCommerce — 3 operation(s) for blog posts.
  name: BigCommerce Blog Posts API
  phrasing_intents:
  - id: getBlogPosts
    intent: List blog posts
    question: How do I list all blog posts on my store?
  - id: createBlogPosts
    intent: Create a blog post
    question: How do I write a new blog post for my store?
  - id: deleteBlogPosts
    intent: Delete a page of blog posts
    question: Can I delete several blog posts in one request?
  - id: getBlogPost
    intent: Get a blog post
    question: How do I read one blog post by its ID?
  - id: updateBlogPost
    intent: Update a blog post
    question: How do I edit an existing blog post?
  - id: deleteBlogPost
    intent: Delete a blog post
    question: How do I delete a single blog post?
  - id: getBlogPostsCount
    intent: Count blog posts
    question: How many blog posts does my store have?
  phrasing_ops: 7
  slug: bigcommerce-blog-posts-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v2
  baseurl_source: declared
  description: The Blog Tags API from BigCommerce — 1 operation(s) for blog tags.
  name: BigCommerce Blog Tags API
  phrasing_intents:
  - id: getBlogTags
    intent: List blog tags
    question: What tags are used on my blog posts?
  phrasing_ops: 1
  slug: bigcommerce-blog-tags-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Brands API from BigCommerce — 2 operation(s) for brands.
  name: BigCommerce Brands API
  phrasing_intents:
  - id: getBrands
    intent: List product brands
    question: Which brands are set up in my store?
  - id: createBrand
    intent: Add a product brand
    question: How do I add a new brand for my products?
  - id: deleteBrands
    intent: Delete brands by name
    question: Can I delete brands by name?
  - id: getBrand
    intent: Get a product brand
    question: What are the details of one brand?
  - id: updateBrand
    intent: Update a product brand
    question: How do I change a brand's name or image?
  - id: deleteBrand
    intent: Delete a product brand
    question: How do I delete one brand?
  phrasing_ops: 6
  slug: bigcommerce-brands-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Bulk Pricing Rules API from BigCommerce — 1 operation(s) for bulk pricing rules.
  name: BigCommerce Bulk Pricing Rules API
  phrasing_intents:
  - id: getBulkPricingRule
    intent: Get a product's bulk pricing rule
    question: How do I see the bulk pricing rule on a product?
  - id: updateBulkPricingRule
    intent: Update a product's bulk pricing rule
    question: How do I change the bulk discount on a product?
  - id: deleteBulkPricingRule
    intent: Delete a product's bulk pricing rule
    question: How do I remove a bulk pricing rule from a product?
  phrasing_ops: 3
  slug: bigcommerce-bulk-pricing-rules-api
- baseURL: https://{store_domain}/api/storefront
  baseurl_source: declared
  description: The Cart API from BigCommerce — 2 operation(s) for cart.
  name: BigCommerce Cart API
  phrasing_intents:
  - id: getCart
    intent: Get the current shopper's cart
    question: What does the shopper have in their cart right now?
  - id: createCart
    intent: Create a new cart for a shopper
    question: How do I start a new cart for a shopper?
  - id: deleteCart
    intent: Delete a cart
    question: Can I delete a cart that was abandoned?
  phrasing_ops: 3
  slug: bigcommerce-cart-api
- baseURL: https://{store_domain}/api/storefront
  baseurl_source: declared
  description: The Cart Currency API from BigCommerce — 1 operation(s) for cart currency.
  name: BigCommerce Cart Currency API
  phrasing_intents:
  - id: updateCartCurrency
    intent: Change the currency of a cart
    question: How do I switch a customer's cart to a different currency?
  phrasing_ops: 1
  slug: bigcommerce-cart-currency-api
- baseURL: https://{store_domain}/api/storefront
  baseurl_source: declared
  description: The Cart Items API from BigCommerce — 2 operation(s) for cart items.
  name: BigCommerce Cart Items API
  phrasing_intents:
  - id: addCartLineItem
    intent: Add an item to a storefront cart
    question: How do I add a product to a shopper's cart on the storefront?
  - id: updateCartLineItem
    intent: Update a cart line item
    question: How do I change the quantity of an item already in a cart?
  - id: deleteCartLineItem
    intent: Remove an item from a cart
    question: How do I remove an item from a shopper's cart?
  phrasing_ops: 3
  slug: bigcommerce-cart-items-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Carts (Single) API from BigCommerce — 2 operation(s) for carts (single).
  name: BigCommerce Carts (Single) API
  phrasing_intents:
  - id: createCart
    intent: Create a cart
    question: How do I create a shopping cart for a customer?
  - id: getCart
    intent: Get a cart
    question: How do I look up a cart by its ID?
  - id: updateCart
    intent: Set a cart's customer ID
    question: How do I attach a customer to an existing cart?
  - id: deleteCart
    intent: Delete a cart
    question: How do I delete a cart?
  phrasing_ops: 4
  slug: bigcommerce-carts-single-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Catalog API from BigCommerce — 1 operation(s) for catalog.
  name: BigCommerce Catalog API
  phrasing_intents:
  - id: getSettingsCatalog
    intent: Get catalog settings
    question: How do I see the catalog settings for my store?
  - id: updateSettingsCatalog
    intent: Update catalog settings
    question: How do I turn on product comparisons for my store?
  phrasing_ops: 2
  slug: bigcommerce-catalog-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Categories API from BigCommerce — 1 operation(s) for categories.
  name: BigCommerce Categories API
  phrasing_intents:
  - id: getAllCategories
    intent: List catalog categories
    question: Which categories are in my store catalog?
  - id: createCategories
    intent: Create a catalog category
    question: How do I create a new category in my BigCommerce store?
  - id: updateCategories
    intent: Update existing categories
    question: How do I rename or reorganize categories I already have?
  - id: deleteTreeCategories
    intent: Delete categories
    question: How do I remove categories I no longer sell?
  phrasing_ops: 4
  slug: bigcommerce-categories-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Categories (Deprecated) API from BigCommerce — 2 operation(s) for categories (deprecated).
  name: BigCommerce Categories (Deprecated) API
  phrasing_intents:
  - id: getCategories
    intent: List catalog categories (deprecated)
    question: How do I list all categories in a BigCommerce store using the deprecated catalog endpoint?
  - id: createCategory
    intent: Create a category (deprecated)
    question: How do I create a new category with the deprecated catalog endpoint?
  - id: deleteCategories
    intent: Delete several categories (deprecated)
    question: How do I delete multiple categories at once with the deprecated catalog endpoint?
  - id: getCategory
    intent: Get one category (deprecated)
    question: How do I fetch a single category with the deprecated catalog endpoint?
  - id: updateCategory
    intent: Update a category (deprecated)
    question: How do I rename an existing category with the deprecated catalog endpoint?
  - id: deleteCategory
    intent: Delete one category (deprecated)
    question: How do I delete a single category with the deprecated catalog endpoint?
  phrasing_ops: 6
  slug: bigcommerce-categories-deprecated-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Category Assignments API from BigCommerce — 1 operation(s) for category assignments.
  name: BigCommerce Category Assignments API
  phrasing_intents:
  - id: getProductsCategoryAssignments
    intent: List product-category assignments
    question: Which categories are assigned to a given product?
  - id: createProductsCategoryAssignments
    intent: Assign products to categories
    question: How do I add a product to a category?
  - id: deleteProductsCategoryAssignments
    intent: Remove product-category assignments
    question: How do I take a product out of a category?
  phrasing_ops: 3
  slug: bigcommerce-category-assignments-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Category Trees API from BigCommerce — 2 operation(s) for category trees.
  name: BigCommerce Category Trees API
  phrasing_intents:
  - id: getCategoryTrees
    intent: List catalog category trees
    question: Which category trees exist in my store?
  - id: upsertCategoryTrees
    intent: Create or update category trees
    question: How do I create a new category tree?
  - id: deleteCategoryTrees
    intent: Delete category trees
    question: How do I delete category trees?
  - id: getCategoryTree
    intent: Get a category tree
    question: What categories are in a category tree?
  phrasing_ops: 4
  slug: bigcommerce-category-trees-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Channel Assignments API from BigCommerce — 1 operation(s) for channel assignments.
  name: BigCommerce Channel Assignments API
  phrasing_intents:
  - id: getProductsChannelAssignments
    intent: List which channels each product is assigned to
    question: Which channels is a given product assigned to?
  - id: createProductsChannelAssignments
    intent: Assign products to channels
    question: How do I make my products available on a new channel?
  - id: deleteProductsChannelAssignments
    intent: Remove product-channel assignments
    question: How do I stop a product from being sold on a channel?
  phrasing_ops: 3
  slug: bigcommerce-channel-assignments-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Channel Settings API from BigCommerce — 1 operation(s) for channel settings.
  name: BigCommerce Channel Settings API
  phrasing_intents:
  - id: getCustomersSettingsChannel
    intent: Get customer settings for a channel
    question: What privacy and customer group settings are configured for a specific channel?
  - id: updateCustomersSettingsChannel
    intent: Update customer settings for a channel
    question: How do I restrict which channels a customer can access?
  phrasing_ops: 2
  slug: bigcommerce-channel-settings-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Channels API from BigCommerce — 2 operation(s) for channels.
  name: BigCommerce Channels API
  phrasing_intents:
  - id: getChannels
    intent: List sales channels
    question: Which sales channels are connected to my store?
  - id: createChannel
    intent: Create a sales channel
    question: How do I connect a new sales channel to my store?
  - id: getChannel
    intent: Get a sales channel
    question: What status and configuration does one of my sales channels have?
  - id: updateChannel
    intent: Update a sales channel
    question: How do I rename an existing sales channel?
  phrasing_ops: 4
  slug: bigcommerce-channels-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Checkout API from BigCommerce — 1 operation(s) for checkout.
  name: BigCommerce Checkout API
  phrasing_intents:
  - id: getCheckout
    intent: Get a checkout
    question: How do I look up a checkout by its ID?
  - id: updateCheckout
    intent: Change a checkout's customer message
    question: How do I change the customer message on an existing checkout?
  phrasing_ops: 2
  slug: bigcommerce-checkout-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Checkout Billing Address API from BigCommerce — 2 operation(s) for checkout billing address.
  name: BigCommerce Checkout Billing Address API
  phrasing_intents:
  - id: addCheckoutBillingAddress
    intent: Add a billing address to a checkout
    question: How do I add a billing address to a shopper's checkout?
  - id: updateCheckoutBillingAddress
    intent: Update a checkout's billing address
    question: Can I change the billing address on a checkout after adding it?
  phrasing_ops: 2
  slug: bigcommerce-checkout-billing-address-api
- baseURL: https://{store_domain}/api/storefront
  baseurl_source: declared
  description: The Checkout Cart Items API from BigCommerce — 1 operation(s) for checkout cart items.
  name: BigCommerce Checkout Cart Items API
  phrasing_intents:
  - id: updateCheckoutLineItem
    intent: Update a line item in a checkout cart
    question: How do I change the quantity of an item in a customer's checkout cart?
  - id: deleteCheckoutLineItem
    intent: Remove a line item from a checkout cart
    question: How do I remove an item from a shopper's cart before they check out?
  phrasing_ops: 2
  slug: bigcommerce-checkout-cart-items-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Checkout Consignments API from BigCommerce — 2 operation(s) for checkout consignments.
  name: BigCommerce Checkout Consignments API
  phrasing_intents:
  - id: addCheckoutConsignment
    intent: Add a consignment to a checkout
    question: How do I add a shipping consignment to a guest checkout?
  - id: updateCheckoutConsignment
    intent: Update a consignment on a checkout
    question: How do I change the shipping address on a checkout consignment?
  - id: deleteCheckoutConsignment
    intent: Remove a consignment from a checkout
    question: How do I remove a shipping address from a checkout?
  phrasing_ops: 3
  slug: bigcommerce-checkout-consignments-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Checkout Coupons API from BigCommerce — 2 operation(s) for checkout coupons.
  name: BigCommerce Checkout Coupons API
  phrasing_intents:
  - id: addCheckoutCoupon
    intent: Apply a coupon to a checkout
    question: How do I apply a coupon code to a shopper's cart?
  - id: deleteCheckoutCoupon
    intent: Remove a coupon from a checkout
    question: How do I remove a coupon from a shopper's cart?
  phrasing_ops: 2
  slug: bigcommerce-checkout-coupons-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Checkout Discounts API from BigCommerce — 1 operation(s) for checkout discounts.
  name: BigCommerce Checkout Discounts API
  phrasing_intents:
  - id: addCheckoutDiscount
    intent: Apply a discount to a checkout
    question: How do I apply a discount to an existing checkout?
  phrasing_ops: 1
  slug: bigcommerce-checkout-discounts-api
- baseURL: https://{store_domain}/api/storefront
  baseurl_source: declared
  description: The Checkout Gift Certificates API from BigCommerce — 2 operation(s) for checkout gift certificates.
  name: BigCommerce Checkout Gift Certificates API
  phrasing_intents:
  - id: addCheckoutGiftCertificate
    intent: Apply a gift certificate to a checkout
    question: How do I apply a gift certificate to a shopper's cart?
  - id: deleteCheckoutGiftCertificate
    intent: Remove a gift certificate from a checkout
    question: How do I remove a gift certificate from a checkout?
  phrasing_ops: 2
  slug: bigcommerce-checkout-gift-certificates-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Checkout Orders API from BigCommerce — 1 operation(s) for checkout orders.
  name: BigCommerce Checkout Orders API
  phrasing_intents:
  - id: createOrder
    intent: Create an order from a checkout
    question: How do I turn a customer's cart into an order?
  phrasing_ops: 1
  slug: bigcommerce-checkout-orders-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Checkout Settings API from BigCommerce — 1 operation(s) for checkout settings.
  name: BigCommerce Checkout Settings API
  phrasing_intents:
  - id: getCheckoutSettings
    intent: Get checkout settings
    question: What are my store's checkout settings?
  - id: updateCheckoutSettings
    intent: Update checkout settings
    question: How do I point my checkout to a custom script?
  phrasing_ops: 2
  slug: bigcommerce-checkout-settings-api
- baseURL: https://{store_domain}/api/storefront
  baseurl_source: declared
  description: The Checkout Spam Protection API from BigCommerce — 1 operation(s) for checkout spam protection.
  name: BigCommerce Checkout Spam Protection API
  phrasing_intents:
  - id: checkoutSpamProtection
    intent: Verify a checkout was made by a human
    question: Is a checkout really from a human or a bot?
  phrasing_ops: 1
  slug: bigcommerce-checkout-spam-protection-api
- baseURL: https://{store_domain}/api/storefront
  baseurl_source: declared
  description: The Checkout Store Credit API from BigCommerce — 1 operation(s) for checkout store credit.
  name: BigCommerce Checkout Store Credit API
  phrasing_intents:
  - id: addCheckoutStoreCredit
    intent: Apply store credit to a checkout
    question: How do I apply a shopper's store credit to their cart?
  - id: removeCheckoutStoreCredit
    intent: Remove store credit from a checkout
    question: How do I take store credit off a checkout?
  phrasing_ops: 2
  slug: bigcommerce-checkout-store-credit-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Checkout Token API from BigCommerce — 1 operation(s) for checkout token.
  name: BigCommerce Checkout Token API
  phrasing_intents:
  - id: createCheckoutToken
    intent: Create a token for a guest checkout confirmation
    question: How do I get a single-use token to show a guest shopper a checkout confirmation page?
  phrasing_ops: 1
  slug: bigcommerce-checkout-token-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Complex Rules API from BigCommerce — 2 operation(s) for complex rules.
  name: BigCommerce Complex Rules API
  phrasing_intents:
  - id: getProductComplexRules
    intent: List a product's complex rules
    question: What complex rules are set on a product?
  - id: createProductComplexRule
    intent: Add a complex rule to a product
    question: How do I change a product's price or weight conditionally?
  - id: getProductComplexRule
    intent: Get one complex rule on a product
    question: What conditions and adjusters does a specific complex rule use?
  - id: updateProductComplexRule
    intent: Update a product's complex rule
    question: Can I change the conditions of an existing complex rule?
  - id: deleteProductComplexRule
    intent: Delete a product's complex rule
    question: How do I remove a complex rule from a product?
  phrasing_ops: 5
  slug: bigcommerce-complex-rules-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Consent API from BigCommerce — 2 operation(s) for consent.
  name: BigCommerce Consent API
  phrasing_intents:
  - id: getCustomerConsent
    intent: Check a customer's cookie consent status
    question: Has this customer given consent to analytics cookies?
  - id: updateCustomerConsent
    intent: Update a customer's consent status
    question: How do I update a customer's consent to allow data collection?
  - id: postCookieConsent
    intent: Set a shopper's cookie consent preferences
    question: How do I record a shopper's choice on analytics, functional and targeting cookies?
  phrasing_ops: 3
  slug: bigcommerce-consent-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v2
  baseurl_source: declared
  description: The Countries API from BigCommerce — 3 operation(s) for countries.
  name: BigCommerce Countries API
  phrasing_intents:
  - id: getCountries
    intent: List all countries
    question: Which countries and territories does BigCommerce support?
  - id: getCountry
    intent: Get one country
    question: What is the name and ISO code of a specific country?
  - id: getCountriesCount
    intent: Count all countries
    question: How many countries are in the BigCommerce country list?
  phrasing_ops: 3
  slug: bigcommerce-countries-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v2
  baseurl_source: declared
  description: The Coupons API from BigCommerce — 3 operation(s) for coupons.
  name: BigCommerce Coupons API
  phrasing_intents:
  - id: getCoupons
    intent: List store coupons
    question: What coupons are set up in my store?
  - id: createCoupon
    intent: Create a new coupon
    question: How do I create a coupon that gives a percentage off?
  - id: deleteCoupons
    intent: Delete several coupons at once
    question: Can I delete multiple coupons in one request?
  - id: getCouponsCount
    intent: Count the store's coupons
    question: How many coupons does my store have?
  - id: updateCoupon
    intent: Update an existing coupon
    question: How do I change the discount amount on a coupon?
  - id: deleteCoupon
    intent: Delete one coupon
    question: How do I remove a single coupon?
  phrasing_ops: 6
  slug: bigcommerce-coupons-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v2
  baseurl_source: declared
  description: The Currencies (Bulk) API from BigCommerce — 1 operation(s) for currencies (bulk).
  name: BigCommerce Currencies (Bulk) API
  phrasing_intents:
  - id: getCurrencies
    intent: List the store's currencies
    question: Which currencies are available to display on my store?
  - id: createCurrency
    intent: Add a new currency to the store
    question: How do I add a new currency so customers can pay in it?
  - id: deleteCurrencies
    intent: Remove all non-default currencies
    question: How do I remove every currency except the default one?
  phrasing_ops: 3
  slug: bigcommerce-currencies-bulk-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v2
  baseurl_source: declared
  description: The Currencies (Single) API from BigCommerce — 1 operation(s) for currencies (single).
  name: BigCommerce Currencies (Single) API
  phrasing_intents:
  - id: getCurrency
    intent: Get a currency
    question: What exchange rate and symbol does a currency use?
  - id: updateCurrency
    intent: Update a currency
    question: How do I change a currency's exchange rate?
  - id: deleteCurrency
    intent: Delete a currency
    question: Can I delete a currency that is the default?
  phrasing_ops: 3
  slug: bigcommerce-currencies-single-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Currency Assignments API from BigCommerce — 2 operation(s) for currency assignments.
  name: BigCommerce Currency Assignments API
  phrasing_intents:
  - id: getAllCurrencyAssignments
    intent: List currency assignments across all channels
    question: Which currencies are enabled across every channel in my store?
  - id: createMultipleChannelsCurrencyAssignments
    intent: Set currency assignments for several channels
    question: How do I assign currencies to several channels at once?
  - id: updateMultipleChannelsCurrencyAssignments
    intent: Update currency assignments for several channels
    question: Can I change the default currency for multiple channels in one request?
  - id: getSingleChannelCurrencyAssignments
    intent: Get a channel's currency assignments
    question: Which currencies are enabled on one specific channel?
  - id: createSingleChannelCurrencyAssignments
    intent: Set enabled and default currencies for a store channel
    question: How do I let customers in one store channel pay in multiple currencies?
  - id: updateSingleChannelCurrencyAssignments
    intent: Update a channel's currency assignments
    question: How do I change the default currency on one channel?
  - id: deleteSingleChannelCurrencyAssignments
    intent: Remove a channel's currency assignments
    question: What happens to a channel's currency settings when I delete its assignments?
  phrasing_ops: 7
  slug: bigcommerce-currency-assignments-api
- baseURL: https://{store_domain}
  baseurl_source: declared
  description: The Current Customers API from BigCommerce — 1 operation(s) for current customers.
  name: BigCommerce Current Customers API
  phrasing_intents:
  - id: getCurrentCustomer
    intent: Identify the logged-in customer
    question: How do I find out which customer is logged in on the storefront?
  phrasing_ops: 1
  slug: bigcommerce-current-customers-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Custom Fields API from BigCommerce — 2 operation(s) for custom fields.
  name: BigCommerce Custom Fields API
  phrasing_intents:
  - id: getProductCustomFields
    intent: List a product's custom fields
    question: What custom fields are attached to a product?
  - id: createProductCustomField
    intent: Add a custom field to a product
    question: How do I add a custom field to a product, like a serial number?
  - id: getProductCustomField
    intent: Get one custom field on a product
    question: What value is stored in a specific custom field on a product?
  - id: updateProductCustomField
    intent: Update a product custom field
    question: How do I change the value of an existing custom field on a product?
  - id: deleteProductCustomField
    intent: Delete a custom field from a product
    question: How do I remove a custom field from a product?
  phrasing_ops: 5
  slug: bigcommerce-custom-fields-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Custom Template Associations API from BigCommerce — 1 operation(s) for custom template associations.
  name: BigCommerce Custom Template Associations API
  phrasing_intents:
  - id: getCustomTemplateAssociations
    intent: List custom template associations
    question: Which custom templates are assigned to products, categories and brands across my storefronts?
  - id: upsertCustomTemplateAssociations
    intent: Set a custom template for storefront entities
    question: Can I choose which custom template a product or category uses in the storefront?
  - id: deleteCustomTemplateAssociations
    intent: Delete custom template associations
    question: How do I remove a custom template association for a product?
  phrasing_ops: 3
  slug: bigcommerce-custom-template-associations-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Customer Batch Metafields API from BigCommerce — 1 operation(s) for customer batch metafields.
  name: BigCommerce Customer Batch Metafields API
  phrasing_intents:
  - id: getallCustomersMetafields
    intent: List customer metafields
    question: What custom fields are stored on my customers?
  - id: createCustomersMetafields
    intent: Create many customer metafields at once
    question: Can I create metafields on many customers in a single request?
  - id: updateCustomersMetafields
    intent: Update many customer metafields at once
    question: How do I update several customer metafields in one request?
  - id: deleteCustomersMetafields
    intent: Delete all customer metafields
    question: Can I wipe every metafield off all customers?
  phrasing_ops: 4
  slug: bigcommerce-customer-batch-metafields-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Customer Impersonation Token API from BigCommerce — 1 operation(s) for customer impersonation token.
  name: BigCommerce Customer Impersonation Token API
  phrasing_intents:
  - id: createTokenWithCustomerImpersonation
    intent: Create a storefront token for customer impersonation
    question: How do I impersonate a customer in the storefront GraphQL API?
  phrasing_ops: 1
  slug: bigcommerce-customer-impersonation-token-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Customer Metafields API from BigCommerce — 2 operation(s) for customer metafields.
  name: BigCommerce Customer Metafields API
  phrasing_intents:
  - id: getCustomersMetafields
    intent: List a customer's metafields
    question: What metafields are stored on a customer?
  - id: createCustomerMetafields
    intent: Add a metafield to a customer
    question: How do I store a custom field on a customer?
  - id: getMetafieldsCustomerId
    intent: Get one metafield on a customer
    question: What is stored in a specific metafield on a customer?
  - id: updateCustomerMetafield
    intent: Update a customer metafield
    question: How do I change a custom field on a customer?
  - id: deleteCustomerMetafieldsId
    intent: Delete a customer metafield
    question: How do I remove a custom field from a customer?
  phrasing_ops: 5
  slug: bigcommerce-customer-metafields-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Customers API from BigCommerce — 1 operation(s) for customers.
  name: BigCommerce Customers API
  phrasing_intents:
  - id: getCustomers
    intent: List customers
    question: Which customers signed up on a given date?
  - id: createCustomers
    intent: Create new customers
    question: How do I add a new customer to my BigCommerce store?
  - id: updateCustomers
    intent: Update existing customers
    question: Can I update several customers in one call?
  - id: deleteCustomers
    intent: Delete customers
    question: How do I delete a customer by ID?
  phrasing_ops: 4
  slug: bigcommerce-customers-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Customs Information API from BigCommerce — 1 operation(s) for customs information.
  name: BigCommerce Customs Information API
  phrasing_intents:
  - id: getCustomsInformation
    intent: Get customs information for products
    question: What country and tariff code are set on a product for export?
  - id: deleteCustomsInformation
    intent: Delete product customs information
    question: How do I remove customs information from a product?
  - id: updateCustomsInformation
    intent: Create or update product customs information
    question: How do I set the country of origin and tariff code on a product?
  phrasing_ops: 3
  slug: bigcommerce-customs-information-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Email Statuses API from BigCommerce — 1 operation(s) for email statuses.
  name: BigCommerce Email Statuses API
  phrasing_intents:
  - id: getSettingsEmailStatuses
    intent: Get transactional email settings
    question: Are abandoned cart emails turned on for my store?
  - id: updateSettingsEmailStatuses
    intent: Turn transactional emails on or off
    question: How do I disable the abandoned cart email?
  phrasing_ops: 2
  slug: bigcommerce-email-statuses-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Email Templates API from BigCommerce — 2 operation(s) for email templates.
  name: BigCommerce Email Templates API
  phrasing_intents:
  - id: getEmailTemplates
    intent: List email templates
    question: Which email templates are available for my store?
  - id: getEmailTemplate
    intent: Get an email template
    question: What does a specific email template contain?
  - id: updateEmailTemplate
    intent: Update or override an email template
    question: How do I change the subject of a global email template?
  - id: deleteEmailTemplateOverride
    intent: Remove a channel email template override
    question: How do I restore an email template to its global default for one channel?
  phrasing_ops: 4
  slug: bigcommerce-email-templates-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Favicon Image API from BigCommerce — 1 operation(s) for favicon image.
  name: BigCommerce Favicon Image API
  phrasing_intents:
  - id: createSettingsFaviconImage
    intent: Upload a favicon image
    question: How do I upload a new favicon for my store?
  phrasing_ops: 1
  slug: bigcommerce-favicon-image-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Form Field Values API from BigCommerce — 1 operation(s) for form field values.
  name: BigCommerce Form Field Values API
  phrasing_intents:
  - id: getCustomersFormFieldValues
    intent: List a customer's form field values
    question: What values have customers filled in on custom signup fields?
  - id: updateCustomerFormFieldValues
    intent: Set or update a customer's form field values
    question: How do I save values for custom signup fields on a customer?
  phrasing_ops: 2
  slug: bigcommerce-form-field-values-api
- baseURL: https://{store_domain}/api/storefront
  baseurl_source: declared
  description: The Form Fields API from BigCommerce — 1 operation(s) for form fields.
  name: BigCommerce Form Fields API
  phrasing_intents:
  - id: getFormFields
    intent: Get the form fields on a storefront
    question: What form fields does my BigCommerce storefront use for checkout?
  phrasing_ops: 1
  slug: bigcommerce-form-fields-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v2
  baseurl_source: declared
  description: The Gift Certificates API from BigCommerce — 2 operation(s) for gift certificates.
  name: BigCommerce Gift Certificates API
  phrasing_intents:
  - id: getGiftCertificate
    intent: Get one gift certificate
    question: How do I look up a single gift certificate by its ID?
  - id: updateGiftCertificate
    intent: Send or change a gift certificate
    question: How do I send a gift certificate to a recipient's email?
  - id: deleteGiftCertificate
    intent: Delete one gift certificate
    question: How do I delete a single gift certificate?
  - id: getGiftCertificates
    intent: List gift certificates
    question: Which gift certificates have been issued to a particular customer?
  - id: createGiftCertificate
    intent: Create a gift certificate
    question: How do I create a gift certificate to send to a friend?
  - id: deleteGiftCertificates
    intent: Delete all gift certificates
    question: How do I clear every gift certificate from the store at once?
  phrasing_ops: 6
  slug: bigcommerce-gift-certificates-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Global Settings API from BigCommerce — 1 operation(s) for global settings.
  name: BigCommerce Global Settings API
  phrasing_intents:
  - id: getCustomersSettings
    intent: Get global customer settings
    question: What privacy and customer group settings are configured globally?
  - id: updateCustomersSettings
    intent: Update global customer settings
    question: How do I change the privacy settings for all customers?
  phrasing_ops: 2
  slug: bigcommerce-global-settings-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Images API from BigCommerce — 6 operation(s) for images.
  name: BigCommerce Images API
  phrasing_intents:
  - id: createBrandImage
    intent: Upload a brand logo image
    question: How do I upload a logo image for a brand?
  - id: deleteBrandImage
    intent: Remove a brand's logo image
    question: How do I remove a brand's logo image?
  - id: createCategoryImage
    intent: Upload a category image
    question: How do I upload a banner image for a category?
  - id: deleteCategoryImage
    intent: Remove a category image
    question: How do I remove a category's banner image?
  - id: createProductModifierImage
    intent: Upload an image for a product modifier value
    question: How do I show a picture when a product option value is selected?
  - id: createProductVariantImage
    intent: Set the image for a product variant
    question: How do I show a specific image when a product variant is selected?
  - id: getProductImages
    intent: List a product's images
    question: What images are attached to a product?
  - id: createProductImage
    intent: Upload an image to a product
    question: How do I upload a new image to a product?
  phrasing_ops: 11
  slug: bigcommerce-images-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Import-Export API from BigCommerce — 6 operation(s) for import-export.
  name: BigCommerce Import-Export API
  phrasing_intents:
  - id: getRedirectImportExportJobs
    intent: List redirect import-export jobs
    question: What 301 redirect import and export jobs have run on my store?
  - id: createRedirectExportJob
    intent: Export 301 redirects
    question: How do I export all my store's 301 redirects to a CSV?
  - id: createRedirectImportJob
    intent: Import 301 redirects from a CSV
    question: How do I bulk import 301 redirects from a CSV file?
  - id: getRedirectExportEvents
    intent: Stream live updates from a redirect export
    question: Can I watch progress on a redirect export as it happens?
  - id: getRedirectImportEvents
    intent: Stream live updates from a redirect import
    question: Can I watch a redirect import as it processes?
  - id: getRedirectExportDownload
    intent: Download a redirect export CSV
    question: Where do I download the CSV of a redirect export?
  phrasing_ops: 6
  slug: bigcommerce-import-export-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Inventory API from BigCommerce — 1 operation(s) for inventory.
  name: BigCommerce Inventory API
  phrasing_intents:
  - id: getSettingsInventory
    intent: Get inventory settings
    question: How is stock handled when a product runs out of stock?
  - id: updateSettingsInventory
    intent: Update inventory settings
    question: How do I stop stock from dropping when a customer cancels an order?
  phrasing_ops: 2
  slug: bigcommerce-inventory-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Inventory Notifications API from BigCommerce — 1 operation(s) for inventory notifications.
  name: BigCommerce Inventory Notifications API
  phrasing_intents:
  - id: getSettingsInventoryNotifications
    intent: Get inventory notification settings
    question: Where do I set the email address for low stock notifications?
  - id: updateSettingsInventoryNotifications
    intent: Update inventory notification settings
    question: How do I change the low stock email address?
  phrasing_ops: 2
  slug: bigcommerce-inventory-notifications-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Items API from BigCommerce — 2 operation(s) for items.
  name: BigCommerce Items API
  phrasing_intents:
  - id: addCartLineItems
    intent: Add items to a cart
    question: How do I add a product to a shopper's cart?
  - id: updateCartLineItem
    intent: Update a cart line item
    question: Can I change the quantity of an item already in a cart?
  - id: deleteCartLineItem
    intent: Remove a line item from a cart
    question: How do I remove an item from a shopper's cart?
  phrasing_ops: 3
  slug: bigcommerce-items-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Listings API from BigCommerce — 2 operation(s) for listings.
  name: BigCommerce Listings API
  phrasing_intents:
  - id: getChannelListings
    intent: List a channel's product listings
    question: Which products are listed on a channel?
  - id: createChannelListings
    intent: List a channel's product listings
    question: How do I list a product on a channel?
  - id: updateChannelListings
    intent: Update channel listings
    question: How do I change the price or stock of products on a channel?
  - id: getChannelListing
    intent: Get one channel listing
    question: What price and stock does a channel listing have?
  phrasing_ops: 4
  slug: bigcommerce-listings-api
- baseURL: https://{store_domain}
  baseurl_source: declared
  description: The Login Token API from BigCommerce — 1 operation(s) for login token.
  name: BigCommerce Login Token API
  phrasing_intents:
  - id: getCustomerLogin
    intent: Log a customer into the store
    question: How do I send a customer a link to log in to my store?
  phrasing_ops: 1
  slug: bigcommerce-login-token-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Logo API from BigCommerce — 1 operation(s) for logo.
  name: BigCommerce Logo API
  phrasing_intents:
  - id: getSettingsLogo
    intent: Get the store's logo settings
    question: What logo type and text is set for my store?
  - id: updateSettingsLogo
    intent: Set the store's logo type and text
    question: How do I change the store's logo type to text?
  phrasing_ops: 2
  slug: bigcommerce-logo-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Logo Image API from BigCommerce — 1 operation(s) for logo image.
  name: BigCommerce Logo Image API
  phrasing_intents:
  - id: createSettingsLogoImage
    intent: Upload a storefront logo image
    question: How do I upload a logo image for my BigCommerce storefront?
  phrasing_ops: 1
  slug: bigcommerce-logo-image-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Manage Webhooks (Bulk) API from BigCommerce — 1 operation(s) for manage webhooks (bulk).
  name: BigCommerce Manage Webhooks (Bulk) API
  phrasing_intents:
  - id: createWebhooks
    intent: Create a webhook
    question: How do I get notified when an order is placed?
  - id: getWebhooks
    intent: List store webhooks
    question: Which webhooks are set up on my store?
  phrasing_ops: 2
  slug: bigcommerce-manage-webhooks-bulk-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Manage Webhooks (Single) API from BigCommerce — 1 operation(s) for manage webhooks (single).
  name: BigCommerce Manage Webhooks (Single) API
  phrasing_intents:
  - id: getWebhook
    intent: Get a webhook
    question: How do I look up one webhook by its ID?
  - id: updateWebhook
    intent: Update a webhook
    question: How do I deactivate a webhook without deleting it?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I remove a webhook I no longer need?
  phrasing_ops: 3
  slug: bigcommerce-manage-webhooks-single-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Menus API from BigCommerce — 1 operation(s) for menus.
  name: BigCommerce Menus API
  phrasing_intents:
  - id: getChannelMenus
    intent: List a channel's Control Panel menus
    question: Which Control Panel side navigation menus are configured for a channel?
  - id: createChannelMenus
    intent: Set a channel's Control Panel menus
    question: How do I replace the Control Panel side navigation menus of a channel?
  - id: deleteChannelMenus
    intent: Remove a channel's Control Panel menus
    question: Can I clear the Control Panel side navigation menus from a channel?
  phrasing_ops: 3
  slug: bigcommerce-menus-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Methods API from BigCommerce — 1 operation(s) for methods.
  name: BigCommerce Methods API
  phrasing_intents:
  - id: getPaymentMethods
    intent: List payment methods accepted for an order
    question: Which payment methods can I offer a shopper on a checkout?
  phrasing_ops: 1
  slug: bigcommerce-methods-api
- baseURL: https://{store_domain}/api/storefront
  baseurl_source: declared
  description: The Order API from BigCommerce — 1 operation(s) for order.
  name: BigCommerce Order API
  phrasing_intents:
  - id: getOrder
    intent: Get an order placed on the storefront
    question: Can I get the order data right after a customer places an order on the storefront?
  phrasing_ops: 1
  slug: bigcommerce-order-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Order Settings API from BigCommerce — 2 operation(s) for order settings.
  name: BigCommerce Order Settings API
  phrasing_intents:
  - id: getGlobalOrderSettings
    intent: Get global order settings
    question: What are my store's global order settings?
  - id: updateGlobalOrderSettings
    intent: Update global order settings
    question: How do I change how orders are handled store-wide?
  - id: getChannelOrderSettings
    intent: Get a channel's order settings
    question: What order settings apply to one channel?
  - id: updateChannelOrderSettings
    intent: Update a channel's order settings
    question: How do I change how one channel handles orders?
  phrasing_ops: 4
  slug: bigcommerce-order-settings-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v2
  baseurl_source: declared
  description: The Pages API from BigCommerce — 2 operation(s) for pages.
  name: BigCommerce Pages API
  phrasing_intents:
  - id: getPages
    intent: List pages (deprecated)
    question: How do I list all the pages on my store with the deprecated pages API?
  - id: createPage
    intent: Create a page (deprecated)
    question: How do I create a new page with the deprecated pages API?
  - id: getPage
    intent: Get a page (deprecated)
    question: How do I fetch one page by ID with the deprecated pages API?
  - id: updatePage
    intent: Update a page (deprecated)
    question: How do I update an existing page with the deprecated pages API?
  - id: deletePage
    intent: Delete a page (deprecated)
    question: How do I delete a page with the deprecated pages API?
  phrasing_ops: 5
  slug: bigcommerce-pages-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Pages (Bulk) API from BigCommerce — 1 operation(s) for pages (bulk).
  name: BigCommerce Pages (Bulk) API
  phrasing_intents:
  - id: getPages
    intent: List content pages
    question: Which content pages exist on my store?
  - id: createPages
    intent: Create content pages
    question: How do I add a new page to my store?
  - id: updatePages
    intent: Update content pages
    question: Can I edit several content pages in one request?
  - id: deletePages
    intent: Delete content pages
    question: Can I delete several pages at once?
  phrasing_ops: 4
  slug: bigcommerce-pages-bulk-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Pages (Single) API from BigCommerce — 1 operation(s) for pages (single).
  name: BigCommerce Pages (Single) API
  phrasing_intents:
  - id: getPage
    intent: Get a content page
    question: How do I fetch a single page's title, body and URL?
  - id: updatePage
    intent: Update a content page
    question: How do I make a page visible in the navigation menu?
  - id: deletePage
    intent: Delete a content page
    question: How do I remove a page from my store?
  phrasing_ops: 3
  slug: bigcommerce-pages-single-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Payment Actions API from BigCommerce — 7 operation(s) for payment actions.
  name: BigCommerce Payment Actions API
  phrasing_intents:
  - id: captureOrderPayment
    intent: Capture a customer's order payment
    question: How do I capture the payment on an order that was authorized but not yet captured?
  - id: voidOrderPayment
    intent: Void an order's payment
    question: How do I cancel a payment on an order that hasn't been captured yet?
  - id: createOrderRefundQuotes
    intent: Quote a refund for an order
    question: How much would a refund of certain items on an order come to, including tax?
  - id: createOrderRefund
    intent: Issue a refund on an order
    question: How do I refund part of an order back to the customer?
  - id: getOrderRefunds
    intent: List refunds on an order
    question: Which refunds have been issued against a particular order?
  - id: getOrderRefund
    intent: Get one order refund
    question: What are the details of a specific refund on an order?
  - id: getOrdersRefunds
    intent: List all order refunds
    question: Which refunds have been issued across my store?
  - id: createOrdersRefundQuotes
    intent: Quote refunds for several orders at once
    question: Can I get refund quotes for a batch of orders in one request?
  phrasing_ops: 8
  slug: bigcommerce-payment-actions-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: BigCommerce Placements API Definition.
  name: BigCommerce Placement API
  phrasing_intents:
  - id: createPlacement
    intent: Place a widget on a page
    question: How do I add a widget to a specific page template?
  - id: getPlacements
    intent: List content placements
    question: Which content widgets are placed on my store's pages?
  - id: getPlacement
    intent: Get a content placement
    question: What template and region does a specific placement target?
  - id: updatePlacement
    intent: Update a content placement
    question: Can I move an existing widget placement to a different region?
  - id: deletePlacement
    intent: Delete a content placement
    question: How do I remove a widget from a page?
  phrasing_ops: 5
  slug: bigcommerce-placement-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Price Lists API from BigCommerce — 2 operation(s) for price lists.
  name: BigCommerce Price Lists API
  phrasing_intents:
  - id: getPriceLists
    intent: List price lists
    question: What price lists are set up for customer group pricing?
  - id: createPriceList
    intent: Create a price list
    question: How do I create a new price list for a customer group?
  - id: deletePriceLists
    intent: Delete several price lists
    question: Can I delete multiple price lists at once?
  - id: getPriceList
    intent: Get a price list
    question: How do I look up one price list by ID?
  - id: updatePriceList
    intent: Update a price list
    question: How do I rename an existing price list?
  - id: deletePriceList
    intent: Delete a price list
    question: How do I delete one price list?
  phrasing_ops: 6
  slug: bigcommerce-price-lists-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Price Lists Assignments API from BigCommerce — 2 operation(s) for price lists assignments.
  name: BigCommerce Price Lists Assignments API
  phrasing_intents:
  - id: getListOfPriceListAssignments
    intent: List price list assignments
    question: Which price list is assigned to a customer group on a channel?
  - id: createPriceListAssignments
    intent: Assign a price list to customer groups
    question: How do I set different prices for different customer groups?
  - id: deletePriceListAssignments
    intent: Remove price list assignments
    question: How do I remove a price list assignment for a customer group?
  - id: upsertPriceListAssignment
    intent: Assign a price list to one customer group
    question: How do I give a single customer group a price list on a channel?
  phrasing_ops: 4
  slug: bigcommerce-price-lists-assignments-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Price Lists Records API from BigCommerce — 4 operation(s) for price lists records.
  name: BigCommerce Price Lists Records API
  phrasing_intents:
  - id: upsertPriceListsRecords
    intent: Create or update many price list records at once
    question: How do I bulk load price list records for several variants in one request?
  - id: getPriceListRecords
    intent: List price list records for a price list
    question: What prices are set for a given price list across my variants?
  - id: upsertPriceListRecords
    intent: Upsert records into a price list
    question: How do I create or update many price records in a single price list with one request?
  - id: deletePriceListRecords
    intent: Delete price list records for a price list
    question: How do I remove price list records for a whole price list?
  - id: getPriceListRecordsByVariantId
    intent: List price list records for a variant
    question: What prices are set for one variant across all my price lists?
  - id: getPriceListRecord
    intent: Get a variant's price on a price list by currency
    question: What is the price of a variant on a price list in a given currency?
  - id: setPriceListRecord
    intent: Set a price list record for a variant and currency
    question: How do I set a custom price for a variant in one currency on a price list?
  - id: deletePriceListRecord
    intent: Delete a price list record for a variant and currency
    question: How do I remove a variant's price in one currency from a price list?
  phrasing_ops: 8
  slug: bigcommerce-price-lists-records-api
- baseURL: https://payments.bigcommerce.com/stores/{store_hash}
  baseurl_source: declared
  description: The Processing API from BigCommerce — 1 operation(s) for processing.
  name: BigCommerce Processing API
  phrasing_intents:
  - id: PaymentsPost
    intent: Process a payment for an order
    question: How do I charge a customer's card for an order?
  phrasing_ops: 1
  slug: bigcommerce-processing-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Product Modifiers API from BigCommerce — 2 operation(s) for product modifiers.
  name: BigCommerce Product Modifiers API
  phrasing_intents:
  - id: getProductModifiers
    intent: List a product's modifiers
    question: What modifiers are attached to a product?
  - id: createProductModifier
    intent: Add a modifier to a product
    question: How do I make a product option required at checkout?
  - id: getProductModifier
    intent: Get one product modifier
    question: What type and required setting does a specific product modifier have?
  - id: updateProductModifier
    intent: Update a product modifier
    question: Can I change the required setting of an existing product modifier?
  - id: deleteProductModifier
    intent: Delete a product modifier
    question: How do I remove a modifier from a product?
  phrasing_ops: 5
  slug: bigcommerce-product-modifiers-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Product Tax Properties API from BigCommerce — 1 operation(s) for product tax properties.
  name: BigCommerce Product Tax Properties API
  phrasing_intents:
  - id: getProductsTaxProperties
    intent: Get tax properties for products
    question: What tax properties are set on a product?
  - id: updateProductTaxProperties
    intent: Set or update product tax properties
    question: How do I set tax properties on products?
  - id: deleteProductTaxProperties
    intent: Remove tax properties from products
    question: How do I clear tax properties from products?
  phrasing_ops: 3
  slug: bigcommerce-product-tax-properties-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Product Variant Options API from BigCommerce — 2 operation(s) for product variant options.
  name: BigCommerce Product Variant Options API
  phrasing_intents:
  - id: getProductVariantOptions
    intent: List a product's variant options
    question: What options are available for a product's variants?
  - id: createProductVariantOption
    intent: Add a variant option to a product
    question: How do I add a new option like size or colour to a product?
  - id: getProductVariantOption
    intent: Get one variant option
    question: What values does a specific variant option have?
  - id: updateProductVariantOption
    intent: Update a variant option
    question: Can I change the name or values of an existing variant option?
  - id: deleteProductVariantOption
    intent: Delete a variant option
    question: How do I remove an option like size from a product?
  phrasing_ops: 5
  slug: bigcommerce-product-variant-options-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Product Variants API from BigCommerce — 2 operation(s) for product variants.
  name: BigCommerce Product Variants API
  phrasing_intents:
  - id: getProductVariants
    intent: List a product's variants
    question: What variants exist for a configurable product?
  - id: createProductVariant
    intent: Create a product variant
    question: How do I add a new SKU variant to a product?
  - id: getProductVariant
    intent: Get one product variant
    question: What price and inventory does a specific variant have?
  - id: updateProductVariant
    intent: Update a product variant
    question: How do I change the price of an existing variant?
  - id: deleteProductVariant
    intent: Delete a product variant
    question: How do I remove a variant from a product?
  phrasing_ops: 5
  slug: bigcommerce-product-variants-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Products API from BigCommerce — 3 operation(s) for products.
  name: BigCommerce Products API
  phrasing_intents:
  - id: getProducts
    intent: List products
    question: How do I list all products in my store?
  - id: updateProducts
    intent: Update products in bulk
    question: How do I update several products in one request?
  - id: createProduct
    intent: Create a product
    question: How do I add a new product to my store?
  - id: deleteProducts
    intent: Delete products
    question: How do I delete products from my store?
  - id: getProduct
    intent: Get a product
    question: How do I look up one product by ID?
  - id: updateProduct
    intent: Update a product
    question: How do I change a product's price and weight?
  - id: deleteProduct
    intent: Delete a product
    question: How do I remove a product from my store?
  - id: getPrices
    intent: Calculate batch pricing for products
    question: How do I get prices for several products in one request?
  phrasing_ops: 8
  slug: bigcommerce-products-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v2
  baseurl_source: declared
  description: The Redirects API from BigCommerce — 4 operation(s) for redirects.
  name: BigCommerce Redirects API
  phrasing_intents:
  - id: getRedirects
    intent: List legacy redirect URLs (deprecated)
    question: Can I still list all redirect URLs with the deprecated redirects endpoint?
  - id: createRedirect
    intent: Create a legacy redirect URL (deprecated)
    question: Can I still create a redirect URL with the deprecated redirects endpoint?
  - id: deleteRedirects
    intent: Delete all legacy redirects (deprecated)
    question: Can I still delete every redirect URL at once with the deprecated endpoint?
  - id: getRedirect
    intent: Get one legacy redirect URL (deprecated)
    question: Can I still fetch a single redirect URL with the deprecated endpoint?
  - id: updateRedirect
    intent: Update a legacy redirect URL (deprecated)
    question: Can I still update a redirect URL with the deprecated endpoint?
  - id: deleteRedirect
    intent: Delete one legacy redirect (deprecated)
    question: Can I still delete a single redirect URL with the deprecated endpoint?
  - id: getRedirectsCount
    intent: Count legacy redirects (deprecated)
    question: Can I still count redirect URLs with the deprecated endpoint?
  - id: getStorefrontRedirects
    intent: List redirects across all storefronts
    question: Which call returns all 301 redirects across every storefront?
  phrasing_ops: 10
  slug: bigcommerce-redirects-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Redirects - Cart Redirect URLs API from BigCommerce — 1 operation(s) for redirects - cart redirect urls.
  name: BigCommerce Redirects - Cart Redirect URLs API
  phrasing_intents:
  - id: createCartRedirectURL
    intent: Create a redirect URL for a cart
    question: How do I give a shopper a link to an existing cart?
  phrasing_ops: 1
  slug: bigcommerce-redirects-cart-redirect-urls-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Regions API from BigCommerce — 1 operation(s) for regions.
  name: BigCommerce Regions API
  phrasing_intents:
  - id: getContentRegions
    intent: List theme regions in a template file
    question: Which theme regions are defined in a theme template file?
  phrasing_ops: 1
  slug: bigcommerce-regions-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Reviews API from BigCommerce — 2 operation(s) for reviews.
  name: BigCommerce Reviews API
  phrasing_intents:
  - id: getProductReviews
    intent: List a product's reviews
    question: What reviews have customers left for a product?
  - id: createProductReview
    intent: Add a customer review to a product
    question: How do I add a customer review to a product?
  - id: getProductReview
    intent: Get one product review
    question: What does a specific customer review say?
  - id: updateProductReview
    intent: Update a product review
    question: Can I change the text or rating of an existing review?
  - id: deleteProductReview
    intent: Delete a product review
    question: Can I remove a customer review from a product?
  phrasing_ops: 5
  slug: bigcommerce-reviews-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Scripts API from BigCommerce — 2 operation(s) for scripts.
  name: BigCommerce Scripts API
  phrasing_intents:
  - id: createScript
    intent: Add a storefront script
    question: How do I add a script to my store's pages?
  - id: getScripts
    intent: List storefront scripts
    question: Which scripts are installed on my store?
  - id: getScript
    intent: Get a storefront script
    question: What source and load method does one script use?
  - id: updateScript
    intent: Update a storefront script
    question: How do I change the source of a script I already added?
  - id: deleteScript
    intent: Delete a storefront script
    question: How do I remove a script from my store?
  phrasing_ops: 5
  slug: bigcommerce-scripts-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Search Filters API from BigCommerce — 3 operation(s) for search filters.
  name: BigCommerce Search Filters API
  phrasing_intents:
  - id: getSettingsEnabledSearchFilters
    intent: List the default product filters
    question: Which default product filters are enabled for my store?
  - id: updateSettingsEnabledSearchFilters
    intent: Update the default product filters
    question: How do I change the default product filters for my whole store?
  - id: getSettingsAvailableFilters
    intent: List filters available for product filtering
    question: What filters can I turn on for product filtering?
  - id: getSettingsFiltersContexts
    intent: List contextual filters per channel or category
    question: Which filters are enabled for a particular channel?
  - id: upsertSettingsFiltersContexts
    intent: Set which search filters appear on each channel or category
    question: How do I make only certain filters show up on the mobile site?
  phrasing_ops: 5
  slug: bigcommerce-search-filters-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Settings API from BigCommerce — 2 operation(s) for settings.
  name: BigCommerce Settings API
  phrasing_intents:
  - id: getGlobalCartSettings
    intent: Get the store's global cart settings
    question: What does the store-wide cart settings page show?
  - id: updateGlobalCartSettings
    intent: Update the store's global cart settings
    question: How do I stop guests from buying on the store?
  - id: getChannelCartSettings
    intent: Get a channel's cart settings
    question: What cart settings are overridden for one channel?
  - id: updateChannelCartSettings
    intent: Update a channel's cart settings
    question: How do I stop guests from buying on one channel?
  phrasing_ops: 4
  slug: bigcommerce-settings-api
- baseURL: https://{app_domain}
  baseurl_source: declared
  description: The Shipping Provider API from BigCommerce — 2 operation(s) for shipping provider.
  name: BigCommerce Shipping Provider API
  phrasing_intents:
  - id: requestShippingRates
    intent: Request shipping rates for a package
    question: How does BigCommerce ask my shipping provider for shipping quotes?
  - id: validateConnectionOptions
    intent: Check shipping provider connection credentials
    question: How does BigCommerce test my shipping provider's connection credentials?
  phrasing_ops: 2
  slug: bigcommerce-shipping-provider-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Site API from BigCommerce — 1 operation(s) for site.
  name: BigCommerce Site API
  phrasing_intents:
  - id: getChannelSite
    intent: Get a channel's site
    question: What URL is a channel's site hosted at?
  - id: updateChannelSite
    intent: Update a channel's site URL
    question: How do I change the hosted URL of a channel's site?
  - id: createChannelSite
    intent: Create a channel's site
    question: How do I create a site for a channel?
  - id: deleteChannelSite
    intent: Delete a channel's site
    question: How do I remove a channel's site?
  phrasing_ops: 4
  slug: bigcommerce-site-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Site Certificate API from BigCommerce — 2 operation(s) for site certificate.
  name: BigCommerce Site Certificate API
  phrasing_intents:
  - id: getSiteCertificate
    intent: Get a site's SSL certificate
    question: What certificate is installed on my site?
  - id: upsertSiteCertificate
    intent: Set or replace a site's SSL certificate
    question: How do I install a custom SSL certificate on a site?
  - id: getSitesCertificates
    intent: List SSL certificates for all sites
    question: Which domains in my store have SSL certificates?
  phrasing_ops: 3
  slug: bigcommerce-site-certificate-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Site Checkout URL API from BigCommerce — 1 operation(s) for site checkout url.
  name: BigCommerce Site Checkout URL API
  phrasing_intents:
  - id: updateCheckoutUrl
    intent: Set a site's custom checkout URL
    question: How do I give my channel site its own checkout URL?
  - id: deleteCheckoutUrl
    intent: Remove a site's custom checkout URL
    question: How do I go back to using the shared checkout URL for a site?
  phrasing_ops: 2
  slug: bigcommerce-site-checkout-url-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Site Routes API from BigCommerce — 2 operation(s) for site routes.
  name: BigCommerce Site Routes API
  phrasing_intents:
  - id: getSiteRoutes
    intent: List a site's routes
    question: What routes are configured on my headless storefront site?
  - id: createSiteRoute
    intent: Create a route on a site
    question: How do I create a new route for a product or category on my storefront?
  - id: updateSiteRoutes
    intent: Upsert routes for a site
    question: How do I upsert routes on a headless storefront site in one request?
  - id: getSiteRoute
    intent: Get one route on a site
    question: What does a specific route on my site point to?
  - id: updateSiteRoute
    intent: Update a route on a site
    question: How do I change the matching pattern of an existing route?
  - id: deleteSiteRoute
    intent: Delete a route from a site
    question: How do I remove a route from my storefront site?
  phrasing_ops: 6
  slug: bigcommerce-site-routes-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: Enables creation and management of external sites (domains) where shoppers shop. Allows for the correct shopping experience to be delivered and maintained (i.e. redirect URLs, email links) when a shop
  name: BigCommerce Sites API
  phrasing_intents:
  - id: createSite
    intent: Link a headless site to a channel
    question: How do I point a headless storefront at a sales channel?
  - id: getSites
    intent: List headless storefront sites
    question: Which headless sites are linked to my sales channels?
  - id: getSite
    intent: Get a headless site
    question: What URL is a headless site hosted at?
  - id: updateSite
    intent: Change a headless site's URL
    question: Can I change the base URL of an existing headless site?
  - id: deleteSite
    intent: Delete a headless site
    question: How do I unlink a headless site from its channel?
  phrasing_ops: 5
  slug: bigcommerce-sites-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Sort Order API from BigCommerce — 1 operation(s) for sort order.
  name: BigCommerce Sort Order API
  phrasing_intents:
  - id: getCategorySortOrders
    intent: Get the sort order of products in a category
    question: In what order are the products sorted within a category?
  - id: updateCategorySortOrders
    intent: Reorder products in a category
    question: How do I change the order products appear in a category?
  phrasing_ops: 2
  slug: bigcommerce-sort-order-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v2
  baseurl_source: declared
  description: The States API from BigCommerce — 5 operation(s) for states.
  name: BigCommerce States API
  phrasing_intents:
  - id: getCountryStates
    intent: List a country's states
    question: What states are in a given country?
  - id: getCountryState
    intent: Get one state of a country
    question: How do I look up a single state by its ID in a country?
  - id: getStatesCount
    intent: Count all states
    question: How many states exist globally?
  - id: getStates
    intent: List all states
    question: Which states are available across every country?
  - id: getCountryStatesCount
    intent: Count a country's states
    question: How many states does a particular country have?
  phrasing_ops: 5
  slug: bigcommerce-states-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v2
  baseurl_source: declared
  description: The Store Information API from BigCommerce — 1 operation(s) for store information.
  name: BigCommerce Store Information API
  phrasing_intents:
  - id: getStoreInformation
    intent: Get store global settings
    question: What are my store's global settings?
  phrasing_ops: 1
  slug: bigcommerce-store-information-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Store Locale API from BigCommerce — 1 operation(s) for store locale.
  name: BigCommerce Store Locale API
  phrasing_intents:
  - id: getSettingsLocale
    intent: Get the store's locale settings
    question: What language and country settings does my store use?
  - id: updateSettingsLocale
    intent: Update the store's locale settings
    question: How do I change the default shopper language?
  phrasing_ops: 2
  slug: bigcommerce-store-locale-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Store Profile API from BigCommerce — 1 operation(s) for store profile.
  name: BigCommerce Store Profile API
  phrasing_intents:
  - id: getSettingsStoreProfile
    intent: Get the store profile settings
    question: What is my store's name, email and phone?
  - id: updateSettingsStoreProfile
    intent: Update the store profile settings
    question: How do I change my store's name or phone number?
  phrasing_ops: 2
  slug: bigcommerce-store-profile-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Stored Instruments API from BigCommerce — 1 operation(s) for stored instruments.
  name: BigCommerce Stored Instruments API
  phrasing_intents:
  - id: getCustomerStoredInstruments
    intent: List a customer's stored payment instruments
    question: Which cards and bank accounts are saved on file for a customer?
  phrasing_ops: 1
  slug: bigcommerce-stored-instruments-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Storefront Category API from BigCommerce — 1 operation(s) for storefront category.
  name: BigCommerce Storefront Category API
  phrasing_intents:
  - id: getSettingsStorefrontCategory
    intent: Get storefront category settings
    question: How do I see how categories are sorted on my storefront?
  - id: updateSettingsStorefrontCategory
    intent: Update storefront category settings
    question: How do I change the default product sort on the category page?
  phrasing_ops: 2
  slug: bigcommerce-storefront-category-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Storefront Product API from BigCommerce — 1 operation(s) for storefront product.
  name: BigCommerce Storefront Product API
  phrasing_intents:
  - id: getSettingsStorefrontProduct
    intent: Get storefront product settings
    question: How do I see which product details show on my storefront?
  - id: updateSettingsStorefrontProduct
    intent: Update storefront product settings
    question: How do I hide the product price from guests on my storefront?
  phrasing_ops: 2
  slug: bigcommerce-storefront-product-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Storefront Robotstxt API from BigCommerce — 1 operation(s) for storefront robotstxt.
  name: BigCommerce Storefront Robotstxt API
  phrasing_intents:
  - id: getSettingsRobotsTxt
    intent: Get the store's robots.txt settings
    question: What robots.txt settings are configured for my store?
  - id: updateSettingsRobotsTxt
    intent: Update the store's robots.txt settings
    question: How do I change the robots.txt settings for my store?
  phrasing_ops: 2
  slug: bigcommerce-storefront-robotstxt-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Storefront Search API from BigCommerce — 1 operation(s) for storefront search.
  name: BigCommerce Storefront Search API
  phrasing_intents:
  - id: getSettingsStorefrontSearch
    intent: Get storefront search settings
    question: How do I see how my storefront search is configured?
  - id: updateSettingsStorefrontSearch
    intent: Update storefront search settings
    question: How do I turn on product filtering in the storefront search?
  phrasing_ops: 2
  slug: bigcommerce-storefront-search-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Storefront Security API from BigCommerce — 1 operation(s) for storefront security.
  name: BigCommerce Storefront Security API
  phrasing_intents:
  - id: getSettingsStorefrontSecurity
    intent: Get storefront security settings
    question: Is my storefront enforcing HSTS and Content-Security-Policy?
  - id: updateSettingsStorefrontSecurity
    intent: Update storefront security settings
    question: How do I turn on HSTS for my storefront?
  phrasing_ops: 2
  slug: bigcommerce-storefront-security-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Storefront SEO API from BigCommerce — 1 operation(s) for storefront seo.
  name: BigCommerce Storefront SEO API
  phrasing_intents:
  - id: getSettingsStorefrontSeo
    intent: Get storefront SEO settings
    question: What is my store's default meta description and keywords for SEO?
  - id: updateSettingsStorefrontSeo
    intent: Update storefront SEO settings
    question: How do I change the default meta description for my store?
  phrasing_ops: 2
  slug: bigcommerce-storefront-seo-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Storefront Status API from BigCommerce — 1 operation(s) for storefront status.
  name: BigCommerce Storefront Status API
  phrasing_intents:
  - id: getSettingsStorefrontStatus
    intent: Get storefront status settings
    question: Is my storefront currently down for maintenance?
  - id: updateSettingsStorefrontStatus
    intent: Update storefront status settings
    question: How do I set a down-for-maintenance message on the storefront?
  phrasing_ops: 2
  slug: bigcommerce-storefront-status-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: BigCommerce Customers API Definition.
  name: BigCommerce Subscribers API
  phrasing_intents:
  - id: getSubscribers
    intent: List email subscribers
    question: Who is subscribed to my newsletter?
  - id: createSubscriber
    intent: Add a subscriber
    question: How do I add a new email subscriber?
  - id: deleteSubscribers
    intent: Delete many subscribers at once
    question: How do I bulk delete subscribers?
  - id: getSubscriber
    intent: Get a subscriber
    question: What are the details of one subscriber?
  - id: updateSubscriber
    intent: Update a subscriber
    question: How do I change a subscriber's name or email?
  - id: deleteSubscriber
    intent: Delete one subscriber
    question: How do I remove a single email subscriber?
  phrasing_ops: 6
  slug: bigcommerce-subscribers-api
- baseURL: https://{store_domain}/api/storefront
  baseurl_source: declared
  description: The Subscription API from BigCommerce — 1 operation(s) for subscription.
  name: BigCommerce Subscription API
  phrasing_intents:
  - id: createSubscription
    intent: Subscribe or update an email subscription
    question: How do I subscribe a customer to the newsletter?
  phrasing_ops: 1
  slug: bigcommerce-subscription-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Summary API from BigCommerce — 1 operation(s) for summary.
  name: BigCommerce Summary API
  phrasing_intents:
  - id: getCatalogSummary
    intent: Get a lightweight catalog inventory summary
    question: How many products and variants do I have in my store?
  phrasing_ops: 1
  slug: bigcommerce-summary-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The System Logs API from BigCommerce — 1 operation(s) for system logs.
  name: BigCommerce System Logs API
  phrasing_intents:
  - id: getStoreSystemLogs
    intent: Get store system logs
    question: How do I see the system logs from my BigCommerce store?
  phrasing_ops: 1
  slug: bigcommerce-system-logs-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Tax Properties API from BigCommerce — 1 operation(s) for tax properties.
  name: BigCommerce Tax Properties API
  phrasing_intents:
  - id: getTaxProperties
    intent: List tax properties
    question: What tax properties are defined in my store?
  - id: updateTaxProperties
    intent: Update tax properties
    question: How do I change the display name of an existing tax property?
  - id: createTaxProperties
    intent: Create tax properties
    question: How do I add a new tax property to my store?
  - id: deleteTaxProperties
    intent: Delete tax properties
    question: How do I remove a tax property I no longer use?
  phrasing_ops: 4
  slug: bigcommerce-tax-properties-api
- baseURL: https://{app_domain}
  baseurl_source: declared
  description: The Tax Provider API from BigCommerce — 4 operation(s) for tax provider.
  name: BigCommerce Tax Provider API
  phrasing_intents:
  - id: estimateTaxes
    intent: Estimate taxes for a cart or order
    question: How do I get a tax estimate for a shopper's cart before checkout?
  - id: voidTaxQuote
    intent: Void a persisted tax quote
    question: How do I cancel a tax quote on an order that was cancelled or refunded?
  - id: commitTaxQuote
    intent: Commit a tax quote to the tax provider
    question: How do I send a confirmed order's taxes to the tax provider?
  - id: adjustTaxQuote
    intent: Adjust a persisted tax quote
    question: How do I adjust taxes on an order after a return or partial refund?
  phrasing_ops: 4
  slug: bigcommerce-tax-provider-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Tax Provider Connection API from BigCommerce — 1 operation(s) for tax provider connection.
  name: BigCommerce Tax Provider Connection API
  phrasing_intents:
  - id: getTaxProviderConnection
    intent: Check a tax provider's connection status
    question: Is my store connected to a third-party tax provider?
  - id: deleteTaxProviderConnection
    intent: Disconnect a tax provider
    question: How do I disconnect a tax provider from my store?
  - id: updateTaxProviderConnection
    intent: Connect a tax provider with credentials
    question: How do I connect my store to a third-party tax provider?
  phrasing_ops: 3
  slug: bigcommerce-tax-provider-connection-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Tax Rates API from BigCommerce — 1 operation(s) for tax rates.
  name: BigCommerce Tax Rates API
  phrasing_intents:
  - id: getTaxRates
    intent: List tax rates
    question: Which tax rates are set up in my store?
  - id: updateTaxRates
    intent: Update tax rates
    question: How do I change an existing tax rate?
  - id: createTaxRates
    intent: Create manual tax rates
    question: How do I set a new tax rate for a specific tax zone?
  - id: deleteTaxRates
    intent: Delete tax rates
    question: How do I remove a tax rate from my store?
  phrasing_ops: 4
  slug: bigcommerce-tax-rates-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Tax Settings API from BigCommerce — 1 operation(s) for tax settings.
  name: BigCommerce Tax Settings API
  phrasing_intents:
  - id: getTaxSettings
    intent: Get global tax settings
    question: What tax settings are configured for my store?
  - id: updateTaxSettings
    intent: Update global tax settings
    question: How do I change the store's tax settings?
  phrasing_ops: 2
  slug: bigcommerce-tax-settings-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Tax Zone Check API from BigCommerce — 1 operation(s) for tax zone check.
  name: BigCommerce Tax Zone Check API
  phrasing_intents:
  - id: zone-check
    intent: Check the tax zone for an address and customer group
    question: Which tax zone applies to a customer's shipping address?
  phrasing_ops: 1
  slug: bigcommerce-tax-zone-check-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Tax Zones API from BigCommerce — 1 operation(s) for tax zones.
  name: BigCommerce Tax Zones API
  phrasing_intents:
  - id: getTaxZones
    intent: List tax zones
    question: Which tax zones are defined on my store?
  - id: updateTaxZones
    intent: Update tax zones
    question: How do I change the name or settings of an existing tax zone?
  - id: createTaxZones
    intent: Create tax zones
    question: How do I define a new tax zone for a region?
  - id: deleteTaxZones
    intent: Delete tax zones
    question: How do I remove a tax zone I no longer need?
  phrasing_ops: 4
  slug: bigcommerce-tax-zones-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v2
  baseurl_source: declared
  description: The Taxes API from BigCommerce — 2 operation(s) for taxes.
  name: BigCommerce Taxes API
  phrasing_intents:
  - id: getTaxClasses
    intent: List tax classes
    question: Which tax classes are set up in my store?
  - id: getTaxClass
    intent: Get a tax class
    question: What is the name of a particular tax class?
  phrasing_ops: 2
  slug: bigcommerce-taxes-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Template Settings API from BigCommerce — 1 operation(s) for template settings.
  name: BigCommerce Template Settings API
  phrasing_intents:
  - id: getAbandonedCartEmailTemplateSettings
    intent: Get abandoned cart email settings
    question: What template settings are used for abandoned cart emails on a channel?
  - id: updateAbandonedCartEmailTemplateSettings
    intent: Set inherited template settings for abandoned cart emails
    question: How do I make abandoned cart emails inherit the global template?
  phrasing_ops: 2
  slug: bigcommerce-template-settings-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Theme Actions API from BigCommerce — 2 operation(s) for theme actions.
  name: BigCommerce Theme Actions API
  phrasing_intents:
  - id: downloadStoreTheme
    intent: Download a theme
    question: How do I download a theme to my computer?
  - id: activateStoreTheme
    intent: Activate a theme
    question: How do I activate a theme on my store?
  phrasing_ops: 2
  slug: bigcommerce-theme-actions-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Theme Configurations API from BigCommerce — 2 operation(s) for theme configurations.
  name: BigCommerce Theme Configurations API
  phrasing_intents:
  - id: getThemeConfiguration
    intent: List a theme's configurations
    question: Which settings are saved in a theme's configuration?
  - id: validateThemeConfiguration
    intent: Validate a theme configuration
    question: Can I check a theme configuration against its schema before saving it?
  phrasing_ops: 2
  slug: bigcommerce-theme-configurations-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Theme Custom Templates API from BigCommerce — 1 operation(s) for theme custom templates.
  name: BigCommerce Theme Custom Templates API
  phrasing_intents:
  - id: getThemeCustomTemplates
    intent: List a theme's custom templates
    question: What custom templates are available for a theme version?
  phrasing_ops: 1
  slug: bigcommerce-theme-custom-templates-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Theme Jobs API from BigCommerce — 1 operation(s) for theme jobs.
  name: BigCommerce Theme Jobs API
  phrasing_intents:
  - id: getStoreThemeJob
    intent: Get a theme job
    question: Has my theme backup or restore job finished?
  phrasing_ops: 1
  slug: bigcommerce-theme-jobs-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Themes API from BigCommerce — 2 operation(s) for themes.
  name: BigCommerce Themes API
  phrasing_intents:
  - id: getStoreThemes
    intent: List store themes
    question: Which themes are installed on my store?
  - id: uploadStoreTheme
    intent: Upload a theme
    question: How do I upload a new theme to my store?
  - id: getStoreTheme
    intent: Get a theme
    question: How do I view one theme's details?
  - id: deleteStoreTheme
    intent: Delete a theme
    question: How do I delete a theme from my store?
  phrasing_ops: 4
  slug: bigcommerce-themes-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Tokens API from BigCommerce — 1 operation(s) for tokens.
  name: BigCommerce Tokens API
  phrasing_intents:
  - id: createPaymentAccessToken
    intent: Create a payment access token for an order
    question: How do I get a payment access token to process an order?
  phrasing_ops: 1
  slug: bigcommerce-tokens-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Transactions API from BigCommerce — 1 operation(s) for transactions.
  name: BigCommerce Transactions API
  phrasing_intents:
  - id: getOrderTransactions
    intent: List an order's transactions
    question: What payments and refunds have been posted to an order?
  phrasing_ops: 1
  slug: bigcommerce-transactions-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Units of Measurement API from BigCommerce — 1 operation(s) for units of measurement.
  name: BigCommerce Units of Measurement API
  phrasing_intents:
  - id: getSettingsMeasurementUnits
    intent: Get the store's units of measurement settings
    question: What weight and length units are set for my store?
  - id: updateSettingsMeasurementUnits
    intent: Update the store's units of measurement settings
    question: How do I change the weight and length units used in my store?
  phrasing_ops: 2
  slug: bigcommerce-units-of-measurement-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Validate Credentials API from BigCommerce — 1 operation(s) for validate credentials.
  name: BigCommerce Validate Credentials API
  phrasing_intents:
  - id: validateCustomerCredentials
    intent: Validate a customer's login credentials
    question: How do I check whether a customer's email and password are valid?
  phrasing_ops: 1
  slug: bigcommerce-validate-credentials-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Values API from BigCommerce — 4 operation(s) for values.
  name: BigCommerce Values API
  phrasing_intents:
  - id: getProductModifierValues
    intent: List values of a product modifier
    question: What values can shoppers pick for a product modifier?
  - id: createProductModifierValue
    intent: Add a value to a product modifier
    question: How do I add a new option to a product modifier?
  - id: getProductModifierValue
    intent: Get one product modifier value
    question: What label and sort order does one product modifier value have?
  - id: updateProductModifierValue
    intent: Update a product modifier value
    question: Can I change the label of an existing product modifier value?
  - id: deleteProductModifierValue
    intent: Delete a product modifier value
    question: How do I remove an option from a product modifier?
  - id: getProductVariantOptionValues
    intent: List values of a product variant option
    question: What values exist for a product's variant option?
  - id: createProductVariantOptionValue
    intent: Add a value to a product variant option
    question: How do I add a new color swatch option to a product?
  - id: getProductVariantOptionValue
    intent: Get one product variant option value
    question: What label and sort order does one product option value have?
  phrasing_ops: 10
  slug: bigcommerce-values-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Variants (Batch) API from BigCommerce — 1 operation(s) for variants (batch).
  name: BigCommerce Variants (Batch) API
  phrasing_intents:
  - id: getVariants
    intent: List product variants
    question: How do I get every variant in my catalog?
  - id: updateVariantsBatch
    intent: Update or create variants in bulk
    question: How do I update many variants at once?
  phrasing_ops: 2
  slug: bigcommerce-variants-batch-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Videos API from BigCommerce — 2 operation(s) for videos.
  name: BigCommerce Videos API
  phrasing_intents:
  - id: getProductVideos
    intent: List a product's videos
    question: What videos are attached to a product?
  - id: createProductVideo
    intent: Add a video to a product
    question: How do I add a YouTube video to a product?
  - id: getProductVideo
    intent: Get one product video
    question: What title and description does a product video have?
  - id: updateProductVideo
    intent: Update a product video
    question: Can I change the title of a product video?
  - id: deleteProductVideo
    intent: Remove a video from a product
    question: How do I remove a video from a product?
  phrasing_ops: 5
  slug: bigcommerce-videos-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Webhook Events API from BigCommerce — 1 operation(s) for webhook events.
  name: BigCommerce Webhook Events API
  phrasing_intents:
  - id: getWebhookEvents
    intent: List webhook events that failed to deliver
    question: Which webhook events failed to reach my endpoint?
  phrasing_ops: 1
  slug: bigcommerce-webhook-events-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Webhooks Admin API from BigCommerce — 1 operation(s) for webhooks admin.
  name: BigCommerce Webhooks Admin API
  phrasing_intents:
  - id: getHooksAdmin
    intent: List admin notification settings
    question: Which email addresses receive notifications when a domain is denylisted?
  - id: updateHooksAdmin
    intent: Set admin notification emails
    question: How do I change the email addresses that get notified when a webhook is deactivated?
  phrasing_ops: 2
  slug: bigcommerce-webhooks-admin-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Widget API from BigCommerce — 2 operation(s) for widget.
  name: BigCommerce Widget API
  phrasing_intents:
  - id: createWidget
    intent: Create a widget
    question: How do I create a widget for my storefront?
  - id: getWidgets
    intent: List widgets
    question: Which widgets are on my store?
  - id: getWidget
    intent: Get a widget
    question: What configuration does a particular widget have?
  - id: updateWidget
    intent: Update a widget
    question: Can I change the configuration of an existing widget?
  - id: deleteWidget
    intent: Delete a widget
    question: How do I remove a widget from my store?
  phrasing_ops: 5
  slug: bigcommerce-widget-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: BigCommerce Widget Templates API Definition.
  name: BigCommerce Widget Template API
  phrasing_intents:
  - id: createWidgetTemplate
    intent: Create a widget template
    question: How do I create a new widget template with Handlebars HTML?
  - id: getWidgetTemplates
    intent: List widget templates
    question: Which widget templates are available for my storefront?
  - id: previewWidget
    intent: Render a widget template
    question: Can I preview a widget template before placing it?
  - id: getWidgetTemplate
    intent: Get a widget template
    question: What HTML template and GraphQL query does a widget template use?
  - id: updateWidgetTemplate
    intent: Update a widget template
    question: How do I change the HTML of an existing widget template?
  - id: deleteWidgetTemplate
    intent: Delete a widget template
    question: How do I delete a widget template I no longer use?
  phrasing_ops: 6
  slug: bigcommerce-widget-template-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Wishlists API from BigCommerce — 2 operation(s) for wishlists.
  name: BigCommerce Wishlists API
  phrasing_intents:
  - id: getWishlists
    intent: List customer wishlists
    question: Which wishlists does a particular customer have?
  - id: createWishlist
    intent: Create a wishlist
    question: How do I create a wishlist for a customer?
  - id: getWishlist
    intent: Get a wishlist
    question: What items are in a specific wishlist?
  - id: updateWishlist
    intent: Update a wishlist's items
    question: How do I replace the items in a wishlist?
  - id: deleteWishlist
    intent: Delete a wishlist
    question: How do I delete a wishlist?
  phrasing_ops: 5
  slug: bigcommerce-wishlists-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Wishlists Items API from BigCommerce — 2 operation(s) for wishlists items.
  name: BigCommerce Wishlists Items API
  phrasing_intents:
  - id: deleteWishlistItem
    intent: Remove an item from a wishlist
    question: How do I take an item off a customer's wishlist?
  - id: addWishlistItem
    intent: Add items to a wishlist
    question: How do I add a product to a customer's wishlist?
  phrasing_ops: 2
  slug: bigcommerce-wishlists-items-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Meta Fields API from BigCommerce — 14 operation(s) for meta fields.
  name: BigCommerce Meta Fields API
  phrasing_intents:
  - id: getCartMetafields
    intent: List a cart's metafields
    question: What metafields are stored on a shopping cart?
  - id: createCartMetafield
    intent: Add a metafield to a cart
    question: How do I store extra data on a shopping cart?
  - id: getCartMetafield
    intent: Get one metafield on a cart
    question: What value is stored in a specific metafield on a cart?
  - id: updateCartMetafield
    intent: Update a metafield on a cart
    question: How do I change the value of a metafield on a cart?
  - id: deleteCartMetafield
    intent: Delete a metafield from a cart
    question: How do I remove a custom field I added to a shopper's cart?
  - id: getBrandMetafields
    intent: List a brand's metafields
    question: What metafields are attached to a product brand?
  - id: createBrandMetafield
    intent: Add a metafield to a brand
    question: How do I attach extra data to a product brand?
  - id: getBrandMetafield
    intent: Get a brand metafield
    question: What custom data is stored on a product brand?
  phrasing_ops: 35
  slug: bigcommerce-meta-fields-api
- baseURL: https://api.bigcommerce.com/stores/{store_hash}/v3
  baseurl_source: declared
  description: The Timezone API from BigCommerce — 1 operation(s) for timezone.
  name: BigCommerce Timezone API
  phrasing_intents:
  - id: getSystemTimestamp
    intent: Get the system timestamp
    question: What time is it on the BigCommerce servers right now?
  phrasing_ops: 1
  slug: bigcommerce-timezone-api
artifact_total: 1514
asyncapis:
- description: AsyncAPI description of BigCommerce's outbound webhook surface. BigCommerce delivers near real-time event notifications by issuing HTTP POST requests with a JSON body to a customer-configured destinat
  name: BigCommerce Webhooks
  slug: bigcommerce-webhooks-asyncapi
collections:
- collection_type: open
  name: BigCommerce Accepted Payment Methods
  slug: open-accepted-payment-methods
- collection_type: open
  name: BigCommerce Abandoned Cart Emails API
  slug: open-bigcommerce-abandoned-cart-emails-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Abandoned Cart Settings API
  slug: open-bigcommerce-abandoned-cart-settings-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Abandoned Carts API
  slug: open-bigcommerce-abandoned-carts-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Abandoned Carts Settings API
  slug: open-bigcommerce-abandoned-carts-settings-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Access API
  slug: open-bigcommerce-access-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Active Theme API
  slug: open-bigcommerce-active-theme-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Addresses API
  slug: open-bigcommerce-addresses-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Analytics API
  slug: open-bigcommerce-analytics-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails API Token API
  slug: open-bigcommerce-api-token-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Attribute Values API
  slug: open-bigcommerce-attribute-values-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Attributes API
  slug: open-bigcommerce-attributes-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Banners API
  slug: open-bigcommerce-banners-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Batch Metafields API
  slug: open-bigcommerce-batch-metafields-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Blog Posts API
  slug: open-bigcommerce-blog-posts-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Blog Tags API
  slug: open-bigcommerce-blog-tags-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Brands API
  slug: open-bigcommerce-brands-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Bulk Pricing Rules API
  slug: open-bigcommerce-bulk-pricing-rules-api
- collection_type: open
  name: BigCommerce Abandoned Emails Cart API
  slug: open-bigcommerce-cart-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Cart Currency API
  slug: open-bigcommerce-cart-currency-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Cart Items API
  slug: open-bigcommerce-cart-items-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Carts (Single) API
  slug: open-bigcommerce-carts-single-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Catalog API
  slug: open-bigcommerce-catalog-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Categories API
  slug: open-bigcommerce-categories-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Categories (Deprecated) API
  slug: open-bigcommerce-categories-deprecated-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Category Assignments API
  slug: open-bigcommerce-category-assignments-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Category Trees API
  slug: open-bigcommerce-category-trees-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Channel Assignments API
  slug: open-bigcommerce-channel-assignments-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Channel Settings API
  slug: open-bigcommerce-channel-settings-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Channels API
  slug: open-bigcommerce-channels-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Checkout API
  slug: open-bigcommerce-checkout-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Checkout Billing Address API
  slug: open-bigcommerce-checkout-billing-address-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Checkout Cart Items API
  slug: open-bigcommerce-checkout-cart-items-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Checkout Consignments API
  slug: open-bigcommerce-checkout-consignments-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Checkout Coupons API
  slug: open-bigcommerce-checkout-coupons-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Checkout Discounts API
  slug: open-bigcommerce-checkout-discounts-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Checkout Gift Certificates API
  slug: open-bigcommerce-checkout-gift-certificates-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Checkout Orders API
  slug: open-bigcommerce-checkout-orders-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Checkout Settings API
  slug: open-bigcommerce-checkout-settings-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Checkout Spam Protection API
  slug: open-bigcommerce-checkout-spam-protection-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Checkout Store Credit API
  slug: open-bigcommerce-checkout-store-credit-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Checkout Token API
  slug: open-bigcommerce-checkout-token-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Complex Rules API
  slug: open-bigcommerce-complex-rules-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Consent API
  slug: open-bigcommerce-consent-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Countries API
  slug: open-bigcommerce-countries-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Coupons API
  slug: open-bigcommerce-coupons-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Currencies (Bulk) API
  slug: open-bigcommerce-currencies-bulk-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Currencies (Single) API
  slug: open-bigcommerce-currencies-single-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Currency Assignments API
  slug: open-bigcommerce-currency-assignments-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Current Customers API
  slug: open-bigcommerce-current-customers-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Custom Fields API
  slug: open-bigcommerce-custom-fields-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Custom Template Associations API
  slug: open-bigcommerce-custom-template-associations-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Customer Batch Metafields API
  slug: open-bigcommerce-customer-batch-metafields-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Customer Impersonation Token API
  slug: open-bigcommerce-customer-impersonation-token-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Customer Metafields API
  slug: open-bigcommerce-customer-metafields-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Customers API
  slug: open-bigcommerce-customers-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Customs Information API
  slug: open-bigcommerce-customs-information-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Email Statuses API
  slug: open-bigcommerce-email-statuses-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Email Templates API
  slug: open-bigcommerce-email-templates-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Favicon Image API
  slug: open-bigcommerce-favicon-image-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Form Field Values API
  slug: open-bigcommerce-form-field-values-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Form Fields API
  slug: open-bigcommerce-form-fields-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Gift Certificates API
  slug: open-bigcommerce-gift-certificates-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Global Settings API
  slug: open-bigcommerce-global-settings-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Images API
  slug: open-bigcommerce-images-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Import-Export API
  slug: open-bigcommerce-import-export-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Inventory API
  slug: open-bigcommerce-inventory-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Inventory Notifications API
  slug: open-bigcommerce-inventory-notifications-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Items API
  slug: open-bigcommerce-items-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Listings API
  slug: open-bigcommerce-listings-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Login Token API
  slug: open-bigcommerce-login-token-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Logo API
  slug: open-bigcommerce-logo-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Logo Image API
  slug: open-bigcommerce-logo-image-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Manage Webhooks (Bulk) API
  slug: open-bigcommerce-manage-webhooks-bulk-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Manage Webhooks (Single) API
  slug: open-bigcommerce-manage-webhooks-single-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Menus API
  slug: open-bigcommerce-menus-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Metafields API
  slug: open-bigcommerce-metafields-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Methods API
  slug: open-bigcommerce-methods-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Methods (Deprecated) API
  slug: open-bigcommerce-methods-deprecated-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Order API
  slug: open-bigcommerce-order-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Order Settings API
  slug: open-bigcommerce-order-settings-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Pages API
  slug: open-bigcommerce-pages-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Pages (Bulk) API
  slug: open-bigcommerce-pages-bulk-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Pages (Single) API
  slug: open-bigcommerce-pages-single-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Payment Actions API
  slug: open-bigcommerce-payment-actions-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Payments API
  slug: open-bigcommerce-payments-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Placement API
  slug: open-bigcommerce-placement-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Price Lists API
  slug: open-bigcommerce-price-lists-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Price Lists Assignments API
  slug: open-bigcommerce-price-lists-assignments-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Price Lists Records API
  slug: open-bigcommerce-price-lists-records-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Processing API
  slug: open-bigcommerce-processing-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Product Modifiers API
  slug: open-bigcommerce-product-modifiers-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Product Tax Properties API
  slug: open-bigcommerce-product-tax-properties-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Product Variant Options API
  slug: open-bigcommerce-product-variant-options-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Product Variants API
  slug: open-bigcommerce-product-variants-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Products API
  slug: open-bigcommerce-products-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Redirects API
  slug: open-bigcommerce-redirects-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Redirects - Cart Redirect URLs API
  slug: open-bigcommerce-redirects-cart-redirect-urls-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Regions API
  slug: open-bigcommerce-regions-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Scripts API
  slug: open-bigcommerce-scripts-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Search Filters API
  slug: open-bigcommerce-search-filters-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Settings API
  slug: open-bigcommerce-settings-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Shipping Provider API
  slug: open-bigcommerce-shipping-provider-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Site API
  slug: open-bigcommerce-site-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Site Certificate API
  slug: open-bigcommerce-site-certificate-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Site Checkout URL API
  slug: open-bigcommerce-site-checkout-url-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Site Routes API
  slug: open-bigcommerce-site-routes-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Sites API
  slug: open-bigcommerce-sites-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Sort Order API
  slug: open-bigcommerce-sort-order-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails States API
  slug: open-bigcommerce-states-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Store Information API
  slug: open-bigcommerce-store-information-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Store Locale API
  slug: open-bigcommerce-store-locale-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Store Profile API
  slug: open-bigcommerce-store-profile-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Stored Instruments API
  slug: open-bigcommerce-stored-instruments-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Storefront Category API
  slug: open-bigcommerce-storefront-category-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Storefront Product API
  slug: open-bigcommerce-storefront-product-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Storefront Robotstxt API
  slug: open-bigcommerce-storefront-robotstxt-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Storefront Search API
  slug: open-bigcommerce-storefront-search-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Storefront Security API
  slug: open-bigcommerce-storefront-security-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Storefront SEO API
  slug: open-bigcommerce-storefront-seo-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Storefront Status API
  slug: open-bigcommerce-storefront-status-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Subscribers API
  slug: open-bigcommerce-subscribers-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Subscription API
  slug: open-bigcommerce-subscription-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Summary API
  slug: open-bigcommerce-summary-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails System Logs API
  slug: open-bigcommerce-system-logs-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Tax Properties API
  slug: open-bigcommerce-tax-properties-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Tax Provider API
  slug: open-bigcommerce-tax-provider-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Tax Provider Connection API
  slug: open-bigcommerce-tax-provider-connection-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Tax Rates API
  slug: open-bigcommerce-tax-rates-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Tax Settings API
  slug: open-bigcommerce-tax-settings-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Tax Zone Check API
  slug: open-bigcommerce-tax-zone-check-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Tax Zones API
  slug: open-bigcommerce-tax-zones-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Taxes API
  slug: open-bigcommerce-taxes-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Template Settings API
  slug: open-bigcommerce-template-settings-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Theme Actions API
  slug: open-bigcommerce-theme-actions-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Theme Configurations API
  slug: open-bigcommerce-theme-configurations-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Theme Custom Templates API
  slug: open-bigcommerce-theme-custom-templates-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Theme Jobs API
  slug: open-bigcommerce-theme-jobs-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Themes API
  slug: open-bigcommerce-themes-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Time Zone API
  slug: open-bigcommerce-time-zone-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Tokens API
  slug: open-bigcommerce-tokens-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Transactions API
  slug: open-bigcommerce-transactions-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Units of Measurement API
  slug: open-bigcommerce-units-of-measurement-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Validate Credentials API
  slug: open-bigcommerce-validate-credentials-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Values API
  slug: open-bigcommerce-values-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Variants (Batch) API
  slug: open-bigcommerce-variants-batch-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Videos API
  slug: open-bigcommerce-videos-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Webhook Events API
  slug: open-bigcommerce-webhook-events-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Webhooks Admin API
  slug: open-bigcommerce-webhooks-admin-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Widget API
  slug: open-bigcommerce-widget-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Widget Template API
  slug: open-bigcommerce-widget-template-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Wishlists API
  slug: open-bigcommerce-wishlists-api
- collection_type: open
  name: BigCommerce Abandoned Cart Emails Wishlists Items API
  slug: open-bigcommerce-wishlists-items-api
- collection_type: open
  name: BigCommerce Payment Access Token
  slug: open-payment-access-token
common:
- group: auth
  href: https://artifacts.apis.io/bigcommerce/well-known/bigcommerce-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bigcommerce-status-security.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.bigcommerce.com/developer/docs/overview/quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://www.bigcommerce.com/resources/guides/
- group: design
  href: https://artifacts.apis.io/bigcommerce/rules/bigcommerce-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bigcommerce-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bigcommerce/rules/bigcommerce-rules.yml
  title: ''
  type: Spectral
  url: rules/bigcommerce-rules.yml
- group: design
  href: https://artifacts.apis.io/bigcommerce/rules/bigcommerce-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bigcommerce-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bigcommerce/rules/bigcommerce-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/bigcommerce-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/bigcommerce/json-ld/bigcommerce-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/bigcommerce-context.jsonld
- group: design
  href: https://artifacts.apis.io/bigcommerce/vocabulary/bigcommerce-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/bigcommerce-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/bigcommerce/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/bigcommerce/asyncapi/bigcommerce-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/bigcommerce-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/bigcommerce/data-model/bigcommerce-data-model.yml
  title: ''
  type: DataModel
  url: data-model/bigcommerce-data-model.yml
- group: design
  href: https://artifacts.apis.io/bigcommerce/components/bigcommerce-components.yml
  title: ''
  type: Components
  url: components/bigcommerce-components.yml
- group: build
  href: https://artifacts.apis.io/bigcommerce/cli/bigcommerce-cli.yml
  title: ''
  type: CLI
  url: cli/bigcommerce-cli.yml
- group: operate
  href: https://artifacts.apis.io/bigcommerce/changelog/bigcommerce-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bigcommerce-changelog.yml
- group: design
  href: https://artifacts.apis.io/bigcommerce/conventions/bigcommerce-conventions.yml
  title: ''
  type: Conventions
  url: conventions/bigcommerce-conventions.yml
- group: start
  href: https://artifacts.apis.io/bigcommerce/sandbox/bigcommerce-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/bigcommerce-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.bigcommerce.com/
- group: auth
  href: https://artifacts.apis.io/bigcommerce/scopes/bigcommerce-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/bigcommerce-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.bigcommerce.com/developer/docs/overview/api-fundamentals/deprecations-sunsets
- group: design
  href: https://artifacts.apis.io/bigcommerce/lifecycle/bigcommerce-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/bigcommerce-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/bigcommerce/errors/bigcommerce-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/bigcommerce-problem-types.yml
- group: design
  href: https://artifacts.apis.io/bigcommerce/conformance/bigcommerce-conformance.yml
  title: ''
  type: Conformance
  url: conformance/bigcommerce-conformance.yml
- group: agent
  href: https://artifacts.apis.io/bigcommerce/llms/bigcommerce-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bigcommerce-llms.txt
- group: build
  href: https://artifacts.apis.io/bigcommerce/mcp/bigcommerce-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/bigcommerce-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/bigcommerce/mcp/bigcommerce-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bigcommerce-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bigcommerce/well-known/bigcommerce-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bigcommerce-well-known.yml
- group: other
  href: https://artifacts.apis.io/bigcommerce/hosts/bigcommerce-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bigcommerce-hosts.yml
- group: build
  href: https://artifacts.apis.io/bigcommerce/integrations/bigcommerce-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/bigcommerce-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/bigcommerce/vendors/bigcommerce-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bigcommerce-vendors.yml
- group: build
  href: https://artifacts.apis.io/bigcommerce/packages/bigcommerce-packages.yml
  title: ''
  type: SDKs
  url: packages/bigcommerce-packages.yml
- group: build
  href: https://artifacts.apis.io/bigcommerce/packages/bigcommerce-packages.yml
  title: ''
  type: Packages
  url: packages/bigcommerce-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://support.bigcommerce.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.bigcommerce.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bigcommerce.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.bigcommerce.com/press/
- group: start
  title: ''
  type: Login
  url: https://login.bigcommerce.com/login/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.bigcommerce.com/developer/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.bigcommerce.com/developer/api-reference/about-our-apis
- group: commercial
  href: https://artifacts.apis.io/bigcommerce/finops/bigcommerce-finops.yml
  title: ''
  type: FinOps
  url: finops/bigcommerce-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.bigcommerce.com/blog/
- group: operate
  href: https://artifacts.apis.io/bigcommerce/rate-limits/bigcommerce-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/bigcommerce-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.bigcommerce.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/bigcommerce/plans/bigcommerce-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bigcommerce-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.bigcommerce.com/
- group: other
  href: https://artifacts.apis.io/bigcommerce/capabilities/bigcommerce-capability-edges.yml
  title: BigCommerce Business Capability Map
  type: CapabilityMap
  url: capabilities/bigcommerce-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/bigcommerce/agentic-access/bigcommerce-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/bigcommerce-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/bigcommerce/security/bigcommerce-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/bigcommerce-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/bigcommerce/security/bigcommerce-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bigcommerce-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/bigcommerce/authentication/bigcommerce-authentication.yml
  title: ''
  type: Authentication
  url: authentication/bigcommerce-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/bigcommerce
- group: start
  title: ''
  type: Portal
  url: https://docs.bigcommerce.com/developer
- group: auth
  title: ''
  type: Authentication
  url: https://docs.bigcommerce.com/developer/docs/overview/api-fundamentals/api-accounts
- group: design
  title: ''
  type: Webhooks
  url: https://docs.bigcommerce.com/developer/docs/integrations/webhooks/overview
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bigcommerce
- group: docs
  title: ''
  type: Documentation
  url: https://docs.bigcommerce.com/developer
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bigcommerce.com/terms/
- group: start
  title: ''
  type: SignUp
  url: https://www.bigcommerce.com/start-your-trial/
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/bigcommerce/refs/heads/main/rules/bigcommerce-spectral-rules.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/bigcommerce/refs/heads/main/vocabulary/bigcommerce-vocabulary.yaml
- group: company
  title: ''
  type: Blog
  url: https://www.bigcommerce.com/rss.xml
- group: commercial
  href: https://artifacts.apis.io/bigcommerce/terms/bigcommerce-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bigcommerce-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bigcommerce/privacy/bigcommerce-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bigcommerce-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/bigcommerce/deprecation/bigcommerce-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/bigcommerce-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/bigcommerce/eligibility/bigcommerce-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bigcommerce-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bigcommerce/ai-preferences/bigcommerce-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bigcommerce-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bigcommerce/data-license/bigcommerce-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bigcommerce-data-license.yml
created: '2023-11-21'
description: BigCommerce is a leading e-commerce platform providing APIs for building and managing online stores, products, catalogs, orders, customers, checkouts, payments, and shipping. BigCommerce powers tens of thousands of online stores with its open SaaS architecture.
examples:
- key_count: 6
  name: BigCommerce Addcartlineitem Example
  slug: bigcommerce-addcartlineitem-example
- key_count: 6
  name: BigCommerce Addcartlineitems Example
  slug: bigcommerce-addcartlineitems-example
- key_count: 6
  name: BigCommerce Addcheckoutbillingaddress Example
  slug: bigcommerce-addcheckoutbillingaddress-example
- key_count: 6
  name: BigCommerce Addcheckoutconsignment Example
  slug: bigcommerce-addcheckoutconsignment-example
- key_count: 6
  name: BigCommerce Addcheckoutcoupon Example
  slug: bigcommerce-addcheckoutcoupon-example
- key_count: 6
  name: BigCommerce Addcheckoutdiscount Example
  slug: bigcommerce-addcheckoutdiscount-example
- key_count: 6
  name: BigCommerce Addcheckoutgiftcertificate Example
  slug: bigcommerce-addcheckoutgiftcertificate-example
- key_count: 6
  name: BigCommerce Addwishlistitem Example
  slug: bigcommerce-addwishlistitem-example
- key_count: 6
  name: BigCommerce Adjusttaxquote Example
  slug: bigcommerce-adjusttaxquote-example
- key_count: 6
  name: BigCommerce Committaxquote Example
  slug: bigcommerce-committaxquote-example
- key_count: 6
  name: BigCommerce Createabandonedcartemailtemplate Example
  slug: bigcommerce-createabandonedcartemailtemplate-example
- key_count: 6
  name: BigCommerce Createbanner Example
  slug: bigcommerce-createbanner-example
- key_count: 6
  name: BigCommerce Createblogposts Example
  slug: bigcommerce-createblogposts-example
- key_count: 6
  name: BigCommerce Createbrand Example
  slug: bigcommerce-createbrand-example
- key_count: 6
  name: BigCommerce Createbrandimage Example
  slug: bigcommerce-createbrandimage-example
- key_count: 6
  name: BigCommerce Createbrandmetafield Example
  slug: bigcommerce-createbrandmetafield-example
- key_count: 6
  name: BigCommerce Createcart Example
  slug: bigcommerce-createcart-example
- key_count: 6
  name: BigCommerce Createcartmetafield Example
  slug: bigcommerce-createcartmetafield-example
- key_count: 6
  name: BigCommerce Createcategories Example
  slug: bigcommerce-createcategories-example
- key_count: 6
  name: BigCommerce Createcategoryimage Example
  slug: bigcommerce-createcategoryimage-example
- key_count: 6
  name: BigCommerce Createcategorymetafield Example
  slug: bigcommerce-createcategorymetafield-example
- key_count: 6
  name: BigCommerce Createcheckoutconsignment Example
  slug: bigcommerce-createcheckoutconsignment-example
- key_count: 6
  name: BigCommerce Createcheckouttoken Example
  slug: bigcommerce-createcheckouttoken-example
- key_count: 6
  name: BigCommerce Createcoupon Example
  slug: bigcommerce-createcoupon-example
- key_count: 6
  name: BigCommerce Createcustomer Example
  slug: bigcommerce-createcustomer-example
- key_count: 6
  name: BigCommerce Createcustomers Example
  slug: bigcommerce-createcustomers-example
- key_count: 6
  name: BigCommerce Createcustomersaddresses Example
  slug: bigcommerce-createcustomersaddresses-example
- key_count: 6
  name: BigCommerce Creategiftcertificate Example
  slug: bigcommerce-creategiftcertificate-example
- key_count: 6
  name: BigCommerce Createorder Example
  slug: bigcommerce-createorder-example
- key_count: 6
  name: BigCommerce Createorderrefund Example
  slug: bigcommerce-createorderrefund-example
- key_count: 6
  name: BigCommerce Createordersrefundquotes Example
  slug: bigcommerce-createordersrefundquotes-example
- key_count: 6
  name: BigCommerce Createpage Example
  slug: bigcommerce-createpage-example
- key_count: 6
  name: BigCommerce Createpages Example
  slug: bigcommerce-createpages-example
- key_count: 6
  name: BigCommerce Createpaymentaccesstoken Example
  slug: bigcommerce-createpaymentaccesstoken-example
- key_count: 6
  name: BigCommerce Createpricelist Example
  slug: bigcommerce-createpricelist-example
- key_count: 6
  name: BigCommerce Createproduct Example
  slug: bigcommerce-createproduct-example
- key_count: 6
  name: BigCommerce Createproductimage Example
  slug: bigcommerce-createproductimage-example
- key_count: 6
  name: BigCommerce Createproductmetafield Example
  slug: bigcommerce-createproductmetafield-example
- key_count: 6
  name: BigCommerce Createproductmodifierimage Example
  slug: bigcommerce-createproductmodifierimage-example
- key_count: 6
  name: BigCommerce Createproductmodifiervalue Example
  slug: bigcommerce-createproductmodifiervalue-example
- key_count: 6
  name: BigCommerce Createproductreview Example
  slug: bigcommerce-createproductreview-example
- key_count: 6
  name: BigCommerce Createproductvariant Example
  slug: bigcommerce-createproductvariant-example
- key_count: 6
  name: BigCommerce Createproductvariantimage Example
  slug: bigcommerce-createproductvariantimage-example
- key_count: 6
  name: BigCommerce Createproductvariantmetafield Example
  slug: bigcommerce-createproductvariantmetafield-example
- key_count: 6
  name: BigCommerce Createproductvariantoption Example
  slug: bigcommerce-createproductvariantoption-example
- key_count: 6
  name: BigCommerce Createproductvariantoptionvalue Example
  slug: bigcommerce-createproductvariantoptionvalue-example
- key_count: 6
  name: BigCommerce Createproductvideo Example
  slug: bigcommerce-createproductvideo-example
- key_count: 6
  name: BigCommerce Createredirect Example
  slug: bigcommerce-createredirect-example
- key_count: 6
  name: BigCommerce Createscript Example
  slug: bigcommerce-createscript-example
- key_count: 6
  name: BigCommerce Createtaxrates Example
  slug: bigcommerce-createtaxrates-example
- key_count: 6
  name: BigCommerce Createtaxzones Example
  slug: bigcommerce-createtaxzones-example
- key_count: 6
  name: BigCommerce Createwebhooks Example
  slug: bigcommerce-createwebhooks-example
- key_count: 6
  name: BigCommerce Createwishlist Example
  slug: bigcommerce-createwishlist-example
- key_count: 6
  name: BigCommerce Deletecartlineitem Example
  slug: bigcommerce-deletecartlineitem-example
- key_count: 6
  name: BigCommerce Deletecheckoutconsignment Example
  slug: bigcommerce-deletecheckoutconsignment-example
- key_count: 6
  name: BigCommerce Deletecheckoutcoupon Example
  slug: bigcommerce-deletecheckoutcoupon-example
- key_count: 6
  name: BigCommerce Deletecheckoutlineitem Example
  slug: bigcommerce-deletecheckoutlineitem-example
- key_count: 6
  name: BigCommerce Deletepage Example
  slug: bigcommerce-deletepage-example
- key_count: 6
  name: BigCommerce Deletepages Example
  slug: bigcommerce-deletepages-example
- key_count: 6
  name: BigCommerce Deletetaxproviderconnection Example
  slug: bigcommerce-deletetaxproviderconnection-example
- key_count: 6
  name: BigCommerce Deletewishlistitem Example
  slug: bigcommerce-deletewishlistitem-example
- key_count: 6
  name: BigCommerce Downloadstoretheme Example
  slug: bigcommerce-downloadstoretheme-example
- key_count: 6
  name: BigCommerce Estimatetaxes Example
  slug: bigcommerce-estimatetaxes-example
- key_count: 6
  name: BigCommerce Getabandonedcartemailtemplates Example
  slug: bigcommerce-getabandonedcartemailtemplates-example
- key_count: 6
  name: BigCommerce Getallcategories Example
  slug: bigcommerce-getallcategories-example
- key_count: 6
  name: BigCommerce Getbanner Example
  slug: bigcommerce-getbanner-example
- key_count: 6
  name: BigCommerce Getbanners Example
  slug: bigcommerce-getbanners-example
- key_count: 6
  name: BigCommerce Getbannerscount Example
  slug: bigcommerce-getbannerscount-example
- key_count: 6
  name: BigCommerce Getblogpost Example
  slug: bigcommerce-getblogpost-example
- key_count: 6
  name: BigCommerce Getblogposts Example
  slug: bigcommerce-getblogposts-example
- key_count: 6
  name: BigCommerce Getblogpostscount Example
  slug: bigcommerce-getblogpostscount-example
- key_count: 6
  name: BigCommerce Getbrand Example
  slug: bigcommerce-getbrand-example
- key_count: 6
  name: BigCommerce Getbrandmetafield Example
  slug: bigcommerce-getbrandmetafield-example
- key_count: 6
  name: BigCommerce Getbrandmetafields Example
  slug: bigcommerce-getbrandmetafields-example
- key_count: 6
  name: BigCommerce Getbrands Example
  slug: bigcommerce-getbrands-example
- key_count: 6
  name: BigCommerce Getbulkpricingrule Example
  slug: bigcommerce-getbulkpricingrule-example
- key_count: 6
  name: BigCommerce Getcategories Example
  slug: bigcommerce-getcategories-example
- key_count: 6
  name: BigCommerce Getcategorymetafield Example
  slug: bigcommerce-getcategorymetafield-example
- key_count: 6
  name: BigCommerce Getcategorymetafields Example
  slug: bigcommerce-getcategorymetafields-example
- key_count: 6
  name: BigCommerce Getcategorytree Example
  slug: bigcommerce-getcategorytree-example
- key_count: 6
  name: BigCommerce Getcategorytrees Example
  slug: bigcommerce-getcategorytrees-example
- key_count: 6
  name: BigCommerce Getcheckout Example
  slug: bigcommerce-getcheckout-example
- key_count: 6
  name: BigCommerce Getcheckoutsettings Example
  slug: bigcommerce-getcheckoutsettings-example
- key_count: 6
  name: BigCommerce Getcoupons Example
  slug: bigcommerce-getcoupons-example
- key_count: 6
  name: BigCommerce Getcouponscount Example
  slug: bigcommerce-getcouponscount-example
- key_count: 6
  name: BigCommerce Getcurrentcustomer Example
  slug: bigcommerce-getcurrentcustomer-example
- key_count: 6
  name: BigCommerce Getcustomerssettings Example
  slug: bigcommerce-getcustomerssettings-example
- key_count: 6
  name: BigCommerce Getcustomerssettingschannel Example
  slug: bigcommerce-getcustomerssettingschannel-example
- key_count: 6
  name: BigCommerce Getcustomerstoredinstruments Example
  slug: bigcommerce-getcustomerstoredinstruments-example
- key_count: 6
  name: BigCommerce Getcustomtemplateassociations Example
  slug: bigcommerce-getcustomtemplateassociations-example
- key_count: 6
  name: BigCommerce Getdefaultabandonedcartemailtemplate Example
  slug: bigcommerce-getdefaultabandonedcartemailtemplate-example
- key_count: 6
  name: BigCommerce Getemailtemplate Example
  slug: bigcommerce-getemailtemplate-example
- key_count: 6
  name: BigCommerce Getemailtemplates Example
  slug: bigcommerce-getemailtemplates-example
- key_count: 6
  name: BigCommerce Getgiftcertificate Example
  slug: bigcommerce-getgiftcertificate-example
- key_count: 6
  name: BigCommerce Getgiftcertificates Example
  slug: bigcommerce-getgiftcertificates-example
- key_count: 6
  name: BigCommerce Getordermetafields Example
  slug: bigcommerce-getordermetafields-example
- key_count: 6
  name: BigCommerce Getpage Example
  slug: bigcommerce-getpage-example
- key_count: 6
  name: BigCommerce Getpages Example
  slug: bigcommerce-getpages-example
- key_count: 6
  name: BigCommerce Getpricelist Example
  slug: bigcommerce-getpricelist-example
- key_count: 6
  name: BigCommerce Getpricelistrecord Example
  slug: bigcommerce-getpricelistrecord-example
- key_count: 6
  name: BigCommerce Getpricelistrecords Example
  slug: bigcommerce-getpricelistrecords-example
- key_count: 6
  name: BigCommerce Getpricelistrecordsbyvariantid Example
  slug: bigcommerce-getpricelistrecordsbyvariantid-example
- key_count: 6
  name: BigCommerce Getpricelists Example
  slug: bigcommerce-getpricelists-example
- key_count: 6
  name: BigCommerce Getprices Example
  slug: bigcommerce-getprices-example
- key_count: 6
  name: BigCommerce Getproduct Example
  slug: bigcommerce-getproduct-example
- key_count: 6
  name: BigCommerce Getproductcomplexrules Example
  slug: bigcommerce-getproductcomplexrules-example
- key_count: 6
  name: BigCommerce Getproductimage Example
  slug: bigcommerce-getproductimage-example
- key_count: 6
  name: BigCommerce Getproductimages Example
  slug: bigcommerce-getproductimages-example
- key_count: 6
  name: BigCommerce Getproductmetafield Example
  slug: bigcommerce-getproductmetafield-example
- key_count: 6
  name: BigCommerce Getproductmetafields Example
  slug: bigcommerce-getproductmetafields-example
- key_count: 6
  name: BigCommerce Getproductmodifiers Example
  slug: bigcommerce-getproductmodifiers-example
- key_count: 6
  name: BigCommerce Getproductmodifiervalue Example
  slug: bigcommerce-getproductmodifiervalue-example
- key_count: 6
  name: BigCommerce Getproductmodifiervalues Example
  slug: bigcommerce-getproductmodifiervalues-example
- key_count: 6
  name: BigCommerce Getproductreview Example
  slug: bigcommerce-getproductreview-example
- key_count: 6
  name: BigCommerce Getproductvariant Example
  slug: bigcommerce-getproductvariant-example
- key_count: 6
  name: BigCommerce Getproductvariantmetafield Example
  slug: bigcommerce-getproductvariantmetafield-example
- key_count: 6
  name: BigCommerce Getproductvariantoptionvalue Example
  slug: bigcommerce-getproductvariantoptionvalue-example
- key_count: 6
  name: BigCommerce Getproductvariantoptionvalues Example
  slug: bigcommerce-getproductvariantoptionvalues-example
- key_count: 6
  name: BigCommerce Getproductvariants Example
  slug: bigcommerce-getproductvariants-example
- key_count: 6
  name: BigCommerce Getproductvideo Example
  slug: bigcommerce-getproductvideo-example
- key_count: 6
  name: BigCommerce Getproductvideos Example
  slug: bigcommerce-getproductvideos-example
- key_count: 6
  name: BigCommerce Getredirect Example
  slug: bigcommerce-getredirect-example
- key_count: 6
  name: BigCommerce Getredirects Example
  slug: bigcommerce-getredirects-example
- key_count: 6
  name: BigCommerce Getredirectscount Example
  slug: bigcommerce-getredirectscount-example
- key_count: 6
  name: BigCommerce Getsettingsavailablefilters Example
  slug: bigcommerce-getsettingsavailablefilters-example
- key_count: 6
  name: BigCommerce Getsettingsemailstatuses Example
  slug: bigcommerce-getsettingsemailstatuses-example
- key_count: 6
  name: BigCommerce Getsettingsenabledsearchfilters Example
  slug: bigcommerce-getsettingsenabledsearchfilters-example
- key_count: 6
  name: BigCommerce Getsettingslocale Example
  slug: bigcommerce-getsettingslocale-example
- key_count: 6
  name: BigCommerce Getsettingsrobotstxt Example
  slug: bigcommerce-getsettingsrobotstxt-example
- key_count: 6
  name: BigCommerce Getsettingsstorefrontsearch Example
  slug: bigcommerce-getsettingsstorefrontsearch-example
- key_count: 6
  name: BigCommerce Getsettingsstorefrontseo Example
  slug: bigcommerce-getsettingsstorefrontseo-example
- key_count: 6
  name: BigCommerce Getsettingsstorefrontstatus Example
  slug: bigcommerce-getsettingsstorefrontstatus-example
- key_count: 6
  name: BigCommerce Getsiteroute Example
  slug: bigcommerce-getsiteroute-example
- key_count: 6
  name: BigCommerce Getsiteroutes Example
  slug: bigcommerce-getsiteroutes-example
- key_count: 6
  name: BigCommerce Getstoreinformation Example
  slug: bigcommerce-getstoreinformation-example
- key_count: 6
  name: BigCommerce Getstoretheme Example
  slug: bigcommerce-getstoretheme-example
- key_count: 6
  name: BigCommerce Getstorethemejob Example
  slug: bigcommerce-getstorethemejob-example
- key_count: 6
  name: BigCommerce Getstorethemes Example
  slug: bigcommerce-getstorethemes-example
- key_count: 6
  name: BigCommerce Getsystemtimestamp Example
  slug: bigcommerce-getsystemtimestamp-example
- key_count: 6
  name: BigCommerce Gettaxclass Example
  slug: bigcommerce-gettaxclass-example
- key_count: 6
  name: BigCommerce Gettaxclasses Example
  slug: bigcommerce-gettaxclasses-example
- key_count: 6
  name: BigCommerce Gettaxproviderconnection Example
  slug: bigcommerce-gettaxproviderconnection-example
- key_count: 6
  name: BigCommerce Gettaxzones Example
  slug: bigcommerce-gettaxzones-example
- key_count: 6
  name: BigCommerce Getthemecustomtemplates Example
  slug: bigcommerce-getthemecustomtemplates-example
- key_count: 6
  name: BigCommerce Getwishlist Example
  slug: bigcommerce-getwishlist-example
- key_count: 6
  name: BigCommerce Getwishlists Example
  slug: bigcommerce-getwishlists-example
- key_count: 6
  name: BigCommerce Paymentspost Example
  slug: bigcommerce-paymentspost-example
- key_count: 6
  name: BigCommerce Postcookieconsent Example
  slug: bigcommerce-postcookieconsent-example
- key_count: 6
  name: BigCommerce Requestshippingrates Example
  slug: bigcommerce-requestshippingrates-example
- key_count: 6
  name: BigCommerce Setpricelistrecord Example
  slug: bigcommerce-setpricelistrecord-example
- key_count: 6
  name: BigCommerce Updateabandonedcartemailtemplate Example
  slug: bigcommerce-updateabandonedcartemailtemplate-example
- key_count: 6
  name: BigCommerce Updatebanner Example
  slug: bigcommerce-updatebanner-example
- key_count: 6
  name: BigCommerce Updateblogpost Example
  slug: bigcommerce-updateblogpost-example
- key_count: 6
  name: BigCommerce Updatebrand Example
  slug: bigcommerce-updatebrand-example
- key_count: 6
  name: BigCommerce Updatebrandmetafield Example
  slug: bigcommerce-updatebrandmetafield-example
- key_count: 6
  name: BigCommerce Updatebulkpricingrule Example
  slug: bigcommerce-updatebulkpricingrule-example
- key_count: 6
  name: BigCommerce Updatecart Example
  slug: bigcommerce-updatecart-example
- key_count: 6
  name: BigCommerce Updatecartlineitem Example
  slug: bigcommerce-updatecartlineitem-example
- key_count: 6
  name: BigCommerce Updatecartmetafield Example
  slug: bigcommerce-updatecartmetafield-example
- key_count: 6
  name: BigCommerce Updatecategorymetafield Example
  slug: bigcommerce-updatecategorymetafield-example
- key_count: 6
  name: BigCommerce Updatechannelcartsettings Example
  slug: bigcommerce-updatechannelcartsettings-example
- key_count: 6
  name: BigCommerce Updatecheckout Example
  slug: bigcommerce-updatecheckout-example
- key_count: 6
  name: BigCommerce Updatecheckoutbillingaddress Example
  slug: bigcommerce-updatecheckoutbillingaddress-example
- key_count: 6
  name: BigCommerce Updatecheckoutconsignment Example
  slug: bigcommerce-updatecheckoutconsignment-example
- key_count: 6
  name: BigCommerce Updatecheckoutlineitem Example
  slug: bigcommerce-updatecheckoutlineitem-example
- key_count: 6
  name: BigCommerce Updatecheckoutsettings Example
  slug: bigcommerce-updatecheckoutsettings-example
- key_count: 6
  name: BigCommerce Updatecheckouturl Example
  slug: bigcommerce-updatecheckouturl-example
- key_count: 6
  name: BigCommerce Updatecoupon Example
  slug: bigcommerce-updatecoupon-example
- key_count: 6
  name: BigCommerce Updatecustomerformfieldvalues Example
  slug: bigcommerce-updatecustomerformfieldvalues-example
- key_count: 6
  name: BigCommerce Updatecustomers Example
  slug: bigcommerce-updatecustomers-example
- key_count: 6
  name: BigCommerce Updatecustomersaddresses Example
  slug: bigcommerce-updatecustomersaddresses-example
- key_count: 6
  name: BigCommerce Updatecustomerssettings Example
  slug: bigcommerce-updatecustomerssettings-example
- key_count: 6
  name: BigCommerce Updatecustomerssettingschannel Example
  slug: bigcommerce-updatecustomerssettingschannel-example
- key_count: 6
  name: BigCommerce Updatecustomsinformation Example
  slug: bigcommerce-updatecustomsinformation-example
- key_count: 6
  name: BigCommerce Updateemailtemplate Example
  slug: bigcommerce-updateemailtemplate-example
- key_count: 6
  name: BigCommerce Updategiftcertificate Example
  slug: bigcommerce-updategiftcertificate-example
- key_count: 6
  name: BigCommerce Updateglobalcartsettings Example
  slug: bigcommerce-updateglobalcartsettings-example
- key_count: 6
  name: BigCommerce Updatehooksadmin Example
  slug: bigcommerce-updatehooksadmin-example
- key_count: 6
  name: BigCommerce Updatepage Example
  slug: bigcommerce-updatepage-example
- key_count: 6
  name: BigCommerce Updatepages Example
  slug: bigcommerce-updatepages-example
- key_count: 6
  name: BigCommerce Updatepricelist Example
  slug: bigcommerce-updatepricelist-example
- key_count: 6
  name: BigCommerce Updateproduct Example
  slug: bigcommerce-updateproduct-example
- key_count: 6
  name: BigCommerce Updateproductimage Example
  slug: bigcommerce-updateproductimage-example
- key_count: 6
  name: BigCommerce Updateproductmetafield Example
  slug: bigcommerce-updateproductmetafield-example
- key_count: 6
  name: BigCommerce Updateproductmodifiervalue Example
  slug: bigcommerce-updateproductmodifiervalue-example
- key_count: 6
  name: BigCommerce Updateproductreview Example
  slug: bigcommerce-updateproductreview-example
- key_count: 6
  name: BigCommerce Updateproducts Example
  slug: bigcommerce-updateproducts-example
- key_count: 6
  name: BigCommerce Updateproducttaxproperties Example
  slug: bigcommerce-updateproducttaxproperties-example
- key_count: 6
  name: BigCommerce Updateproductvariant Example
  slug: bigcommerce-updateproductvariant-example
- key_count: 6
  name: BigCommerce Updateproductvariantmetafield Example
  slug: bigcommerce-updateproductvariantmetafield-example
- key_count: 6
  name: BigCommerce Updateproductvariantoption Example
  slug: bigcommerce-updateproductvariantoption-example
- key_count: 6
  name: BigCommerce Updateproductvariantoptionvalue Example
  slug: bigcommerce-updateproductvariantoptionvalue-example
- key_count: 6
  name: BigCommerce Updateproductvideo Example
  slug: bigcommerce-updateproductvideo-example
- key_count: 6
  name: BigCommerce Updateredirect Example
  slug: bigcommerce-updateredirect-example
- key_count: 6
  name: BigCommerce Updatesettingsemailstatuses Example
  slug: bigcommerce-updatesettingsemailstatuses-example
- key_count: 6
  name: BigCommerce Updatesettingsenabledsearchfilters Example
  slug: bigcommerce-updatesettingsenabledsearchfilters-example
- key_count: 6
  name: BigCommerce Updatesettingslocale Example
  slug: bigcommerce-updatesettingslocale-example
- key_count: 6
  name: BigCommerce Updatesettingsstorefrontsearch Example
  slug: bigcommerce-updatesettingsstorefrontsearch-example
- key_count: 6
  name: BigCommerce Updatesettingsstorefrontseo Example
  slug: bigcommerce-updatesettingsstorefrontseo-example
- key_count: 6
  name: BigCommerce Updatesettingsstorefrontstatus Example
  slug: bigcommerce-updatesettingsstorefrontstatus-example
- key_count: 6
  name: BigCommerce Updatesiteroutes Example
  slug: bigcommerce-updatesiteroutes-example
- key_count: 6
  name: BigCommerce Updatetaxproviderconnection Example
  slug: bigcommerce-updatetaxproviderconnection-example
- key_count: 6
  name: BigCommerce Updatetaxrates Example
  slug: bigcommerce-updatetaxrates-example
- key_count: 6
  name: BigCommerce Updatetaxzones Example
  slug: bigcommerce-updatetaxzones-example
- key_count: 6
  name: BigCommerce Updatevariantsbatch Example
  slug: bigcommerce-updatevariantsbatch-example
- key_count: 6
  name: BigCommerce Updatewishlist Example
  slug: bigcommerce-updatewishlist-example
- key_count: 6
  name: BigCommerce Uploadstoretheme Example
  slug: bigcommerce-uploadstoretheme-example
- key_count: 6
  name: BigCommerce Upsertcategorytrees Example
  slug: bigcommerce-upsertcategorytrees-example
- key_count: 6
  name: BigCommerce Upsertcustomersattributevalues Example
  slug: bigcommerce-upsertcustomersattributevalues-example
- key_count: 6
  name: BigCommerce Upsertcustomtemplateassociations Example
  slug: bigcommerce-upsertcustomtemplateassociations-example
- key_count: 6
  name: BigCommerce Upsertpricelistrecords Example
  slug: bigcommerce-upsertpricelistrecords-example
- key_count: 6
  name: BigCommerce Upsertsitecertificate Example
  slug: bigcommerce-upsertsitecertificate-example
- key_count: 6
  name: BigCommerce Validateconnectionoptions Example
  slug: bigcommerce-validateconnectionoptions-example
- key_count: 6
  name: BigCommerce Validatecustomercredentials Example
  slug: bigcommerce-validatecustomercredentials-example
features:
- 'Standard $29/mo: up to $50K online revenue, 0% transaction fees'
- 'Plus $79/mo: up to $180K, customer groups, abandoned cart saver'
- 'Pro $299/mo: up to $400K, advanced reporting, priority support'
- 'Enterprise custom: $1M+ revenue, unlimited API, B2B price lists'
- 'All plans: unlimited products, staff, storage, bandwidth'
- 'REST API: 450 req/30s Standard/Plus, 600 Pro, unlimited Enterprise'
- 'Storefront GraphQL: 60 req/min'
- OAuth 2.0 for app authentication
- Webhooks v3 for store event subscriptions
- BigCommerce Channels for multi-storefront
- BigCommerce for WordPress
- Headless commerce with Catalyst (Next.js)
- Multi-Storefront for managing multiple sites
- B2B Edition for wholesale (separate license)
- Advanced multi-currency
- Single-page checkout (customizable on Pro+)
finops:
- has_sources: true
  method: derived
  name: BigCommerce Finops
  primary_unit: store
  service_category: ''
  slug: bigcommerce-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/bigcommerce.png
integrations:
- description: Accept card payments via Stripe payment gateway integration.
  name: Stripe
- description: Accept PayPal and Venmo payments on BigCommerce storefronts.
  name: PayPal
- description: Sync orders and manage fulfillment with ShipStation.
  name: ShipStation
- description: Sync customer and order data with Salesforce CRM.
  name: Salesforce
- description: Integrate BigCommerce with NetSuite ERP for unified commerce.
  name: NetSuite
- description: Sync customer and order data to Klaviyo for email marketing automation.
  name: Klaviyo
- description: Sync product catalog to Google Shopping for paid and organic visibility.
  name: Google Shopping
json_schemas:
- name: 301RedirectImportExportJobRead
  property_count: 9
  slug: bigcommerce-301-redirect-import-export-job-read
- name: 301RedirectRead
  property_count: 5
  slug: bigcommerce-301-redirect-read
- name: 301RedirectImportExportJobRead
  property_count: 9
  slug: bigcommerce-301redirectimportexportjobread
- name: 301RedirectRead
  property_count: 5
  slug: bigcommerce-301redirectread
- name: 301RedirectUpsert
  property_count: 3
  slug: bigcommerce-301redirectupsert
- name: AbandondedCartEmailPayload
  property_count: 4
  slug: bigcommerce-abandonded-cart-email-payload
- name: AbandondedCartEmail
  property_count: 6
  slug: bigcommerce-abandonded-cart-email
- name: AbandondedCartEmail
  property_count: 6
  slug: bigcommerce-abandondedcartemail
- name: ''
  property_count: 4
  slug: bigcommerce-abandondedcartemailpayload
- name: AbandonedCartSettings
  property_count: 1
  slug: bigcommerce-abandoned-cart-settings
- name: AbandonedCartEmailModel
  property_count: 3
  slug: bigcommerce-abandonedcartemailmodel
- name: abandonedCartInfo_Full
  property_count: 1
  slug: bigcommerce-abandonedcartinfo-full
- name: AbandonedCartSettings
  property_count: 1
  slug: bigcommerce-abandonedcartsettings
- name: Activate
  property_count: 2
  slug: bigcommerce-activate
- name: ActiveTheme
  property_count: 4
  slug: bigcommerce-activetheme
- name: address_Base
  property_count: 13
  slug: bigcommerce-address-base
- name: address_Full
  property_count: 15
  slug: bigcommerce-address-full
- name: address_Post
  property_count: 13
  slug: bigcommerce-address-post
- name: Address Properties
  property_count: 13
  slug: bigcommerce-address-properties
- name: address_Put
  property_count: 13
  slug: bigcommerce-address-put
- name: Address
  property_count: 10
  slug: bigcommerce-address
- name: addresses
  property_count: 2
  slug: bigcommerce-addresses
- name: Address Properties
  property_count: 13
  slug: bigcommerce-addressproperties
- name: Address Response
  property_count: 1
  slug: bigcommerce-addressresponse
- name: AddressTypeEnumValues
  property_count: 0
  slug: bigcommerce-addresstypeenumvalues
- name: adjuster_Full
  property_count: 2
  slug: bigcommerce-adjuster-full
- name: adjusters_Full
  property_count: 4
  slug: bigcommerce-adjusters-full
- name: Adjustment Amount
  property_count: 0
  slug: bigcommerce-adjustmentamount
- name: Amount
  property_count: 0
  slug: bigcommerce-amount
- name: Amount Bound Item
  property_count: 5
  slug: bigcommerce-amountbounditem
- name: AnalyticsProvider
  property_count: 4
  slug: bigcommerce-analytics-provider
- name: AnalyticsProviders
  property_count: 0
  slug: bigcommerce-analytics-providers
- name: AnalyticsProvider
  property_count: 4
  slug: bigcommerce-analyticsprovider
- name: AnalyticsProviders
  property_count: 0
  slug: bigcommerce-analyticsproviders
- name: anyTypePage
  property_count: 10
  slug: bigcommerce-anytypepage
- name: Applied Coupon
  property_count: 4
  slug: bigcommerce-appliedcoupon
- name: Applied Discount
  property_count: 2
  slug: bigcommerce-applieddiscount
- name: AssignmentForPutRequest
  property_count: 2
  slug: bigcommerce-assignment-for-put-request
- name: AssignmentForPutResponse
  property_count: 2
  slug: bigcommerce-assignment-for-put-response
- name: AssignmentForGetResponse
  property_count: 4
  slug: bigcommerce-assignmentforgetresponse
- name: AssignmentForPutRequest
  property_count: 2
  slug: bigcommerce-assignmentforputrequest
- name: AssignmentForPutResponse
  property_count: 2
  slug: bigcommerce-assignmentforputresponse
- name: AssignmentsForGetResponse
  property_count: 2
  slug: bigcommerce-assignments-for-get-response
- name: AssignmentsForGetResponse
  property_count: 2
  slug: bigcommerce-assignmentsforgetresponse
- name: AssignmentsForRequest
  property_count: 3
  slug: bigcommerce-assignmentsforrequest
- name: attribute_Full
  property_count: 6
  slug: bigcommerce-attribute-full
- name: attribute_Post
  property_count: 2
  slug: bigcommerce-attribute-post
- name: attribute_Put
  property_count: 2
  slug: bigcommerce-attribute-put
- name: attributeValue_Base
  property_count: 4
  slug: bigcommerce-attribute-value-base
- name: attributeValue_Base
  property_count: 4
  slug: bigcommerce-attributevalue-base
- name: Attribute Value
  property_count: 6
  slug: bigcommerce-attributevalue
- name: authentication
  property_count: 3
  slug: bigcommerce-authentication
- name: AvailableFilter
  property_count: 0
  slug: bigcommerce-available-filter
- name: AvailableFilter
  property_count: 0
  slug: bigcommerce-availablefilter
- name: AvailableNormalFilter
  property_count: 4
  slug: bigcommerce-availablenormalfilter
- name: AvailableOtherFilter
  property_count: 3
  slug: bigcommerce-availableotherfilter
- name: AvailablePriceFilter
  property_count: 5
  slug: bigcommerce-availablepricefilter
- name: AVS Results
  property_count: 4
  slug: bigcommerce-avsresult
- name: Bank Account Instrument
  property_count: 5
  slug: bigcommerce-bank-account-instrument
- name: Bank Account Instrument
  property_count: 5
  slug: bigcommerce-bankaccountinstrument
- name: banner_Base
  property_count: 9
  slug: bigcommerce-banner-base
- name: banner_Full
  property_count: 2
  slug: bigcommerce-banner-full
- name: banner_Put
  property_count: 0
  slug: bigcommerce-banner-put
- name: BaseError
  property_count: 2
  slug: bigcommerce-baseerror
- name: Base Item
  property_count: 19
  slug: bigcommerce-baseitem
- name: Base Rate Request
  property_count: 6
  slug: bigcommerce-baseoptions
- name: Base Options
  property_count: 3
  slug: bigcommerce-baseoptionsschema
- name: BatchOperationMeta
  property_count: 3
  slug: bigcommerce-batchoperationmeta
- name: beta4DetailedErrors
  property_count: 0
  slug: bigcommerce-beta4detailederrors
- name: beta4ErrorResponse
  property_count: 1
  slug: bigcommerce-beta4errorresponse
- name: beta5DetailedErrors
  property_count: 0
  slug: bigcommerce-beta5detailederrors
- name: beta5ErrorResponse
  property_count: 1
  slug: bigcommerce-beta5errorresponse
- name: betaDetailedErrors
  property_count: 0
  slug: bigcommerce-betadetailederrors
- name: betaErrorResponse
  property_count: 1
  slug: bigcommerce-betaerrorresponse
- name: BigCommerceProtectedAppSections
  property_count: 0
  slug: bigcommerce-bigcommerceprotectedappsections
- name: BillingAddress
  property_count: 12
  slug: bigcommerce-billingaddress
- name: blogPost_Base_Post
  property_count: 10
  slug: bigcommerce-blog-post-base-post
- name: blogPost_Base_Res
  property_count: 13
  slug: bigcommerce-blog-post-base-res
- name: blogPost_Full
  property_count: 14
  slug: bigcommerce-blog-post-full
- name: blogTags
  property_count: 0
  slug: bigcommerce-blog-tags
- name: blogPost_Base_Post
  property_count: 10
  slug: bigcommerce-blogpost-base-post
- name: blogPost_Base_Res
  property_count: 13
  slug: bigcommerce-blogpost-base-res
- name: blogPost_Base
  property_count: 13
  slug: bigcommerce-blogpost-base
- name: blogPost_Full
  property_count: 1
  slug: bigcommerce-blogpost-full
- name: blogTags
  property_count: 0
  slug: bigcommerce-blogtags
- name: brand_Full
  property_count: 8
  slug: bigcommerce-brand-full
- name: bulkPricingRule_Full
  property_count: 4
  slug: bigcommerce-bulk-pricing-rule-full
- name: BulkPricingTier
  property_count: 5
  slug: bigcommerce-bulk-pricing-tier
- name: bulkPricingRule_Full
  property_count: 4
  slug: bigcommerce-bulkpricingrule-full
- name: BulkPricingTier
  property_count: 4
  slug: bigcommerce-bulkpricingtier
- name: callback_category_data
  property_count: 1
  slug: bigcommerce-callback-category-data
- name: Card Instrument
  property_count: 9
  slug: bigcommerce-card-instrument
- name: Card
  property_count: 9
  slug: bigcommerce-card
- name: Card Instrument
  property_count: 9
  slug: bigcommerce-cardinstrument
- name: Carrier Quote Object
  property_count: 2
  slug: bigcommerce-carrierquoteobject
- name: Cart Create Post Data
  property_count: 7
  slug: bigcommerce-cart-create-post-data
- name: Cart_Full
  property_count: 17
  slug: bigcommerce-cart-full
- name: Cart_Line_Item_Update_Post
  property_count: 3
  slug: bigcommerce-cart-line-item-update-post
- name: Cart_Line_Item_Update_Put
  property_count: 3
  slug: bigcommerce-cart-line-item-update-put
- name: Custom item
  property_count: 0
  slug: bigcommerce-cart-postcustomitem
- name: Item with modifier
  property_count: 5
  slug: bigcommerce-cart-postmodifier
- name: Item with variant
  property_count: 6
  slug: bigcommerce-cart-postvariant
- name: cart_Put
  property_count: 2
  slug: bigcommerce-cart-put
- name: Cart Update Put Request Data
  property_count: 1
  slug: bigcommerce-cart-update-put-request-data
- name: Cart Coupon
  property_count: 5
  slug: bigcommerce-cartcoupon
- name: Cart Create Post Data
  property_count: 7
  slug: bigcommerce-cartcreatepostdata
- name: cartLineItemGiftCertificate_Put
  property_count: 6
  slug: bigcommerce-cartlineitemgiftcertificate-put
- name: Gift Wrapping Request Data
  property_count: 2
  slug: bigcommerce-cartlineitemgiftwrapping-put
- name: cartLineItemPut
  property_count: 4
  slug: bigcommerce-cartlineitemput
- name: Cart Request Data
  property_count: 3
  slug: bigcommerce-cartrequestdata
- name: CartSettings
  property_count: 1
  slug: bigcommerce-cartsettings
- name: Cart Update Put Request Data
  property_count: 1
  slug: bigcommerce-cartupdateputrequestdata
- name: Cart Update Request
  property_count: 2
  slug: bigcommerce-cartupdaterequest
- name: CatalogSettings
  property_count: 2
  slug: bigcommerce-catalog-settings
- name: CatalogSettings
  property_count: 2
  slug: bigcommerce-catalogsettings
- name: categoriesTree_Resp
  property_count: 2
  slug: bigcommerce-categoriestree-resp
- name: categoriesTreeNode_Full
  property_count: 5
  slug: bigcommerce-categoriestreenode-full
- name: category_Full
  property_count: 15
  slug: bigcommerce-category-full
- name: Category ID
  property_count: 0
  slug: bigcommerce-category-id
- name: CategoryList
  property_count: 2
  slug: bigcommerce-category-list
- name: CategoryNodeTree
  property_count: 2
  slug: bigcommerce-category-node-tree
- name: Category
  property_count: 1
  slug: bigcommerce-category
- name: CategoryTreeListRequest
  property_count: 0
  slug: bigcommerce-category-tree-list-request
- name: CategoryTreeList
  property_count: 2
  slug: bigcommerce-category-tree-list
- name: CategoryTree
  property_count: 2
  slug: bigcommerce-category-tree
- name: Category UUID
  property_count: 0
  slug: bigcommerce-category-uuid
- name: categoryAccessLevel
  property_count: 2
  slug: bigcommerce-categoryaccesslevel
- name: Category
  property_count: 11
  slug: bigcommerce-categorybase
- name: CategoryList
  property_count: 2
  slug: bigcommerce-categorylist
- name: CategoryListingModeEnumValues
  property_count: 0
  slug: bigcommerce-categorylistingmodeenumvalues
- name: CategoryNode
  property_count: 7
  slug: bigcommerce-categorynode
- name: CategoryNodeTree
  property_count: 2
  slug: bigcommerce-categorynodetree
- name: CategoryTree
  property_count: 2
  slug: bigcommerce-categorytree
- name: CategoryTreeList
  property_count: 2
  slug: bigcommerce-categorytreelist
- name: CategoryTreeListRequest
  property_count: 0
  slug: bigcommerce-categorytreelistrequest
- name: CertificateResponse
  property_count: 2
  slug: bigcommerce-certificate-response
- name: CertificateResponse
  property_count: 2
  slug: bigcommerce-certificateresponse
- name: CertificateWrite
  property_count: 3
  slug: bigcommerce-certificatewrite
- name: ChannelAbandonedCartSettingsRequest
  property_count: 8
  slug: bigcommerce-channel-abandoned-cart-settings-request
- name: ChannelAbandonedCartSettingsResponse
  property_count: 2
  slug: bigcommerce-channel-abandoned-cart-settings-response
- name: ChannelCartSettingsRequest
  property_count: 1
  slug: bigcommerce-channel-cart-settings-request
- name: ChannelCartSettingsResponse
  property_count: 2
  slug: bigcommerce-channel-cart-settings-response
- name: channel_menus_Post
  property_count: 2
  slug: bigcommerce-channel-menus-post
- name: ChannelOrderSettings
  property_count: 1
  slug: bigcommerce-channel-order-settings
- name: ChannelAbandonedCartSettings
  property_count: 8
  slug: bigcommerce-channelabandonedcartsettings
- name: ChannelAbandonedCartSettingsRequest
  property_count: 0
  slug: bigcommerce-channelabandonedcartsettingsrequest
- name: ChannelAbandonedCartSettingsResponse
  property_count: 2
  slug: bigcommerce-channelabandonedcartsettingsresponse
- name: ChannelCartSettings
  property_count: 1
  slug: bigcommerce-channelcartsettings
- name: ChannelCartSettingsRequest
  property_count: 0
  slug: bigcommerce-channelcartsettingsrequest
- name: ChannelCartSettingsResponse
  property_count: 2
  slug: bigcommerce-channelcartsettingsresponse
- name: ChannelConfigMeta
  property_count: 1
  slug: bigcommerce-channelconfigmeta
- name: ChannelDateCreated
  property_count: 0
  slug: bigcommerce-channeldatecreated
- name: ChannelDateModified
  property_count: 0
  slug: bigcommerce-channeldatemodified
- name: ChannelId
  property_count: 0
  slug: bigcommerce-channelid
- name: ChannelIdForListing
  property_count: 0
  slug: bigcommerce-channelidforlisting
- name: ChannelListingDateCreated
  property_count: 0
  slug: bigcommerce-channellistingdatecreated
- name: ChannelListingDateModified
  property_count: 0
  slug: bigcommerce-channellistingdatemodified
- name: ChannelListingVariantDateCreated
  property_count: 0
  slug: bigcommerce-channellistingvariantdatecreated
- name: ChannelListingVariantDateModified
  property_count: 0
  slug: bigcommerce-channellistingvariantdatemodified
- name: ChannelName
  property_count: 0
  slug: bigcommerce-channelname
- name: ChannelOrderSettings
  property_count: 1
  slug: bigcommerce-channelordersettings
- name: ChannelPlatform
  property_count: 0
  slug: bigcommerce-channelplatform
- name: ChannelProductDescription
  property_count: 0
  slug: bigcommerce-channelproductdescription
- name: ChannelProductMultipleVariants
  property_count: 0
  slug: bigcommerce-channelproductmultiplevariants
- name: ChannelProductName
  property_count: 0
  slug: bigcommerce-channelproductname
- name: ChannelProductVariantDescription
  property_count: 0
  slug: bigcommerce-channelproductvariantdescription
- name: ChannelProductVariantFull
  property_count: 9
  slug: bigcommerce-channelproductvariantfull
- name: ChannelProductVariantName
  property_count: 0
  slug: bigcommerce-channelproductvariantname
- name: ChannelProductVariantPartial
  property_count: 6
  slug: bigcommerce-channelproductvariantpartial
- name: ''
  property_count: 0
  slug: bigcommerce-channelstatus
- name: ChannelType
  property_count: 0
  slug: bigcommerce-channeltype
- name: ChannelWithCurrencies
  property_count: 13
  slug: bigcommerce-channelwithcurrencies
- name: ChannelWithoutCurrencies
  property_count: 12
  slug: bigcommerce-channelwithoutcurrencies
- name: Check Connection Options Request Payload
  property_count: 1
  slug: bigcommerce-check-connection-options-request-payload
- name: Check Connection Options Response Payload
  property_count: 2
  slug: bigcommerce-check-connection-options-response-payload
- name: Check Connection Options Request Payload
  property_count: 1
  slug: bigcommerce-checkconnectionoptionsrequestpayload
- name: Check Connection Options Response Payload
  property_count: 2
  slug: bigcommerce-checkconnectionoptionsresponsepayload
- name: checkout_Full
  property_count: 19
  slug: bigcommerce-checkout-full
- name: Checkout_Put
  property_count: 1
  slug: bigcommerce-checkout-put
- name: Checkout
  property_count: 19
  slug: bigcommerce-checkout
- name: checkoutCart
  property_count: 13
  slug: bigcommerce-checkoutcart
- name: Checkout Coupon
  property_count: 5
  slug: bigcommerce-checkoutcoupon
- name: checkoutGiftCertificates
  property_count: 0
  slug: bigcommerce-checkoutgiftcertificates
- name: checkouts_Resp
  property_count: 1
  slug: bigcommerce-checkouts-resp
- name: Checkouts settings request
  property_count: 4
  slug: bigcommerce-checkouts-settings-request
- name: Checkouts Settings
  property_count: 4
  slug: bigcommerce-checkouts-settings
- name: Checkouts Settings
  property_count: 4
  slug: bigcommerce-checkoutssettings
- name: Checkouts settings request
  property_count: 4
  slug: bigcommerce-checkoutssettingsrequest
- name: checkoutTax
  property_count: 2
  slug: bigcommerce-checkouttax
- name: Collection Meta
  property_count: 1
  slug: bigcommerce-collection-meta
- name: Collection Meta
  property_count: 1
  slug: bigcommerce-collectionmeta
- name: complexRule_Base
  property_count: 12
  slug: bigcommerce-complex-rule-base
- name: complexRule_Base
  property_count: 12
  slug: bigcommerce-complexrule-base
- name: complexRuleConditionBase
  property_count: 6
  slug: bigcommerce-complexruleconditionbase
- name: config_Full
  property_count: 24
  slug: bigcommerce-config-full
- name: ConfiguredFiltersOverride
  property_count: 2
  slug: bigcommerce-configured-filters-override
- name: ConfiguredFilters
  property_count: 0
  slug: bigcommerce-configured-filters
- name: ConfiguredFilter
  property_count: 0
  slug: bigcommerce-configuredfilter
- name: ConfiguredFilters
  property_count: 0
  slug: bigcommerce-configuredfilters
- name: ConfiguredFiltersOverride
  property_count: 2
  slug: bigcommerce-configuredfiltersoverride
- name: Connection Options Instance
  property_count: 0
  slug: bigcommerce-connectionoptionsinstance
- name: consent_Full
  property_count: 3
  slug: bigcommerce-consent-full
- name: ConsentPreferences
  property_count: 2
  slug: bigcommerce-consent-preferences
- name: consentAllow
  property_count: 0
  slug: bigcommerce-consentallow
- name: ConsentPreferences
  property_count: 2
  slug: bigcommerce-consentpreferences
- name: consignment_Full
  property_count: 11
  slug: bigcommerce-consignment-full
- name: consignmentAvailableShippingOptions
  property_count: 2
  slug: bigcommerce-consignmentavailableshippingoptions
- name: ConsignmentFormField
  property_count: 2
  slug: bigcommerce-consignmentformfield
- name: ConsignmentLineItem
  property_count: 1
  slug: bigcommerce-consignmentlineitem
- name: Consignments
  property_count: 1
  slug: bigcommerce-consignments
- name: consignmentShippingOption_Base
  property_count: 6
  slug: bigcommerce-consignmentshippingoption-base
- name: Contact Entity
  property_count: 2
  slug: bigcommerce-contactentity
- name: ContactFields
  property_count: 5
  slug: bigcommerce-contactfields
- name: ContentSortEnumValues
  property_count: 0
  slug: bigcommerce-contentsortenumvalues
- name: count_Full
  property_count: 1
  slug: bigcommerce-count-full
- name: count_Response
  property_count: 1
  slug: bigcommerce-count-response
- name: countriesState_Full
  property_count: 4
  slug: bigcommerce-countriesstate-full
- name: countriesStates_Full
  property_count: 2
  slug: bigcommerce-countriesstates-full
- name: country_Base
  property_count: 3
  slug: bigcommerce-country-base
- name: country_Full
  property_count: 2
  slug: bigcommerce-country-full
- name: coupon_Base
  property_count: 12
  slug: bigcommerce-coupon-base
- name: Coupon Code Request
  property_count: 1
  slug: bigcommerce-coupon-code-request
- name: coupon_Full
  property_count: 3
  slug: bigcommerce-coupon-full
- name: Coupon Code Field
  property_count: 0
  slug: bigcommerce-couponcode
- name: Coupon Code Request
  property_count: 1
  slug: bigcommerce-couponcoderequest
- name: Coupon Resource
  property_count: 2
  slug: bigcommerce-couponsresource
- name: CreateBatchPriceListAssignmentsRequest
  property_count: 0
  slug: bigcommerce-create-batch-price-list-assignments-request
- name: Create Categories
  property_count: 0
  slug: bigcommerce-create-categories
- name: CreateChannelReq
  property_count: 8
  slug: bigcommerce-create-channel-req
- name: Create Consignment Request
  property_count: 0
  slug: bigcommerce-create-consignment-request
- name: CreateMultipleListingsReq
  property_count: 0
  slug: bigcommerce-create-multiple-listings-req
- name: CreateBatchPriceListAssignmentsRequest
  property_count: 0
  slug: bigcommerce-createbatchpricelistassignmentsrequest
- name: Create Categories
  property_count: 0
  slug: bigcommerce-createcategories
- name: CreateChannelReq
  property_count: 8
  slug: bigcommerce-createchannelreq
- name: Create Consignment Request
  property_count: 0
  slug: bigcommerce-createconsignmentrequest
- name: CreateMultipleListingsReq
  property_count: 0
  slug: bigcommerce-createmultiplelistingsreq
- name: CreateReturn
  property_count: 0
  slug: bigcommerce-createreturn
- name: CreateReturnRequest
  property_count: 2
  slug: bigcommerce-createreturnrequest
- name: CreateReturnRequestItem
  property_count: 4
  slug: bigcommerce-createreturnrequestitem
- name: Credit Card
  property_count: 5
  slug: bigcommerce-creditcard
- name: currency_Base
  property_count: 13
  slug: bigcommerce-currency-base
- name: currency_Full
  property_count: 2
  slug: bigcommerce-currency-full
- name: currency_Post
  property_count: 0
  slug: bigcommerce-currency-post
- name: currency_Put
  property_count: 0
  slug: bigcommerce-currency-put
- name: CurrencyRequiredWithoutChannelId
  property_count: 2
  slug: bigcommerce-currency-required-without-channel-id
- name: Currency
  property_count: 1
  slug: bigcommerce-currency
- name: CurrencyNotRequiredWithChannelId
  property_count: 3
  slug: bigcommerce-currencynotrequiredwithchannelid
- name: CurrencyRequiredWithChannelId
  property_count: 3
  slug: bigcommerce-currencyrequiredwithchannelid
- name: CurrencyRequiredWithoutChannelId
  property_count: 2
  slug: bigcommerce-currencyrequiredwithoutchannelid
- name: Custom Field Post
  property_count: 2
  slug: bigcommerce-custom-field-post
- name: Custom Field Put
  property_count: 2
  slug: bigcommerce-custom-field-put
- name: Custom
  property_count: 1
  slug: bigcommerce-custom
- name: CustomTemplateAssociation
  property_count: 8
  slug: bigcommerce-custom-template-association
- name: CustomTemplateAssociation
  property_count: 4
  slug: bigcommerce-custom-template-association-upsert
- name: CustomAppSections
  property_count: 0
  slug: bigcommerce-customappsections
- name: customer_Base
  property_count: 0
  slug: bigcommerce-customer-base
- name: CustomerChannelSettingsObject
  property_count: 3
  slug: bigcommerce-customer-channel-settings-object
- name: customer_Full
  property_count: 18
  slug: bigcommerce-customer-full
- name: customer_Post
  property_count: 16
  slug: bigcommerce-customer-post
- name: customer_Put
  property_count: 16
  slug: bigcommerce-customer-put
- name: CustomerSettingsObject
  property_count: 2
  slug: bigcommerce-customer-settings-object
- name: customerAddresses_Base
  property_count: 11
  slug: bigcommerce-customeraddresses-base
- name: customerAddresses_CustomerPost
  property_count: 12
  slug: bigcommerce-customeraddresses-customerpost
- name: customerAttributes_Base
  property_count: 2
  slug: bigcommerce-customerattributes-base
- name: customerAuthentication_PostPut
  property_count: 2
  slug: bigcommerce-customerauthentication-postput
- name: customerChannelIds
  property_count: 0
  slug: bigcommerce-customerchannelids
- name: CustomerChannelSettingsObject
  property_count: 3
  slug: bigcommerce-customerchannelsettingsobject
- name: CustomerCreateData
  property_count: 6
  slug: bigcommerce-customercreatedata
- name: Customer Details
  property_count: 2
  slug: bigcommerce-customerdetails
- name: Customer Group
  property_count: 2
  slug: bigcommerce-customergroup
- name: Customer Login SSO
  property_count: 8
  slug: bigcommerce-customerloginsso
- name: CustomerSettingsObject
  property_count: 2
  slug: bigcommerce-customersettingsobject
- name: CustomerStoredCreditAmounts
  property_count: 0
  slug: bigcommerce-customerstoredcreditamounts
- name: Custom Field
  property_count: 2
  slug: bigcommerce-customfield
- name: Product Custom Field Data
  property_count: 3
  slug: bigcommerce-customfielddata
- name: Custom Field Post
  property_count: 2
  slug: bigcommerce-customfieldpost
- name: Custom Field Put
  property_count: 2
  slug: bigcommerce-customfieldput
- name: customFields
  property_count: 2
  slug: bigcommerce-customfields
- name: customsInformationRequest
  property_count: 5
  slug: bigcommerce-customs-information-request
- name: customsInformation
  property_count: 7
  slug: bigcommerce-customs-information
- name: customsInformationRequest
  property_count: 5
  slug: bigcommerce-customsinformation-request
- name: customsInformation
  property_count: 7
  slug: bigcommerce-customsinformation
- name: CustomTemplateAssociation
  property_count: 8
  slug: bigcommerce-customtemplateassociation
- name: CustomTemplateAssociation
  property_count: 4
  slug: bigcommerce-customtemplateassociationupsert
- name: customUrl_Full
  property_count: 2
  slug: bigcommerce-customurl-full
- name: CVV Result
  property_count: 2
  slug: bigcommerce-cvvresult
- name: Data
  property_count: 1
  slug: bigcommerce-data
- name: dateFormat
  property_count: 3
  slug: bigcommerce-dateformat
- name: Date Range
  property_count: 2
  slug: bigcommerce-daterange
- name: Date Value
  property_count: 2
  slug: bigcommerce-datevalue
- name: DeclareCustomerConsentRequest
  property_count: 2
  slug: bigcommerce-declare-customer-consent-request
- name: DeclareCustomerConsentRequest
  property_count: 2
  slug: bigcommerce-declarecustomerconsentrequest
- name: default_product_sort
  property_count: 1
  slug: bigcommerce-default-product-sort
- name: DefaultCurrency
  property_count: 0
  slug: bigcommerce-defaultcurrency
- name: Deny
  property_count: 0
  slug: bigcommerce-deny
- name: description
  property_count: 1
  slug: bigcommerce-description
- name: DetailedErrors
  property_count: 0
  slug: bigcommerce-detailederrors
- name: Dimension Value
  property_count: 2
  slug: bigcommerce-dimensionvalue
- name: EmailTemplate
  property_count: 4
  slug: bigcommerce-email-template
- name: EmailTemplatesCollection
  property_count: 0
  slug: bigcommerce-email-templates-collection
- name: EmailTemplate
  property_count: 4
  slug: bigcommerce-emailtemplate
- name: EmailTemplatesCollection
  property_count: 0
  slug: bigcommerce-emailtemplatescollection
- name: EmailTemplateUpdate
  property_count: 3
  slug: bigcommerce-emailtemplateupdate
- name: Empty meta response.
  property_count: 0
  slug: bigcommerce-empty-meta
- name: EmptyResponse
  property_count: 2
  slug: bigcommerce-empty-response
- name: Empty meta response.
  property_count: 0
  slug: bigcommerce-emptymeta
- name: EmptyResponse
  property_count: 2
  slug: bigcommerce-emptyresponse
- name: EnabledTransactionalEmails
  property_count: 11
  slug: bigcommerce-enabled-transactional-emails
- name: EnabledBrandFilter
  property_count: 8
  slug: bigcommerce-enabledbrandfilter
- name: EnabledCategoryFilter
  property_count: 7
  slug: bigcommerce-enabledcategoryfilter
- name: EnabledCurrencies
  property_count: 0
  slug: bigcommerce-enabledcurrencies
- name: EnabledFilter
  property_count: 0
  slug: bigcommerce-enabledfilter
- name: EnabledFilters
  property_count: 0
  slug: bigcommerce-enabledfilters
- name: EnabledFiltersOverride
  property_count: 2
  slug: bigcommerce-enabledfiltersoverride
- name: EnabledMiscFilter
  property_count: 10
  slug: bigcommerce-enabledmiscfilter
- name: EnabledPriceFilter
  property_count: 5
  slug: bigcommerce-enabledpricefilter
- name: EnabledProductFilter
  property_count: 8
  slug: bigcommerce-enabledproductfilter
- name: EnabledRatingFilter
  property_count: 5
  slug: bigcommerce-enabledratingfilter
- name: ''
  property_count: 11
  slug: bigcommerce-enabledtransactionalemails
- name: error_Base
  property_count: 4
  slug: bigcommerce-error-base
- name: error_Full
  property_count: 3
  slug: bigcommerce-error-full
- name: errorMultiStatus
  property_count: 4
  slug: bigcommerce-error-multi-status
- name: Error
  property_count: 4
  slug: bigcommerce-error
- name: ErrorAdditional
  property_count: 1
  slug: bigcommerce-erroradditional
- name: ErrorBasic
  property_count: 3
  slug: bigcommerce-errorbasic
- name: ErrorDetail
  property_count: 0
  slug: bigcommerce-errordetail
- name: errorDetailed_Full
  property_count: 1
  slug: bigcommerce-errordetailed-full
- name: errorMultiStatus
  property_count: 4
  slug: bigcommerce-errormultistatus
- name: ErrorRequest
  property_count: 1
  slug: bigcommerce-errorrequest
- name: errorResponse_409
  property_count: 5
  slug: bigcommerce-errorresponse-409
- name: errorResponse_422
  property_count: 5
  slug: bigcommerce-errorresponse-422
- name: ErrorResponse
  property_count: 5
  slug: bigcommerce-errorresponse
- name: ErrorResponse400
  property_count: 1
  slug: bigcommerce-errorresponse400
- name: ErrorResponse404
  property_count: 1
  slug: bigcommerce-errorresponse404
- name: ErrorResponse409
  property_count: 1
  slug: bigcommerce-errorresponse409
- name: ErrorResponse422
  property_count: 1
  slug: bigcommerce-errorresponse422
- name: _errors
  property_count: 0
  slug: bigcommerce-errors
- name: ExternalId
  property_count: 0
  slug: bigcommerce-externalid
- name: Failed
  property_count: 0
  slug: bigcommerce-failed
- name: FailedQuoteError
  property_count: 3
  slug: bigcommerce-failedquoteerror
- name: FormFieldGroups
  property_count: 3
  slug: bigcommerce-form-field-groups
- name: formFieldValue_Full
  property_count: 0
  slug: bigcommerce-form-field-value-full
- name: formField
  property_count: 2
  slug: bigcommerce-formfield
- name: FormFieldGroups
  property_count: 3
  slug: bigcommerce-formfieldgroups
- name: FormFields
  property_count: 0
  slug: bigcommerce-formfields
- name: Customer Address Form Field Value
  property_count: 3
  slug: bigcommerce-formfieldvalue-address
- name: Customer Form Field Value
  property_count: 3
  slug: bigcommerce-formfieldvalue-customer
- name: formFieldValue_Full
  property_count: 0
  slug: bigcommerce-formfieldvalue-full
- name: Generic Form Field Value
  property_count: 2
  slug: bigcommerce-formfieldvalue
- name: forward
  property_count: 2
  slug: bigcommerce-forward
- name: Error Response
  property_count: 4
  slug: bigcommerce-generalerror
- name: Error Response
  property_count: 4
  slug: bigcommerce-generalerrorwitherrors
- name: GetCertificatesResponse
  property_count: 2
  slug: bigcommerce-get-certificates-response
- name: Get Categories
  property_count: 6
  slug: bigcommerce-getcategories
- name: GetCertificatesResponse
  property_count: 2
  slug: bigcommerce-getcertificatesresponse
- name: GetReturnableItems
  property_count: 0
  slug: bigcommerce-getreturnableitems
- name: GetReturnsSettings
  property_count: 2
  slug: bigcommerce-getreturnssettings
- name: giftCertificate_Full
  property_count: 16
  slug: bigcommerce-gift-certificate-full
- name: giftCertificate_Post
  property_count: 14
  slug: bigcommerce-gift-certificate-post
- name: giftCertificate_Put
  property_count: 14
  slug: bigcommerce-gift-certificate-put
- name: Gift Certificate Request
  property_count: 1
  slug: bigcommerce-gift-certificate-request
- name: GiftCertificate
  property_count: 2
  slug: bigcommerce-gift-certificate
- name: giftCertificate_Base
  property_count: 5
  slug: bigcommerce-giftcertificate-base
- name: giftCertificate_Full
  property_count: 11
  slug: bigcommerce-giftcertificate-full
- name: giftCertificate_Post
  property_count: 9
  slug: bigcommerce-giftcertificate-post
- name: giftCertificate_Put
  property_count: 9
  slug: bigcommerce-giftcertificate-put
- name: Gift Certificate
  property_count: 5
  slug: bigcommerce-giftcertificate
- name: Gift Certificate Request
  property_count: 1
  slug: bigcommerce-giftcertificaterequest
- name: Gift Wrapping
  property_count: 3
  slug: bigcommerce-giftwrapping
- name: GlobalAbandonedCartSettingsRequest
  property_count: 8
  slug: bigcommerce-global-abandoned-cart-settings-request
- name: GlobalAbandonedCartSettingsResponse
  property_count: 2
  slug: bigcommerce-global-abandoned-cart-settings-response
- name: GlobalCartSettingsRequest
  property_count: 1
  slug: bigcommerce-global-cart-settings-request
- name: GlobalCartSettingsResponse
  property_count: 2
  slug: bigcommerce-global-cart-settings-response
- name: GlobalOrderSettings
  property_count: 1
  slug: bigcommerce-global-order-settings
- name: GlobalAbandonedCartSettingsRequest
  property_count: 0
  slug: bigcommerce-globalabandonedcartsettingsrequest
- name: GlobalAbandonedCartSettingsResponse
  property_count: 2
  slug: bigcommerce-globalabandonedcartsettingsresponse
- name: GlobalCartSettingsRequest
  property_count: 0
  slug: bigcommerce-globalcartsettingsrequest
- name: GlobalCartSettingsResponse
  property_count: 2
  slug: bigcommerce-globalcartsettingsresponse
- name: GlobalOrderSettings
  property_count: 1
  slug: bigcommerce-globalordersettings
- name: handling_type
  property_count: 0
  slug: bigcommerce-handling-type
- name: harmonizedSystemCodes
  property_count: 0
  slug: bigcommerce-harmonizedsystemcodes
- name: HistoryEvent
  property_count: 6
  slug: bigcommerce-history-event
- name: HistoryEvent
  property_count: 6
  slug: bigcommerce-historyevent
- name: HSTSMaxAgeEnumValues
  property_count: 0
  slug: bigcommerce-hstsmaxageenumvalues
- name: IconUrl
  property_count: 0
  slug: bigcommerce-iconurl
- name: id
  property_count: 1
  slug: bigcommerce-id
- name: image_url
  property_count: 1
  slug: bigcommerce-image-url
- name: ImportErrors
  property_count: 0
  slug: bigcommerce-importerrors
- name: ImportExportJobStatus
  property_count: 0
  slug: bigcommerce-importexportjobstatus
- name: ImportExportJobType
  property_count: 0
  slug: bigcommerce-importexportjobtype
- name: IndexMeta
  property_count: 1
  slug: bigcommerce-index-meta
- name: IndexMeta
  property_count: 1
  slug: bigcommerce-indexmeta
- name: InstallCertificateData
  property_count: 2
  slug: bigcommerce-install-certificate-data
- name: InstallCertificateData
  property_count: 2
  slug: bigcommerce-installcertificatedata
- name: CertificateInfo
  property_count: 8
  slug: bigcommerce-installedcertificatedetail
- name: InventoryNotificationsSettings
  property_count: 2
  slug: bigcommerce-inventory-notifications-settings
- name: InventorySettings
  property_count: 10
  slug: bigcommerce-inventory-settings
- name: InventoryNotificationsSettings
  property_count: 2
  slug: bigcommerce-inventorynotificationssettings
- name: InventorySettings
  property_count: 10
  slug: bigcommerce-inventorysettings
- name: is_visible
  property_count: 1
  slug: bigcommerce-is-visible
- name: IsListableFromUI
  property_count: 0
  slug: bigcommerce-islistablefromui
- name: IsVisible
  property_count: 0
  slug: bigcommerce-isvisible
- name: Item
  property_count: 3
  slug: bigcommerce-item
- name: item_type
  property_count: 0
  slug: bigcommerce-item-type
- name: Item Custom
  property_count: 5
  slug: bigcommerce-itemcustom
- name: Item Custom
  property_count: 5
  slug: bigcommerce-itemcustomget
- name: ''
  property_count: 22
  slug: bigcommerce-itemdigital
- name: ''
  property_count: 22
  slug: bigcommerce-itemdigitalget
- name: Item Gift Certificate
  property_count: 8
  slug: bigcommerce-itemgiftcertificate
- name: Item Gift Certificate
  property_count: 8
  slug: bigcommerce-itemgiftcertificateget
- name: ItemPhysical
  property_count: 19
  slug: bigcommerce-itemphysical
- name: ''
  property_count: 22
  slug: bigcommerce-itemphysicalget
- name: ItemPricing
  property_count: 11
  slug: bigcommerce-itempricing
- name: ItemReferenceId
  property_count: 2
  slug: bigcommerce-itemreferenceid
- name: ItemsRefund
  property_count: 0
  slug: bigcommerce-itemsrefund
- name: Job Id
  property_count: 1
  slug: bigcommerce-job-id
- name: Job Response
  property_count: 2
  slug: bigcommerce-job-response
- name: Job
  property_count: 7
  slug: bigcommerce-job
- name: Job Id
  property_count: 1
  slug: bigcommerce-jobid
- name: Job Response
  property_count: 2
  slug: bigcommerce-jobresponse
- name: Key Value Pair
  property_count: 2
  slug: bigcommerce-keyvaluepair
- name: Key Value Pair Schema
  property_count: 8
  slug: bigcommerce-keyvaluepairschema
- name: layout_file
  property_count: 1
  slug: bigcommerce-layout-file
- name: requestLineItems
  property_count: 0
  slug: bigcommerce-line-items-request
- name: Line Item Gift Certificate Request Data
  property_count: 7
  slug: bigcommerce-lineitemgiftcertificaterequestdata
- name: Line Item Request Data
  property_count: 5
  slug: bigcommerce-lineitemrequestdata
- name: line_items
  property_count: 4
  slug: bigcommerce-lineitems
- name: LineItemsGet
  property_count: 4
  slug: bigcommerce-lineitemsget
- name: requestLineItems
  property_count: 0
  slug: bigcommerce-lineitemsrequest
- name: links_Full
  property_count: 3
  slug: bigcommerce-links-full
- name: Links
  property_count: 3
  slug: bigcommerce-links
- name: Listing
  property_count: 10
  slug: bigcommerce-listing
- name: ListingId
  property_count: 0
  slug: bigcommerce-listingid
- name: ListingState
  property_count: 0
  slug: bigcommerce-listingstate
- name: Locale
  property_count: 3
  slug: bigcommerce-locale
- name: LocaleCollection
  property_count: 0
  slug: bigcommerce-localecollection
- name: LocaleObject
  property_count: 2
  slug: bigcommerce-localeobject
- name: LogoSettings
  property_count: 4
  slug: bigcommerce-logo-settings
- name: LogoSettingsUpdate
  property_count: 2
  slug: bigcommerce-logo-settings-update
- name: LogoSettings
  property_count: 4
  slug: bigcommerce-logosettings
- name: LogoSettingsUpdate
  property_count: 2
  slug: bigcommerce-logosettingsupdate
- name: MeasurementUnitsSettings
  property_count: 6
  slug: bigcommerce-measurement-units-settings
- name: MeasurementUnitsSettings
  property_count: 6
  slug: bigcommerce-measurementunitssettings
- name: Merchant Calculated Override
  property_count: 2
  slug: bigcommerce-merchantoverride
- name: Message
  property_count: 2
  slug: bigcommerce-message
- name: metaCollection_Full
  property_count: 1
  slug: bigcommerce-meta-collection-full
- name: Response meta
  property_count: 0
  slug: bigcommerce-meta-collection-open
- name: metaCollection
  property_count: 1
  slug: bigcommerce-meta-collection
- name: meta_description
  property_count: 1
  slug: bigcommerce-meta-description
- name: Response meta
  property_count: 0
  slug: bigcommerce-meta-empty-full
- name: MetaFieldCollectionDeleteResponseSuccess
  property_count: 3
  slug: bigcommerce-meta-field-collection-delete-response-success
- name: MetaFieldCollectionPostPutResponses
  property_count: 3
  slug: bigcommerce-meta-field-collection-post-put-responses
- name: MetaFieldCollectionResponse_POST_PUT_6
  property_count: 3
  slug: bigcommerce-meta-field-collection-response-post-put-6
- name: MetaFieldCollectionResponse
  property_count: 1
  slug: bigcommerce-meta-field-collection-response
- name: meta_keywords
  property_count: 1
  slug: bigcommerce-meta-keywords
- name: Response meta
  property_count: 0
  slug: bigcommerce-meta-open
- name: MetaPaginationObject
  property_count: 1
  slug: bigcommerce-meta-pagination-object
- name: Meta
  property_count: 1
  slug: bigcommerce-meta
- name: metaCollection_Full
  property_count: 1
  slug: bigcommerce-metacollection-full
- name: Response meta
  property_count: 0
  slug: bigcommerce-metacollection-open
- name: _metaCollection
  property_count: 1
  slug: bigcommerce-metacollection
- name: metaCollectionFull
  property_count: 1
  slug: bigcommerce-metacollectionfull
- name: MetaData
  property_count: 3
  slug: bigcommerce-metadata
- name: Response meta
  property_count: 0
  slug: bigcommerce-metaempty-full
- name: _metaEmpty
  property_count: 0
  slug: bigcommerce-metaempty
- name: Response meta
  property_count: 0
  slug: bigcommerce-metaemptyfull
- name: MetaError
  property_count: 0
  slug: bigcommerce-metaerror
- name: metafield_Base
  property_count: 5
  slug: bigcommerce-metafield-base-2
- name: metafield_Base
  property_count: 5
  slug: bigcommerce-metafield-base-3
- name: metafield_Base
  property_count: 5
  slug: bigcommerce-metafield-base-4
- name: MetafieldBase_Post_2
  property_count: 5
  slug: bigcommerce-metafield-base-post-2
- name: MetafieldBase_Post
  property_count: 5
  slug: bigcommerce-metafield-base-post
- name: MetafieldBase_Put
  property_count: 5
  slug: bigcommerce-metafield-base-put
- name: metafield_Base
  property_count: 5
  slug: bigcommerce-metafield-base
- name: metafield_Full
  property_count: 5
  slug: bigcommerce-metafield-full
- name: metafield_Post
  property_count: 5
  slug: bigcommerce-metafield-post
- name: metafield_Put
  property_count: 5
  slug: bigcommerce-metafield-put
- name: Metafield
  property_count: 4
  slug: bigcommerce-metafield
- name: MetafieldBase_Post
  property_count: 5
  slug: bigcommerce-metafieldbase-post
- name: MetafieldBase_Put
  property_count: 5
  slug: bigcommerce-metafieldbase-put
- name: MetafieldBase
  property_count: 7
  slug: bigcommerce-metafieldbase
- name: MetaFieldCollectionDeleteResponseSuccess
  property_count: 3
  slug: bigcommerce-metafieldcollectiondeleteresponsesuccess
- name: MetaFieldCollectionPostPutResponses
  property_count: 3
  slug: bigcommerce-metafieldcollectionpostputresponses
- name: MetaFieldCollectionResponse_Batch_POST_PUT
  property_count: 3
  slug: bigcommerce-metafieldcollectionresponse-batch-post-put
- name: MetaFieldCollectionResponse_Batch
  property_count: 2
  slug: bigcommerce-metafieldcollectionresponse-batch
- name: MetaFieldCollectionResponse_POST_PUT
  property_count: 3
  slug: bigcommerce-metafieldcollectionresponse-post-put
- name: MetaFieldCollectionResponse
  property_count: 2
  slug: bigcommerce-metafieldcollectionresponse
- name: MetaFieldCollectionResponsePartialSuccess_DELETE
  property_count: 3
  slug: bigcommerce-metafieldcollectionresponsepartialsuccess-delete
- name: MetaFieldCollectionResponsePartialSuccess_POST_PUT
  property_count: 3
  slug: bigcommerce-metafieldcollectionresponsepartialsuccess-post-put
- name: MetafieldPost_Batch
  property_count: 1
  slug: bigcommerce-metafieldpost-batch
- name: MetafieldPost
  property_count: 1
  slug: bigcommerce-metafieldpost
- name: MetafieldPut_Batch
  property_count: 2
  slug: bigcommerce-metafieldput-batch
- name: MetafieldPut
  property_count: 1
  slug: bigcommerce-metafieldput
- name: MetafieldResponse
  property_count: 1
  slug: bigcommerce-metafieldresponse
- name: Response meta
  property_count: 0
  slug: bigcommerce-metaopen
- name: MetaPagination
  property_count: 1
  slug: bigcommerce-metapagination
- name: MetaPaginationObject
  property_count: 1
  slug: bigcommerce-metapaginationobject
- name: MetaRefund
  property_count: 3
  slug: bigcommerce-metarefund
- name: MetaWithFullPagination
  property_count: 1
  slug: bigcommerce-metawithfullpagination
- name: MetaWithPartialPagination
  property_count: 1
  slug: bigcommerce-metawithpartialpagination
- name: Error Response
  property_count: 4
  slug: bigcommerce-methodnotallowederror
- name: Money Value
  property_count: 2
  slug: bigcommerce-moneyvalue
- name: MultiStatus
  property_count: 3
  slug: bigcommerce-multi-status
- name: MultiStatus
  property_count: 3
  slug: bigcommerce-multistatus
- name: name
  property_count: 1
  slug: bigcommerce-name
- name: new-model
  property_count: 0
  slug: bigcommerce-new-model
- name: Update Consignment Request
  property_count: 5
  slug: bigcommerce-newupdateconsignment
- name: No Content
  property_count: 4
  slug: bigcommerce-no-content
- name: No Content
  property_count: 4
  slug: bigcommerce-nocontent
- name: Not Found
  property_count: 4
  slug: bigcommerce-notfound
- name: NotifyAtMinutes
  property_count: 0
  slug: bigcommerce-notifyatminutes
- name: Offline
  property_count: 1
  slug: bigcommerce-offline
- name: Response meta
  property_count: 0
  slug: bigcommerce-open-meta
- name: Response meta
  property_count: 0
  slug: bigcommerce-openmeta
- name: order_Nate
  property_count: 23
  slug: bigcommerce-order-nate
- name: Order
  property_count: 1
  slug: bigcommerce-order
- name: Order Item Digital
  property_count: 23
  slug: bigcommerce-orderitemdigital
- name: Order Item Gift Certificate
  property_count: 5
  slug: bigcommerce-orderitemgiftcertificate
- name: Order Line Item
  property_count: 3
  slug: bigcommerce-orderlineitem
- name: page_Base_Res
  property_count: 20
  slug: bigcommerce-page-base-res
- name: page_Base
  property_count: 20
  slug: bigcommerce-page-base
- name: page_Full
  property_count: 1
  slug: bigcommerce-page-full
- name: PagePutBulk
  property_count: 19
  slug: bigcommerce-page-put-bulk
- name: PagePut
  property_count: 18
  slug: bigcommerce-page-put
- name: PageResponseObject
  property_count: 2
  slug: bigcommerce-page-response
- name: ''
  property_count: 11
  slug: bigcommerce-page
- name: page_title
  property_count: 1
  slug: bigcommerce-page-title
- name: PageBase
  property_count: 7
  slug: bigcommerce-pagebase
- name: pageMeta
  property_count: 3
  slug: bigcommerce-pagemeta
- name: PagePut
  property_count: 18
  slug: bigcommerce-pageput
- name: PagePutBulk
  property_count: 19
  slug: bigcommerce-pageputbulk
- name: PageResponseObject
  property_count: 2
  slug: bigcommerce-pageresponse
- name: PagesCollectionResponse
  property_count: 2
  slug: bigcommerce-pages-collection-response
- name: ''
  property_count: 2
  slug: bigcommerce-pagescollectionresponse
- name: pagination_Full
  property_count: 6
  slug: bigcommerce-pagination-full
- name: pagination_Partial
  property_count: 4
  slug: bigcommerce-pagination-partial
- name: Pagination
  property_count: 6
  slug: bigcommerce-pagination
- name: parent_id
  property_count: 1
  slug: bigcommerce-parent-id
- name: PartialSuccessNoContentResponse
  property_count: 2
  slug: bigcommerce-partial-success-no-content-response
- name: PartialSuccessResponse
  property_count: 3
  slug: bigcommerce-partial-success-response
- name: PartialSuccessNoContentResponse
  property_count: 2
  slug: bigcommerce-partialsuccessnocontentresponse
- name: PartialSuccessResponse
  property_count: 3
  slug: bigcommerce-partialsuccessresponse
- name: PayPal Account Instrument
  property_count: 4
  slug: bigcommerce-pay-pal-account-instrument
- name: payment_Base
  property_count: 3
  slug: bigcommerce-payment-base
- name: paymentMethod_Full
  property_count: 6
  slug: bigcommerce-paymentmethod-full
- name: paymentMethodStoredInstrument
  property_count: 8
  slug: bigcommerce-paymentmethodstoredinstrument
- name: Payment Option
  property_count: 6
  slug: bigcommerce-paymentoption
- name: Payment Request
  property_count: 3
  slug: bigcommerce-paymentrequest
- name: PayPal Account Instrument
  property_count: 4
  slug: bigcommerce-paypalaccountinstrument
- name: PickupConsignment
  property_count: 7
  slug: bigcommerce-pickupconsignment
- name: PickupConsignmentLocation
  property_count: 11
  slug: bigcommerce-pickupconsignmentlocation
- name: Pickup Option
  property_count: 1
  slug: bigcommerce-pickupoption
- name: placement_Base
  property_count: 4
  slug: bigcommerce-placement-base
- name: placement_Full
  property_count: 6
  slug: bigcommerce-placement-full
- name: placement_Post
  property_count: 3
  slug: bigcommerce-placement-post
- name: placement_Put
  property_count: 3
  slug: bigcommerce-placement-put
- name: Refund Quotes Request - BATCH
  property_count: 0
  slug: bigcommerce-post-refund-quotes-request
- name: post_Site
  property_count: 2
  slug: bigcommerce-post-site
- name: Refund Quotes Request - BATCH
  property_count: 0
  slug: bigcommerce-postrefundquotesrequest
- name: Refunds Request - BATCH
  property_count: 0
  slug: bigcommerce-postrefundsrequest
- name: PreferredOutcome
  property_count: 3
  slug: bigcommerce-preferredoutcome
- name: PriceRecordBatchItem
  property_count: 5
  slug: bigcommerce-price-record-batch-item
- name: PriceListAssignmentsBatchErrorResponse
  property_count: 5
  slug: bigcommerce-pricelistassignmentsbatcherrorresponse
- name: PriceRange
  property_count: 2
  slug: bigcommerce-pricerange
- name: PriceRecordBase
  property_count: 5
  slug: bigcommerce-pricerecordbase
- name: PriceRecordBatchErrorResponse
  property_count: 2
  slug: bigcommerce-pricerecordbatcherrorresponse
- name: PriceRecordBatchItem
  property_count: 5
  slug: bigcommerce-pricerecordbatchitem
- name: PriceRecordIdentifiers
  property_count: 4
  slug: bigcommerce-pricerecordidentifiers
- name: PricingRequest
  property_count: 4
  slug: bigcommerce-pricingrequest
- name: PricingResponse
  property_count: 2
  slug: bigcommerce-pricingresponse
- name: Problem
  property_count: 3
  slug: bigcommerce-problem
- name: product_Base
  property_count: 67
  slug: bigcommerce-product-base
- name: ProductCategoryAssignment
  property_count: 2
  slug: bigcommerce-product-category-assignment
- name: ProductChannelAssignment
  property_count: 2
  slug: bigcommerce-product-channel-assignment
- name: product_Full
  property_count: 10
  slug: bigcommerce-product-full
- name: productImage_Full
  property_count: 12
  slug: bigcommerce-product-image-full
- name: productImage_Put
  property_count: 10
  slug: bigcommerce-product-image-put
- name: productModifier_Full
  property_count: 9
  slug: bigcommerce-product-modifier-full
- name: productModifierOptionValue_Full
  property_count: 7
  slug: bigcommerce-product-modifier-option-value-full
- name: productOption_Full
  property_count: 8
  slug: bigcommerce-product-option-full
- name: product_Put_Collection
  property_count: 0
  slug: bigcommerce-product-put-collection
- name: product_Put
  property_count: 0
  slug: bigcommerce-product-put
- name: productSortOrder
  property_count: 2
  slug: bigcommerce-product-sort-order
- name: ProductTaxProperty
  property_count: 2
  slug: bigcommerce-product-tax-property
- name: productVariant_Full
  property_count: 25
  slug: bigcommerce-product-variant-full
- name: productVariant_Post
  property_count: 22
  slug: bigcommerce-product-variant-post
- name: productVariant_Put
  property_count: 20
  slug: bigcommerce-product-variant-put
- name: productVideo_Full
  property_count: 8
  slug: bigcommerce-product-video-full
- name: ProductCategoryAssignment
  property_count: 2
  slug: bigcommerce-productcategoryassignment
- name: ProductChannelAssignment
  property_count: 2
  slug: bigcommerce-productchannelassignment
- name: productCustomField_Base
  property_count: 3
  slug: bigcommerce-productcustomfield-base
- name: productCustomField_Put
  property_count: 3
  slug: bigcommerce-productcustomfield-put
- name: ProductId
  property_count: 0
  slug: bigcommerce-productid
- name: productImage_Base
  property_count: 5
  slug: bigcommerce-productimage-base
- name: productImage_Full
  property_count: 7
  slug: bigcommerce-productimage-full
- name: productImage_Put
  property_count: 5
  slug: bigcommerce-productimage-put
- name: productModifier_Base
  property_count: 5
  slug: bigcommerce-productmodifier-base
- name: productModifier_Full
  property_count: 4
  slug: bigcommerce-productmodifier-full
- name: productModifierOptionValue_Base
  property_count: 5
  slug: bigcommerce-productmodifieroptionvalue-base
- name: productModifierOptionValue_Full
  property_count: 2
  slug: bigcommerce-productmodifieroptionvalue-full
- name: productOption_Base
  property_count: 7
  slug: bigcommerce-productoption-base
- name: productOption_Full
  property_count: 1
  slug: bigcommerce-productoption-full
- name: Product Option
  property_count: 4
  slug: bigcommerce-productoption
- name: productOptionConfig_Full
  property_count: 24
  slug: bigcommerce-productoptionconfig-full
- name: productOptionOptionValue_Base
  property_count: 4
  slug: bigcommerce-productoptionoptionvalue-base
- name: productOptionOptionValue_Full
  property_count: 1
  slug: bigcommerce-productoptionoptionvalue-full
- name: Product Option Selection
  property_count: 2
  slug: bigcommerce-productoptionselection
- name: ProductSortEnumValues
  property_count: 0
  slug: bigcommerce-productsortenumvalues
- name: productSortOrder
  property_count: 2
  slug: bigcommerce-productsortorder
- name: ProductTaxProperty
  property_count: 2
  slug: bigcommerce-producttaxproperty
- name: productVariant_Base
  property_count: 18
  slug: bigcommerce-productvariant-base
- name: productVariant_Full
  property_count: 7
  slug: bigcommerce-productvariant-full
- name: productVariant_Post
  property_count: 22
  slug: bigcommerce-productvariant-post
- name: productVariant_Put_Product
  property_count: 19
  slug: bigcommerce-productvariant-put-product
- name: productVariant_Put
  property_count: 2
  slug: bigcommerce-productvariant-put
- name: productVariantOptionValue_Base
  property_count: 2
  slug: bigcommerce-productvariantoptionvalue-base
- name: productVariantOptionValue_Full
  property_count: 2
  slug: bigcommerce-productvariantoptionvalue-full
- name: productVideo_Base
  property_count: 5
  slug: bigcommerce-productvideo-base
- name: productVideo_Full
  property_count: 3
  slug: bigcommerce-productvideo-full
- name: Property
  property_count: 6
  slug: bigcommerce-property
- name: PropertyPOST
  property_count: 3
  slug: bigcommerce-propertypost
- name: PropertyPUT
  property_count: 4
  slug: bigcommerce-propertyput
- name: publishedDate
  property_count: 3
  slug: bigcommerce-publisheddate
- name: PutCheckoutUrl
  property_count: 1
  slug: bigcommerce-put-checkout-url
- name: put_Site
  property_count: 1
  slug: bigcommerce-put-site
- name: ''
  property_count: 1
  slug: bigcommerce-putcheckouturl
- name: Quantity Bound Item
  property_count: 4
  slug: bigcommerce-quantitybounditem
- name: Rate Request Payload
  property_count: 3
  slug: bigcommerce-rate-request-payload
- name: Rate Response Payload
  property_count: 3
  slug: bigcommerce-rate-response-payload
- name: Rate Options Instance
  property_count: 0
  slug: bigcommerce-rateoptionsinstance
- name: Rate Options Schema
  property_count: 0
  slug: bigcommerce-rateoptionsschema
- name: Rate Quote Object
  property_count: 9
  slug: bigcommerce-ratequoteobject
- name: Rate Request Item
  property_count: 12
  slug: bigcommerce-raterequestitem
- name: Rate Request Payload
  property_count: 3
  slug: bigcommerce-raterequestpayload
- name: Rate Response Payload
  property_count: 3
  slug: bigcommerce-rateresponsepayload
- name: ReadShared
  property_count: 7
  slug: bigcommerce-readshared
- name: Reason
  property_count: 3
  slug: bigcommerce-reason
- name: ReceivedItems_Base
  property_count: 0
  slug: bigcommerce-receiveditems-base
- name: ReceivedItems_Put
  property_count: 0
  slug: bigcommerce-receiveditems-put
- name: redirect
  property_count: 4
  slug: bigcommerce-redirect
- name: Redirect_urls_Post
  property_count: 1
  slug: bigcommerce-redirect-urls-post
- name: RedirectTo
  property_count: 3
  slug: bigcommerce-redirectto
- name: Reference Value
  property_count: 2
  slug: bigcommerce-referencevalue
- name: RefundQuote_Post
  property_count: 1
  slug: bigcommerce-refund-quote-post
- name: RefundRequest_Post
  property_count: 3
  slug: bigcommerce-refund-request-post
- name: Refund
  property_count: 10
  slug: bigcommerce-refund
- name: RefundID_Get
  property_count: 2
  slug: bigcommerce-refundid-get
- name: Refund Item
  property_count: 5
  slug: bigcommerce-refunditem
- name: Refund Method
  property_count: 0
  slug: bigcommerce-refundmethod
- name: Refund Payment
  property_count: 6
  slug: bigcommerce-refundpayment
- name: RefundQuote_Full
  property_count: 7
  slug: bigcommerce-refundquote-full
- name: RefundQuote_Post
  property_count: 1
  slug: bigcommerce-refundquote-post
- name: RefundRequest_Post
  property_count: 3
  slug: bigcommerce-refundrequest-post
- name: AdjustRequest
  property_count: 1
  slug: bigcommerce-request-adjust
- name: Create Cart Request Object
  property_count: 0
  slug: bigcommerce-request-cart
- name: DocumentRequest
  property_count: 7
  slug: bigcommerce-request-document
- name: ItemRequest
  property_count: 9
  slug: bigcommerce-request-item
- name: TaxProperty
  property_count: 2
  slug: bigcommerce-request-item-tax-property
- name: requestLineItemPut
  property_count: 0
  slug: bigcommerce-request-line-item-put
- name: QuoteRequest
  property_count: 5
  slug: bigcommerce-request-quote
- name: Create Cart Request Object
  property_count: 0
  slug: bigcommerce-requestcart
- name: Line Item Request Data
  property_count: 0
  slug: bigcommerce-requestcartpostlineitem
- name: Request Context
  property_count: 1
  slug: bigcommerce-requestcontext
- name: Request Headers
  property_count: 1
  slug: bigcommerce-requestheaders
- name: Line Item Gift Certificate Request Data
  property_count: 7
  slug: bigcommerce-requestlineitemgiftcertificate
- name: Contact Entity
  property_count: 2
  slug: bigcommerce-requestlineitemgiftcertificaterecipient
- name: Contact Entity
  property_count: 2
  slug: bigcommerce-requestlineitemgiftcertificatesender
- name: requestLineItemPut
  property_count: 0
  slug: bigcommerce-requestlineitemput
- name: Gift Wrapping Request Data
  property_count: 2
  slug: bigcommerce-requestpostorputgiftwrapping
- name: Connection Status
  property_count: 1
  slug: bigcommerce-response-connection
- name: Document
  property_count: 5
  slug: bigcommerce-response-document
- name: Item
  property_count: 2
  slug: bigcommerce-response-item
- name: Quote
  property_count: 2
  slug: bigcommerce-response-quote
- name: TaxPrice
  property_count: 5
  slug: bigcommerce-response-taxprice
- name: Cart Read
  property_count: 14
  slug: bigcommerce-responsecart
- name: Base Item
  property_count: 20
  slug: bigcommerce-responsecartbaseitem
- name: Response Cart Coupons
  property_count: 0
  slug: bigcommerce-responsecartcoupons
- name: Currency
  property_count: 1
  slug: bigcommerce-responsecartcurrency
- name: responseCartDiscounts
  property_count: 0
  slug: bigcommerce-responsecartdiscounts
- name: Response Line Items Object
  property_count: 4
  slug: bigcommerce-responsecartlineitems
- name: Item Custom
  property_count: 6
  slug: bigcommerce-responsecartlineitemscustomitems
- name: Item Digital
  property_count: 0
  slug: bigcommerce-responsecartlineitemsdigitalitems
- name: Base Item
  property_count: 20
  slug: bigcommerce-responsecartlineitemsdigitalitemsallof0
- name: Applied Discount
  property_count: 2
  slug: bigcommerce-responsecartlineitemsdigitalitemsallof0discountsitems
- name: Product Option
  property_count: 4
  slug: bigcommerce-responsecartlineitemsdigitalitemsallof0optionsitems
- name: Item Gift Certificate
  property_count: 8
  slug: bigcommerce-responsecartlineitemsgiftcertificates
- name: Contact Entity
  property_count: 2
  slug: bigcommerce-responsecartlineitemsgiftcertificatesrecipient
- name: Contact Entity
  property_count: 2
  slug: bigcommerce-responsecartlineitemsgiftcertificatessender
- name: Item Physical
  property_count: 0
  slug: bigcommerce-responsecartlineitemsitemsphysicalitemsitems
- name: Product Option
  property_count: 4
  slug: bigcommerce-responsecartlineitemsitemsphysicalitemsitemsallof0optionsite
- name: responseCartLineItemsItemsPhysicalItemsItemsAllOf1
  property_count: 2
  slug: bigcommerce-responsecartlineitemsitemsphysicalitemsitemsallof1
- name: Gift Wrapping
  property_count: 3
  slug: bigcommerce-responsecartlineitemsphysicalitemgiftwrapping
- name: ResponseErrorBrief
  property_count: 3
  slug: bigcommerce-responseerrorbrief
- name: ResponseErrorDetailed
  property_count: 4
  slug: bigcommerce-responseerrordetailed
- name: ResponseErrorItemized
  property_count: 4
  slug: bigcommerce-responseerroritemized
- name: ResponseMeta
  property_count: 1
  slug: bigcommerce-responsemeta
- name: Return_Full
  property_count: 7
  slug: bigcommerce-return-full
- name: ReturnItem
  property_count: 8
  slug: bigcommerce-returnitem
- name: ReviewedItems_Base
  property_count: 0
  slug: bigcommerce-revieweditems-base
- name: ReviewedItems_Put
  property_count: 0
  slug: bigcommerce-revieweditems-put
- name: RobotsTxtSettings
  property_count: 1
  slug: bigcommerce-robots-txt-settings
- name: RobotsTxtSettings
  property_count: 1
  slug: bigcommerce-robotstxtsettings
- name: SalesTax
  property_count: 5
  slug: bigcommerce-salestax
- name: SaveError
  property_count: 4
  slug: bigcommerce-saveerror
- name: scratch
  property_count: 1
  slug: bigcommerce-scratch
- name: script_Base
  property_count: 12
  slug: bigcommerce-script-base
- name: script_Full
  property_count: 4
  slug: bigcommerce-script-full
- name: script_Post
  property_count: 1
  slug: bigcommerce-script-post
- name: script_Put
  property_count: 1
  slug: bigcommerce-script-put
- name: script_Response
  property_count: 2
  slug: bigcommerce-script-response
- name: script_responseCollection
  property_count: 2
  slug: bigcommerce-script-responsecollection
- name: search_keywords
  property_count: 1
  slug: bigcommerce-search-keywords
- name: ContextIdentifier
  property_count: 2
  slug: bigcommerce-searchfilteroverridecontextidentifier
- name: ScopeIdentifier
  property_count: 2
  slug: bigcommerce-searchfilteroverridescopeidentifier
- name: searchKeywords
  property_count: 1
  slug: bigcommerce-searchkeywords
- name: SEOSettings
  property_count: 4
  slug: bigcommerce-seosettings
- name: shipping_type
  property_count: 0
  slug: bigcommerce-shipping-type
- name: Shipping Address
  property_count: 7
  slug: bigcommerce-shippingaddress
- name: ShippingConsignment
  property_count: 30
  slug: bigcommerce-shippingconsignment
- name: site_Full
  property_count: 6
  slug: bigcommerce-site-full
- name: site_Post
  property_count: 2
  slug: bigcommerce-site-post
- name: site_Put
  property_count: 1
  slug: bigcommerce-site-put
- name: siteRoute_Base
  property_count: 3
  slug: bigcommerce-site-route-base
- name: siteRoute_Full
  property_count: 4
  slug: bigcommerce-site-route-full
- name: siteRoutes_Route_Base
  property_count: 3
  slug: bigcommerce-site-routes-route-base
- name: Site
  property_count: 8
  slug: bigcommerce-site
- name: SiteCreate
  property_count: 3
  slug: bigcommerce-sitecreate
- name: siteRoute_Base
  property_count: 3
  slug: bigcommerce-siteroute-base
- name: siteRoute_Full
  property_count: 1
  slug: bigcommerce-siteroute-full
- name: siteRoutes_Route_Base
  property_count: 3
  slug: bigcommerce-siteroutes-route-base
- name: sort_order
  property_count: 1
  slug: bigcommerce-sort-order
- name: SpamProtectionRequest
  property_count: 1
  slug: bigcommerce-spam-protection-request
- name: SpamProtectionRequest
  property_count: 1
  slug: bigcommerce-spamprotectionrequest
- name: Status_Full
  property_count: 0
  slug: bigcommerce-status-full
- name: Status
  property_count: 0
  slug: bigcommerce-status
- name: StatusUpdate_Full
  property_count: 2
  slug: bigcommerce-statusupdate-full
- name: store/app/uninstalled
  property_count: 1
  slug: bigcommerce-store-app-uninstalled
- name: store/cart/abandoned
  property_count: 1
  slug: bigcommerce-store-cart-abandoned
- name: store/cart/converted
  property_count: 1
  slug: bigcommerce-store-cart-converted
- name: store/cart/couponApplied
  property_count: 1
  slug: bigcommerce-store-cart-couponapplied
- name: store/cart/created
  property_count: 1
  slug: bigcommerce-store-cart-created
- name: store/cart/deleted
  property_count: 1
  slug: bigcommerce-store-cart-deleted
- name: store/cart/lineItem/created
  property_count: 1
  slug: bigcommerce-store-cart-lineitem-created
- name: store/cart/lineItem/deleted
  property_count: 1
  slug: bigcommerce-store-cart-lineitem-deleted
- name: store/cart/lineItem/updated
  property_count: 1
  slug: bigcommerce-store-cart-lineitem-updated
- name: store/cart/lineItem/*
  property_count: 1
  slug: bigcommerce-store-cart-lineitem-wildcard
- name: store/cart/updated
  property_count: 1
  slug: bigcommerce-store-cart-updated
- name: store/cart/*
  property_count: 0
  slug: bigcommerce-store-cart-wildcard
- name: store/category/created
  property_count: 0
  slug: bigcommerce-store-category-created
- name: store/category/deleted
  property_count: 1
  slug: bigcommerce-store-category-deleted
- name: store/category/updated
  property_count: 1
  slug: bigcommerce-store-category-updated
- name: store/category/*
  property_count: 0
  slug: bigcommerce-store-category-wildcard
- name: store/channel/created
  property_count: 1
  slug: bigcommerce-store-channel-created
- name: store/channel/updated
  property_count: 1
  slug: bigcommerce-store-channel-updated
- name: store/channel/*
  property_count: 0
  slug: bigcommerce-store-channel-wildcard
- name: store/customer/address/created
  property_count: 1
  slug: bigcommerce-store-customer-address-created
- name: store/customer/address/deleted
  property_count: 1
  slug: bigcommerce-store-customer-address-deleted
- name: store/customer/address/updated
  property_count: 1
  slug: bigcommerce-store-customer-address-updated
- name: store/customer/created
  property_count: 1
  slug: bigcommerce-store-customer-created
- name: store/customer/deleted
  property_count: 1
  slug: bigcommerce-store-customer-deleted
- name: store/customer/payment/instrument/default/updated
  property_count: 1
  slug: bigcommerce-store-customer-payment-instrument-default-updated
- name: store/customer/updated
  property_count: 1
  slug: bigcommerce-store-customer-updated
- name: store/customer/*
  property_count: 0
  slug: bigcommerce-store-customer-wildcard
- name: Store Information
  property_count: 38
  slug: bigcommerce-store-information
- name: store/information/updated
  property_count: 1
  slug: bigcommerce-store-information-updated
- name: store/order/archived
  property_count: 1
  slug: bigcommerce-store-order-archived
- name: store/order/created
  property_count: 1
  slug: bigcommerce-store-order-created
- name: store/order/message/created
  property_count: 1
  slug: bigcommerce-store-order-message-created
- name: store/order/refund/created
  property_count: 1
  slug: bigcommerce-store-order-refund-created
- name: store/order/statusUpdated
  property_count: 1
  slug: bigcommerce-store-order-statusupdated
- name: store/order/updated
  property_count: 1
  slug: bigcommerce-store-order-updated
- name: store/order/*
  property_count: 0
  slug: bigcommerce-store-order-wildcard
- name: store/product/created
  property_count: 1
  slug: bigcommerce-store-product-created
- name: store/product/deleted
  property_count: 1
  slug: bigcommerce-store-product-deleted
- name: store/product/inventory/order/updated
  property_count: 1
  slug: bigcommerce-store-product-inventory-order-updated
- name: store/product/inventory/updated
  property_count: 1
  slug: bigcommerce-store-product-inventory-updated
- name: store/product/updated
  property_count: 1
  slug: bigcommerce-store-product-updated
- name: store/product/*
  property_count: 0
  slug: bigcommerce-store-product-wildcard
- name: Store Profile
  property_count: 5
  slug: bigcommerce-store-profile
- name: store/shipment/created
  property_count: 1
  slug: bigcommerce-store-shipment-created
- name: store/shipment/deleted
  property_count: 1
  slug: bigcommerce-store-shipment-deleted
- name: store/shipment/updated
  property_count: 1
  slug: bigcommerce-store-shipment-updated
- name: store/shipment/*
  property_count: 0
  slug: bigcommerce-store-shipment-wildcard
- name: store/sku/created
  property_count: 1
  slug: bigcommerce-store-sku-created
- name: store/sku/deleted
  property_count: 1
  slug: bigcommerce-store-sku-deleted
- name: store/sku/inventory/order/updated
  property_count: 1
  slug: bigcommerce-store-sku-inventory-order-updated
- name: store/sku/inventory/updated
  property_count: 1
  slug: bigcommerce-store-sku-inventory-updated
- name: store/sku/updated
  property_count: 1
  slug: bigcommerce-store-sku-updated
- name: store/sku/*
  property_count: 0
  slug: bigcommerce-store-sku-wildcard
- name: store/subscriber/created
  property_count: 1
  slug: bigcommerce-store-subscriber-created
- name: store/subscriber/deleted
  property_count: 1
  slug: bigcommerce-store-subscriber-deleted
- name: store/subscriber/updated
  property_count: 1
  slug: bigcommerce-store-subscriber-updated
- name: store/subscriber/*
  property_count: 0
  slug: bigcommerce-store-subscriber-wildcard
- name: StoreCredit
  property_count: 1
  slug: bigcommerce-storecredit
- name: StoredBankAccount
  property_count: 2
  slug: bigcommerce-stored-bank-account
- name: Stored Card
  property_count: 3
  slug: bigcommerce-stored-card
- name: StoredPayPalAccount
  property_count: 2
  slug: bigcommerce-stored-pay-pal-account
- name: StoredBankAccount
  property_count: 2
  slug: bigcommerce-storedbankaccount
- name: Stored Card
  property_count: 3
  slug: bigcommerce-storedcard
- name: StoredPayPalAccount
  property_count: 2
  slug: bigcommerce-storedpaypalaccount
- name: StorefrontCategorySettings
  property_count: 3
  slug: bigcommerce-storefront-category-settings
- name: StorefrontProductSettings
  property_count: 12
  slug: bigcommerce-storefront-product-settings
- name: StorefrontSearchSettings
  property_count: 4
  slug: bigcommerce-storefront-search-settings
- name: StorefrontSecuritySettings
  property_count: 4
  slug: bigcommerce-storefront-security-settings
- name: StorefrontStatus
  property_count: 3
  slug: bigcommerce-storefront-status
- name: StorefrontCategorySettings
  property_count: 3
  slug: bigcommerce-storefrontcategorysettings
- name: StorefrontProductSettings
  property_count: 12
  slug: bigcommerce-storefrontproductsettings
- name: StorefrontSearchSettings
  property_count: 4
  slug: bigcommerce-storefrontsearchsettings
- name: StorefrontSecuritySettings
  property_count: 4
  slug: bigcommerce-storefrontsecuritysettings
- name: ''
  property_count: 3
  slug: bigcommerce-storefrontstatus
- name: Store Information
  property_count: 38
  slug: bigcommerce-storeinformation
- name: Store Profile
  property_count: 5
  slug: bigcommerce-storeprofile
- name: subscriber_Base
  property_count: 6
  slug: bigcommerce-subscriber-base
- name: subscriber_Full
  property_count: 3
  slug: bigcommerce-subscriber-full
- name: subscriber_Post
  property_count: 0
  slug: bigcommerce-subscriber-post
- name: subscriber_Put
  property_count: 0
  slug: bigcommerce-subscriber-put
- name: Subscriber
  property_count: 8
  slug: bigcommerce-subscriber
- name: SubscriptionRequest
  property_count: 3
  slug: bigcommerce-subscription-request
- name: Subscription
  property_count: 7
  slug: bigcommerce-subscription
- name: SubscriptionRequest
  property_count: 3
  slug: bigcommerce-subscriptionrequest
- name: SuccessBatchResponse
  property_count: 2
  slug: bigcommerce-success-batch-response
- name: SuccessResponse
  property_count: 2
  slug: bigcommerce-success-response
- name: Success
  property_count: 0
  slug: bigcommerce-success
- name: SuccessBatchResponse
  property_count: 2
  slug: bigcommerce-successbatchresponse
- name: SuccessNoContentResponse
  property_count: 1
  slug: bigcommerce-successnocontentresponse
- name: SuccessResponse
  property_count: 2
  slug: bigcommerce-successresponse
- name: SystemLog
  property_count: 7
  slug: bigcommerce-system-log
- name: SystemLog
  property_count: 7
  slug: bigcommerce-systemlog
- name: taxClass_Full
  property_count: 4
  slug: bigcommerce-tax-class-full
- name: Tax_Rate
  property_count: 6
  slug: bigcommerce-tax-rate
- name: Tax_RatePOST
  property_count: 5
  slug: bigcommerce-tax-ratepost
- name: Tax_RatePUT
  property_count: 6
  slug: bigcommerce-tax-rateput
- name: Tax_Settings
  property_count: 7
  slug: bigcommerce-tax-settings
- name: Tax_Zone
  property_count: 5
  slug: bigcommerce-tax-zone
- name: Tax_ZonePOST
  property_count: 4
  slug: bigcommerce-tax-zonepost
- name: Tax_ZonePUT
  property_count: 5
  slug: bigcommerce-tax-zoneput
- name: taxClass_Full
  property_count: 4
  slug: bigcommerce-taxclass-full
- name: TaxClass
  property_count: 3
  slug: bigcommerce-taxclass
- name: Tax Exempt (Order Level)
  property_count: 4
  slug: bigcommerce-taxexemptitem
- name: TaxPrice
  property_count: 4
  slug: bigcommerce-taxprice
- name: TaxZone
  property_count: 5
  slug: bigcommerce-taxzone
- name: Template
  property_count: 3
  slug: bigcommerce-template
- name: themeConfiguration_Write
  property_count: 2
  slug: bigcommerce-theme-configuration-write
- name: Theme Response
  property_count: 2
  slug: bigcommerce-theme-response
- name: Theme
  property_count: 4
  slug: bigcommerce-theme
- name: themeConfiguration_Full
  property_count: 6
  slug: bigcommerce-themeconfiguration-full
- name: themeConfiguration_Write
  property_count: 2
  slug: bigcommerce-themeconfiguration-write
- name: themeRegion
  property_count: 1
  slug: bigcommerce-themeregion
- name: Theme Response
  property_count: 2
  slug: bigcommerce-themeresponse
- name: Themes Collection Response
  property_count: 2
  slug: bigcommerce-themes-collection-response
- name: Themes Collection Meta
  property_count: 1
  slug: bigcommerce-themescollectionmeta
- name: Themes Collection Response
  property_count: 2
  slug: bigcommerce-themescollectionresponse
- name: timeStamp_Full
  property_count: 1
  slug: bigcommerce-time-stamp-full
- name: timeStamp_Full
  property_count: 1
  slug: bigcommerce-timestamp-full
- name: timeZone
  property_count: 5
  slug: bigcommerce-timezone
- name: Token_Base
  property_count: 1
  slug: bigcommerce-token-base
- name: Token_Full
  property_count: 2
  slug: bigcommerce-token-full
- name: TokenPostImpersonation
  property_count: 2
  slug: bigcommerce-token-post-impersonation
- name: TokenPostSimple
  property_count: 1
  slug: bigcommerce-token-post-simple
- name: Tokenized Card
  property_count: 6
  slug: bigcommerce-tokenized-card
- name: Tokenized Card
  property_count: 6
  slug: bigcommerce-tokenizedcard
- name: TokenPostImpersonation
  property_count: 2
  slug: bigcommerce-tokenpostimpersonation
- name: TokenPostSimple
  property_count: 1
  slug: bigcommerce-tokenpostsimple
- name: Total
  property_count: 0
  slug: bigcommerce-total
- name: Transaction_Post
  property_count: 13
  slug: bigcommerce-transaction-post
- name: ''
  property_count: 22
  slug: bigcommerce-transaction
- name: Transit Time Object
  property_count: 2
  slug: bigcommerce-transittimeobject
- name: TranslationDefinition
  property_count: 2
  slug: bigcommerce-translationdefinition
- name: Tree ID
  property_count: 0
  slug: bigcommerce-tree-id
- name: Tree
  property_count: 3
  slug: bigcommerce-tree
- name: typeBlog
  property_count: 1
  slug: bigcommerce-typeblog
- name: typeContactForm
  property_count: 2
  slug: bigcommerce-typecontactform
- name: typeFeed
  property_count: 1
  slug: bigcommerce-typefeed
- name: typeLink
  property_count: 1
  slug: bigcommerce-typelink
- name: typePage
  property_count: 0
  slug: bigcommerce-typepage
- name: typeRaw
  property_count: 2
  slug: bigcommerce-typeraw
- name: UpdateCategories
  property_count: 0
  slug: bigcommerce-update-categories
- name: UpdateChannelReq
  property_count: 6
  slug: bigcommerce-update-channel-req
- name: Update Consignment Request
  property_count: 4
  slug: bigcommerce-update-consignment-request
- name: UpdateMultipleListingsReq
  property_count: 0
  slug: bigcommerce-update-multiple-listings-req
- name: UpdateCategories
  property_count: 0
  slug: bigcommerce-updatecategories
- name: UpdateChannelReq
  property_count: 6
  slug: bigcommerce-updatechannelreq
- name: Update Consignment Request
  property_count: 4
  slug: bigcommerce-updateconsignmentrequest
- name: UpdateMultipleListingsReq
  property_count: 0
  slug: bigcommerce-updatemultiplelistingsreq
- name: UpdateReturnStatuses
  property_count: 0
  slug: bigcommerce-updatereturnstatuses
- name: UpdateReturnStatusesRequest
  property_count: 0
  slug: bigcommerce-updatereturnstatusesrequest
- name: UpsertMultipleChannelsCurrencyAssignmentsReq
  property_count: 0
  slug: bigcommerce-upsert-multiple-channels-currency-assignments-req
- name: UpsertListingWithListingIdReq
  property_count: 7
  slug: bigcommerce-upsertlistingwithlistingidreq
- name: UpsertListingWithoutListingIdReq
  property_count: 6
  slug: bigcommerce-upsertlistingwithoutlistingidreq
- name: UpsertMultipleChannelsCurrencyAssignmentsReq
  property_count: 0
  slug: bigcommerce-upsertmultiplechannelscurrencyassignmentsreq
- name: Url
  property_count: 2
  slug: bigcommerce-url
- name: ValidateCustomerCredentialsObject
  property_count: 3
  slug: bigcommerce-validate-customer-credentials-object
- name: ValidateCustomerCredentialsResponseObject
  property_count: 2
  slug: bigcommerce-validate-customer-credentials-response-object
- name: ValidateCustomerCredentialsObject
  property_count: 3
  slug: bigcommerce-validatecustomercredentialsobject
- name: ValidateCustomerCredentialsResponseObject
  property_count: 2
  slug: bigcommerce-validatecustomercredentialsresponseobject
- name: VariantId
  property_count: 0
  slug: bigcommerce-variantid
- name: VariantState
  property_count: 0
  slug: bigcommerce-variantstate
- name: Variation
  property_count: 4
  slug: bigcommerce-variation
- name: views
  property_count: 1
  slug: bigcommerce-views
- name: webhook_Base
  property_count: 5
  slug: bigcommerce-webhook-base
- name: ''
  property_count: 5
  slug: bigcommerce-webhook-callback-base
- name: webhook_Full
  property_count: 5
  slug: bigcommerce-webhook-full
- name: webhook_Put
  property_count: 5
  slug: bigcommerce-webhook-put
- name: Weight Value
  property_count: 2
  slug: bigcommerce-weightvalue
- name: Which Theme To Download
  property_count: 1
  slug: bigcommerce-which-theme-to-download
- name: Which Theme To Download
  property_count: 1
  slug: bigcommerce-whichthemetodownload
- name: widget_Base
  property_count: 3
  slug: bigcommerce-widget-base
- name: widget_Full
  property_count: 6
  slug: bigcommerce-widget-full
- name: widget_Post
  property_count: 5
  slug: bigcommerce-widget-post
- name: widget_Put
  property_count: 3
  slug: bigcommerce-widget-put
- name: widgetTemplate_Post
  property_count: 5
  slug: bigcommerce-widget-template-post
- name: WidgetTemplatePreviewResponse
  property_count: 1
  slug: bigcommerce-widget-template-preview-response
- name: WidgetTemplatePreview
  property_count: 1
  slug: bigcommerce-widget-template-preview
- name: widgetTemplate_Put
  property_count: 6
  slug: bigcommerce-widget-template-put
- name: ''
  property_count: 0
  slug: bigcommerce-widgetschema
- name: widgetSchemaArray
  property_count: 7
  slug: bigcommerce-widgetschemaarray
- name: widgetSchemaConditional
  property_count: 3
  slug: bigcommerce-widgetschemaconditional
- name: widgetSchemaHidden
  property_count: 2
  slug: bigcommerce-widgetschemahidden
- name: widgetSchemaSetting_Base
  property_count: 6
  slug: bigcommerce-widgetschemasetting-base
- name: widgetSchemaTab
  property_count: 3
  slug: bigcommerce-widgetschematab
- name: widgetSchemaTabSections
  property_count: 2
  slug: bigcommerce-widgetschematabsections
- name: widgetSchemaTabSectionsSettings
  property_count: 0
  slug: bigcommerce-widgetschematabsectionssettings
- name: widgetTemplate_Base
  property_count: 4
  slug: bigcommerce-widgettemplate-base
- name: widgetTemplate_Full
  property_count: 6
  slug: bigcommerce-widgettemplate-full
- name: widgetTemplate_Post
  property_count: 5
  slug: bigcommerce-widgettemplate-post
- name: widgetTemplate_Put
  property_count: 2
  slug: bigcommerce-widgettemplate-put
- name: WidgetTemplatePreview
  property_count: 1
  slug: bigcommerce-widgettemplatepreview
- name: ''
  property_count: 1
  slug: bigcommerce-widgettemplatepreviewresponse
- name: wishlist_Full
  property_count: 6
  slug: bigcommerce-wishlist-full
- name: wishlistItem_Post
  property_count: 1
  slug: bigcommerce-wishlist-item-post
- name: wishlist_Post
  property_count: 4
  slug: bigcommerce-wishlist-post
- name: wishlist_Put
  property_count: 4
  slug: bigcommerce-wishlist-put
- name: wishlistItem_Full
  property_count: 3
  slug: bigcommerce-wishlistitem-full
- name: wishlistItem_Post
  property_count: 1
  slug: bigcommerce-wishlistitem-post
- name: wrapping_type
  property_count: 0
  slug: bigcommerce-wrapping-type
- name: Collection Meta
  property_count: 3
  slug: bigcommerce-writecollectionpartialsuccessmeta
- name: Collection Meta
  property_count: 3
  slug: bigcommerce-writecollectionsuccessmeta
- name: ZoneCheck
  property_count: 4
  slug: bigcommerce-zone-check
- name: ZoneCheck
  property_count: 4
  slug: bigcommerce-zonecheck
- name: Zone Options Instance
  property_count: 0
  slug: bigcommerce-zoneoptionsinstance
json_structures:
- name: BigCommerce Structure
  property_count: 0
  slug: bigcommerce-structure
jsonld:
- class_count: 120
  name: Bigcommerce Context
  property_count: 175
  slug: bigcommerce-context
layout: provider
mcp_servers:
- description: Remote MCP server at {store_domain}; 24 tools listed.
  name: BigCommerce Storefront MCP
  slug: bigcommerce-storefront-mcp
modified: '2026-10-06'
name: BigCommerce
nav: Providers
network: true
overview: 'BigCommerce publishes 59 API contracts, indexed on the [APIs.io](https://apis.io/) network as 158 APIs, including Abandoned Cart Emails API, Abandoned Cart Settings API, Abandoned Carts API, and 155 more. Tagged areas include E-Commerce, Retail, Catalog, Order, and Checkout.


  The BigCommerce catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 4 Spectral governance rulesets.


  BigCommerce''s developer surface includes getting-started guide, documentation, CLI, changelog, sandbox, support, API reference, and 60 more developer resources.'
plans:
- name: BigCommerce Plans Pricing
  plan_count: 7
  slug: bigcommerce-plans-pricing
- name: BigCommerce Price Estimates
  plan_count: 0
  slug: bigcommerce-price-estimates
random_paper: 29
rate_limits:
- limit_count: 2
  name: BigCommerce Rate Limits
  slug: bigcommerce-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: BigCommerce — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: bigcommerce-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: BigCommerce — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: bigcommerce-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: BigCommerce API Rules
  rule_count: 15
  severity_counts:
    error: 9
    hint: 0
    info: 2
    warn: 4
  slug: bigcommerce-rules
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: BigCommerce API Rules
  rule_count: 31
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 23
  slug: bigcommerce-spectral-rules
scopes:
- name: BigCommerce Scopes
  scope_count: 34
  slug: bigcommerce-scopes
  summary_line: 34 scopes
score:
  band: exemplar
  composite: 83.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.61
      facet: regulatory
      mean: 19.5
      score: 36.9
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 75.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 83.13
  coverage:
    artifact_dirs: 51
    catalog_earned: 87.5
    catalog_earned_first_party: 20.0
    catalog_gap: 27.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 18.2
    contract_quality: 74.4
    developer_ergonomics: 80.8
    discoverability: 85.0
    operational_transparency: 81.0
  previous_composite: 83.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 11.3
      total: 150
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 36.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/bigcommerce/bigcommerce-2026-06-20T173231.png
security:
- kind: authentication
  name: BigCommerce Authentication
  slug: bigcommerce-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: BigCommerce Domain Security
  slug: bigcommerce-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: BigCommerce Trust Center
  slug: bigcommerce-trust-center
  summary_line: SOC 2, ISO 27001, ISO 27017, ISO 27018, PCI DSS, GDPR, CSA STAR, FIPS 140
skill_count: 2
skills:
- name: bigcommerce-order-refund
  slug: bigcommerce-order-refund
  url: https://artifacts.apis.io/bigcommerce/skills/bigcommerce-order-refund.md
- name: bigcommerce-storefront-cart-to-checkout
  slug: bigcommerce-storefront-cart-to-checkout
  url: https://artifacts.apis.io/bigcommerce/skills/bigcommerce-storefront-cart-to-checkout.md
slug: bigcommerce
tags:
- E-Commerce
- Retail
- Catalog
- Order
- Checkout
- Payments
- Software-as-a-Service
use_cases:
- description: Build custom storefronts powered by BigCommerce APIs and GraphQL.
  name: Headless Commerce
- description: Sync orders, inventory, and customers with ERP systems via API.
  name: ERP Integration
- description: List products and sync inventory across Amazon, eBay, and other marketplaces.
  name: Marketplace Selling
- description: Replace the standard checkout with a branded custom checkout experience.
  name: Custom Checkout
- description: Build B2B wholesale portals with customer group pricing and quote workflows.
  name: Wholesale Portals
- description: Automate order fulfillment with warehouse management and 3PL systems.
  name: Order Fulfillment Automation
website: https://www.bigcommerce.com/
---
