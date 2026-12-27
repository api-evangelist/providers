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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 37.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 95
  human_in_the_loop: 1
  name: Shoplazza Agentic Access
  operation_count: 197
  slug: shoplazza-agentic-access
  summary_line: 197 operations · 95 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://developer.myshoplaza.com/openapi/2022-01
  baseurl_source: declared
  description: The Access API from Shoplazza — 1 operation(s) for access.
  name: Shoplazza Access API
  phrasing_intents:
  - id: get-access-scopes
    intent: List the access scopes available for OAuth
    question: Which OAuth scopes can I request when connecting an app?
  phrasing_ops: 1
  slug: shoplazza-access-api
- baseURL: https://developer.myshoplaza.com/openapi/2022-01
  baseurl_source: declared
  description: The App Proxy API from Shoplazza — 3 operation(s) for app proxy.
  name: Shoplazza App Proxy API
  phrasing_intents:
  - id: get-app-proxy-list
    intent: List app proxy routes
    question: Which app proxy routes are configured on my store?
  - id: create-app-proxy
    intent: Add an app proxy route
    question: How do I proxy requests to my own app's endpoint through the store?
  - id: app-proxy-count
    intent: Count app proxy routes
    question: How many app proxy routes are configured?
  - id: delete-app-proxy
    intent: Delete an app proxy route
    question: How do I remove an app proxy route?
  - id: app-proxy-details
    intent: Get an app proxy route
    question: What URL and path does a specific app proxy route point to?
  phrasing_ops: 5
  slug: shoplazza-app-proxy-api
- baseURL: https://developer.myshoplaza.com/openapi/2022-01
  baseurl_source: declared
  description: The Billing API API from Shoplazza — 10 operation(s) for billing api.
  name: Shoplazza Billing API
  phrasing_intents:
  - id: payment-session
    intent: Complete a payment callback
    question: How does a payment app confirm a completed payment?
  - id: notify-payment
    intent: Notify a payment status change
    question: How do I tell the store a payment failed?
  - id: creates-an-application-charge
    intent: Create a one-time application charge
    question: How do I charge a merchant a one-time fee?
  - id: application-charge-list
    intent: List one-time application charges
    question: Which one-time charges has my app made?
  - id: get-application-charge-detail
    intent: Get a one-time application charge
    question: What are the details of a one-time charge?
  - id: create-recurring-aplication-charge
    intent: Create a recurring application charge
    question: How do I charge a merchant a recurring fee?
  - id: get-recurring-application-charge-list
    intent: List recurring application charges
    question: Which subscriptions has my app charged?
  - id: get-recurring-application-charge
    intent: Get a recurring application charge
    question: What are the details of a subscription charge?
  phrasing_ops: 14
  slug: shoplazza-billing-api-api
- baseURL: https://developer.myshoplaza.com/openapi/2022-01
  baseurl_source: declared
  description: The Custom Area API from Shoplazza — 2 operation(s) for custom area.
  name: Shoplazza Custom Area API
  phrasing_intents:
  - id: get-province-list
    intent: List provinces of a country
    question: What provinces exist in a given country?
  - id: create-custom-areas
    intent: Create custom provinces
    question: How do I add a custom province to a country?
  - id: delete-custom-areas
    intent: Delete custom provinces
    question: Can I remove custom provinces I added?
  - id: get-children-areas
    intent: List child areas of a province
    question: What child areas belong to a province?
  phrasing_ops: 4
  slug: shoplazza-custom-area-api
- baseURL: https://developer.myshoplaza.com/openapi/2022-01
  baseurl_source: declared
  description: The Customer API from Shoplazza — 6 operation(s) for customer.
  name: Shoplazza Customer API
  phrasing_intents:
  - id: customer-list
    intent: List customers
    question: How do I find customers who signed up after a certain date?
  - id: create-customer
    intent: Create a customer
    question: How do I add a new customer to my store?
  - id: customer-details
    intent: Get a customer's details
    question: What are the details of a specific customer?
  - id: update-customer
    intent: Update a customer
    question: How do I change a customer's email or phone number?
  - id: customer-count
    intent: Count customers
    question: How many customers do I have in total?
  - id: get-address-list
    intent: List a customer's addresses
    question: What addresses are on file for a customer?
  - id: create-address
    intent: Add an address to a customer
    question: How do I add a shipping address for a customer?
  - id: get-address-details
    intent: Get one of a customer's addresses
    question: What are the details of a specific customer address?
  phrasing_ops: 11
  slug: shoplazza-customer-api
