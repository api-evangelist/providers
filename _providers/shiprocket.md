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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://apiv2.shiprocket.in/v1/external
  baseurl_source: declared
  description: The Account API from Shiprocket — 1 operation(s) for account.
  name: Shiprocket Account API
  phrasing_intents:
  - id: getWalletBalance
    intent: Get my Shiprocket wallet balance
    question: How much money is left in my Shiprocket wallet?
  phrasing_ops: 1
  slug: shiprocket-account-api
- baseURL: https://apiv2.shiprocket.in/v1/external
  baseurl_source: declared
  description: The authentication token is an alphanumeric code, unique to your Shiprocket account, can be used from any system to validate your API calls to access Shiprocket's resources. Shiprocket API uses JWT to
  name: Shiprocket Authentication API
  phrasing_intents:
  - id: generateToken
    intent: Log in and get an access token
    question: How do I get an access token to call the Shiprocket API?
  - id: tokenLogout
    intent: Log out and invalidate the token
    question: How do I log out of the Shiprocket API?
  phrasing_ops: 2
  slug: shiprocket-authentication-api-api
- baseURL: https://apiv2.shiprocket.in/v1/external
  baseurl_source: declared
  description: Use this API to get details about all the integrated channels in your Shiprocket account, including channel id. This channel id can be used to select or specify a custom channel at the time of order c
  name: Shiprocket Channels API
  phrasing_intents:
  - id: getIntegratedChannelDetails
    intent: List integrated channels
    question: Which sales channels have I already connected to Shiprocket?
  - id: createCustomChannel
    intent: Create a custom channel
    question: How do I add a new manual channel for a marketplace I sell on?
  phrasing_ops: 2
  slug: shiprocket-channels-api
- baseURL: https://apiv2.shiprocket.in/v1/external
  baseurl_source: declared
  conformant_ops: 1
  description: The following APIs provide details about the various country codes and their respective zone details along with the locality details.
  name: Shiprocket Countries API
  phrasing_intents:
  - id: getCountryCodes
    intent: List countries and their codes
    question: Which countries and their ISO codes are in Shiprocket's database?
  - id: getAllZones
    intent: List zones within a country
    question: What zones exist within a given country?
  - id: getLocalityDetails
    intent: Look up a postcode's locality details
    question: What locality details come back for a given pincode?
  phrasing_ops: 3
  slug: shiprocket-countries-api
- baseURL: https://apiv2.shiprocket.in/v1/external
  baseurl_source: declared
  description: 'Use these APIs to assign AWB to your order, check for courier serviceability, and request for the pickup of your order. All available couriers, along with their codes, are mentioned below:'
  name: Shiprocket Couriers API
  phrasing_intents:
  - id: generateAWBForShipment
    intent: Assign an AWB to a shipment
    question: How do I get a tracking number for a shipment?
  - id: listOfCouriers
    intent: List couriers and their counts
    question: Which courier services are available to me?
  - id: checkCourierServiceability
    intent: Check courier serviceability
    question: Which couriers can deliver from my pickup to a delivery postcode?
  - id: requestForShipmentPickup
    intent: Request a pickup for a shipment
    question: How do I schedule a courier pickup for one of my shipments?
  - id: uploadBlockedPincodes
    intent: Block or unblock delivery pincodes
    question: How do I stop deliveries to certain pincodes?
  - id: getBlockedPincodes
    intent: Get the blocked pincodes list
    question: Which pincodes are blocked from delivery?
  phrasing_ops: 6
  slug: shiprocket-couriers-api
