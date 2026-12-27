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
  - rate-limits
  - security
  - sandbox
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 192
  human_in_the_loop: 0
  name: Cart.com Agentic Access
  operation_count: 262
  slug: cart-com-agentic-access
  summary_line: 262 operations · 192 acting
api_count: 1
apis:
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Adcodes API from Cart.com — 2 operation(s) for adcodes.
  name: Cart.com Adcodes API
  phrasing_intents:
  - id: get-adcodes
    intent: List adcodes
    question: Which adcodes have been created for my affiliate program?
  - id: post-adcodes
    intent: Create an adcode
    question: How do I create a new adcode for an affiliate?
  - id: delete-adcodes-id
    intent: Delete an adcode
    question: How do I remove an adcode I no longer use?
  - id: put-adcodes-adcode_id
    intent: Update an adcode
    question: Can I change the commission on an existing adcode?
  phrasing_ops: 4
  slug: cart-com-adcodes-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Addresses API from Cart.com — 2 operation(s) for addresses.
  name: Cart.com Addresses API
  phrasing_intents:
  - id: get-addresses
    intent: List my customer addresses
    question: Which addresses are on file for my customers?
  - id: post-addresses
    intent: Add a shipping or billing address
    question: How do I add a new shipping address for a customer?
  - id: put-addresses-id
    intent: Update an address
    question: How do I change the city on an existing address?
  - id: delete-addresses-id
    intent: Delete an address
    question: How do I remove an address from a customer's account?
  phrasing_ops: 4
  slug: cart-com-addresses-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Attribute Groups API from Cart.com — 2 operation(s) for attribute groups.
  name: Cart.com Attribute Groups API
  phrasing_intents:
  - id: get-attribute_groups
    intent: List attribute groups
    question: What attribute groups are defined for my store?
  - id: post-attribute_groups
    intent: Create an attribute group
    question: How do I add a new attribute group like Size or Color?
  - id: put-attribute_groups-id
    intent: Update an attribute group
    question: Can I hide an existing attribute group?
  - id: delete-attribute_groups-id
    intent: Delete an attribute group
    question: How do I remove an attribute group I no longer sell?
  phrasing_ops: 4
  slug: cart-com-attribute-groups-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Attributes API from Cart.com — 2 operation(s) for attributes.
  name: Cart.com Attributes API
  phrasing_intents:
  - id: get-attributes
    intent: List product attributes
    question: What attributes are defined for my products?
  - id: post-attributes
    intent: Create a product attribute
    question: How do I add a new attribute like color or size?
  - id: put-attributes-id
    intent: Update a product attribute
    question: Can I rename an existing attribute?
  - id: delete-attributes-id
    intent: Delete a product attribute
    question: How do I remove an attribute I no longer use?
  phrasing_ops: 4
  slug: cart-com-attributes-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Blog Categories API from Cart.com — 2 operation(s) for blog categories.
  name: Cart.com Blog Categories API
  phrasing_intents:
  - id: get-blog_categories
    intent: List blog categories
    question: What blog categories exist on my store?
  - id: post-blog_categories
    intent: Create a blog category
    question: How do I add a new blog category to my store?
  - id: put-blog_categories-id
    intent: Update a blog category
    question: Can I rename an existing blog category?
  - id: delete-blog_categories-id
    intent: Delete a blog category
    question: How do I remove a blog category?
  phrasing_ops: 4
  slug: cart-com-blog-categories-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Blog Posts API from Cart.com — 2 operation(s) for blog posts.
  name: Cart.com Blog Posts API
  phrasing_intents:
  - id: get-blog_posts
    intent: List blog posts
    question: What blog posts have been published on my store?
  - id: post-blog_posts
    intent: Create a blog post
    question: How do I publish a new blog post?
  - id: put-blog_post-id
    intent: Update a blog post
    question: Can I change the content or publish date of an existing blog post?
  - id: delete-blog_post-id
    intent: Delete a blog post
    question: How do I remove a blog post I no longer want on my store?
  phrasing_ops: 4
  slug: cart-com-blog-posts-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Blogs API from Cart.com — 2 operation(s) for blogs.
  name: Cart.com Blogs API
  phrasing_intents:
  - id: get-blogs
    intent: List my blogs
    question: Which blogs have I set up for my store?
  - id: post-blogs
    intent: Create a blog
    question: How do I create a new blog for my store?
  - id: put-blogs-id
    intent: Update a blog
    question: Can I rename an existing blog or change its settings?
  - id: delete-blogs-id
    intent: Delete a blog
    question: How do I delete a blog I no longer need?
  phrasing_ops: 4
  slug: cart-com-blogs-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Cart Items API from Cart.com — 2 operation(s) for cart items.
  name: Cart.com Cart Items API
  phrasing_intents:
  - id: get-cart_items
    intent: List items in the cart
    question: What items are in my shopping cart?
  - id: post-cart_items
    intent: Add an item to the cart
    question: How do I add a product to a shopper's cart?
  - id: put-cart_items-id
    intent: Update a cart item
    question: Can I change the quantity of an item already in the cart?
  - id: delete-cart_items-id
    intent: Remove an item from the cart
    question: How do I remove an item from a shopper's cart?
  phrasing_ops: 4
  slug: cart-com-cart-items-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Carts API from Cart.com — 1 operation(s) for carts.
  name: Cart.com Carts API
  phrasing_intents:
  - id: get-carts
    intent: List shopping carts
    question: Which carts exist in my store?
  phrasing_ops: 1
  slug: cart-com-carts-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Categories API from Cart.com — 2 operation(s) for categories.
  name: Cart.com Categories API
  phrasing_intents:
  - id: get-categories
    intent: List product categories
    question: What product categories are set up in my store?
  - id: post-categories
    intent: Create a product category
    question: How do I add a new product category?
  - id: put-categories-id
    intent: Update a product category
    question: How do I rename or re-sort an existing category?
  - id: delete-categories-id
    intent: Delete a product category
    question: How do I remove a category I no longer sell?
  phrasing_ops: 4
  slug: cart-com-categories-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Coupon Codes API from Cart.com — 2 operation(s) for coupon codes.
  name: Cart.com Coupon Codes API
  phrasing_intents:
  - id: get-coupon_codes
    intent: List coupon codes
    question: Which discount coupon codes are set up in my store?
  - id: post-coupon_codes
    intent: Create a coupon code
    question: How do I create a new discount coupon code?
  - id: put-coupon_codes-id
    intent: Update a coupon code
    question: Can I deactivate a coupon code I no longer want?
  - id: delete-coupon_codes-id
    intent: Delete a coupon code
    question: Can I delete a coupon code that was created by mistake?
  phrasing_ops: 4
  slug: cart-com-coupon-codes-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Credit Cards API from Cart.com — 2 operation(s) for credit cards.
  name: Cart.com Credit Cards API
  phrasing_intents:
  - id: get-credit_cards
    intent: List a customer's saved credit cards
    question: Which credit cards are saved on a customer's account?
  - id: post-credit_cards
    intent: Add a credit card to a customer
    question: How do I save a new credit card for a shopper?
  - id: put-credit_cards-id
    intent: Update a saved credit card
    question: Can I change the expiration date on a saved card?
  - id: delete-credit_cards-id
    intent: Delete a saved credit card
    question: How do I remove a card from a customer's account?
  phrasing_ops: 4
  slug: cart-com-credit-cards-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Custom Field Values API from Cart.com — 2 operation(s) for custom field values.
  name: Cart.com Custom Field Values API
  phrasing_intents:
  - id: get-custom_field_values
    intent: List custom field values
    question: What values have been stored for my custom fields?
  - id: post-custom_field_values
    intent: Add a custom field value
    question: How do I store a custom value against a product or order?
  - id: put-custom_field_value-id
    intent: Update a custom field value
    question: How do I change a custom field value I already stored?
  - id: delete-custom_field_value-id
    intent: Delete a custom field value
    question: How do I remove a custom field value?
  phrasing_ops: 4
  slug: cart-com-custom-field-values-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Custom Fields API from Cart.com — 2 operation(s) for custom fields.
  name: Cart.com Custom Fields API
  phrasing_intents:
  - id: get-custom_fields
    intent: List custom fields
    question: What custom fields have I defined for my store?
  - id: post-custom_fields
    intent: Create a custom field
    question: How do I add a custom field to my store?
  - id: put-custom_fields-id
    intent: Update a custom field
    question: How do I rename an existing custom field?
  - id: delete-custom_fields-id
    intent: Delete a custom field
    question: How do I remove a custom field I no longer use?
  phrasing_ops: 4
  slug: cart-com-custom-fields-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Custom Shipping Methods API from Cart.com — 2 operation(s) for custom shipping methods.
  name: Cart.com Custom Shipping Methods API
  phrasing_intents:
  - id: get-custom_shipping_methods
    intent: List custom shipping methods
    question: What custom shipping methods are set up on my store?
  - id: post-custom_shipping_methods
    intent: Create a custom shipping method
    question: How do I add a custom shipping method with a markup?
  - id: put-custom_shipping_methods-id
    intent: Update a custom shipping method
    question: Can I change the markup on an existing custom shipping method?
  - id: delete-custom_shipping_methods-id
    intent: Delete a custom shipping method
    question: How do I remove a custom shipping method?
  phrasing_ops: 4
  slug: cart-com-custom-shipping-methods-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Customer Association API from Cart.com — 2 operation(s) for customer association.
  name: Cart.com Customer Association API
  phrasing_intents:
  - id: get-customer_association
    intent: List customer associations
    question: Which customers are associated with a given customer?
  - id: post-customer_association
    intent: Associate a child customer with a parent
    question: How do I link a child customer to a parent customer?
  - id: put-customer_association-id
    intent: Update a customer association
    question: Can I change the parent or child in an existing customer association?
  - id: delete-customer_association-id
    intent: Delete a customer association
    question: How do I unlink two customers from their association?
  phrasing_ops: 4
  slug: cart-com-customer-association-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Customer Payment Methods API from Cart.com — 2 operation(s) for customer payment methods.
  name: Cart.com Customer Payment Methods API
  phrasing_intents:
  - id: get-customer_payment_methods
    intent: List a customer's saved payment methods
    question: Which cards and payment methods are saved on a customer's account?
  - id: post-customer_payment_methods
    intent: Add a payment method to a customer
    question: How do I save a new card to a customer's account?
  - id: put-customer_payment_methods-id
    intent: Update a customer's saved payment method
    question: Can I change the details of a saved card?
  - id: delete-customer_payment_methods-id
    intent: Remove a saved payment method
    question: How do I remove a card from a customer's saved payment methods?
  phrasing_ops: 4
  slug: cart-com-customer-payment-methods-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Customer Types API from Cart.com — 2 operation(s) for customer types.
  name: Cart.com Customer Types API
  phrasing_intents:
  - id: get-customer_types
    intent: List customer types
    question: What customer types are defined in my store?
  - id: post-customer_types
    intent: Create a customer type
    question: How do I add a new customer type like wholesale or VIP?
  - id: put-customer_types-id
    intent: Update a customer type
    question: Can I rename an existing customer type?
  - id: delete-customer_types-id
    intent: Delete a customer type
    question: How do I remove a customer type I no longer use?
  phrasing_ops: 4
  slug: cart-com-customer-types-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Customers API from Cart.com — 2 operation(s) for customers.
  name: Cart.com Customers API
  phrasing_intents:
  - id: get-customers
    intent: List customers
    question: Who are the customers in my store?
  - id: post-customers
    intent: Create a customer
    question: How do I add a new customer to my store?
  - id: put-customers-id
    intent: Update a customer
    question: How do I change a customer's email or phone?
  - id: delete-customers-id
    intent: Delete a customer
    question: How do I remove a customer from my store?
  phrasing_ops: 4
  slug: cart-com-customers-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Discount Actions API from Cart.com — 2 operation(s) for discount actions.
  name: Cart.com Discount Actions API
  phrasing_intents:
  - id: get-discount_actions
    intent: List discount actions
    question: What discount actions are set up on my store?
  - id: post-discount_actions
    intent: Create a discount action
    question: How do I add a new discount action to a product?
  - id: put-discount_actions-id
    intent: Update a discount action
    question: Can I change the amount or target of an existing discount action?
  - id: delete-discount_actions-id
    intent: Delete a discount action
    question: How do I remove a discount action I no longer use?
  phrasing_ops: 4
  slug: cart-com-discount-actions-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Discount Methods API from Cart.com — 2 operation(s) for discount methods.
  name: Cart.com Discount Methods API
  phrasing_intents:
  - id: get-discount_methods
    intent: List discount methods
    question: What discount methods are set up on my store?
  - id: post-discount_methods
    intent: Create a discount method
    question: How do I add a new coupon code for a sale?
  - id: put-discount_methods-id
    intent: Update a discount method
    question: Can I disable a discount method I no longer need?
  - id: delete-discount_methods-id
    intent: Delete a discount method
    question: How do I remove an old coupon code?
  phrasing_ops: 4
  slug: cart-com-discount-methods-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Discount Rules API from Cart.com — 2 operation(s) for discount rules.
  name: Cart.com Discount Rules API
  phrasing_intents:
  - id: get-discount_rules
    intent: List discount rules
    question: Which discount rules are set up on my store?
  - id: post-discount_rules
    intent: Create a discount rule
    question: How do I add a BOGO discount rule?
  - id: delete-discount_rules-id
    intent: Delete a discount rule
    question: How do I remove a discount rule from my store?
  - id: put-discount_rules-id
    intent: Update a discount rule
    question: Can I change the target of an existing discount rule?
  phrasing_ops: 4
  slug: cart-com-discount-rules-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Drips API from Cart.com — 2 operation(s) for drips.
  name: Cart.com Drips API
  phrasing_intents:
  - id: get-drips
    intent: List drip email series
    question: Which drip email series are set up for my store?
  - id: post-drips
    intent: Create a drip email series
    question: How do I set up a new drip email series?
  - id: put-drips-id
    intent: Update a drip email series
    question: Can I rename an existing drip series?
  - id: delete-drips-id
    intent: Delete a drip email series
    question: How do I delete a drip email series?
  phrasing_ops: 4
  slug: cart-com-drips-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Email Templates API from Cart.com — 2 operation(s) for email templates.
  name: Cart.com Email Templates API
  phrasing_intents:
  - id: get-email_templates
    intent: List email templates
    question: What email templates are available for my store?
  - id: post-email_templates
    intent: Create an email template
    question: How do I add a new order confirmation email template?
  - id: put-email_templates-id
    intent: Update an email template
    question: Can I change the subject line of an existing email template?
  - id: delete-email_templates-id
    intent: Delete an email template
    question: How do I remove a custom email template?
  phrasing_ops: 4
  slug: cart-com-email-templates-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The External Image Whitelist API from Cart.com — 2 operation(s) for external image whitelist.
  name: Cart.com External Image Whitelist API
  phrasing_intents:
  - id: get-external_image_whitelist
    intent: List external image whitelist items
    question: Which external image URLs are on my store's whitelist?
  - id: post-external_image_whitelist
    intent: Add an external image URL to the whitelist
    question: How do I allow a third-party image URL on my product pages?
  - id: put-external_image_whitelist-id
    intent: Update an external image whitelist item
    question: Can I change the URL of an existing external image whitelist item?
  - id: delete-external_image_whitelist-id
    intent: Remove an external image whitelist item
    question: How do I stop allowing an external image URL on my store?
  phrasing_ops: 4
  slug: cart-com-external-image-whitelist-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Gift Certificate Transactions API from Cart.com — 2 operation(s) for gift certificate transactions.
  name: Cart.com Gift Certificate Transactions API
  phrasing_intents:
  - id: get-gift_certificate_transactions
    intent: List gift certificate transactions
    question: What transactions have been recorded against a gift certificate?
  - id: post-gift_certificate_transactions
    intent: Record a gift certificate transaction
    question: How do I record a gift certificate being spent on an order?
  - id: put-gift_certificate_transactions-id
    intent: Update a gift certificate transaction
    question: Can I change the status of a gift certificate transaction?
  - id: delete-gift_certificate_transactions-id
    intent: Delete a gift certificate transaction
    question: How do I reverse a gift certificate transaction I issued by mistake?
  phrasing_ops: 4
  slug: cart-com-gift-certificate-transactions-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Gift Certificates API from Cart.com — 2 operation(s) for gift certificates.
  name: Cart.com Gift Certificates API
  phrasing_intents:
  - id: get-gift_certificates
    intent: List gift certificates
    question: Which gift certificates have been issued in my store?
  - id: post-gift_certificates
    intent: Create a gift certificate
    question: How do I create a gift certificate for a customer?
  - id: put-gift_certificates-id
    intent: Update a gift certificate
    question: Can I change the amount on an existing gift certificate?
  - id: delete-gift_certificates-id
    intent: Delete a gift certificate
    question: How do I delete a gift certificate?
  phrasing_ops: 4
  slug: cart-com-gift-certificates-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The IP Blacklist API from Cart.com — 2 operation(s) for ip blacklist.
  name: Cart.com IP Blacklist API
  phrasing_intents:
  - id: get-blacklisted_ips
    intent: List blacklisted IP addresses
    question: Which IP addresses are currently blacklisted?
  - id: post-blacklisted_ips
    intent: Add an IP address to the blacklist
    question: How do I block a suspicious IP address from my store?
  - id: put-blacklisted_ips-id
    intent: Update a blacklisted IP address
    question: Can I change the description of an existing blacklisted IP?
  - id: delete-blacklisted_ips-id
    intent: Remove an IP address from the blacklist
    question: How do I unblock an IP address I blacklisted by mistake?
  phrasing_ops: 4
  slug: cart-com-ip-blacklist-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Links API from Cart.com — 2 operation(s) for links.
  name: Cart.com Links API
  phrasing_intents:
  - id: get-links
    intent: List menu links
    question: What links are in my store's navigation menu?
  - id: post-links
    intent: Create a menu link
    question: How do I add a new link to my store's navigation?
  - id: put-links-id
    intent: Update a menu link
    question: How do I change the URL of an existing link?
  - id: delete-links-id
    intent: Delete a menu link
    question: How do I remove a link from my navigation?
  phrasing_ops: 4
  slug: cart-com-links-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Mailing Lists API from Cart.com — 2 operation(s) for mailing lists.
  name: Cart.com Mailing Lists API
  phrasing_intents:
  - id: get-mailing_lists
    intent: List mailing lists
    question: Which mailing lists exist for my store?
  - id: post-mailing_lists
    intent: Create a mailing list
    question: How do I add a new signup list for my store?
  - id: put-maling_lists-id
    intent: Update a mailing list
    question: Can I rename an existing mailing list?
  - id: delete-maling_lists-id
    intent: Delete a mailing list
    question: How do I remove a mailing list I no longer use?
  phrasing_ops: 4
  slug: cart-com-mailing-lists-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Manufacturers API from Cart.com — 2 operation(s) for manufacturers.
  name: Cart.com Manufacturers API
  phrasing_intents:
  - id: get-manufacturers
    intent: List product manufacturers
    question: Which brands are available on my store?
  - id: post-manufacturers
    intent: Create a manufacturer
    question: How do I add a new brand to my store?
  - id: put-manufacturers-id
    intent: Update a manufacturer
    question: Can I change a manufacturer's description or logo?
  - id: delete-manufacturers-id
    intent: Delete a manufacturer
    question: How do I remove a brand from my store?
  phrasing_ops: 4
  slug: cart-com-manufacturers-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Marketing API from Cart.com — 16 operation(s) for marketing.
  name: Cart.com Marketing API
  phrasing_intents:
  - id: get-discount_actions
    intent: List discount actions
    question: What discount actions are set up for my store?
  - id: post-discount_actions
    intent: Create a discount action
    question: How do I create a new discount action?
  - id: put-discount_actions-id
    intent: Update a discount action
    question: Can I change the modifier amount on an existing discount action?
  - id: delete-discount_actions-id
    intent: Delete a discount action
    question: How do I remove a discount action?
  - id: get-discount_methods
    intent: List discount methods
    question: Which discount methods are available?
  - id: post-discount_methods
    intent: Create a coupon or discount method
    question: How do I create a coupon or promo code for my store?
  - id: put-discount_methods-id
    intent: Update a discount method
    question: Can I change the name or expiry of an existing discount method?
  - id: delete-discount_methods-id
    intent: Delete a discount method
    question: How do I remove a discount method?
  phrasing_ops: 32
  slug: cart-com-marketing-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Microstores API from Cart.com — 2 operation(s) for microstores.
  name: Cart.com Microstores API
  phrasing_intents:
  - id: get-microstores
    intent: List microstores
    question: Which microstores exist in my account?
  - id: post-microstores
    intent: Create a microstore
    question: How do I create a new microstore?
  - id: put-microstores-id
    intent: Update a microstore
    question: Can I change the address or phone of an existing microstore?
  - id: delete-microstores-id
    intent: Delete a microstore
    question: How do I delete a microstore?
  phrasing_ops: 4
  slug: cart-com-microstores-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Notifications API from Cart.com — 2 operation(s) for notifications.
  name: Cart.com Notifications API
  phrasing_intents:
  - id: get-notifications
    intent: List product notifications
    question: Which products have notifications set up for them?
  - id: post-notifications
    intent: Create a product notification
    question: How do I notify a customer when a product comes back in stock?
  - id: put-notifications-id
    intent: Update a product notification
    question: Can I change the email on an existing product notification?
  - id: delete-notifications-id
    intent: Delete a product notification
    question: How do I stop a customer from getting a product notification?
  phrasing_ops: 4
  slug: cart-com-notifications-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Order Addresses API from Cart.com — 2 operation(s) for order addresses.
  name: Cart.com Order Addresses API
  phrasing_intents:
  - id: get-order_addresses
    intent: List a customer's order addresses
    question: What shipping and billing addresses are on file for my customer?
  - id: post-order_addresses
    intent: Add an order address
    question: How do I add a new shipping address for a customer?
  - id: put-order_addresses-id
    intent: Update an order address
    question: How do I change the phone number on an existing order address?
  - id: delete-order_addresses-id
    intent: Delete an order address
    question: How do I remove an old shipping address from a customer?
  phrasing_ops: 4
  slug: cart-com-order-addresses-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Order Items API from Cart.com — 2 operation(s) for order items.
  name: Cart.com Order Items API
  phrasing_intents:
  - id: get-order_items
    intent: List order line items
    question: What line items are on my orders?
  - id: post-order_items
    intent: Add an item to an order
    question: How do I add a product to an order?
  - id: put-order_items-id
    intent: Update an order item
    question: Can I change the quantity of an item on an order?
  - id: delete-order_items-id
    intent: Remove an item from an order
    question: How do I remove an item from an order?
  phrasing_ops: 4
  slug: cart-com-order-items-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Order Payments API from Cart.com — 2 operation(s) for order payments.
  name: Cart.com Order Payments API
  phrasing_intents:
  - id: get-order_payments
    intent: List order payments
    question: Which payments have been made against my orders?
  - id: post-order_payments
    intent: Pay an order
    question: How do I charge a customer's card for an order?
  - id: put-order_payments-id
    intent: Update an order payment
    question: Can I mark an order payment as approved or declined?
  - id: delete-order_payments-id
    intent: Delete an order payment
    question: Can I remove a payment from an order?
  phrasing_ops: 4
  slug: cart-com-order-payments-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Order Shipments API from Cart.com — 2 operation(s) for order shipments.
  name: Cart.com Order Shipments API
  phrasing_intents:
  - id: get-order_shipments
    intent: List order shipments
    question: Which shipments have been sent for my orders?
  - id: post-order_shipments
    intent: Ship an order
    question: How do I mark an order as shipped?
  - id: put-order_shipments-id
    intent: Update an order shipment
    question: Can I change the tracking number on a shipment after it ships?
  - id: delete-order_shipments-id
    intent: Delete an order shipment
    question: Can I remove a shipment record I added by mistake?
  phrasing_ops: 4
  slug: cart-com-order-shipments-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Order Statuses API from Cart.com — 2 operation(s) for order statuses.
  name: Cart.com Order Statuses API
  phrasing_intents:
  - id: get-order_statuses
    intent: List order statuses
    question: What order statuses exist in my store?
  - id: post-order_statuses
    intent: Create an order status
    question: How do I add a new order status like Processing or Shipped?
  - id: put-order_statuses-id
    intent: Update an order status
    question: How do I change the color of an existing order status?
  - id: delete-order_statuses-id
    intent: Delete an order status
    question: How do I remove an order status I no longer use?
  phrasing_ops: 4
  slug: cart-com-order-statuses-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Orders API from Cart.com — 2 operation(s) for orders.
  name: Cart.com Orders API
  phrasing_intents:
  - id: get-orders
    intent: List orders
    question: What orders have been placed in my store?
  - id: post-orders
    intent: Create an order
    question: How do I create a new order for a customer?
  - id: put-orders-id
    intent: Update an order
    question: Can I change the status of an existing order?
  - id: delete-orders-id
    intent: Delete an order
    question: How do I delete an order?
  phrasing_ops: 4
  slug: cart-com-orders-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Pages API from Cart.com — 2 operation(s) for pages.
  name: Cart.com Pages API
  phrasing_intents:
  - id: get-pages
    intent: List content pages
    question: Which pages are on my store?
  - id: post-pages
    intent: Create a content page
    question: How do I add a new page to my store?
  - id: put-pages-id
    intent: Update a content page
    question: Can I change an existing page's content?
  - id: delete-pages-id
    intent: Delete a content page
    question: How do I remove a page from my store?
  phrasing_ops: 4
  slug: cart-com-pages-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Payment Methods API from Cart.com — 2 operation(s) for payment methods.
  name: Cart.com Payment Methods API
  phrasing_intents:
  - id: get-payment_methods
    intent: List payment methods
    question: Which payment methods are available to my customers?
  - id: post-payment_methods
    intent: Create a payment method
    question: How do I add a new payment method like Apple Pay?
  - id: put-payment_methods-id
    intent: Update a payment method
    question: Can I change the sort order of an existing payment method?
  - id: delete-payment_methods-id
    intent: Delete a payment method
    question: How do I remove a payment method customers can no longer use?
  phrasing_ops: 4
  slug: cart-com-payment-methods-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Price Calculator Rule Modifiers API from Cart.com — 2 operation(s) for price calculator rule modifiers.
  name: Cart.com Price Calculator Rule Modifiers API
  phrasing_intents:
  - id: get-price_calculator_rule_modifiers
    intent: List price calculator rule modifiers
    question: What modifiers are applied to my price calculator rules?
  - id: post-price_calculator_rule_modifiers
    intent: Add a modifier to a price calculator rule
    question: How do I add a discount or tax modifier to a price calculator rule?
  - id: put-price_calculator_rule_modifier-id
    intent: Update a price calculator rule modifier
    question: Can I change the value of an existing rule modifier?
  - id: delete-price_calculator_rule_modifier-id
    intent: Delete a price calculator rule modifier
    question: How do I remove a rule modifier from my price calculator?
  phrasing_ops: 4
  slug: cart-com-price-calculator-rule-modifiers-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Price Calculator Rules API from Cart.com — 2 operation(s) for price calculator rules.
  name: Cart.com Price Calculator Rules API
  phrasing_intents:
  - id: get-price_calculator_rules
    intent: List price calculator rules
    question: What price calculator rules are configured for my stores?
  - id: post-price_calculator_rules
    intent: Create a price calculator rule
    question: How do I add a tiered price for a customer type?
  - id: put-price_calculator_rules-id
    intent: Update a price calculator rule
    question: Can I change the starting quantity of an existing price calculator rule?
  - id: delete-price_calculator_rules-id
    intent: Delete a price calculator rule
    question: How do I remove a pricing tier from a store?
  phrasing_ops: 4
  slug: cart-com-price-calculator-rules-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Price Calculators API from Cart.com — 2 operation(s) for price calculators.
  name: Cart.com Price Calculators API
  phrasing_intents:
  - id: get-price_calculators
    intent: List price calculators
    question: Which price calculators are set up for my store?
  - id: post-price_calculators
    intent: Create a price calculator
    question: How do I create a price calculator that matches certain item numbers?
  - id: put-price_calculators-id
    intent: Update a price calculator
    question: Can I change the item number pattern of an existing price calculator?
  - id: delete-price_calculators-id
    intent: Delete a price calculator
    question: How do I delete a price calculator?
  phrasing_ops: 4
  slug: cart-com-price-calculators-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Product Inactive In Store API from Cart.com — 2 operation(s) for product inactive in store.
  name: Cart.com Product Inactive In Store API
  phrasing_intents:
  - id: get-product_inactive_in_store
    intent: List products marked inactive in store
    question: Which products are currently inactive in my store?
  - id: post-product_inactive_in_store
    intent: Mark a product inactive in store
    question: How do I mark a product as inactive in a store?
  - id: put-product_inactive_in_store-id
    intent: Update a product inactive in store record
    question: Can I change the store or customer type on an existing inactive product record?
  - id: delete-product_inactive_in_store-id
    intent: Delete a product inactive in store record
    question: How do I remove a product inactive in store record?
  phrasing_ops: 4
  slug: cart-com-product-inactive-in-store-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Product Lists API from Cart.com — 2 operation(s) for product lists.
  name: Cart.com Product Lists API
  phrasing_intents:
  - id: get-product_lists
    intent: List all product lists in my store
    question: Which product lists exist in my Cart.com store?
  - id: post-product_lists
    intent: Create a product list
    question: How do I save a list of products for later?
  - id: put-product_lists-id
    intent: Update a product list
    question: Can I rename an existing product list?
  - id: delete-product_lists-id
    intent: Delete a product list
    question: How do I delete a product list?
  phrasing_ops: 4
  slug: cart-com-product-lists-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Product Pictures API from Cart.com — 2 operation(s) for product pictures.
  name: Cart.com Product Pictures API
  phrasing_intents:
  - id: get-product_pictures
    intent: List a product's pictures
    question: What pictures are attached to a product?
  - id: post-product_pictures
    intent: Add a picture to a product
    question: How do I upload a new image to a product?
  - id: put-product_pictures-id
    intent: Update a product picture
    question: Can I change the alt text of an existing product image?
  - id: delete-product_pictures-id
    intent: Delete a product picture
    question: How do I remove an image from a product?
  phrasing_ops: 4
  slug: cart-com-product-pictures-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Product Pricing API from Cart.com — 2 operation(s) for product pricing.
  name: Cart.com Product Pricing API
  phrasing_intents:
  - id: get-product_pricing
    intent: List product pricing
    question: What prices are set for my products?
  - id: post-product_pricing
    intent: Add a product price
    question: How do I set a price for a product?
  - id: put-product_pricing-id
    intent: Update an existing product price
    question: How do I change the price on a product pricing record I already created?
  - id: delete-product_pricing-id
    intent: Delete a product price
    question: How do I remove a price entry for a product variant?
  phrasing_ops: 4
  slug: cart-com-product-pricing-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Product Reviews API from Cart.com — 2 operation(s) for product reviews.
  name: Cart.com Product Reviews API
  phrasing_intents:
  - id: get-product_reviews
    intent: List product reviews
    question: What reviews have customers left for my products?
  - id: post-product_reviews
    intent: Add a product review
    question: How do I let a customer leave a review on a product?
  - id: put-product_reviews-id
    intent: Update a product review
    question: Can I edit a review a customer already wrote?
  - id: delete-product_reviews-id
    intent: Delete a product review
    question: How do I remove a customer review?
  phrasing_ops: 4
  slug: cart-com-product-reviews-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Product Statuses API from Cart.com — 2 operation(s) for product statuses.
  name: Cart.com Product Statuses API
  phrasing_intents:
  - id: get-product_statuses
    intent: List product statuses
    question: What product statuses are defined for my store?
  - id: post-product_statuses
    intent: Create a product status
    question: How do I add a new status like 'Pre-Order' for products?
  - id: put-product_statuses-id
    intent: Update a product status
    question: Can I change an existing product status's name or time frame?
  - id: delete-product_statuses-id
    intent: Delete a product status
    question: How do I remove a product status I no longer use?
  phrasing_ops: 4
  slug: cart-com-product-statuses-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Product Variants API from Cart.com — 2 operation(s) for product variants.
  name: Cart.com Product Variants API
  phrasing_intents:
  - id: get-product_variants
    intent: List product variants
    question: What variants exist for a product?
  - id: post-product_variants
    intent: Create a product variant
    question: How do I add a new variant to a product?
  - id: put-product_variants-id
    intent: Update a product variant
    question: How do I change the price adjustment of an existing variant?
  - id: delete-product_variants-id
    intent: Delete a product variant
    question: How do I remove a variant from a product?
  phrasing_ops: 4
  slug: cart-com-product-variants-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Products API from Cart.com — 3 operation(s) for products.
  name: Cart.com Products API
  phrasing_intents:
  - id: get-inventory
    intent: Get inventory of a product
    question: How many units of a product are in stock?
  - id: get-products
    intent: List products
    question: Which products are in my catalog?
  - id: post-products
    intent: Create a product
    question: How do I add a new product to my store?
  - id: put-products-id
    intent: Update a product
    question: How do I change a product's price or description?
  - id: delete-products-id
    intent: Delete a product
    question: How do I remove a product from my store?
  phrasing_ops: 5
  slug: cart-com-products-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Profiles API from Cart.com — 2 operation(s) for profiles.
  name: Cart.com Profiles API
  phrasing_intents:
  - id: get-profiles
    intent: List user profiles
    question: Which user profiles exist in my store?
  - id: post-profiles
    intent: Create a user profile
    question: How do I create a new user profile with a username?
  - id: put-profiles-id
    intent: Update a user profile
    question: How do I change an existing user's display name?
  - id: delete-profiles-id
    intent: Delete a user profile
    question: How do I delete a user profile?
  phrasing_ops: 4
  slug: cart-com-profiles-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Quotes API from Cart.com — 2 operation(s) for quotes.
  name: Cart.com Quotes API
  phrasing_intents:
  - id: get-quotes
    intent: List quotes
    question: What quotes have been created in my store?
  - id: post-quotes
    intent: Create a quote
    question: How do I create a quote for a customer?
  - id: put-quotes-id
    intent: Update a quote
    question: How do I update an existing quote?
  - id: delete-quotes-id
    intent: Delete a quote
    question: How do I delete a quote?
  phrasing_ops: 4
  slug: cart-com-quotes-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Regions API from Cart.com — 2 operation(s) for regions.
  name: Cart.com Regions API
  phrasing_intents:
  - id: get-regions
    intent: List shipping and tax regions
    question: Which countries and states are in my shipping regions?
  - id: post-regions
    intent: Create a shipping or tax region
    question: How do I add a new shipping region with a markup?
  - id: put-regions-id
    intent: Update a region
    question: Can I change the markup on an existing region?
  - id: delete-regions-id
    intent: Delete a region
    question: How do I remove a region I no longer ship to?
  phrasing_ops: 4
  slug: cart-com-regions-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Sessions API from Cart.com — 1 operation(s) for sessions.
  name: Cart.com Sessions API
  phrasing_intents:
  - id: get-sessions
    intent: List customer sessions
    question: Which sessions have customers been active in on my store?
  phrasing_ops: 1
  slug: cart-com-sessions-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Shipping Provider Services API from Cart.com — 2 operation(s) for shipping provider services.
  name: Cart.com Shipping Provider Services API
  phrasing_intents:
  - id: get-shipping_provider_services
    intent: List shipping provider services
    question: Which shipping provider services are available for my store?
  - id: put-shipping_provider_services-id
    intent: Update a shipping provider service
    question: How do I turn a shipping provider service on or off?
  phrasing_ops: 2
  slug: cart-com-shipping-provider-services-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Shipping Providers API from Cart.com — 2 operation(s) for shipping providers.
  name: Cart.com Shipping Providers API
  phrasing_intents:
  - id: get-shipping_providers
    intent: List shipping providers
    question: Which shipping providers are available for my store?
  - id: put-shipping_providers-id
    intent: Update a shipping provider
    question: How do I change the markup on a shipping provider?
  phrasing_ops: 2
  slug: cart-com-shipping-providers-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Shipping Rate Adjustments API from Cart.com — 2 operation(s) for shipping rate adjustments.
  name: Cart.com Shipping Rate Adjustments API
  phrasing_intents:
  - id: get-shipping_rate_adjustments
    intent: List shipping rate adjustments
    question: Which shipping rate adjustments are set up for my store?
  - id: post-shipping_rate_adjustments
    intent: Create a shipping rate adjustment
    question: How do I add a discount to a shipping method for a product?
  - id: put-shipping_rate_adjustments-id
    intent: Update a shipping rate adjustment
    question: Can I change the amount of an existing shipping adjustment?
  - id: delete-shipping_rate_adjustments-id
    intent: Delete a shipping rate adjustment
    question: How do I remove a shipping rate adjustment?
  phrasing_ops: 4
  slug: cart-com-shipping-rate-adjustments-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Store Locations API from Cart.com — 2 operation(s) for store locations.
  name: Cart.com Store Locations API
  phrasing_intents:
  - id: get-store_locations
    intent: List store locations
    question: Which store locations are set up for my online store?
  - id: post-store_locations
    intent: Create a store location
    question: How do I add a new store location for my online store?
  - id: put-store_locations-id
    intent: Update a store location
    question: How do I change the address of an existing store location?
  - id: delete-store_locations-id
    intent: Delete a store location
    question: How do I remove a store location I no longer sell in?
  phrasing_ops: 4
  slug: cart-com-store-locations-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Stores API from Cart.com — 1 operation(s) for stores.
  name: Cart.com Stores API
  phrasing_intents:
  - id: get-stores
    intent: List stores
    question: Which stores exist in my account?
  phrasing_ops: 1
  slug: cart-com-stores-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Subscriptions API from Cart.com — 2 operation(s) for subscriptions.
  name: Cart.com Subscriptions API
  phrasing_intents:
  - id: get-subscriptions
    intent: List subscriptions
    question: Which subscriptions are on my store?
  - id: post-subscriptions
    intent: Subscribe a customer to a plan
    question: How do I enroll a customer in a subscription plan?
  - id: put-subscriptions-id
    intent: Update a subscription
    question: Can I change the next due date of an existing subscription?
  - id: delete-subscriptions-id
    intent: Delete a subscription
    question: How do I cancel a customer's subscription?
  phrasing_ops: 4
  slug: cart-com-subscriptions-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Tax Rates API from Cart.com — 2 operation(s) for tax rates.
  name: Cart.com Tax Rates API
  phrasing_intents:
  - id: get-tax_rates
    intent: List tax rates
    question: What tax rates apply to products in my store?
  - id: post-tax_rates
    intent: Create a tax rate
    question: How do I add a new tax rate for a region?
  - id: put-tax_rates-id
    intent: Update a tax rate
    question: Can I change an existing tax rate?
  - id: delete-tax_rates-id
    intent: Delete a tax rate
    question: How do I remove a tax rate?
  phrasing_ops: 4
  slug: cart-com-tax-rates-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Theme Import API from Cart.com — 1 operation(s) for theme import.
  name: Cart.com Theme Import API
  phrasing_intents:
  - id: post-themes-import
    intent: Import a theme
    question: How do I upload a theme file to my store?
  phrasing_ops: 1
  slug: cart-com-theme-import-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The URL Redirects API from Cart.com — 2 operation(s) for url redirects.
  name: Cart.com URL Redirects API
  phrasing_intents:
  - id: get-url_redirects
    intent: List URL redirects
    question: Which URL redirects are set up on my store?
  - id: post-url_redirects
    intent: Create a URL redirect
    question: How do I send visitors from an old URL to a new one?
  - id: put-url_redirects-id
    intent: Update a URL redirect
    question: Can I change the target URL of an existing redirect?
  - id: delete-url_redirects-id
    intent: Delete a URL redirect
    question: How do I remove a redirect that is no longer needed?
  phrasing_ops: 4
  slug: cart-com-url-redirects-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Users API from Cart.com — 1 operation(s) for users.
  name: Cart.com Users API
  phrasing_intents:
  - id: get-users
    intent: List users
    question: Who are the users in my store?
  phrasing_ops: 1
  slug: cart-com-users-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Variant Groups API from Cart.com — 2 operation(s) for variant groups.
  name: Cart.com Variant Groups API
  phrasing_intents:
  - id: get-variant_groups
    intent: List variant groups
    question: Which variant groups exist in my store?
  - id: post-variant_groups
    intent: Create a variant group
    question: How do I add a new option group like Size or Colour?
  - id: put-variant_groups-id
    intent: Update a variant group
    question: Can I change the name or order of an existing variant group?
  - id: delete-variant_groups-id
    intent: Delete a variant group
    question: How do I remove an option group shoppers no longer pick from?
  phrasing_ops: 4
  slug: cart-com-variant-groups-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Variant Inventory API from Cart.com — 2 operation(s) for variant inventory.
  name: Cart.com Variant Inventory API
  phrasing_intents:
  - id: get-variant_inventory
    intent: List variant inventory items
    question: How do I see the stock levels for every variant of a product?
  - id: post-variant_inventory
    intent: Create a variant inventory item
    question: How do I add stock for a specific combination of product variants?
  - id: put-variant_inventory-id
    intent: Update a variant inventory item
    question: How do I change the stock level of one variant?
  - id: delete-variant_inventory-id
    intent: Delete a variant inventory item
    question: How do I remove a variant from inventory?
  phrasing_ops: 4
  slug: cart-com-variant-inventory-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Warehouses API from Cart.com — 2 operation(s) for warehouses.
  name: Cart.com Warehouses API
  phrasing_intents:
  - id: get-warehouses
    intent: List warehouses
    question: Which warehouses are set up in my store?
  - id: post-warehouses
    intent: Create a warehouse
    question: How do I add a new warehouse for shipping?
  - id: put-warehouses-id
    intent: Update a warehouse
    question: Can I change the address of an existing warehouse?
  - id: delete-warehouses-id
    intent: Delete a warehouse
    question: How do I remove a warehouse I no longer ship from?
  phrasing_ops: 4
  slug: cart-com-warehouses-api
