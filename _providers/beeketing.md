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
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: verified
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
  score: 36.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: You can query the Checkout resource to return abandoned checkouts. A checkout is considered abandoned when a customer leaves the checkout after the first page without completing their purchase
  name: Beeketing Abandoned Checkout API
  phrasing_intents:
  - id: retrieves-a-list-of-checkouts
    intent: List abandoned checkouts
    question: Which shoppers abandoned their carts?
  - id: count-checkouts
    intent: Count abandoned checkouts
    question: How many abandoned checkouts do we have?
  - id: receive-webhook-from-twilio
    intent: Handle the Twilio SMS webhook
    question: How does the SMS recovery status update when a Twilio message fails?
  - id: retrieves-a-checkout
    intent: Retrieve an abandoned checkout
    question: What's the full abandoned checkout record for a customer who left on the first page?
  - id: cancel-recovery-email
    intent: Cancel a scheduled abandoned-checkout email
    question: How do I stop the automated abandoned-checkout email from going out?
  - id: cancel-recovery-sms
    intent: Cancel a scheduled abandoned-checkout SMS
    question: How do I stop the abandoned-checkout SMS from being sent?
  - id: send-recovery-email
    intent: Send an abandoned-checkout email manually
    question: Can I resend the abandoned-checkout email myself instead of waiting for the schedule?
  - id: get-email-preview
    intent: Preview an abandoned-checkout email
    question: What would the abandoned-checkout email say for a specific checkout?
  phrasing_ops: 12
  slug: beeketing-abandoned-checkout-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The Balance API from Beeketing — 2 operation(s) for balance.
  name: Beeketing Balance API
  phrasing_intents:
  - id: charge-invoice
    intent: Charge a customer's balance
    question: How do I capture a charge against a customer's balance?
  - id: refund-balance
    intent: Refund a customer's balance
    question: How do I give a customer a refund from their balance?
  phrasing_ops: 2
  slug: beeketing-balance-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The Collect resource connects a product to a custom collection. </br></br>Collects are meant for managing the relationship between products and custom collections. For every product in a custom collec
  name: Beeketing Collect API
  phrasing_intents:
  - id: retrieve-a-list-of-collect
    intent: List product-to-collection links
    question: Which products are in a given custom collection?
  - id: create-a-collect
    intent: Add a product to a custom collection
    question: How do I put a product into a custom collection?
  - id: retrieve-a-count-of-collect
    intent: Count product-to-collection links
    question: How many product-to-collection links exist?
  - id: retrieve-a-single-collect
    intent: Get one product-to-collection link by ID
    question: What product and collection does a particular collect ID connect?
  - id: delete-a-collect
    intent: Remove a product from a collection
    question: How do I take a product out of a collection?
  phrasing_ops: 5
  slug: beeketing-collect-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The Custom Collection API from Beeketing — 3 operation(s) for custom collection.
  name: Beeketing Custom Collection API
  phrasing_intents:
  - id: retrieve-a-list-of-custom-collections
    intent: List custom product collections
    question: What custom collections have I created for my store?
  - id: retrieve-a-count-of-custom-collections
    intent: Count custom collections
    question: How many custom collections do I have?
  - id: retrieve-a-single-custom-collections
    intent: Get a custom collection by ID
    question: How do I look up one custom collection by its ID?
  - id: delete-a-custom-collection
    intent: Delete a custom collection
    question: How do I delete a custom collection I no longer need?
  - id: update-custom-collection
    intent: Create or update a custom collection
    question: How do I update an existing custom collection like Footwear?
  phrasing_ops: 5
  slug: beeketing-custom-collection-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The Customer Address API from Beeketing — 4 operation(s) for customer address.
  name: Beeketing Customer Address API
  phrasing_intents:
  - id: get-customer-addresses-by-customer-id
    intent: List a customer's addresses
    question: What shipping and billing addresses does a customer have?
  - id: create-customer-address-for-customer
    intent: Add an address to a customer
    question: How do I add a new shipping address for a customer?
  - id: delete-bulk-customer-addresses-by-customer-ids
    intent: Bulk remove a customer's addresses
    question: Can I remove several addresses from a customer at once?
  - id: get-customer-address-by-customer-id-and-address-id
    intent: Get one customer address
    question: How can I look up a single saved address on a customer?
  - id: delete-customer-address-by-customer-id-and-address-id
    intent: Remove a customer address
    question: How do I remove one saved address from a customer?
  - id: update-customer-address-for-customer
    intent: Update a customer address
    question: Can I change the postal code of an existing customer address?
  - id: set-default-customer-address-for-a-customer
    intent: Set a customer's default address
    question: Can I make one saved address the customer's default?
  phrasing_ops: 7
  slug: beeketing-customer-address-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The Customer API from Beeketing — 4 operation(s) for customer.
  name: Beeketing Customer API
  phrasing_intents:
  - id: retrieves-a-list-of-customers
    intent: List customers
    question: How do I get a list of all my customers?
  - id: creates-a-customer
    intent: Create a customer
    question: How do I add a new customer to my store?
  - id: retrieves-a-count-of-all-customers
    intent: Count all customers
    question: How many customers do I have in total?
  - id: send-invitation-email-to-customer
    intent: Invite a customer to create an account
    question: How do I send an account invite to a customer?
  - id: retrieves-a-single-customer
    intent: Retrieve a single customer
    question: Can I look up one customer's details by ID?
  - id: deletes-a-customer
    intent: Delete a customer
    question: How do I remove a customer who has no orders?
  - id: updates-a-customer
    intent: Update a customer
    question: How do I change a customer's email or phone number?
  phrasing_ops: 7
  slug: beeketing-customer-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: You can use the domain resource to view
  name: Beeketing Domain API
  phrasing_intents:
  - id: get-list-domain-of-the-shop-by-shop-id.
    intent: List a shop's connected domains
    question: Which domains are connected to my shop?
  phrasing_ops: 1
  slug: beeketing-domain-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The DraftOrder API from Beeketing — 2 operation(s) for draftorder.
  name: Beeketing Draft Order API
  phrasing_intents:
  - id: retrieves-a-list-of-draft-orders
    intent: List draft orders
    question: Which draft orders are open, sent or completed?
  - id: create-a-draft-order
    intent: Create a draft order
    question: How do I create a draft order with line items for a customer?
  - id: receive-a-single-draftorder
    intent: Get a draft order
    question: What line items and totals are on one draft order?
  - id: deletes-a-draft-order
    intent: Delete a draft order
    question: How do I delete a draft order I no longer need?
  - id: update-a-draft-order
    intent: Update a draft order
    question: How do I change the details of an existing draft order?
  phrasing_ops: 5
  slug: beeketing-draftorder-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: You can use the Fulfillment resource to view, create, modify, or delete an order's fulfillment. </br></br>A fulfillment represents a group of one or more items in an order
  name: Beeketing Fulfillment API
  phrasing_intents:
  - id: retrieves-fulfillments-associated-with-an-order
    intent: List fulfillments for an order
    question: Which fulfillments have been created for a given order?
  - id: create-fulfillment
    intent: Create a fulfillment for an order
    question: How do I record that an order's items have been shipped?
  - id: retrieves-a-count-of-fulfillments-associated-with-a-specific-order
    intent: Count fulfillments for an order
    question: How many fulfillments does an order have?
  - id: retrieves-fulfillment
    intent: Get a single order fulfillment
    question: Can I look up one specific fulfillment by its ID?
  - id: update-fulfillment
    intent: Update an order fulfillment
    question: Can I change the tracking details on an existing fulfillment?
  - id: cancel-a-fulfillment
    intent: Cancel an order fulfillment
    question: How do I cancel a fulfillment that shouldn't go out anymore?
  - id: complete-a-fulfillment
    intent: Mark an order fulfillment as complete
    question: How do I mark a fulfillment as complete once it has shipped?
  - id: mark-a-fulfillment-as-open
    intent: Move a pending fulfillment to open
    question: How do I transition a pending fulfillment to open?
  phrasing_ops: 8
  slug: beeketing-fulfillment-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The FulfillmentService API from Beeketing — 2 operation(s) for fulfillmentservice.
  name: Beeketing Fulfillment Service API
  phrasing_intents:
  - id: receive-a-list-of-all-fulfillmentservices
    intent: List fulfillment services
    question: Which fulfillment services are available to my app?
  - id: create-a-new-fulfillmentservices
    intent: Create a fulfillment service
    question: How do I add a new fulfillment service for my app?
  - id: receive-a-single-fulfillmentservices
    intent: Get a fulfillment service
    question: What are the details of one fulfillment service?
  - id: remove-a-fulfillmentservice-from-the-database
    intent: Delete a fulfillment service
    question: How do I remove a fulfillment service from my app?
  - id: modify-an-existing-fulfillmentservice
    intent: Update a fulfillment service
    question: How do I rename or change an existing fulfillment service?
  phrasing_ops: 5
  slug: beeketing-fulfillmentservice-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The Metafield API from Beeketing — 3 operation(s) for metafield.
  name: Beeketing Metafield API
  phrasing_intents:
  - id: retrieves-meta-fields
    intent: List metafields on a resource
    question: Can I list all metafields on a product or order?
  - id: create-meta-field
    intent: Create a metafield
    question: How do I add a custom metafield to a product?
  - id: counts-meta-fields
    intent: Count metafields on a resource
    question: How many metafields exist on a product?
  - id: retrieves-specific-meta-field
    intent: Get a metafield by ID
    question: How do I read one metafield on a product?
  - id: delete-meta-field
    intent: Delete a metafield
    question: How do I remove a metafield from a product?
  - id: update-meta-field
    intent: Update a metafield on a product
    question: How do I change a metafield's value on a product?
  phrasing_ops: 6
  slug: beeketing-metafield-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: An order is a customer's completed request to purchase one or more products from a shop. An order is created when a customer completes the checkout process, during which time they provide an email add
  name: Beeketing Order API
  phrasing_intents:
  - id: retrieves-a-list-of-orders
    intent: List orders
    question: Which orders have a chargeback deadline before a certain date?
  - id: creates-an-order
    intent: Create an order
    question: Can I create an order through the API without collecting payment?
  - id: retrieves-an-order-count
    intent: Count orders
    question: How many orders have a chargeback status of open?
  - id: retrieves-a-specific-order
    intent: Retrieve an order
    question: How do I look up one order by its ID?
  - id: deletes-an-order
    intent: Delete an order
    question: How do I delete a test order by its ID?
  - id: updates-an-order
    intent: Update an existing order
    question: How do I change the financial status on an order that already exists?
  - id: adjust-order
    intent: Adjust an order's line items
    question: Can I add a custom line item to an order?
  - id: cancel-specific-order
    intent: Cancel an order and issue a refund
    question: How do I cancel an order and refund the customer?
  phrasing_ops: 9
  slug: beeketing-order-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The Page API from Beeketing — 3 operation(s) for page.
  name: Beeketing Page API
  phrasing_intents:
  - id: retrieves-a-list-pages-of-a-shop-id
    intent: List all pages
    question: What pages exist on my shop?
  - id: create-a-page
    intent: Create a page
    question: How do I add a new page to my shop?
  - id: retrieves-a-list-pages-of-a-shop-id-with-package-is-plusbase
    intent: List pages from the PlusBase package
    question: Which pages does the PlusBase package return?
  - id: retrieves-a-specific-page
    intent: Get a page
    question: How do I fetch one page by ID?
  - id: delete-a-specific-page
    intent: Delete a page
    question: How do I delete a page from my shop?
  - id: update-a-page
    intent: Update a page
    question: How do I edit an existing page?
  phrasing_ops: 6
  slug: beeketing-page-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The Payment Simulator API from Beeketing — 4 operation(s) for payment simulator.
  name: Beeketing Payment Simulator API
  phrasing_intents:
  - id: post-redirect-handler
    intent: Send a payment redirect to the simulator
    question: How do I send a payment redirect to the payment simulator?
  - id: capture,-refund-or-void-handler
    intent: Capture, refund or void a simulated transaction
    question: How do I capture a payment through the payment simulator?
  - id: check-credential-handler
    intent: Check payment simulator credentials
    question: How do I verify my payment simulator credentials?
  - id: get-transaction-handler
    intent: Get a simulated transaction
    question: What is the status of a simulated transaction?
  phrasing_ops: 4
  slug: beeketing-payment-simulator-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: PhubOrderApi
  name: Beeketing Phub Order API
  phrasing_intents:
  - id: import-order-via-api
    intent: Import an order from Phub
    question: How do I import an order from Phub into my shop?
  - id: get-phub-order-import-by-id
    intent: Get a Phub order import
    question: What line items and shipping address did a Phub order import have?
  - id: update-import-order-via-api
    intent: Update a Phub order import
    question: Can I correct the shipping address on a Phub order import?
  phrasing_ops: 3
  slug: beeketing-phuborderapi-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The PriceRule API from Beeketing — 3 operation(s) for pricerule.
  name: Beeketing Price Rule API
  phrasing_intents:
  - id: create-price-rule
    intent: Create a price rule
    question: How do I create a discount that applies to a collection of products?
  - id: counts-all-price-rules
    intent: Count price rules
    question: How many price rules are set up in my store?
  - id: retrieves-a-single-price-rule
    intent: Get a price rule by ID
    question: How do I look up the details of one price rule?
  - id: delete-a-single-price-rule
    intent: Delete a price rule
    question: How do I remove a price rule entirely?
  - id: updates-a-single-price-rule
    intent: Update the title of a price rule
    question: Can I change the title of a price rule?
  phrasing_ops: 5
  slug: beeketing-pricerule-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The Product resource lets you update and create products in a merchant's store. You can use product variants with the Product resource to create or update different versions of the same product. You c
  name: Beeketing Product API
  phrasing_intents:
  - id: get-all-products
    intent: List products in the store
    question: Which products are in my store?
  - id: delete-multi-products
    intent: Delete several products at once
    question: Can I delete multiple products and their variants and images in one call?
  - id: create-a-product
    intent: Create a product
    question: How do I add a new product to my store?
  - id: patch-multiple-product
    intent: Update several products at once
    question: Can I change the title of many products in one request?
  - id: get-products-by-collection-id
    intent: List products in a collection
    question: Which products are in a particular collection?
  - id: get-count-of-all-products
    intent: Count the products in the store
    question: How many products do I have in total?
  - id: get-all-tag-of-product-in-shop
    intent: List product tags
    question: What tags are used on my products?
  - id: get-all-types-of-products-in-shop
    intent: List product types
    question: What product types exist in my store?
  phrasing_ops: 15
  slug: beeketing-product-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The Product Image API from Beeketing — 3 operation(s) for product image.
  name: Beeketing Product Image API
  phrasing_intents:
  - id: get-all-images-of-a-product
    intent: List all images of a product
    question: What images are attached to a product?
  - id: create-a-product-image
    intent: Upload an image to a product
    question: How do I add a new image to a product?
  - id: update-multi-product-images-for-multi-variants
    intent: Add images to a product's variants
    question: How do I upload images for all of a product's variants at once?
  - id: get-count-of-all-images-of-a-product
    intent: Count a product's images
    question: How many images does a product have?
  - id: get-detail-of-an-image-of-a-product
    intent: Get one product image
    question: What are the details of a specific product image?
  - id: delete-a-product-image
    intent: Delete a product image
    question: How do I remove an image from a product?
  - id: update-a-product-image
    intent: Update a product image
    question: How do I change the alt text or position of a product image?
  phrasing_ops: 7
  slug: beeketing-product-image-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: A variant can be added to a Product resource to represent one version of a product with several options. The Product resource will have a variant for every possible combination of its options. Each pr
  name: Beeketing Product Variant API
  phrasing_intents:
  - id: get-all-variants-of-a-product
    intent: List a product's variants
    question: What variants exist for a product?
  - id: create-a-variant-of-a-product
    intent: Add a variant to a product
    question: How do I add a new variant to a product?
  - id: get-count-of-all-variants-of-a-product
    intent: Count a product's variants
    question: What's the total variant count for a product, without listing them all?
  - id: delete-a-variant-of-product
    intent: Delete a product variant
    question: How do I remove a variant from a product?
  - id: get-detail-of-a-variant
    intent: Get a product variant by ID
    question: What title and price does a variant have?
  - id: update-a-variant-of-a-product
    intent: Update a variant's title and price
    question: How do I change a variant's title or price?
  phrasing_ops: 6
  slug: beeketing-product-variant-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The Redirect API from Beeketing — 2 operation(s) for redirect.
  name: Beeketing Redirect API
  phrasing_intents:
  - id: retrieves-a-list-redirects-of-a-shop-id
    intent: List URL redirects in a shop
    question: What URL redirects are set up in my shop right now?
  - id: delete-redirects-by-ids
    intent: Delete multiple redirects in bulk
    question: Can I delete several redirects at once instead of one by one?
  - id: create-a-redirect
    intent: Create a URL redirect
    question: How do I add a new redirect from an old URL to a new page in my shop?
  - id: retrieves-a-specific-redirect
    intent: Get a single redirect by ID
    question: What are the details of one specific redirect in my shop?
  - id: delete-a-specific-redirect
    intent: Delete a single redirect by ID
    question: How do I remove one redirect from my shop?
  - id: update-a-redirect
    intent: Update an existing redirect
    question: How do I change where an existing redirect points?
  phrasing_ops: 6
  slug: beeketing-redirect-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: There are two major parts to a refund:</br>- A record of money returned to the customer</br>- The line items included in the refund, along with restocking instructions</br></br>Before you create a ref
  name: Beeketing Refund API
  phrasing_intents:
  - id: retrieves-a-list-of-refunds-for-an-order
    intent: List refunds on an order
    question: What refunds have already been issued against an order?
  - id: create-the-refund
    intent: Issue a refund on an order
    question: How do I refund money to a customer on an order?
  - id: calculate-the-refund
    intent: Calculate a refund before issuing it
    question: How do I figure out the exact transactions a refund will cover?
  - id: retrieve-a-specific-refund
    intent: Get one refund on an order
    question: What are the details of a single refund on an order?
  phrasing_ops: 4
  slug: beeketing-refund-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The ScriptTag API from Beeketing — 2 operation(s) for scripttag.
  name: Beeketing Script Tag API
  phrasing_intents:
  - id: retrieves-a-list-of-script_tags
    intent: List script tags
    question: Which script tags are installed on my store?
  - id: create-script_tag
    intent: Install a script tag
    question: How do I add a script tag to my store?
  - id: get-script_tag-by-id
    intent: Get a script tag
    question: What URL and handle does a script tag have?
  - id: delete-script_tag-by-id
    intent: Remove a script tag
    question: How do I uninstall a script tag?
  - id: update-script_tag
    intent: Update a script tag
    question: How do I change the source of an existing script tag?
  phrasing_ops: 5
  slug: beeketing-scripttag-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The Shop API from Beeketing — 1 operation(s) for shop.
  name: Beeketing Shop API
  phrasing_intents:
  - id: retrieves-the-shop's-configuration
    intent: Get the shop's configuration
    question: What is my shop's configuration?
  phrasing_ops: 1
  slug: beeketing-shop-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The SmartCollection API from Beeketing — 3 operation(s) for smartcollection.
  name: Beeketing Smart Collection API
  phrasing_intents:
  - id: retrieve-a-list-of-smart-collections
    intent: List smart collections
    question: What smart collections exist in my store?
  - id: retrieve-a-count-of-smart-collections
    intent: Count smart collections
    question: How many smart collections are in my store?
  - id: retrieve-a-single-smart-collections
    intent: Get a smart collection
    question: How do I view one smart collection's rules?
  - id: delete-a-smart-collection
    intent: Remove a smart collection
    question: How do I delete a smart collection?
  phrasing_ops: 4
  slug: beeketing-smartcollection-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: There are two major parts to a refund:</br>- A record of money returned to the customer</br>- The line items included in the refund, along with restocking instructions</br></br>Before you create a ref
  name: Beeketing Transaction API
  phrasing_intents:
  - id: retrieves-a-list-of-transactions
    intent: List an order's transactions
    question: What transactions have been posted against an order?
  - id: creates-a-transaction-for-an-order
    intent: Create a transaction for an order
    question: How do I record a new payment transaction against an order?
  - id: retrieves-a-count-of-an-order's-transactions
    intent: Count an order's transactions
    question: How many transactions does an order have?
  - id: retrieves-a-specific-transaction
    intent: Retrieve a single order transaction
    question: What amount and status does one particular transaction on an order have?
  phrasing_ops: 4
  slug: beeketing-transaction-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The Webhook API from Beeketing — 2 operation(s) for webhook.
  name: Beeketing Webhook API
  phrasing_intents:
  - id: retrieves-a-list-of-webhooks
    intent: List webhook subscriptions in a store
    question: Which webhook subscriptions are set up on my ShopBase store?
  - id: create-webhook
    intent: Create a webhook subscription
    question: How do I subscribe to a store event by creating a new webhook?
  - id: get-webhook-by-id
    intent: Retrieve a single webhook by ID
    question: What are the details of one specific webhook subscription?
  - id: delete-webhook-by-id
    intent: Delete a webhook subscription
    question: How do I remove a webhook I no longer need?
  - id: update-webhook
    intent: Update an existing webhook subscription
    question: How do I change the topic or address of a webhook I already created?
  phrasing_ops: 5
  slug: beeketing-webhook-api