- baseURL: https://developer.myshoplaza.com/openapi/2022-01
  baseurl_source: declared
  description: The Data API from Shoplazza — 5 operation(s) for data.
  name: Shoplazza Data API
  phrasing_intents:
  - id: data-details
    intent: Look up a data task by ID
    question: How do I fetch the details of a specific data task?
  - id: data-count
    intent: Count data tasks
    question: How many data tasks have been processed?
  - id: data-list
    intent: List data tasks
    question: Which data tasks have been processed?
  - id: create-data
    intent: Query data for a time range
    question: How do I pull data for a specific time window?
  - id: data-analysis
    intent: Analyze data over a time range
    question: How do I get daily sales and order counts for my shop?
  phrasing_ops: 5
  slug: shoplazza-data-api
- baseURL: https://developer.myshoplaza.com/openapi/2022-01
  baseurl_source: declared
  description: The Discounts API from Shoplazza — 14 operation(s) for discounts.
  name: Shoplazza Discounts API
  phrasing_intents:
  - id: price-rule-list
    intent: List price rules
    question: Which price rules are set up for discounts?
  - id: create-price-rule
    intent: Create a price rule
    question: How do I create a new price rule?
  - id: price-rule-count
    intent: Count price rules
    question: How many price rules exist?
  - id: price-rule-detail
    intent: Get a price rule
    question: What conditions and discount does a price rule apply?
  - id: update-price-rule
    intent: Update a price rule
    question: Can I change the conditions of an existing price rule?
  - id: delete-price-rule
    intent: Delete a price rule
    question: How do I remove a price rule?
  - id: create-discount-code
    intent: Create a discount code for a price rule
    question: How do I generate a new discount code for a price rule?
  - id: get-discount-code-list
    intent: List discount codes for a price rule
    question: Which discount codes are tied to a price rule?
  phrasing_ops: 20
  slug: shoplazza-discounts-api
- baseURL: https://developer.myshoplaza.com/openapi/2022-01
  baseurl_source: declared
  description: Upload image materials to the material library and the material library operations of material
  name: Shoplazza File API
  phrasing_intents:
  - id: create-file
    intent: Upload image files to the material library
    question: How do I upload product images to the material library?
  - id: get-file-list
    intent: List files in the material library
    question: Which images are in my material library?
  - id: get-create-file-task
    intent: Check an image upload task
    question: Has my image upload task finished?
  - id: delete-file
    intent: Delete a material library file
    question: How do I remove an image from the material library?
  - id: get-file-detail
    intent: Get a material library file
    question: What are the details of a material library file?
  phrasing_ops: 5
  slug: shoplazza-file-api
- baseURL: https://developer.myshoplaza.com/openapi/2022-01
  baseurl_source: declared
  description: The Fullfillment API from Shoplazza — 5 operation(s) for fullfillment.
  name: Shoplazza Fullfillment API
  phrasing_intents:
  - id: fulfillment-list
    intent: List fulfillments for an order
    question: What has been shipped for a particular order?
  - id: create_fulfillment
    intent: Ship an order with a tracking number
    question: How do I record a shipment for an order?
  - id: fulfillment_count
    intent: Count fulfillments for an order
    question: How many fulfillments exist for an order?
  - id: fulfillment_show
    intent: Get one fulfillment
    question: What tracking number and carrier are on a specific fulfillment?
  - id: update_fulfillment
    intent: Update a fulfillment
    question: Can I change the tracking number on a fulfillment?
  - id: complete_fulfillment
    intent: Mark a fulfillment as complete
    question: How do I mark a fulfillment as complete?
  - id: cancel_fulfillment
    intent: Cancel a fulfillment
    question: Can I cancel a fulfillment that hasn't shipped yet?
  phrasing_ops: 7
  slug: shoplazza-fullfillment-api
