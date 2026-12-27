---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.tryoto.com/rest/v2
  baseurl_source: declared
  description: The Account API from OTO Global — 4 operation(s) for account.
  name: OTO Global Account API
  phrasing_intents:
  - id: accountInfo
    intent: Get my account profile and balance
    question: What subscription package am I on and how much credit remains?
  - id: buyCredit
    intent: Buy credit to top up my account
    question: How do I top up my OTO account balance with more credit?
  - id: requestMobileVerification
    intent: Request a phone verification code
    question: How do I send a verification code to a seller's phone?
  - id: verifyMobileNumber
    intent: Verify a phone number with an OTP
    question: How do I confirm a phone number with the code I received?
  phrasing_ops: 4
  slug: oto-global-account-api
- baseURL: https://api.tryoto.com/rest/v2
  baseurl_source: declared
  description: 'You need your refresh_token for authorization. You can obtain your token from the UI by following these steps: Go to Settings → API Integrations . Click the Connect button to activate your Refresh Tok'
  name: OTO Global Authorization API
  phrasing_intents:
  - id: refreshToken
    intent: Get a new access token from a refresh token
    question: How do I get a fresh access token before mine expires?
  - id: healthCheck
    intent: Check the system health
    question: Is the system up and responding right now?
  phrasing_ops: 2
  slug: oto-global-authorization-api
- baseURL: https://api.tryoto.com/rest/v2
  baseurl_source: declared
  description: The Brands API from OTO Global — 2 operation(s) for brands.
  name: OTO Global Brands API
  phrasing_intents:
  - id: getBrandList
    intent: List brands (client stores)
    question: Which brands or client stores are registered on my account?
  - id: createBrand
    intent: Add a new brand (client store)
    question: How do I register a new brand or client store in OTO?
  phrasing_ops: 2
  slug: oto-global-brands-api
- baseURL: https://api.tryoto.com/rest/v2
  baseurl_source: declared
  description: The Carrier Integrations API from OTO Global — 10 operation(s) for carrier integrations.
  name: OTO Global Carrier Integrations API
  phrasing_intents:
  - id: getDeliveryEstimation
    intent: Estimate a delivery date
    question: When will my shipment arrive, based on the carrier's SLA?
  - id: aiEstimatedDeliveryDates
    intent: Get AI-predicted delivery dates
    question: Can AI predict pickup and delivery dates from operational data?
  - id: checkCoverage
    intent: Check if a location is in coverage
    question: Is a given latitude and longitude within my delivery coverage?
  - id: availableCities
    intent: List cities covered for delivery
    question: Which cities can I deliver to with my active delivery companies?
  - id: availableTimeslots
    intent: List delivery time slots
    question: What delivery time slots are available for a courier?
  - id: dcList
    intent: List integrated delivery companies
    question: Which delivery companies are integrated with OTO?
  - id: dcConfig
    intent: Get a delivery company's configuration template
    question: What account credentials does a delivery company need before I can activate it?
  - id: dcActivation
    intent: Activate a delivery company
    question: How do I activate a delivery company using my configuration settings?
  phrasing_ops: 10
  slug: oto-global-carrier-integrations-api
- baseURL: https://api.tryoto.com/rest/v2
  baseurl_source: declared
  description: The Customer Notifications API from OTO Global — 1 operation(s) for customer notifications.
  name: OTO Global Customer Notifications API
  phrasing_intents:
  - id: customernotifications
    intent: Get customer notifications for an order
    question: What customer notifications were generated for an order?
  phrasing_ops: 1
  slug: oto-global-customer-notifications-api
- baseURL: https://api.tryoto.com/rest/v2
  baseurl_source: declared
  description: The Marketplace API from OTO Global — 2 operation(s) for marketplace.
  name: OTO Global Marketplace API
  phrasing_intents:
  - id: register
    intent: Register a vendor at OTO
    question: How do I create an OTO account for one of my marketplace's vendors?
  - id: clientInfo
    intent: Look up a registered vendor's details
    question: How do I retrieve the details of a vendor I already registered on OTO?
  - id: getClientInfo
    intent: Get a vendor's account status
    question: When does my vendor's account expire and how much credit is left?
  phrasing_ops: 3
  slug: oto-global-marketplace-api
- baseURL: https://api.tryoto.com/rest/v2
  baseurl_source: declared
  description: The National Address API from OTO Global — 1 operation(s) for national address.
  name: OTO Global National Address API
  phrasing_intents:
  - id: getNationalAddressFromShortCode
    intent: Look up a national address from its short code
    question: How do I expand a national address short code into the full address?
  phrasing_ops: 1
  slug: oto-global-national-address-api