- baseURL: https://{shop}.onshopbase.com/admin
  baseurl_source: declared
  description: The Discount Code API from Beeketing — 3 operation(s) for discount code.
  name: Beeketing Discount Code API
  phrasing_intents:
  - id: retrieves-price-rules
    intent: List discount code price rules
    question: What discount price rules do I have set up?
  - id: get-a-list-discount-code
    intent: List discount codes in a price rule
    question: Which coupon codes are issued under a given price rule?
  - id: create-a-discount-code
    intent: Create a discount code
    question: How do I generate a new coupon code for a price rule?
  - id: get-a-discount-code
    intent: Get a single discount code
    question: What does one discount code look like, and how many times has it been redeemed?
  - id: delete-a-discount-code
    intent: Delete a discount code
    question: Can I remove a discount code I issued by mistake?
  - id: update-a-discount-code
    intent: Change the code of a discount
    question: Can I change the text of a coupon code I already created?
  phrasing_ops: 6
  slug: beeketing-discount-code-api
artifact_total: 41
asyncapis:
- description: ''
  name: Beeketing Webhooks
  slug: beeketing-webhooks
common:
- group: other
  href: https://artifacts.apis.io/beeketing/capabilities/beeketing-capability-edges.yml
  title: Beeketing Business Capability Map
  type: CapabilityMap
  url: capabilities/beeketing-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://opencommercegroup.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.shopbase.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.shopbase.com