- baseURL: https://www.americommerce.com/api/v1
  baseurl_source: declared
  description: The Wishlists API from Cart.com — 2 operation(s) for wishlists.
  name: Cart.com Wishlists API
  phrasing_intents:
  - id: get-wishlists
    intent: List a customer's wishlists
    question: Which wishlists does a customer have?
  - id: post-wishlists
    intent: Create a wishlist
    question: How do I save a list of products a customer might buy later?
  - id: put-wishlists-id
    intent: Update a wishlist
    question: Can I rename an existing wishlist?
  - id: delete-wishlists-id
    intent: Delete a wishlist
    question: Can I remove a wishlist a customer no longer wants?
  phrasing_ops: 4
  slug: cart-com-wishlists-api
artifact_total: 82
asyncapis:
- description: ''
  name: Cart Com Online Store Webhooks
  slug: cart-com-online-store-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://cart.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/cart-com/capabilities/cart-com-capability-edges.yml
  title: Cart.com Business Capability Map
  type: CapabilityMap
  url: capabilities/cart-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cart-com/agentic-access/cart-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cart-com-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cart-com/security/cart-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cart-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/cart-com/authentication/cart-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cart-com-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://cart.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.cart.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.cart.com/docs/rest-api/ZG9jOjM2MjI2-the-online-store-api