- baseURL: https://api.tryoto.com/rest/v2
  baseurl_source: declared
  description: The Orders API from OTO Global — 9 operation(s) for orders.
  name: OTO Global Orders API
  phrasing_intents:
  - id: createOrder
    intent: Create an order
    question: How do I create a new order through the OTO API?
  - id: updateOrder
    intent: Update order details before shipment
    question: Can I edit an order's customer or delivery option before a shipment exists?
  - id: updateOrderStatus
    intent: Change an order's status manually
    question: Can I mark orders as delivered or returned when they have no shipment?
  - id: cancelOrder
    intent: Cancel an order
    question: Can I cancel an order that already has a shipment?
  - id: orders
    intent: List my orders
    question: Which orders have I created in OTO?
  - id: holdOrder
    intent: Place an order on hold
    question: Can I pause an order while I verify the customer's payment?
  - id: unHoldOrder
    intent: Release a held order
    question: How do I resume processing an order that was on hold?
  - id: orderDetails
    intent: Get an order's details, status and history
    question: What is the status and history of a specific order?
  phrasing_ops: 9
  slug: oto-global-orders-api
- baseURL: https://api.tryoto.com/rest/v2
  baseurl_source: declared
  description: The OTO FLEX API from OTO Global — 2 operation(s) for oto flex.
  name: OTO Global OTO FLEX API
  phrasing_intents:
  - id: assignDriver
    intent: Assign a driver to shipments
    question: How do I assign a driver to several orders at once?
  - id: trackDriver
    intent: Track a driver's location in real time
    question: Can I get GPS updates for a driver's location while an order is in transit?
  phrasing_ops: 2
  slug: oto-global-oto-flex-api
- baseURL: https://api.tryoto.com/rest/v2
  baseurl_source: declared
  description: The Pickup Locations API from OTO Global — 3 operation(s) for pickup locations.
  name: OTO Global Pickup Locations API
  phrasing_intents:
  - id: createPickupLocation
    intent: Register a new pickup location
    question: How do I add a new pickup point to my shipping network?
  - id: updatePickupLocation
    intent: Edit an existing pickup location
    question: How do I correct the details of a pickup location I already registered?
  - id: getPickupLocationList
    intent: List pickup locations
    question: Which pickup locations were added in a date range?
  phrasing_ops: 3
  slug: oto-global-pickup-locations-api
- baseURL: https://api.tryoto.com/rest/v2
  baseurl_source: declared
  description: The Products API from OTO Global — 5 operation(s) for products.
  name: OTO Global Products API
  phrasing_intents:
  - id: createProduct
    intent: Add a new product to the catalog
    question: How do I add a new product to my catalog with its SKU and price?
  - id: productList
    intent: List products in the inventory
    question: What products are in my inventory, with their SKUs and barcodes?
  - id: addBox
    intent: Create a new box with dimensions
    question: How do I define a brand-new box type with its length, width and height?
  - id: updateBox
    intent: Change an existing box's dimensions
    question: Can I change the size of a box I already defined?
  - id: getBox
    intent: List all boxes
    question: What boxes do I have in my account?
  phrasing_ops: 5
  slug: oto-global-products-api
- baseURL: https://api.tryoto.com/rest/v2
  baseurl_source: declared
  description: The Return Shipments API from OTO Global — 4 operation(s) for return shipments.
  name: OTO Global Return Shipments API
  phrasing_intents:
  - id: createReturnShipment
    intent: Create a return order for a delivered order
    question: How do I start a return for an order that was already delivered?
  - id: getReturnLink
    intent: Get a return request link for a customer
    question: Can I give my customer a link to request a return themselves?
  - id: getReturnDetails
    intent: Get details of a reverse shipment
    question: What return reason and items are recorded on a reverse shipment?
  - id: triggerReturnSms
    intent: Send a return confirmation SMS
    question: Can I send an SMS to the customer when a return is requested?
  phrasing_ops: 4
  slug: oto-global-return-shipments-api
- baseURL: https://api.tryoto.com/rest/v2
  baseurl_source: declared
  description: The Sales Channels API from OTO Global — 3 operation(s) for sales channels.
  name: OTO Global Sales Channels API
  phrasing_intents:
  - id: getSalesChannelsList
    intent: List sales channels available for integration
    question: Which sales channels can I connect my store to?
  - id: getSalesChannelConfig
    intent: Get the configuration template for a sales channel
    question: What credentials does a sales channel need to activate?
  - id: salesChannelActivation
    intent: Activate a sales channel
    question: How do I activate a sales channel for my OTO account?
  phrasing_ops: 3
  slug: oto-global-sales-channels-api