- group: docs
  title: ''
  type: APIReference
  url: https://api-doc.shopbase.com
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.shopbase.com/build-an-app/making-your-first-request.md
- group: operate
  title: ''
  type: Support
  url: https://help.shopbase.com/en/
- group: company
  title: ''
  type: Blog
  url: https://www.shopbase.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/beeketing
- group: commercial
  title: ''
  type: Pricing
  url: https://www.shopbase.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://accounts.shopbase.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://accounts.shopbase.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shopbase.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shopbase.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://www.shopbasestatus.com
- group: auth
  href: https://artifacts.apis.io/beeketing/authentication/beeketing-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beeketing-authentication.yml
- group: auth
  href: https://artifacts.apis.io/beeketing/scopes/beeketing-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/beeketing-scopes.yml
- group: design
  href: https://artifacts.apis.io/beeketing/asyncapi/beeketing-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/beeketing-webhooks.yml
- group: operate
  href: https://artifacts.apis.io/beeketing/rate-limits/beeketing-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/beeketing-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/beeketing/errors/beeketing-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/beeketing-problem-types.yml
- group: design
  href: https://artifacts.apis.io/beeketing/conventions/beeketing-conventions.yml
  title: ''
  type: Conventions
  url: conventions/beeketing-conventions.yml
- group: design
  href: https://artifacts.apis.io/beeketing/lifecycle/beeketing-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/beeketing-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/beeketing/sandbox/beeketing-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/beeketing-sandbox.yml