- group: docs
  title: ''
  type: APIReference
  url: https://developers.cart.com/docs/rest-api
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.cart.com/docs/rest-api/ZG9jOjM2MjI2-the-online-store-api
- group: operate
  title: ''
  type: Support
  url: https://cart.com/contact/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://cart.com/knowledge
- group: company
  title: ''
  type: Blog
  url: https://cart.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AmeriCommerce
- group: start
  title: ''
  type: SignUp
  url: https://console.cart.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cart.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cart.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://cart.canny.io/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.cart.com/
- group: build
  title: ''
  type: Integrations
  url: https://cart.com/our-integrations
- group: auth
  href: https://artifacts.apis.io/cart-com/scopes/cart-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cart-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/cart-com/conventions/cart-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cart-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/cart-com/errors/cart-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/cart-com-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/cart-com/rate-limits/cart-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cart-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/cart-com/lifecycle/cart-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cart-com-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/cart-com/lifecycle/cart-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cart-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cart-com/conformance/cart-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cart-com-conformance.yml
- group: design
  href: https://artifacts.apis.io/cart-com/data-model/cart-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cart-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/cart-com/packages/cart-com-packages.yml
  title: ''
  type: Packages
  url: packages/cart-com-packages.yml
- group: build
  href: https://artifacts.apis.io/cart-com/examples/cart-com-code-samples.yml
  title: ''
  type: Examples
  url: examples/cart-com-code-samples.yml