- baseURL: https://developer.myshoplaza.com/openapi/2022-01
  baseurl_source: declared
  description: The Gift Card API from Shoplazza — 3 operation(s) for gift card.
  name: Shoplazza Gift Card API
  phrasing_intents:
  - id: authentication
    intent: Check gift card API access
    question: Is the gift card API reachable with my access token?
  - id: create-gift-card
    intent: Create a gift card
    question: How do I issue a new gift card to a customer?
  - id: get-gift-card-detail
    intent: Get a gift card's details
    question: What is the current balance and status of a gift card?
  - id: update-gift-card
    intent: Update a gift card
    question: Can I change the balance or expiry date of an existing gift card?
  - id: disable-gift-card
    intent: Disable a gift card
    question: How do I deactivate a gift card so it can't be used?
  phrasing_ops: 5
  slug: shoplazza-gift-card-api
- baseURL: https://developer.myshoplaza.com/openapi/2022-01
  baseurl_source: declared
  description: The Meta Definition API from Shoplazza — 5 operation(s) for meta definition.
  name: Shoplazza Meta Definition API
  phrasing_intents:
  - id: metafield-definition-list
    intent: List metafield definitions for a resource
    question: Which metafield definitions are defined on products?
  - id: create-metafield-definition
    intent: Create a metafield definition
    question: How do I add a new metafield definition to products?
  - id: metafield-definition-detail
    intent: Get a metafield definition
    question: What type and name does a particular metafield definition have?
  - id: update-metafield-definition
    intent: Update a metafield definition
    question: Can I rename an existing metafield definition?
  - id: delete-metafield-definition
    intent: Delete a metafield definition
    question: How do I remove a metafield definition I no longer use?
  - id: metafield-definition-count
    intent: Count metafield definitions for a resource
    question: How many metafield definitions exist for a given resource type?
  - id: metafield-definition-by-group-count
    intent: Count metafield definitions grouped by owner resource
    question: How are my metafield definitions distributed across products, variants and collections?
  phrasing_ops: 7
  slug: shoplazza-meta-definition-api
- baseURL: https://developer.myshoplaza.com/openapi/2022-01
  baseurl_source: declared
  description: The Metafield API from Shoplazza — 6 operation(s) for metafield.
  name: Shoplazza Metafield API
  phrasing_intents:
  - id: create-shop-matefield
    intent: Create a metafield on the shop
    question: How do I attach a custom field to my shop?
  - id: get-shop-metafield-list
    intent: List metafields on the shop
    question: What metafields are attached to my shop?
  - id: get-shop-metafield-details
    intent: Get a shop metafield
    question: What value is stored in one shop metafield?
  - id: update-shop-matefield
    intent: Update a shop metafield
    question: Can I change the value of an existing shop metafield?
  - id: delete-shop-metafield
    intent: Delete a shop metafield
    question: How do I remove a custom field from my shop?
  - id: get-shop-metafields-count
    intent: Count metafields on the shop
    question: How many metafields does my shop have?
  - id: get-metafield-list
    intent: List metafields on a resource
    question: What metafields are attached to a product or order?
  - id: create-matefield
    intent: Create a metafield on a resource
    question: How do I add a custom field to a product?
  phrasing_ops: 12
  slug: shoplazza-metafield-api
- baseURL: https://developer.myshoplaza.com/openapi/2022-01
  baseurl_source: declared
  description: The Order API from Shoplazza — 11 operation(s) for order.
  name: Shoplazza Order API
  phrasing_intents:
  - id: order-list
    intent: List orders
    question: Which orders were placed in a given date range?
  - id: create-order
    intent: Create an order
    question: How do I create a new order with line items and shipping?
  - id: order-details
    intent: Get an order's details
    question: What are the line items and totals on a specific order?
  - id: delete-order
    intent: Delete an order
    question: How do I delete an order?
  - id: update-order
    intent: Update an order
    question: Can I change the note or tags on an existing order?
  - id: order-details-by-number
    intent: Get an order by its number
    question: Can I look up an order by its order number instead of its ID?
  - id: order-count
    intent: Count orders
    question: How many orders were placed in a given period?
  - id: cancel-order
    intent: Cancel an order
    question: How do I cancel an order?
  phrasing_ops: 16
  slug: shoplazza-order-api