- group: design
  href: https://artifacts.apis.io/beeketing/components/beeketing-components.yml
  title: ''
  type: Components
  url: components/beeketing-components.yml
- group: design
  href: https://artifacts.apis.io/beeketing/conformance/beeketing-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beeketing-conformance.yml
- group: auth
  href: https://artifacts.apis.io/beeketing/security/beeketing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beeketing-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/beeketing/llms/beeketing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beeketing-llms.txt
- group: docs
  href: https://artifacts.apis.io/beeketing/openapi/_original/beeketing-shopbase-admin-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/beeketing-shopbase-admin-openapi.json
- group: other
  href: https://artifacts.apis.io/beeketing/overlays/beeketing-shopbase-admin-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/beeketing-shopbase-admin-overlay.yaml
- group: design
  href: https://artifacts.apis.io/beeketing/data-model/beeketing-data-model.yml
  title: ''
  type: DataModel
  url: data-model/beeketing-data-model.yml
- group: build
  href: https://artifacts.apis.io/beeketing/packages/beeketing-packages.yml
  title: ''
  type: Packages
  url: packages/beeketing-packages.yml
- group: build
  href: https://artifacts.apis.io/beeketing/cli/beeketing-cli.yml
  title: ''
  type: CLI
  url: cli/beeketing-cli.yml