- group: design
  href: https://artifacts.apis.io/cart-com/components/cart-com-components.yml
  title: ''
  type: Components
  url: components/cart-com-components.yml
- group: start
  href: https://artifacts.apis.io/cart-com/sandbox/cart-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/cart-com-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/cart-com/well-known/cart-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cart-com-well-known.yml
- group: agent
  href: https://artifacts.apis.io/cart-com/llms/cart-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cart-com-llms.txt
- group: other
  href: https://artifacts.apis.io/cart-com/overlays/cart-com-online-store-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/cart-com-online-store-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/cart-com/mcp/cart-com-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/cart-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/cart-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/cart-com/asyncapi/cart-com-online-store-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/cart-com-online-store-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/cart-com/terms/cart-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cart-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cart-com/privacy/cart-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cart-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cart-com/eligibility/cart-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cart-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cart-com/ai-preferences/cart-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cart-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cart-com/data-license/cart-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cart-com-data-license.yml
created: '2026-07-31'
description: Cart.com is a unified commerce and logistics provider for B2C and B2B brands, combining an ecommerce storefront platform (the former AmeriCommerce Online Store), marketplace and channel management, order management, warehouse management, and a nationwide fulfillment network into a single operating system for commerce. Its developer surface is the Online Store API — a JSON REST API published as OpenAPI 3.1 covering catalog, orders, carts, customers, content, marketing, shipping and store settings — plus a webhook subscription system with thirty event types, an OAuth 2 authorization flow with coarse read/write scopes, and a client-side JavaScript Client API for storefront themes.
image: https://cart.com/hubfs/6316383d5bc18bb4fa6ae7a9_favicon-32x32.png
layout: provider
modified: '2026-10-06'
name: Cart.com
nav: Providers
network: true
overview: 'Cart.com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 71 APIs, including Adcodes API, Addresses API, Attribute Groups API, and 68 more. Tagged areas include Company, E-Commerce, Retail, Order Management, and Fulfillment.


  The Cart.com catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Cart.com''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 36 more developer resources.'