- baseURL: https://apiv2.shiprocket.in/v1/external
  baseurl_source: declared
  description: Using these APIs, you can create new orders in your Shiprocket account or update existing orders. You can also cancel an order, bulk import orders from a CSV file and update inventory for an ordered p
  name: Shiprocket Create Or Update Order API
  phrasing_intents:
  - id: createCustomOrder
    intent: Create a quick custom order
    question: How do I create a quick order without storing the product in my catalogue?
  - id: createChannelSpecificOrder
    intent: Create an order under a channel
    question: How do I create an order that lands under a specific channel?
  - id: changeUpdatePickupLocationOfCreatedOrders
    intent: Change the pickup location of an order
    question: How do I change the pickup location of an order I already created?
  - id: updateCustomerDeliveryAddress
    intent: Update a customer's delivery address
    question: How do I correct a customer's delivery address after the order is placed?
  - id: updateOrder
    intent: Update an order's items or details
    question: Can I change the quantity of an item on an order after it's created?
  - id: cancelAnOrder
    intent: Cancel an order
    question: How do I cancel an order that hasn't been shipped yet?
  - id: addInventoryForOrderedProduct
    intent: Add inventory for an ordered product
    question: How do I top up stock for a product that ran out after an order?
  - id: mapUnmappedProducts
    intent: Map unmapped inventory products
    question: How do I link unmapped products in my inventory to existing products?
  phrasing_ops: 9
  slug: shiprocket-create-or-update-order-api
- baseURL: https://apiv2.shiprocket.in/v1/external
  baseurl_source: declared
  description: Use this API to get the discrepancy details of your account.
  name: Shiprocket Discrepancy Details API
  phrasing_intents:
  - id: getDicrepancyData
    intent: Get billing discrepancy data
    question: Is there a billing discrepancy on my account?
  phrasing_ops: 1
  slug: shiprocket-discrepancy-details-api
- baseURL: https://apiv2.shiprocket.in/v1/external
  baseurl_source: declared
  description: Check the status response of files that have been imported using the API.
  name: Shiprocket File Imports API
  phrasing_intents:
  - id: getFileImportResults
    intent: Check a file import for errors
    question: Did my bulk order import fail because of errors?
  phrasing_ops: 1
  slug: shiprocket-file-imports-api
- baseURL: https://apiv2.shiprocket.in/v1/external
  baseurl_source: declared
  description: The Hyperlocal API from Shiprocket — 12 operation(s) for hyperlocal.
  name: Shiprocket Hyperlocal API
  phrasing_intents:
  - id: createCustomOrder
    intent: Create a quick custom order
    question: How do I create an order for a product not in my master catalogue?
  - id: generateAWBForShipment
    intent: Assign an AWB to a shipment
    question: How do I get an Air Waybill number for a shipment?
  - id: checkCourierServiceability
    intent: Check courier serviceability between postcodes
    question: Which couriers can deliver from my pickup postcode to a delivery postcode?
  - id: getAllOrders
    intent: List all orders
    question: What orders have been created in my Shiprocket account?
  - id: getSpecificOrderDetails
    intent: Get an order's details
    question: What are the shipment details of one order?
  - id: exportYourOrders
    intent: Export all orders as a CSV
    question: How do I download a CSV of every order in my account?
  - id: getTrackingThroughAWB
    intent: Track a shipment by AWB
    question: What is the current status of a shipment with a given AWB?
  - id: getTrackingDataForMultipleAWBS
    intent: Track several shipments by AWB
    question: Can I track up to 50 shipments at once by AWB?
  phrasing_ops: 12
  slug: shiprocket-hyperlocal-api
- baseURL: https://apiv2.shiprocket.in/v1/external
  baseurl_source: declared
  description: These endpoints are used for operations related to international orders and shipments.
  name: Shiprocket International API
  phrasing_intents:
  - id: requestForShipmentPickup
    intent: Request a pickup for a shipment
    question: How do I schedule a pickup for a shipment I already assigned an AWB to?
  - id: getTrackingThroughAWB
    intent: Track a shipment by AWB
    question: Where is my shipment with a given AWB number?
  - id: getTrackingThroughShipmentID
    intent: Track a shipment by shipment ID
    question: Can I track a shipment using its shipment ID instead of an AWB?
  - id: getTrackingDataThroughOrderID
    intent: Track a shipment by order ID
    question: How do I track a shipment when I only have the order ID?
  - id: tracking
    intent: Track all my international shipments
    question: Can I see the tracking status of every international shipment in one place?
  - id: internationalKYC
    intent: Submit KYC documents for international shipping
    question: How do I upload my business documents for international shipping?
  - id: addBankDetails
    intent: Add bank details for international payouts
    question: How do I add my bank account for international payouts?
  - id: createOrder
    intent: Create an international order
    question: How do I create a quick custom order for international shipping?
  phrasing_ops: 13
  slug: shiprocket-international-api