- group: commercial
  href: https://artifacts.apis.io/beeketing/plans/beeketing-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/beeketing-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/beeketing/changelog/beeketing-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/beeketing-changelog.yml
- group: agent
  href: https://artifacts.apis.io/beeketing/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://updates.shopbase.com/
- group: operate
  title: ''
  type: Roadmap
  url: https://ideas.shopbase.com/
created: '2026-07-17'
description: 'Beeketing began as a Vietnam-founded e-commerce marketing startup (backed by 500 Global) that built conversion-optimization apps for Shopify and other online stores, and evolved into OpenCommerce Group — the operator of ShopBase, a cross-border commerce platform serving 100,000+ merchants across 195 countries alongside PrintBase and PlusBase. The developer surface is the ShopBase Developer Platform: a Shopify-style REST Admin API (plus a GraphQL Admin API) for building public and private apps, themes, and payment gateways. It is secured with OAuth 2.0 authorization-code flow (public apps) or HTTP Basic auth (private apps), scoped with granular access scopes, and supports webhooks, leaky-bucket rate limiting, an app/theme store, and a Storefront SDK. A machine-readable contract is published: a Swagger 2.0 document of 97 paths, 153 operations and 268 definitions, served at https://api-doc.shopbase.com/public-swagger.json and rendered with ReDoc.'
finops:
- has_sources: true
  method: derived
  name: Beeketing Finops
  primary_unit: store
  service_category: ''
  slug: beeketing-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/beeketing.png