- baseURL: https://developer.myshoplaza.com/openapi/2022-01
  baseurl_source: declared
  description: The Order Risk API from Shoplazza — 4 operation(s) for order risk.
  name: Shoplazza Order Risk API
  phrasing_intents:
  - id: order-risk
    intent: Get risk scores for an order
    question: What fraud risk score does a particular order have?
  - id: order-risk-list
    intent: List risk scores for an order
    question: Which risk scores have been recorded for an order?
  - id: order-risk-detail
    intent: Get one risk score on an order
    question: What does a specific risk score on an order say?
  - id: update-order-risk
    intent: Update a risk score on an order
    question: Can I change the fraud risk score on an order?
  - id: delete-order-risk
    intent: Delete a risk score from an order
    question: Can I remove a risk score from an order?
  - id: create-order-risk
    intent: Add a risk score to an order
    question: Can I add a new fraud risk score to an order?
  phrasing_ops: 6
  slug: shoplazza-order-risk-api
- baseURL: https://developer.myshoplaza.com/openapi/2022-01
  baseurl_source: declared
  description: The Page API from Shoplazza — 4 operation(s) for page.
  name: Shoplazza Page API
  phrasing_intents:
  - id: get-page-list
    intent: List pages
    question: Which pages are in my store?
  - id: create-page
    intent: Create a page
    question: How do I add a new page to my store?
  - id: get-page-details
    intent: Get a page's details
    question: What content is on a particular page?
  - id: update-page
    intent: Update a page
    question: How do I edit an existing page?
  - id: delete-page
    intent: Delete a page
    question: How do I remove a page from my store?
  - id: count-page
    intent: Count pages
    question: How many pages are in my store?
  phrasing_ops: 6
  slug: shoplazza-page-api
- baseURL: https://developer.myshoplaza.com/openapi/2022-01
  baseurl_source: declared
  description: The Product API from Shoplazza — 21 operation(s) for product.
  name: Shoplazza Product API
  phrasing_intents:
  - id: product_list
    intent: List products
    question: Which products are in a particular collection?
  - id: create_product
    intent: Create a product
    question: How do I add a new product to my store?
  - id: product_count
    intent: Count products
    question: How many products are in my store?
  - id: product_show
    intent: Get a product
    question: What are the details of one product?
  - id: update_product
    intent: Update a product
    question: How do I change a product's title or description?
  - id: delete_product
    intent: Delete a product
    question: How do I remove a product from my store?
  - id: variant_show
    intent: Get a product variant
    question: What are the details of one product variant?
  - id: update_variant
    intent: Update a product variant
    question: How do I change a variant's price or SKU?
  phrasing_ops: 37
  slug: shoplazza-product-api
- baseURL: https://developer.myshoplaza.com/openapi/2022-01
  baseurl_source: declared
  description: The Redirect API from Shoplazza — 3 operation(s) for redirect.
  name: Shoplazza Redirect API
  phrasing_intents:
  - id: create-redirect
    intent: Create a URL redirect
    question: How do I redirect an old URL to a new one?
  - id: redirect-list
    intent: List URL redirects
    question: Which URL redirects are set up on my store?
  - id: redirect-detail
    intent: Get a URL redirect
    question: Where does a specific redirect point to?
  - id: update-redirect
    intent: Update a URL redirect
    question: How do I change where an existing redirect points?
  - id: delete-redirect
    intent: Delete a URL redirect
    question: How do I remove a redirect I no longer need?
  - id: search-redirect
    intent: Find a redirect by source URL
    question: Which redirect rule matches a given source path?
  phrasing_ops: 6
  slug: shoplazza-redirect-api