- baseURL: https://apiv2.shiprocket.in/v1/external
  baseurl_source: declared
  description: Use this API to update and get Inventory details.
  name: Shiprocket Inventory API
  phrasing_intents:
  - id: getInventoryDetails
    intent: Get inventory details for a product
    question: How many units of a product are in stock?
  - id: updateYourInventory
    intent: Update a product's inventory
    question: How do I add stock to a product?
  phrasing_ops: 2
  slug: shiprocket-inventory-api
- baseURL: https://apiv2.shiprocket.in/v1/external
  baseurl_source: declared
  description: These APIs are designed for the generation of manifests, invoices and labels for your shipment. You can also get manifest details and print a manifest using the respective API's.
  name: Shiprocket Labels | Manifests | Invoice API
  phrasing_intents:
  - id: generateManifest
    intent: Generate a shipping manifest
    question: How do I create a manifest for my orders to hand to the courier?
  - id: printManifest
    intent: Print a generated manifest
    question: Can I print the manifest of an order I already generated?
  - id: generateLabel
    intent: Generate a shipping label
    question: How do I get a shipping label for an order?
  - id: generateInvoice
    intent: Generate an invoice for an order
    question: Can I generate an invoice for my order?
  - id: generateLabelInvoiceCombined
    intent: Generate a combined label and invoice PDF
    question: Can I get one PDF with the label followed by the invoice for each shipment?
  phrasing_ops: 5
  slug: shiprocket-labels-manifests-invoice-api
- baseURL: https://apiv2.shiprocket.in/v1/external
  baseurl_source: declared
  description: The Listings API from Shiprocket — 6 operation(s) for listings.
  name: Shiprocket Listings API
  phrasing_intents:
  - id: getAllListings
    intent: List all channel product listings
    question: How do I see every product listing in my channel?
  - id: mapChannelProduct
    intent: Map a channel product to a master product
    question: How do I link a product in my channel catalogue to a master catalogue product?
  - id: importCatalogMappings
    intent: Import channel-to-master product mappings from a CSV
    question: How do I bulk map channel products to master products from a CSV?
  - id: exportMappedProducts
    intent: Export mapped channel products
    question: Which of my channel products are already mapped to master products?
  - id: exportUnmappedProducts
    intent: Export unmapped channel products
    question: Which channel products are still not mapped to master products?
  - id: exportCatalogSample
    intent: Download a sample catalogue sheet
    question: What does a channel catalogue mapping sheet look like?
  phrasing_ops: 6
  slug: shiprocket-listings-api
- baseURL: https://apiv2.shiprocket.in/v1/external
  baseurl_source: declared
  description: These APIs can be used to get details about your shipments that are in NDR, as well as manage them, which includes fetching NDR shipments from your account (all or specific) and taking actions such as
  name: Shiprocket NDR API
  phrasing_intents:
  - id: getAllNDRShipments
    intent: List undelivered shipments
    question: Which of my shipments were undelivered?
  - id: getSpecificNDRShipmentDetails
    intent: Get an undelivered shipment's details
    question: What happened with a specific undelivered shipment?
  - id: actionNDR
    intent: Retry or return an undelivered shipment
    question: Can I retry an undelivered shipment?
  phrasing_ops: 3
  slug: shiprocket-ndr-api
- baseURL: https://apiv2.shiprocket.in/v1/external
  baseurl_source: declared
  description: These APIs can be used to get details about your created orders, as well as manage them, which include fetching orders from your channel, syncing their status, and exporting them to a CSV file. Filter
  name: Shiprocket Orders API
  phrasing_intents:
  - id: getAllOrders
    intent: List all orders in the account
    question: How do I pull every order from my Shiprocket account?
  - id: getSpecificOrderDetails
    intent: Get one order's details
    question: What are the shipment details of a specific order?
  - id: exportYourOrders
    intent: Export all orders as a CSV
    question: How do I download all my orders as a CSV file?
  phrasing_ops: 3
  slug: shiprocket-orders-api