random_paper: 30
rate_limits:
- limit_count: 5
  name: Cart.com Rate Limits
  slug: cart-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: Cart.com API Rules
  rule_count: 48
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 3
  slug: cart-com-rules
scopes:
- name: Cart.com Scopes
  scope_count: 17
  slug: cart-com-scopes
  summary_line: 17 scopes · authorizationCode
score:
  band: strong
  composite: 54.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.35
  coverage:
    artifact_dirs: 39
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 18.2
    contract_quality: 62.6
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 76.2
  previous_composite: 54.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 71
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cart-com/cart-com-2026-08-07T163035.png
security:
- kind: authentication
  name: Cart.com Authentication
  slug: cart-com-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Cart.com Domain Security
  slug: cart-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: Create and fulfill an order on a Cart.com Online Store
  slug: cart-com-create-and-fulfill-order
  url: https://artifacts.apis.io/cart-com/skills/cart-com-create-and-fulfill-order.md
- name: Manage customers and B2B profiles on a Cart.com Online Store
  slug: cart-com-manage-customers
  url: https://artifacts.apis.io/cart-com/skills/cart-com-manage-customers.md
- name: Subscribe to Cart.com Online Store webhooks
  slug: cart-com-subscribe-to-webhooks
  url: https://artifacts.apis.io/cart-com/skills/cart-com-subscribe-to-webhooks.md
- name: Sync a product catalog into a Cart.com Online Store
  slug: cart-com-sync-catalog
  url: https://artifacts.apis.io/cart-com/skills/cart-com-sync-catalog.md
slug: cart-com
tags:
- Company
- E-Commerce
- Retail
- Order Management
- Fulfillment
- Logistics
- Marketplace
- Storefront
- Catalog
- Shipping
website: https://cart.com/
---