- baseURL: https://developer.myshoplaza.com/openapi/2022-01
  baseurl_source: declared
  description: The Shop API from Shoplazza — 8 operation(s) for shop.
  name: Shoplazza Shop API
  phrasing_intents:
  - id: shop-details
    intent: Get my shop's details
    question: What is my shop's name, email and domain?
  - id: update-shop
    intent: Update my shop's details
    question: How do I change my shop's name or email?
  - id: create-comment
    intent: Post a product review
    question: How do I post a star rating and comment on a product?
  - id: batch-create-comment
    intent: Post many product reviews at once
    question: Can I import a batch of product reviews in one call?
  - id: create-script-tag
    intent: Add a script tag to my shop
    question: How do I load a JavaScript snippet on my product or collection pages?
  - id: get-script-tag-list
    intent: List script tags on my shop
    question: Which script tags are installed on my shop?
  - id: update-script-tag
    intent: Replace a script tag's URL
    question: How do I change the JavaScript URL a script tag loads?
  - id: delete-script-tag
    intent: Remove a script tag
    question: How do I remove a script tag from my shop?
  phrasing_ops: 11
  slug: shoplazza-shop-api
- baseURL: https://developer.myshoplaza.com/openapi/2022-01
  baseurl_source: declared
  description: The Theme API from Shoplazza — 9 operation(s) for theme.
  name: Shoplazza Theme API
  phrasing_intents:
  - id: get-theme
    intent: Get a theme's information
    question: What are the details of a particular theme?
  - id: delete-theme
    intent: Delete a theme
    question: How do I delete a theme I no longer use?
  - id: get-default-theme
    intent: Get the published theme
    question: Which theme is currently published on my store?
  - id: get-theme-list
    intent: List store themes
    question: What themes are available on my store?
  - id: publish-theme
    intent: Publish a theme
    question: How do I make a theme live on my store?
  - id: upload-theme
    intent: Upload a theme package
    question: How do I upload a local theme package?
  - id: download-theme
    intent: Download a theme as a zip
    question: Can I download a theme as a zip file?
  - id: get-theme-doctree
    intent: Get a theme's file directory
    question: What files and folders does a theme have?
  phrasing_ops: 13
  slug: shoplazza-theme-api
- baseURL: https://developer.myshoplaza.com/openapi/2022-01
  baseurl_source: declared
  description: The Webhook API from Shoplazza — 3 operation(s) for webhook.
  name: Shoplazza Webhook API
  phrasing_intents:
  - id: webhook-list
    intent: List webhooks
    question: Which webhooks are registered on my store?
  - id: create-webhook
    intent: Create a webhook
    question: How do I get order events pushed to my server?
  - id: webhook-count
    intent: Count webhooks
    question: How many webhooks are registered?
  - id: webhook-details
    intent: Get a webhook
    question: What URL and topics does a webhook have?
  - id: update-webhook
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: delete-webhook
    intent: Delete a webhook
    question: How do I stop a webhook from firing?
  phrasing_ops: 6
  slug: shoplazza-webhook-api
artifact_total: 50
asyncapis:
- description: ''
  name: Shoplazza Webhooks
  slug: shoplazza-webhooks
collections:
- collection_type: open
  name: SPZ Admin Access API
  slug: open-shoplazza-access-api
- collection_type: open
  name: SPZ Admin Access App Proxy API
  slug: open-shoplazza-app-proxy-api
- collection_type: open
  name: SPZ Admin Access Billing API API
  slug: open-shoplazza-billing-api-api
- collection_type: open
  name: SPZ Admin Access Custom Area API
  slug: open-shoplazza-custom-area-api
- collection_type: open
  name: SPZ Admin Access Customer API
  slug: open-shoplazza-customer-api
- collection_type: open
  name: SPZ Admin Access Data API
  slug: open-shoplazza-data-api
- collection_type: open
  name: SPZ Admin Access Discounts API
  slug: open-shoplazza-discounts-api
- collection_type: open
  name: SPZ Admin Access File API
  slug: open-shoplazza-file-api