- baseURL: https://apiv2.shiprocket.in/v1/external
  baseurl_source: declared
  description: Use these APIs to get a list of all available pickup locations in your account or add a new pickup location.
  name: Shiprocket Pickup Addresses API
  phrasing_intents:
  - id: getAllPickupLocations
    intent: List pickup locations
    question: Which pickup locations are set up on my Shiprocket account?
  - id: addANewPickupLocation
    intent: Add a pickup location
    question: How do I add a new pickup address for my store?
  phrasing_ops: 2
  slug: shiprocket-pickup-addresses-api
- baseURL: https://apiv2.shiprocket.in/v1/external
  baseurl_source: declared
  description: Use these APIs to get information on your added products or update their details. You can also add a new product or import them in bulk.
  name: Shiprocket Products API
  phrasing_intents:
  - id: getAllProducts
    intent: List all products in my account
    question: How do I see every product I have in Shiprocket?
  - id: addNewProducts
    intent: Add a new product
    question: How do I add a single product to my account?
  - id: getSpecificProductDetails
    intent: Get one product's details
    question: What are the details of a specific product?
  - id: convertToQCProduct
    intent: Convert a product to a QC product
    question: How do I convert an existing product into a QC product?
  - id: bulkImportProducts
    intent: Import products from a CSV file
    question: How do I import many products at once from a CSV?
  - id: getSampleCsvFormat
    intent: Get the sample CSV format for products
    question: What does the CSV format for bulk product import look like?
  phrasing_ops: 6
  slug: shiprocket-products-api
- baseURL: https://apiv2.shiprocket.in/v1/external
  baseurl_source: declared
  description: The Return & Exchange Orders API from Shiprocket — 6 operation(s) for return & exchange orders.
  name: Shiprocket Return & Exchange Orders API
  phrasing_intents:
  - id: generateAWBForShipment
    intent: Assign an AWB to a shipment
    question: How do I get an Air Waybill number for a shipment?
  - id: checkCourierServiceability
    intent: Check courier serviceability between postcodes
    question: Which couriers can deliver from one postcode to another?
  - id: createAReturnOrder
    intent: Create a return order for a rejected order
    question: How do I open a return because the customer rejected a package?
  - id: createExchangeOrder
    intent: Create an exchange order
    question: How do I create an exchange order when a customer gets the wrong item?
  - id: updateReturnOrder
    intent: Update a return order
    question: How do I change the dimensions of a return order?
  - id: getAllReturnOrders
    intent: List return orders
    question: Which return orders have been created in my account?
  phrasing_ops: 6
  slug: shiprocket-return-exchange-orders-api
- baseURL: https://apiv2.shiprocket.in/v1/external
  baseurl_source: declared
  description: These APIs can be used to get shipment details. You can either get all shipment details at once or the details of a particular shipment. Below are some associated status codes related to the shipments
  name: Shiprocket Shipments API
  phrasing_intents:
  - id: getAllShipmentDetails
    intent: List all shipments
    question: How do I see every shipment in my account?
  - id: getDetailsOfSpecificShipment
    intent: Get one shipment's details
    question: What are the details of a specific shipment?
  - id: cancelAShipment
    intent: Cancel a shipment before pickup
    question: Can I cancel a shipment before it goes out for pickup?
  phrasing_ops: 3
  slug: shiprocket-shipments-api
- baseURL: https://apiv2.shiprocket.in/v1/external
  baseurl_source: declared
  description: The Statement Details API from Shiprocket — 1 operation(s) for statement details.
  name: Shiprocket Statement Details API
  phrasing_intents:
  - id: getStatementDetails
    intent: Get my account statement details
    question: How much money has Shiprocket credited or debited to my account?
  phrasing_ops: 1
  slug: shiprocket-statement-details-api