layout: provider
modified: '2026-09-16'
name: Beeketing
nav: Providers
network: true
overview: 'Beeketing publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 27 APIs, including Abandoned Checkout API, Balance API, Collect API, and 24 more. Tagged areas include Company, E-Commerce, Cross-Border Commerce, Marketing, and Shopify Apps.


  The Beeketing catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Beeketing''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 30 more developer resources.'
plans:
- name: Beeketing Plans Pricing
  plan_count: 7
  slug: beeketing-plans-pricing
- name: Beeketing Price Estimates
  plan_count: 0
  slug: beeketing-price-estimates
random_paper: 22
rate_limits:
- limit_count: 2
  name: Beeketing Rate Limits
  slug: beeketing-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Beeketing API Rules
  rule_count: 60
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 14
  slug: beeketing-rules
scopes:
- name: Beeketing Scopes
  scope_count: 24
  slug: beeketing-scopes
  summary_line: 24 scopes · authorizationCode
score:
  band: strong
  composite: 60.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.77
      facet: regulatory
      mean: 19.5
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 58.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.71
  coverage:
    artifact_dirs: 37
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 60.7
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 45.2
  previous_composite: 60.7
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 27
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/beeketing/beeketing-2026-07-25T202630.png
security:
- kind: authentication
  name: Beeketing Authentication
  slug: beeketing-authentication
  summary_line: oauth2/http/apiKey · 5 schemes
- kind: domain-security
  name: Beeketing Domain Security
  slug: beeketing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: beeketing-fulfill-an-order
  slug: beeketing-fulfill-an-order
  url: https://artifacts.apis.io/beeketing/skills/beeketing-fulfill-an-order.md
- name: beeketing-manage-webhooks
  slug: beeketing-manage-webhooks
  url: https://artifacts.apis.io/beeketing/skills/beeketing-manage-webhooks.md
- name: beeketing-recover-abandoned-checkouts
  slug: beeketing-recover-abandoned-checkouts
  url: https://artifacts.apis.io/beeketing/skills/beeketing-recover-abandoned-checkouts.md
- name: beeketing-refund-an-order
  slug: beeketing-refund-an-order
  url: https://artifacts.apis.io/beeketing/skills/beeketing-refund-an-order.md
- name: beeketing-sync-product-catalog
  slug: beeketing-sync-product-catalog
  url: https://artifacts.apis.io/beeketing/skills/beeketing-sync-product-catalog.md
slug: beeketing
tags:
- Company
- E-Commerce
- Cross-Border Commerce
- Marketing
- Shopify Apps
- REST API
- OAuth
- Webhook
- Themes
- Payments
- Authentication
website: https://opencommercegroup.com
---