- collection_type: open
  name: SPZ Admin Access Fullfillment API
  slug: open-shoplazza-fullfillment-api
- collection_type: open
  name: SPZ Admin Access Gift Card API
  slug: open-shoplazza-gift-card-api
- collection_type: open
  name: SPZ Admin Access Meta Definition API
  slug: open-shoplazza-meta-definition-api
- collection_type: open
  name: SPZ Admin Access Metafield API
  slug: open-shoplazza-metafield-api
- collection_type: open
  name: SPZ Admin Access Order API
  slug: open-shoplazza-order-api
- collection_type: open
  name: SPZ Admin Access Order Risk API
  slug: open-shoplazza-order-risk-api
- collection_type: open
  name: SPZ Admin Access Page API
  slug: open-shoplazza-page-api
- collection_type: open
  name: SPZ Admin Access Product API
  slug: open-shoplazza-product-api
- collection_type: open
  name: SPZ Admin Access Redirect API
  slug: open-shoplazza-redirect-api
- collection_type: open
  name: SPZ Admin Access Shop API
  slug: open-shoplazza-shop-api
- collection_type: open
  name: SPZ Admin Access Theme API
  slug: open-shoplazza-theme-api
- collection_type: open
  name: SPZ Admin Access Webhook API
  slug: open-shoplazza-webhook-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.shoplazza.dev/changelog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://shoplazza.dev
- group: other
  href: https://artifacts.apis.io/shoplazza/capabilities/shoplazza-capability-edges.yml
  title: Shoplazza Business Capability Map
  type: CapabilityMap
  url: capabilities/shoplazza-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/shoplazza/overlays/shoplazza-admin-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/shoplazza-admin-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/shoplazza/security/shoplazza-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shoplazza-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.shoplazza.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://www.shoplazza.dev/docs/app/getting-started/
- group: docs
  title: ''
  type: APIReference
  url: https://www.shoplazza.dev/api/openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://www.shoplazza.dev/docs/app/getting-started/
- group: auth
  title: ''
  type: Authentication
  url: https://www.shoplazza.dev/docs/app/building-blocks/authentication/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.shoplazza.dev/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Shoplazza
- group: operate
  title: ''
  type: Support
  url: https://www.shoplazza.dev/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://helpcenter.shoplazza.com/
- group: start
  title: ''
  type: SignUp
  url: https://partners.shoplazza.com/
- group: start
  title: ''
  type: Login
  url: https://partners.shoplazza.com/partner-login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shoplazza.cn/pages/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shoplazza.cn/pages/privacy
- group: operate
  title: ''
  type: Deprecation
  url: https://www.shoplazza.dev/changelog
- group: other
  title: ''
  type: AppStore
  url: https://appstore.shoplazza.com/
- group: design
  href: https://artifacts.apis.io/shoplazza/asyncapi/shoplazza-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/shoplazza-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/shoplazza/authentication/shoplazza-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shoplazza-authentication.yml
- group: auth
  href: https://artifacts.apis.io/shoplazza/scopes/shoplazza-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/shoplazza-scopes.yml
- group: build
  href: https://artifacts.apis.io/shoplazza/packages/shoplazza-packages.yml
  title: ''
  type: Packages
  url: packages/shoplazza-packages.yml
- group: build
  href: https://artifacts.apis.io/shoplazza/packages/shoplazza-packages.yml
  title: ''
  type: SDKs
  url: packages/shoplazza-packages.yml
- group: build
  href: https://artifacts.apis.io/shoplazza/cli/shoplazza-cli.yml
  title: ''
  type: CLI
  url: cli/shoplazza-cli.yml
- group: agent
  href: https://artifacts.apis.io/shoplazza/mcp/shoplazza-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/shoplazza-mcp.yml
- group: agent
  href: https://artifacts.apis.io/shoplazza/llms/shoplazza-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shoplazza-llms.txt
- group: design
  href: https://artifacts.apis.io/shoplazza/conformance/shoplazza-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shoplazza-conformance.yml