- baseURL: https://apiv2.shiprocket.in/v1/external
  baseurl_source: declared
  description: 'Use these APIs to get the tracking details of your shipments through the AWB code or the Shipment ID. Shipment Status Codes:'
  name: Shiprocket Tracking API
  phrasing_intents:
  - id: getTrackingThroughAWB
    intent: Track a shipment by AWB
    question: How do I see the tracking history of a shipment using its AWB code?
  - id: getTrackingDataForMultipleAWBS
    intent: Track several shipments by AWB
    question: Can I track up to 50 shipments at once by AWB?
  - id: getTrackingThroughShipmentID
    intent: Track a shipment by shipment ID
    question: How do I track a shipment using its own shipment ID?
  - id: getTrackingDataThroughOrderID
    intent: Track a shipment by order ID
    question: How do I find a shipment's tracking details from my order number?
  phrasing_ops: 4
  slug: shiprocket-tracking-api
- baseURL: https://apiv2.shiprocket.in/v1/external
  baseurl_source: declared
  description: This is an all-in-one API to create an order, ship the order, add a new pickup location and generate a label along with the manifest for the same.
  name: Shiprocket Wrapper API
  phrasing_intents:
  - id: forward
    intent: Ship an order and generate a label
    question: How do I ship an order and get its label in one step?
  - id: return
    intent: Create a return and schedule a reverse pickup
    question: How do I record a return shipment and schedule a reverse pickup?
  phrasing_ops: 2
  slug: shiprocket-wrapper-api-api
artifact_total: 33
asyncapis:
- description: ''
  name: Shiprocket Tracking Webhooks
  slug: shiprocket-tracking-webhooks
collections:
- collection_type: postman
  name: Shiprocket API
  slug: postman-shiprocket-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.shiprocket.in/feed/
- group: other
  href: https://artifacts.apis.io/shiprocket/capabilities/shiprocket-capability-edges.yml
  title: Shiprocket Business Capability Map
  type: CapabilityMap
  url: capabilities/shiprocket-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/shiprocket/security/shiprocket-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shiprocket-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/shiprocket/authentication/shiprocket-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shiprocket-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.shiprocket.in/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.shiprocket.in/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://apidocs.shiprocket.in/
- group: docs
  title: ''
  type: APIReference
  url: https://apidocs.shiprocket.in/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.shiprocket.in/developers/
- group: build
  title: ''
  type: Postman
  url: https://apidocs.shiprocket.in/
- group: company
  title: ''
  type: Blog
  url: https://www.shiprocket.in/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.shiprocket.in/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.shiprocket.in/register
- group: start
  title: ''
  type: Login
  url: https://app.shiprocket.in/login
- group: operate
  title: ''
  type: Support
  url: https://support.shiprocket.in/support/home
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shiprocket.in/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shiprocket.in/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.shiprocket.in/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bfrs
- group: agent
  href: https://artifacts.apis.io/shiprocket/llms/shiprocket-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shiprocket-llms.txt
- group: agent
  href: https://artifacts.apis.io/shiprocket/well-known/shiprocket-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shiprocket-well-known.yml
- group: agent
  href: https://artifacts.apis.io/shiprocket/mcp/shiprocket-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shiprocket-mcp.yml
- group: build
  href: https://artifacts.apis.io/shiprocket/mcp/shiprocket-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/shiprocket-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/shiprocket/packages/shiprocket-packages.yml
  title: ''
  type: Packages
  url: packages/shiprocket-packages.yml
- group: design
  href: https://artifacts.apis.io/shiprocket/components/shiprocket-components.yml
  title: ''
  type: Components
  url: components/shiprocket-components.yml
- group: design
  href: https://artifacts.apis.io/shiprocket/asyncapi/shiprocket-tracking-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/shiprocket-tracking-webhooks.yml
- group: design
  href: https://artifacts.apis.io/shiprocket/conventions/shiprocket-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shiprocket-conventions.yml