- baseURL: https://api.tryoto.com/rest/v2
  baseurl_source: declared
  description: The Shipments API from OTO Global — 2 operation(s) for shipments.
  name: OTO Global Shipments API
  phrasing_intents:
  - id: createShipment
    intent: Create a shipment for an order
    question: How do I create a shipment for an order?
  - id: cancelShipment
    intent: Cancel a shipment
    question: Can I cancel a shipment that has already been picked up?
  phrasing_ops: 2
  slug: oto-global-shipments-api
- baseURL: https://api.tryoto.com/rest/v2
  baseurl_source: declared
  description: The Shipping Label(AWB) API from OTO Global — 1 operation(s) for shipping label(awb).
  name: OTO Global Shipping Label(AWB) API
  phrasing_intents:
  - id: orderId
    intent: Get a print URL for an air waybill
    question: How do I get a print link for an air waybill?
  phrasing_ops: 1
  slug: oto-global-shipping-label-awb-api
- baseURL: https://api.tryoto.com/rest/v2
  baseurl_source: declared
  description: The Shipping Prices API from OTO Global — 4 operation(s) for shipping prices.
  name: OTO Global Shipping Prices API
  phrasing_intents:
  - id: checkOTODeliveryFee
    intent: Calculate OTO's shipping price
    question: How much would OTO charge to ship a package from one city to another?
  - id: checkDeliveryFee
    intent: Quote contract-based delivery prices by route
    question: What would my negotiated contract rate be for sending a package between two cities?
  - id: getDeliveryFee
    intent: Get shipping fees for an existing order
    question: What shipping rates does each delivery company offer for an order I already created?
  - id: getDeliveryOptions
    intent: Check delivery coverage for a city or order
    question: Is my city covered by my active delivery company contracts?
  phrasing_ops: 4
  slug: oto-global-shipping-prices-api
- baseURL: https://api.tryoto.com/rest/v2
  baseurl_source: declared
  description: The Stock Management API from OTO Global — 8 operation(s) for stock management.
  name: OTO Global Stock Management API
  phrasing_intents:
  - id: updateStockQuantity
    intent: Adjust or set stock quantity for a SKU
    question: How do I add or remove units from a product's stock on hand?
  - id: checkInventoryStock
    intent: Check on-hand and forecasted stock for a SKU
    question: Is a particular product in stock at my pickup locations?
  - id: checkGlobalStock
    intent: Get total stock across all locations
    question: What is the total stock of a SKU across every location?
  - id: createInventoryOrder
    intent: Create an inbound or outbound inventory order
    question: How do I move bulk items into or out of a warehouse in OTO?
  - id: updatePackingStatus
    intent: Mark an order as packed or picked
    question: How do I record that an order has been picked or packed?
  - id: getPackingOrders
    intent: List orders ready for pick and pack
    question: Which orders are waiting to be picked and packed in my warehouse?
  - id: availableStoresForPickup
    intent: Find stores holding items for pickup
    question: Which store has the items I want to pick up?
  - id: availableCitiesForPickup
    intent: List cities where in-store pickup is supported
    question: In which cities can customers pick up their orders?
  phrasing_ops: 8
  slug: oto-global-stock-management-api
- baseURL: https://api.tryoto.com/rest/v2
  baseurl_source: declared
  description: The Tracking API from OTO Global — 3 operation(s) for tracking.
  name: OTO Global Tracking API
  phrasing_intents:
  - id: orderStatus
    intent: Check an order's current status
    question: Where is my order right now and has it been picked up or delivered?
  - id: orderHistory
    intent: Get an order's lifecycle history
    question: What status changes has an order gone through over its lifecycle?
  - id: trackShipment
    intent: Track a shipment by tracking number
    question: How do I track a shipment using its tracking number and delivery company?
  phrasing_ops: 3
  slug: oto-global-tracking-api
- baseURL: https://api.tryoto.com/rest/v2
  baseurl_source: declared
  description: The Transactions API from OTO Global — 3 operation(s) for transactions.
  name: OTO Global Transactions API
  phrasing_intents:
  - id: getShippingPriceTransactionsList
    intent: Get shipping price transactions
    question: What did my configured shipping price contracts calculate for a given shipment?
  - id: creditTransactions
    intent: List credit transactions
    question: Can I pull back the credit transactions on an order?
  - id: shipmentTransactions
    intent: List shipment transactions
    question: What transactions happened on a shipment?
  phrasing_ops: 3
  slug: oto-global-transactions-api