- group: design
  href: https://artifacts.apis.io/shoplazza/errors/shoplazza-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shoplazza-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shoplazza/lifecycle/shoplazza-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/shoplazza-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/shoplazza/conventions/shoplazza-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shoplazza-conventions.yml
- group: operate
  href: https://artifacts.apis.io/shoplazza/changelog/shoplazza-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/shoplazza-changelog.yml
- group: design
  href: https://artifacts.apis.io/shoplazza/components/shoplazza-components.yml
  title: ''
  type: Components
  url: components/shoplazza-components.yml
- group: design
  href: https://artifacts.apis.io/shoplazza/data-model/shoplazza-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shoplazza-data-model.yml
- group: operate
  href: https://artifacts.apis.io/shoplazza/rate-limits/shoplazza-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shoplazza-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/shoplazza/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/shoplazza/agentic-access/shoplazza-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shoplazza-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/shoplazza/terms/shoplazza-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shoplazza-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shoplazza/privacy/shoplazza-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shoplazza-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/shoplazza/deprecation/shoplazza-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/shoplazza-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/shoplazza/eligibility/shoplazza-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shoplazza-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/shoplazza/ai-preferences/shoplazza-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/shoplazza-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/shoplazza/data-license/shoplazza-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/shoplazza-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/shoplazza/shoplazza-cli
created: '2026-07-17'
description: Shoplazza is a global e-commerce SaaS platform that lets merchants build and run online stores, and lets partners extend the platform through public apps, payment apps, storefront themes, and checkout/theme extensions. Its developer surface is the versioned REST Admin API (date-based vYYYYMM versions served under /openapi/YYYY-MM/), authorized with OAuth 2.0 access tokens and scoped permissions, plus webhooks for store events, an app billing API, App Bridge for embedded admin apps, the Shoplazza CLI, and official OAuth SDKs. Shoplazza is backed by SoftBank Vision Fund. This profile was enriched from Shoplazza's public developer documentation (shoplazza.dev) and its published OpenAPI 3.1 specification.
image: https://www.shoplazza.dev/img/logo.png
layout: provider
modified: '2026-10-06'
name: Shoplazza
nav: Providers
network: true
overview: 'Shoplazza publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Access API, App Proxy API, Billing API, and 17 more. Tagged areas include Company, Enterprise, E-Commerce, Online Store, and Retail.


  The Shoplazza catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Shoplazza''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, support, signup flow, and 38 more developer resources.'
random_paper: 28
rate_limits:
- limit_count: 4
  name: Shoplazza Rate Limits
  slug: shoplazza-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Shoplazza API Rules
  rule_count: 51
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 10
  slug: shoplazza-rules
scopes:
- name: Shoplazza Scopes
  scope_count: 29
  slug: shoplazza-scopes
  summary_line: 29 scopes
score:
  band: strong
  composite: 57.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.77
      facet: regulatory
      mean: 19.5
      score: 24.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.3
  coverage:
    artifact_dirs: 39
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 65.0
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 66.7
  previous_composite: 57.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 20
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
    score: 0.0
screenshot: https://apis.io/screenshots/shoplazza/shoplazza-2026-08-17T081837.png
security:
- kind: authentication
  name: Shoplazza Authentication
  slug: shoplazza-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: Shoplazza Domain Security
  slug: shoplazza-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 3
skills:
- name: Process Shoplazza orders (fulfill, cancel, refund)
  slug: shoplazza-fulfill-and-refund-orders
  url: https://artifacts.apis.io/shoplazza/skills/shoplazza-fulfill-and-refund-orders.md
- name: Manage Shoplazza products and variants
  slug: shoplazza-manage-products
  url: https://artifacts.apis.io/shoplazza/skills/shoplazza-manage-products.md
- name: Subscribe to Shoplazza store events with webhooks
  slug: shoplazza-subscribe-webhooks
  url: https://artifacts.apis.io/shoplazza/skills/shoplazza-subscribe-webhooks.md
slug: shoplazza
tags:
- Company
- Enterprise
- E-Commerce
- Online Store
- Retail
- Payments
- Webhook
- REST API
- Application
- Developer Platform
website: https://shoplazza.dev
---