- group: design
  href: https://artifacts.apis.io/shiprocket/errors/shiprocket-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shiprocket-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shiprocket/lifecycle/shiprocket-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/shiprocket-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/shiprocket/conformance/shiprocket-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shiprocket-conformance.yml
- group: operate
  href: https://artifacts.apis.io/shiprocket/rate-limits/shiprocket-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shiprocket-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shiprocket/plans/shiprocket-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shiprocket-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/shiprocket/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/shiprocket/overlays/shiprocket-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/shiprocket-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/shiprocket/data-model/shiprocket-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shiprocket-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/shiprocket/terms/shiprocket-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shiprocket-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shiprocket/eligibility/shiprocket-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shiprocket-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/shiprocket/data-license/shiprocket-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/shiprocket-data-license.yml
created: '2026-09-18'
description: 'Shiprocket (BigFoot Retail Solutions Pvt Ltd, formerly KartRocket) is India''s largest eCommerce shipping and enablement platform, aggregating 25+ courier partners into one panel for D2C brands, SMEs and enterprise sellers: domestic and hyperlocal shipping, cross-border (ShipX/CargoX), warehouse fulfillment, returns and NDR management, COD reconciliation, checkout (fastrr), capital and the Sense address-intelligence and RTO-prediction APIs. The public Shiprocket API (apiv2.shiprocket.in/v1/external, JWT bearer from an API-user login) covers order create/update/cancel, courier serviceability and AWB assignment, pickup scheduling, labels/manifests/invoices, tracking, returns/exchanges, NDR actions, products, listings, channels, inventory, wallet and statements, and is published as a public Postman collection with tracking webhooks. An official open-source MCP server (bfrs/shiprocket-mcp) exposes ten of those flows to AI agents.'
finops:
- has_sources: true
  method: derived
  name: Shiprocket Finops
  primary_unit: subscription
  service_category: ''
  slug: shiprocket-finops
  template: false
image: https://sr-website.shiprocket.in/wp-content/uploads/2025/02/OG-Image-for-Shiprocket.png
layout: provider
mcp_servers:
- description: Official Shiprocket Model Context Protocol server. Wraps the public Shiprocket REST API (apiv2.shiprocket.in/v1/external + serviceability.shiprocket.in) as ten tools for rate shopping, EDD, order crea
  name: Shiprocket MCP
  slug: shiprocket-mcp
modified: '2026-10-06'
name: Shiprocket
nav: Providers
network: true
overview: 'Shiprocket publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Account API, Authentication API, Channels API, and 19 more. Tagged areas include Company, Shipping, Logistics, E-Commerce, and Fulfillment.


  The Shiprocket catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Shiprocket''s developer surface includes authentication, documentation, API reference, getting-started guide, engineering blog, pricing, signup flow, and 31 more developer resources.'
plans:
- name: Shiprocket Plans Pricing
  plan_count: 4
  slug: shiprocket-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Shiprocket Rate Limits
  slug: shiprocket-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Shiprocket API Rules
  rule_count: 62
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 13
  slug: shiprocket-rules
score:
  band: strong
  composite: 56.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.14
  coverage:
    artifact_dirs: 37
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 62.4
    developer_ergonomics: 62.2
    discoverability: 71.7
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 56.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 22
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shiprocket/shiprocket-2026-10-11T125813.png
security:
- kind: authentication
  name: Shiprocket Authentication
  slug: shiprocket-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Shiprocket Domain Security
  slug: shiprocket-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: shiprocket-ship-an-order
  slug: shiprocket-ship-an-order
  url: https://artifacts.apis.io/shiprocket/skills/shiprocket-ship-an-order.md
- name: shiprocket-track-and-handle-ndr
  slug: shiprocket-track-and-handle-ndr
  url: https://artifacts.apis.io/shiprocket/skills/shiprocket-track-and-handle-ndr.md
slug: shiprocket
tags:
- Company
- Shipping
- Logistics
- E-Commerce
- Fulfillment
- Last Mile Delivery
- Order Management
- Courier Aggregation
- India
website: https://www.shiprocket.in/
---