- baseURL: https://api.tryoto.com/rest/v2
  baseurl_source: declared
  description: 'WEBHOOK for ORDER There are 3 types of webhook for now, newOrders, orderStatus , shipmentError and walletTransaction. OTO will push updates to the registered webhook endpoint for the orderStatus type '
  name: OTO Global Webhook API
  phrasing_intents:
  - id: webhook
    intent: Register a webhook endpoint
    question: How do I start receiving order status change updates at my own endpoint?
  - id: getWebhook
    intent: List registered webhooks
    question: Which webhooks are currently registered to receive order status updates?
  - id: putWebhook
    intent: Update an existing webhook
    question: How do I change the URL or secret key on a webhook that already exists?
  - id: deleteWebhook
    intent: Remove a registered webhook
    question: How do I stop a webhook from receiving further updates?
  phrasing_ops: 4
  slug: oto-global-webhook-api
artifact_total: 49
asyncapis:
- description: ''
  name: Oto Global Webhooks
  slug: oto-global-webhooks
collections:
- collection_type: open
  name: OTO API V2 Account API
  slug: open-oto-global-account-api
- collection_type: open
  name: OTO API V2 Account Authorization API
  slug: open-oto-global-authorization-api
- collection_type: open
  name: OTO API V2 Account Brands API
  slug: open-oto-global-brands-api
- collection_type: open
  name: OTO API V2 Account Carrier Integrations API
  slug: open-oto-global-carrier-integrations-api
- collection_type: open
  name: OTO API V2 Account Customer Notifications API
  slug: open-oto-global-customer-notifications-api
- collection_type: open
  name: OTO API V2 Account Marketplace API
  slug: open-oto-global-marketplace-api
- collection_type: open
  name: OTO API V2 Account National Address API
  slug: open-oto-global-national-address-api
- collection_type: open
  name: OTO API V2 Account Orders API
  slug: open-oto-global-orders-api
- collection_type: open
  name: OTO API V2 Account OTO FLEX API
  slug: open-oto-global-oto-flex-api
- collection_type: open
  name: OTO API V2 Account Pickup Locations API
  slug: open-oto-global-pickup-locations-api
- collection_type: open
  name: OTO API V2 Account Products API
  slug: open-oto-global-products-api
- collection_type: open
  name: OTO API V2 Account Return Shipments API
  slug: open-oto-global-return-shipments-api
- collection_type: open
  name: OTO API V2 Account Sales Channels API
  slug: open-oto-global-sales-channels-api
- collection_type: open
  name: OTO API V2 Account Shipments API
  slug: open-oto-global-shipments-api
- collection_type: open
  name: OTO API V2 Account Shipping Label(AWB) API
  slug: open-oto-global-shipping-label-awb-api
- collection_type: open
  name: OTO API V2 Account Shipping Prices API
  slug: open-oto-global-shipping-prices-api
- collection_type: open
  name: OTO API V2 Account Stock Management API
  slug: open-oto-global-stock-management-api
- collection_type: open
  name: OTO API V2 Account Tracking API
  slug: open-oto-global-tracking-api
- collection_type: open
  name: OTO API V2 Account Transactions API
  slug: open-oto-global-transactions-api
- collection_type: open
  name: OTO API V2 Account Webhook API
  slug: open-oto-global-webhook-api
common:
- group: commercial
  href: https://artifacts.apis.io/oto-global/plans/oto-global-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oto-global-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/oto-global/capabilities/oto-global-capability-edges.yml
  title: OTO Global Business Capability Map
  type: CapabilityMap
  url: capabilities/oto-global-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/oto-global/security/oto-global-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oto-global-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tryoto.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://apis.tryoto.com/
- group: docs
  title: ''
  type: Documentation
  url: https://apis.tryoto.com/
- group: docs
  title: ''
  type: APIReference
  url: https://apis.tryoto.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.tryoto.com/api-integration
- group: operate
  title: ''
  type: Support
  url: https://help.tryoto.com/en/support/home
- group: company
  title: ''
  type: Blog
  url: https://www.tryoto.com/otopedia/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tryoto.com/plans-ksa
- group: start
  title: ''
  type: SignUp
  url: https://app.tryoto.com/register/en_US
- group: start
  title: ''
  type: Login
  url: https://app.tryoto.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tryoto.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tryoto.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tryoto.com
- group: docs
  href: https://artifacts.apis.io/oto-global/openapi/_original/oto-global-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/oto-global-openapi.yml
- group: build
  href: https://artifacts.apis.io/oto-global/postman/oto-global-postman.json
  title: ''
  type: Postman
  url: postman/oto-global-postman.json
- group: auth
  href: https://artifacts.apis.io/oto-global/authentication/oto-global-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oto-global-authentication.yml
- group: design
  href: https://artifacts.apis.io/oto-global/conventions/oto-global-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oto-global-conventions.yml
- group: design
  href: https://artifacts.apis.io/oto-global/errors/oto-global-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/oto-global-error-codes.yml
- group: design
  href: https://artifacts.apis.io/oto-global/lifecycle/oto-global-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/oto-global-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/oto-global/sandbox/oto-global-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/oto-global-sandbox.yml
- group: design
  href: https://artifacts.apis.io/oto-global/conformance/oto-global-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oto-global-conformance.yml
- group: design
  href: https://artifacts.apis.io/oto-global/data-model/oto-global-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oto-global-data-model.yml
- group: agent
  href: https://artifacts.apis.io/oto-global/well-known/oto-global-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oto-global-well-known.yml
- group: agent
  href: https://artifacts.apis.io/oto-global/mcp/oto-global-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/oto-global-mcp.yml
- group: agent
  href: https://artifacts.apis.io/oto-global/llms/oto-global-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oto-global-llms.txt
- group: other
  href: https://artifacts.apis.io/oto-global/overlays/oto-global-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/oto-global-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/oto-global/asyncapi/oto-global-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/oto-global-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/oto-global/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/oto-global/terms/oto-global-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/oto-global-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/oto-global/privacy/oto-global-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/oto-global-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/oto-global/eligibility/oto-global-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/oto-global-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/oto-global/ai-preferences/oto-global-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/oto-global-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/oto-global/data-license/oto-global-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/oto-global-data-license.yml
created: '2026-07-17'
description: OTO is a multi-carrier shipping and fulfillment platform for e-commerce businesses, headquartered in Saudi Arabia and serving 10,000+ merchants. It connects a single integration to 450+ shipping carriers and provides order management, warehouse and picking/packing automation, real-time tracking with customer notifications, returns management, address validation, and omnichannel order synchronization. The OTO REST API V2 (base https://api.tryoto.com/rest/v2, staging at staging-api.tryoto.com) exposes 74 operations across orders, shipments, returns, tracking, shipping rates, carrier integrations, pickup locations, products, stock management, sales channels, and webhooks. Authentication is a bearer access_token minted from a dashboard refresh_token.
finops:
- has_sources: true
  method: derived
  name: OTO Global Finops
  primary_unit: subscription
  service_category: ''
  slug: oto-global-finops
  template: false
image: https://www.tryoto.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: OTO Global
nav: Providers
network: true
overview: 'OTO Global publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 20 APIs, including Account API, Authorization API, Brands API, and 17 more. Tagged areas include Company, Shipping, Logistics, Fulfillment, and E-Commerce.


  The OTO Global catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  OTO Global''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 29 more developer resources.'
plans:
- name: OTO Global Plans Pricing
  plan_count: 5
  slug: oto-global-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: OTO Global API Rules
  rule_count: 57
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 2
  slug: oto-global-rules
score:
  band: developing
  composite: 51.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 20.4
      score: 17.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 51.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.77
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 58.5
    developer_ergonomics: 61.0
    discoverability: 73.2
    operational_transparency: 21.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - saudi-arabia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 51.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 20
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/oto-global/oto-global-2026-08-07T191028.png
security:
- kind: authentication
  name: OTO Global Authentication
  slug: oto-global-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: OTO Global Domain Security
  slug: oto-global-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Create an order and ship it with OTO
  slug: oto-global-create-order-and-ship
  url: https://artifacts.apis.io/oto-global/skills/oto-global-create-order-and-ship.md
- name: Create and manage a return with OTO
  slug: oto-global-handle-return
  url: https://artifacts.apis.io/oto-global/skills/oto-global-handle-return.md
- name: Register OTO webhooks for order and wallet events
  slug: oto-global-register-webhooks
  url: https://artifacts.apis.io/oto-global/skills/oto-global-register-webhooks.md
slug: oto-global
tags:
- Company
- Shipping
- Logistics
- Fulfillment
- E-Commerce
- Delivery
- Carrier
- Returns
- Saudi Arabia
website: https://tryoto.com
---
