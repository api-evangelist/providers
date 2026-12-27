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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: ShipStation Agentic Access
  operation_count: 37
  slug: shipstation-agentic-access
  summary_line: 37 operations · 18 acting
api_count: 3
apis:
- description: The ShipStation V2 API is the next-generation shipping and inventory API built on ShipEngine technology. It provides improved endpoints for creating orders, managing customers, querying order and ship
  name: ShipStation V2 API
  slug: shipstation-v2-api
- baseURL: https://ssapi.shipstation.com
  baseurl_source: spec
  description: Manage ShipStation account settings
  name: ShipStation Accounts API
  phrasing_intents:
  - id: listTags
    intent: List tags defined for the account
    question: What tags have I defined for my orders?
  - id: createTag
    intent: Create an order tag
    question: How do I create a new tag to label orders?
  phrasing_ops: 2
  slug: shipstation-accounts-api
- baseURL: https://api.shipstation.com
  baseurl_source: spec
  description: Query carriers and services
  name: ShipStation Carriers API
  phrasing_intents:
  - id: getShippingRates
    intent: Get shipping rates for a shipment
    question: What is the cheapest shipping rate from my warehouse to a customer's zip code?
  - id: listCarriers
    intent: List connected shipping carriers
    question: Which shipping carriers are connected to my ShipStation account?
  - id: listCarrierServices
    intent: List services offered by a carrier
    question: What shipping services does a particular carrier offer?
  - id: listCarrierPackages
    intent: List package types for a carrier
    question: What package types can I ship with a given carrier?
  phrasing_ops: 4
  slug: shipstation-carriers-api
- baseURL: https://ssapi.shipstation.com
  baseurl_source: spec
  description: Manage customer records
  name: ShipStation Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List customers
    question: Which customers are on a particular marketplace?
  - id: getCustomer
    intent: Get a customer
    question: How do I look up a customer by ID?
  - id: updateCustomer
    intent: Update a customer
    question: How do I change a customer's address or email?
  phrasing_ops: 3
  slug: shipstation-customers-api
- baseURL: https://ssapi.shipstation.com
  baseurl_source: spec
  description: Manage third-party fulfillments
  name: ShipStation Fulfillments API
  phrasing_intents:
  - id: listFulfillments
    intent: List fulfilled orders
    question: Which orders have been fulfilled?
  phrasing_ops: 1
  slug: shipstation-fulfillments-api
- baseURL: https://ssapi.shipstation.com
  baseurl_source: spec
  description: Manage customer orders
  name: ShipStation Orders API
  phrasing_intents:
  - id: listOrders
    intent: List orders matching criteria
    question: Which orders were placed at a store between two dates?
  - id: createOrUpdateOrder
    intent: Create or replace an order
    question: How do I create an order with a customer's billing and shipping address?
  - id: getOrder
    intent: Get a single order
    question: What are the details of one order?
  - id: deleteOrder
    intent: Delete an order
    question: How do I remove an order from ShipStation?
  - id: createOrder
    intent: Create an order for the first time
    question: How do I add a new order to ShipStation?
  - id: createOrders
    intent: Create many orders in one request
    question: Can I import a batch of orders in a single call?
  - id: holdOrderUntil
    intent: Hold an order until a date
    question: How do I hold an order until a certain date?
  - id: markOrderAsShipped
    intent: Mark an order as shipped
    question: How do I mark an order as shipped without a label?
  phrasing_ops: 9
  slug: shipstation-orders-api
- baseURL: https://api.shipstation.com
  baseurl_source: spec
  description: Manage product records
  name: ShipStation Products API
  phrasing_intents:
  - id: getProducts
    intent: List products
    question: Which products do I have in ShipStation?
  - id: getProduct
    intent: Get a product
    question: How do I look up one product by its ID?
  - id: updateProduct
    intent: Update a product
    question: How do I change a product's price or dimensions?
  phrasing_ops: 3
  slug: shipstation-products-api
- baseURL: https://api.shipstation.com
  baseurl_source: spec
  description: Create and manage shipments
  name: ShipStation Shipments API
  phrasing_intents:
  - id: listShipments
    intent: List shipments
    question: Which orders have been shipped to a given recipient?
  - id: createShipmentLabel
    intent: Create a shipping label
    question: How do I print a shipping label for an order?
  - id: getShippingRates
    intent: Get shipping rates for a shipment
    question: What are the shipping rates from my warehouse to a customer's postal code?
  - id: voidLabel
    intent: Void a shipping label
    question: How do I void a label I already printed?
  phrasing_ops: 4
  slug: shipstation-shipments-api
- baseURL: https://ssapi.shipstation.com
  baseurl_source: spec
  description: Manage marketplace store connections
  name: ShipStation Stores API
  phrasing_intents:
  - id: listStores
    intent: List connected stores
    question: Which stores are connected to my ShipStation account?
  - id: getStore
    intent: Get a store's details
    question: What are the settings of one connected store?
  - id: refreshStore
    intent: Refresh a store's order feed
    question: How do I pull fresh orders from a store?
  phrasing_ops: 3
  slug: shipstation-stores-api
- baseURL: https://api.shipstation.com
  baseurl_source: spec
  description: Manage warehouse locations
  name: ShipStation Warehouses API
  phrasing_intents:
  - id: listWarehouses
    intent: List my warehouses
    question: Which warehouses do I have set up for shipping?
  - id: createWarehouse
    intent: Create a warehouse
    question: How do I add a new warehouse for my fulfillment?
  - id: getWarehouse
    intent: Get a warehouse
    question: What origin address is set on a specific warehouse?
  - id: updateWarehouse
    intent: Update a warehouse
    question: How do I change the origin address of an existing warehouse?
  - id: deleteWarehouse
    intent: Delete a warehouse
    question: Can I remove a warehouse I no longer use?
  phrasing_ops: 5
  slug: shipstation-warehouses-api
- baseURL: https://api.shipstation.com
  baseurl_source: spec
  description: Manage webhook subscriptions
  name: ShipStation Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List registered webhooks
    question: Which webhooks have I registered for account notifications?
  - id: subscribeToWebhook
    intent: Subscribe a URL to an event type
    question: How do I get ShipStation notifications sent to my own URL when an order ships?
  - id: unsubscribeFromWebhook
    intent: Unsubscribe a webhook
    question: How do I stop receiving notifications for a webhook I no longer need?
  phrasing_ops: 3
  slug: shipstation-webhooks-api
- baseURL: https://api.shipstation.com
  baseurl_source: declared
  description: Manage account settings, including label image preferences and configurations.
  name: ShipStation Account API
  slug: shipstation-account-api
- baseURL: https://api.shipstation.com
  baseurl_source: declared
  description: Validate shipping addresses to ensure accuracy and improve delivery success rates.
  name: ShipStation Addresses API
  slug: shipstation-addresses-api
- baseURL: https://api.shipstation.com
  baseurl_source: declared
  description: Process labels in bulk and receive a large number of labels and customs forms in bulk responses. Batching is ideal for workflows that need to process hundreds or thousands of labels quickly.
  name: ShipStation Batches API
  slug: shipstation-batches-api
- baseURL: https://api.shipstation.com
  baseurl_source: declared
  description: Configure the shipping options your buyers see at checkout and calculate live shipping rates for a cart. A **checkout rates configuration** groups one or more **delivery options** (for example, `live_
  name: ShipStation Checkout Rates API
  slug: shipstation-checkout-rates-api
- baseURL: https://api.shipstation.com
  baseurl_source: declared
  description: Manage carrier connections, including adding new carriers, updating settings, and managing payment information.
  name: ShipStation Connections API
  slug: shipstation-connections-api
- baseURL: https://api.shipstation.com
  baseurl_source: declared
  description: Predict delivery dates for carrier and service combinations on a lane, using ShipStation's delivery prediction model instead of the estimate quoted by the carrier.
  name: ShipStation Delivery Predictions API
  slug: shipstation-delivery-predictions-api
- baseURL: https://api.shipstation.com
  baseurl_source: declared
  description: Document Upload lets you submit self-prepared customs paperwork — such as Pro Forma Invoices, USMCA forms (for example, the USMCA Certification of Origin), and other supporting documents — directly to
  name: ShipStation Documents API
  slug: shipstation-documents-api
- baseURL: https://api.shipstation.com
  baseurl_source: declared
  description: Download your label files in PDF, PNG, and ZPL.
  name: ShipStation Downloads API
  slug: shipstation-downloads-api
- baseURL: https://api.shipstation.com
  baseurl_source: declared
  description: Quote, book, track, and manage less-than-truckload (LTL) freight shipments through a freight provider connected to your account.
  name: ShipStation Freight API
  slug: shipstation-freight-api
- baseURL: https://api.shipstation.com
  baseurl_source: declared
  description: Manage inventory, adjust quantities, and handle warehouses and locations.
  name: ShipStation Inventory API
  slug: shipstation-inventory-api
- baseURL: https://api.shipstation.com
  baseurl_source: declared
  description: Purchase and print shipping labels for any carrier active on your account. The labels endpoint also supports creating return labels, voiding labels, and getting label details like tracking.
  name: ShipStation Labels API
  slug: shipstation-labels-api
- baseURL: https://api.shipstation.com
  baseurl_source: declared
  description: Create mailing labels for USPS including NetStamps, mail labels and envelopes.
  name: ShipStation Mailing API
  slug: shipstation-mailing-api
- baseURL: https://api.shipstation.com
  baseurl_source: declared
  description: A manifest is a document that provides a list of the day's shipments. It typically contains a barcode that allows the pickup driver to scan a single document to register all shipments, rather than sca
  name: ShipStation Manifests API
  slug: shipstation-manifests-api
- baseURL: https://api.shipstation.com
  baseurl_source: declared
  description: Scheduled pickups and manage pickup requests for supported carriers.
  name: ShipStation Package Pickups API
  slug: shipstation-package-pickups-api
- baseURL: https://api.shipstation.com
  baseurl_source: declared
  description: Create custom package types to use for your shipments, rather than the carriers' default package types.
  name: ShipStation Package Types API
  slug: shipstation-package-types-api
- baseURL: https://api.shipstation.com
  baseurl_source: declared
  description: Create and manage purchase orders from suppliers to replenish inventory. Track order status, receive products, and update inventory levels automatically.
  name: ShipStation Purchase Orders API
  slug: shipstation-purchase-orders-api
- baseURL: https://api.shipstation.com
  baseurl_source: declared
  description: Manage rate shoppers. Rate shoppers define carrier service collections and rules for automatic rate selection when purchasing labels. Includes both default strategies (cheapest, fastest, best_value) a
  name: ShipStation Rate Shoppers API
  slug: shipstation-rate-shoppers-api
- baseURL: https://api.shipstation.com
  baseurl_source: declared
  description: Quickly compare rates using the Rates endpoint. You can see and compare rates for the carriers connected to your account (as long as they support sending rates).
  name: ShipStation Rates API
  slug: shipstation-rates-api
- baseURL: https://api.shipstation.com
  baseurl_source: declared
  description: Search for carrier service points (pickup and drop-off locations) where shipments can be delivered or picked up by customers.
  name: ShipStation Service Points API
  slug: shipstation-service-points-api
- baseURL: https://api.shipstation.com
  baseurl_source: declared
  description: Manage supplier information including contact details, email addresses, and physical addresses. Suppliers are used when creating purchase orders.
  name: ShipStation Suppliers API
  slug: shipstation-suppliers-api
- baseURL: https://api.shipstation.com
  baseurl_source: declared
  description: Tags are text-based identifiers you can add to shipments to help in your shipment management workflows.
  name: ShipStation Tags API
  slug: shipstation-tags-api
- baseURL: https://api.shipstation.com
  baseurl_source: declared
  description: Manage authentication tokens for accessing ShipStation services and dashboards.
  name: ShipStation Tokens API
  slug: shipstation-tokens-api
- baseURL: https://api.shipstation.com
  baseurl_source: declared
  description: Manage totes (bins or containers) used in warehouse picking and packing operations. Create, update, delete totes and track tote quantities by warehouse.
  name: ShipStation Totes API
  slug: shipstation-totes-api
- baseURL: https://api.shipstation.com
  baseurl_source: declared
  description: Use the tracking endpoint to stop receiving tracking updates (more dedicated tracking endpoint methods coming soon).
  name: ShipStation Tracking API
  slug: shipstation-tracking-api
- baseURL: https://api.shipstation.com
  baseurl_source: declared
  description: Manage and retrieve user information for the ShipStation account. This endpoint allows you to list users with various filtering options.
  name: ShipStation Users API
  slug: shipstation-users-api
artifact_total: 202
asyncapis:
- description: AsyncAPI description of the ShipStation V1 outbound webhook surface. ShipStation delivers event notifications by issuing HTTP POST requests with a JSON body to a `target_url` that the customer registe
  name: ShipStation Webhooks
  slug: shipstation-webhooks-asyncapi
- description: ''
  name: Shipstation Webhooks
  slug: shipstation-webhooks
collections:
- collection_type: postman
  name: ShipStation V1 Accounts API
  slug: postman-shipstation-accounts-api
- collection_type: postman
  name: ShipStation V1 Accounts Carriers API
  slug: postman-shipstation-carriers-api
- collection_type: postman
  name: ShipStation V1 Accounts Customers API
  slug: postman-shipstation-customers-api
- collection_type: postman
  name: ShipStation V1 Accounts Fulfillments API
  slug: postman-shipstation-fulfillments-api
- collection_type: postman
  name: ShipStation V1 Accounts Orders API
  slug: postman-shipstation-orders-api
- collection_type: postman
  name: ShipStation V1 Accounts Products API
  slug: postman-shipstation-products-api
- collection_type: postman
  name: ShipStation V1 Accounts Shipments API
  slug: postman-shipstation-shipments-api
- collection_type: postman
  name: ShipStation V1 Accounts Stores API
  slug: postman-shipstation-stores-api
- collection_type: postman
  name: ShipStation V1 Accounts Warehouses API
  slug: postman-shipstation-warehouses-api
- collection_type: postman
  name: ShipStation V1 Accounts Webhooks API
  slug: postman-shipstation-webhooks-api
- collection_type: open
  name: ShipStation V1 Accounts API
  slug: open-shipstation-accounts-api
- collection_type: open
  name: ShipStation V1 Accounts Carriers API
  slug: open-shipstation-carriers-api
- collection_type: open
  name: ShipStation V1 Accounts Customers API
  slug: open-shipstation-customers-api
- collection_type: open
  name: ShipStation V1 Accounts Fulfillments API
  slug: open-shipstation-fulfillments-api
- collection_type: open
  name: ShipStation V1 Accounts Orders API
  slug: open-shipstation-orders-api
- collection_type: open
  name: ShipStation V1 Accounts Products API
  slug: open-shipstation-products-api
- collection_type: open
  name: ShipStation V1 Accounts Shipments API
  slug: open-shipstation-shipments-api
- collection_type: open
  name: ShipStation V1 Accounts Stores API
  slug: open-shipstation-stores-api
- collection_type: open
  name: ShipStation V1 API
  slug: open-shipstation-v1
- collection_type: open
  name: ShipStation V1 Accounts Warehouses API
  slug: open-shipstation-warehouses-api
- collection_type: open
  name: ShipStation V1 Accounts Webhooks API
  slug: open-shipstation-webhooks-api
common:
- group: operate
  href: https://artifacts.apis.io/shipstation/changelog/shipstation-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/shipstation-changelog.yml
- group: design
  href: https://artifacts.apis.io/shipstation/rules/shipstation-rules.yml
  title: ''
  type: Spectral
  url: rules/shipstation-rules.yml
- group: design
  href: https://artifacts.apis.io/shipstation/rules/shipstation-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/shipstation-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/shipstation/rules/shipstation-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/shipstation-asyncapi-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/shipstation/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shipstation/asyncapi/shipstation-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/shipstation-webhooks.yml
- group: design
  href: https://artifacts.apis.io/shipstation/asyncapi/shipstation-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/shipstation-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/shipstation/data-model/shipstation-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shipstation-data-model.yml
- group: design
  href: https://artifacts.apis.io/shipstation/conventions/shipstation-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shipstation-conventions.yml
- group: design
  href: https://artifacts.apis.io/shipstation/errors/shipstation-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shipstation-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shipstation/conformance/shipstation-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shipstation-conformance.yml
- group: other
  href: https://artifacts.apis.io/shipstation/overlays/shipstation-accounts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/shipstation-accounts-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/shipstation/llms/shipstation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shipstation-llms.txt
- group: agent
  href: https://artifacts.apis.io/shipstation/mcp/shipstation-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shipstation-mcp.yml
- group: agent
  href: https://artifacts.apis.io/shipstation/well-known/shipstation-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shipstation-well-known.yml
- group: other
  href: https://artifacts.apis.io/shipstation/hosts/shipstation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/shipstation-hosts.yml
- group: build
  href: https://artifacts.apis.io/shipstation/integrations/shipstation-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/shipstation-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/shipstation/vendors/shipstation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/shipstation-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.shipstation.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.shipstation.com/press/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.shipstation.com/apis/release-notes
- group: commercial
  href: https://artifacts.apis.io/shipstation/finops/shipstation-finops.yml
  title: ''
  type: FinOps
  url: finops/shipstation-finops.yml
- group: operate
  href: https://artifacts.apis.io/shipstation/rate-limits/shipstation-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shipstation-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.shipstation.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/shipstation/plans/shipstation-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shipstation-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/shipstation/capabilities/shipstation-capability-edges.yml
  title: ShipStation Business Capability Map
  type: CapabilityMap
  url: capabilities/shipstation-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/shipstation/overview
- group: agent
  href: https://artifacts.apis.io/shipstation/agentic-access/shipstation-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shipstation-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/shipstation/security/shipstation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shipstation-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/shipstation/authentication/shipstation-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shipstation-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shipstation
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shipstation
- group: docs
  title: ''
  type: Documentation
  url: https://www.shipstation.com/docs/api/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.shipstation.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.shipstation.com/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://www.shipstation.com/docs/api/requirements/
- group: docs
  title: ''
  type: OpenAPI
  url: https://docs.shipstation.com/openapi/downloads
- group: operate
  title: ''
  type: Support
  url: https://help.shipstation.com/hc/en-us/articles/360025856212-ShipStation-API
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shipstation.com/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shipstation.com/legal/privacy-policy/
- group: company
  title: ''
  type: Website
  url: https://www.shipstation.com
- group: build
  title: ''
  type: Integrations
  url: https://www.shipstation.com/partners/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.shipstation.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.shipstation.com/feed/
created: '2025-03-01'
description: ShipStation is a leading shipping platform for ecommerce businesses providing APIs to integrate shipping workflows into applications. The ShipStation API enables developers to automate order management, create shipments, generate labels, track packages, manage warehouses, and connect to multiple carriers. ShipStation offers both V1 (ssapi.shipstation.com) and V2 (ShipEngine-powered) API versions.
examples:
- key_count: 4
  name: ShipStation Create Label Example
  slug: shipstation-create-label-example
- key_count: 4
  name: ShipStation Create Order Example
  slug: shipstation-create-order-example
features:
- 'Starter $14.99/mo: 50 shipments, 3 users'
- 'Standard $29.99/mo: 50 shipments, 10 users, API access'
- 'Premium $349.99/mo: advanced inventory + warehouse'
- Unlimited store connections (Shopify, WooCommerce, BigCommerce, Amazon, eBay, Etsy, etc.)
- Automated rate shopping across carriers
- Bring your own carrier accounts
- Return labels and exchanges
- Shipping API v1 and v2
- Default 40 req/min/account
- Webhooks for order/shipment events
- API key + secret auth
- Auto-Routing (Premium)
- Cubiscan integration (Premium)
- Open Database Connectivity (ODBC) on Premium
- Mobile app for label printing
- Owned by Auctane (parent company)
finops:
- has_sources: true
  method: derived
  name: ShipStation Finops
  primary_unit: shipments
  service_category: ''
  slug: shipstation-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shipstation.png
json_schemas:
- name: Address
  property_count: 11
  slug: shipstation-address
- name: assign_user_to_batch_request_body
  property_count: 1
  slug: shipstation-assign-user-to-batch-request-body
- name: book_freight_shipment_request_body
  property_count: 10
  slug: shipstation-book-freight-shipment-request-body
- name: book_freight_shipment_response_body
  property_count: 11
  slug: shipstation-book-freight-shipment-response-body
- name: bulk_create_tote_response
  property_count: 2
  slug: shipstation-bulk-create-tote-response
- name: calculate_checkout_rates_request_body
  property_count: 4
  slug: shipstation-calculate-checkout-rates-request-body
- name: calculate_checkout_rates_response_body
  property_count: 3
  slug: shipstation-calculate-checkout-rates-response-body
- name: calculate_rates_request_body
  property_count: 1
  slug: shipstation-calculate-rates-request-body
- name: calculate_rates_response_body
  property_count: 42
  slug: shipstation-calculate-rates-response-body
- name: Carrier
  property_count: 8
  slug: shipstation-carrier
- name: CarrierService
  property_count: 6
  slug: shipstation-carrierservice
- name: checkout_rates_config_response_body
  property_count: 4
  slug: shipstation-checkout-rates-config-response-body
- name: checkout_rates_option_request_body
  property_count: 12
  slug: shipstation-checkout-rates-option-request-body
- name: checkout_rates_option_response_body
  property_count: 16
  slug: shipstation-checkout-rates-option-response-body
- name: checkout_rates_quote_response_body
  property_count: 3
  slug: shipstation-checkout-rates-quote-response-body
- name: compare_bulk_rates_request_body
  property_count: 5
  slug: shipstation-compare-bulk-rates-request-body
- name: connect_carrier_request_body
  property_count: 0
  slug: shipstation-connect-carrier-request-body
- name: connect_carrier_response_body
  property_count: 1
  slug: shipstation-connect-carrier-response-body
- name: create_and_process_batch_request_body
  property_count: 5
  slug: shipstation-create-and-process-batch-request-body
- name: create_batch_request_body
  property_count: 4
  slug: shipstation-create-batch-request-body
- name: create_combined_label_document_request_body
  property_count: 3
  slug: shipstation-create-combined-label-document-request-body
- name: create_envelope_label_request_body
  property_count: 14
  slug: shipstation-create-envelope-label-request-body
- name: create_label_from_shipping_rule_request_body
  property_count: 5
  slug: shipstation-create-label-from-shipping-rule-request-body
- name: create_label_rate_shopper_request_body
  property_count: 5
  slug: shipstation-create-label-rate-shopper-request-body
- name: create_label_response_body
  property_count: 47
  slug: shipstation-create-label-response-body
- name: create_mail_labels_request_body
  property_count: 15
  slug: shipstation-create-mail-labels-request-body
- name: create_manifest_by_object_request_body
  property_count: 5
  slug: shipstation-create-manifest-by-object-request-body
- name: create_manifest_label_ids_request_body
  property_count: 1
  slug: shipstation-create-manifest-label-ids-request-body
- name: create_manifest_response_body
  property_count: 15
  slug: shipstation-create-manifest-response-body
- name: create_netstamps_labels_request_body
  property_count: 14
  slug: shipstation-create-netstamps-labels-request-body
- name: create_package_type_request_body
  property_count: 5
  slug: shipstation-create-package-type-request-body
- name: create_package_type_response_body
  property_count: 5
  slug: shipstation-create-package-type-response-body
- name: create_return_label_request_body
  property_count: 6
  slug: shipstation-create-return-label-request-body
- name: create_tag_request_body
  property_count: 2
  slug: shipstation-create-tag-request-body
- name: create_tag_response_body
  property_count: 1
  slug: shipstation-create-tag-response-body
- name: Customer
  property_count: 14
  slug: shipstation-customer
- name: CustomerPaginatedList
  property_count: 4
  slug: shipstation-customerpaginatedlist
- name: delete_scheduled_pickup_response_body
  property_count: 1
  slug: shipstation-delete-scheduled-pickup-response-body
- name: delivery_predictions_request_body
  property_count: 6
  slug: shipstation-delivery-predictions-request-body
- name: delivery_predictions_response_body
  property_count: 2
  slug: shipstation-delivery-predictions-response-body
- name: Dimensions
  property_count: 4
  slug: shipstation-dimensions
- name: empty_response_body
  property_count: 0
  slug: shipstation-empty-response-body
- name: error_response_body
  property_count: 2
  slug: shipstation-error-response-body
- name: estimate_rates_request_body
  property_count: 13
  slug: shipstation-estimate-rates-request-body
- name: estimate_rates_response_body
  property_count: 0
  slug: shipstation-estimate-rates-response-body
- name: freight_shipment_response_body
  property_count: 11
  slug: shipstation-freight-shipment-response-body
- name: freight_shipment_tracking_response_body
  property_count: 12
  slug: shipstation-freight-shipment-tracking-response-body
- name: freight_tracking_response_body
  property_count: 9
  slug: shipstation-freight-tracking-response-body
- name: Fulfillment
  property_count: 11
  slug: shipstation-fulfillment
- name: FulfillmentPaginatedList
  property_count: 4
  slug: shipstation-fulfillmentpaginatedlist
- name: get_carrier_settings_response_body
  property_count: 0
  slug: shipstation-get-carrier-settings-response-body
- name: get_freight_quotes_request_body
  property_count: 8
  slug: shipstation-get-freight-quotes-request-body
- name: get_manifest_by_id_response_body
  property_count: 10
  slug: shipstation-get-manifest-by-id-response-body
- name: get_package_type_by_id_response_body
  property_count: 5
  slug: shipstation-get-package-type-by-id-response-body
- name: get_rate_by_id_response_body
  property_count: 26
  slug: shipstation-get-rate-by-id-response-body
- name: get_service_point_by_id_response_body
  property_count: 1
  slug: shipstation-get-service-point-by-id-response-body
- name: get_service_points_request
  property_count: 8
  slug: shipstation-get-service-points-request
- name: get_tracking_log_response_body
  property_count: 16
  slug: shipstation-get-tracking-log-response-body
- name: label
  property_count: 47
  slug: shipstation-label-2
- name: Label
  property_count: 11
  slug: shipstation-label
- name: LabelCreateRequest
  property_count: 12
  slug: shipstation-labelcreaterequest
- name: list_batch_errors_response_body
  property_count: 2
  slug: shipstation-list-batch-errors-response-body
- name: list_batches_response_body
  property_count: 5
  slug: shipstation-list-batches-response-body
- name: list_documents_response_body
  property_count: 0
  slug: shipstation-list-documents-response-body
- name: list_manifests_response_body
  property_count: 5
  slug: shipstation-list-manifests-response-body
- name: list_package_types_response_body
  property_count: 1
  slug: shipstation-list-package-types-response-body
- name: list_pickup_response_body
  property_count: 5
  slug: shipstation-list-pickup-response-body
- name: list_service_points_response_body
  property_count: 4
  slug: shipstation-list-service-points-response-body
- name: list_shipment_labels_response_body
  property_count: 0
  slug: shipstation-list-shipment-labels-response-body
- name: list_tags_response_body
  property_count: 1
  slug: shipstation-list-tags-response-body
- name: multi_label_response_body
  property_count: 49
  slug: shipstation-multi-label-response-body
- name: ShipStation Order
  property_count: 27
  slug: shipstation-order
- name: OrderCreateRequest
  property_count: 29
  slug: shipstation-ordercreaterequest
- name: OrderItem
  property_count: 15
  slug: shipstation-orderitem
- name: OrderPaginatedList
  property_count: 4
  slug: shipstation-orderpaginatedlist
- name: Package
  property_count: 5
  slug: shipstation-package
- name: pickup_response_body
  property_count: 12
  slug: shipstation-pickup-response-body
- name: process_batch_request_body
  property_count: 4
  slug: shipstation-process-batch-request-body
- name: Product
  property_count: 31
  slug: shipstation-product
- name: ProductPaginatedList
  property_count: 4
  slug: shipstation-productpaginatedlist
- name: Rate
  property_count: 4
  slug: shipstation-rate
- name: rate_shopper_response
  property_count: 8
  slug: shipstation-rate-shopper-response
- name: RateRequest
  property_count: 12
  slug: shipstation-raterequest
- name: register_document_request_body
  property_count: 3
  slug: shipstation-register-document-request-body
- name: register_document_response_body
  property_count: 2
  slug: shipstation-register-document-response-body
- name: schedule_pickup_request_body
  property_count: 12
  slug: shipstation-schedule-pickup-request-body
- name: schedule_pickup_response_body
  property_count: 12
  slug: shipstation-schedule-pickup-response-body
- name: send_documents_response_body
  property_count: 2
  slug: shipstation-send-documents-response-body
- name: ShipStation Shipment
  property_count: 22
  slug: shipstation-shipment
- name: ShipmentPaginatedList
  property_count: 4
  slug: shipstation-shipmentpaginatedlist
- name: Store
  property_count: 14
  slug: shipstation-store
- name: Tag
  property_count: 3
  slug: shipstation-tag
- name: tokens_get_ephemeral_token_response_body
  property_count: 2
  slug: shipstation-tokens-get-ephemeral-token-response-body
- name: tote_create_batch_request
  property_count: 2
  slug: shipstation-tote-create-batch-request
- name: tote_quantity_response
  property_count: 2
  slug: shipstation-tote-quantity-response
- name: tote
  property_count: 5
  slug: shipstation-tote
- name: tote_update_request
  property_count: 3
  slug: shipstation-tote-update-request
- name: update_carrier_settings_request_body
  property_count: 0
  slug: shipstation-update-carrier-settings-request-body
- name: update_package_type_request_body
  property_count: 5
  slug: shipstation-update-package-type-request-body
- name: validate_address_request_body
  property_count: 0
  slug: shipstation-validate-address-request-body
- name: validate_address_response_body
  property_count: 0
  slug: shipstation-validate-address-response-body
- name: void_label_response_body
  property_count: 3
  slug: shipstation-void-label-response-body
- name: Warehouse
  property_count: 6
  slug: shipstation-warehouse
- name: WarehouseCreateRequest
  property_count: 4
  slug: shipstation-warehousecreaterequest
- name: Webhook
  property_count: 14
  slug: shipstation-webhook
- name: WebhookCreateRequest
  property_count: 4
  slug: shipstation-webhookcreaterequest
- name: Weight
  property_count: 3
  slug: shipstation-weight
json_structures:
- name: ShipStation Order Structure
  property_count: 0
  slug: shipstation-order-structure
- name: ShipStation Structure
  property_count: 0
  slug: shipstation-structure
jsonld:
- class_count: 43
  name: Shipstation Context
  property_count: 20
  slug: shipstation-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.shipstation.com over HTTP.
  name: ShipStation MCP Server
  slug: shipstation
modified: '2026-05-30'
name: ShipStation
nav: Providers
network: true
overview: 'ShipStation publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including Accounts API, Carriers API, Customers API, and 33 more. Tagged areas include ShipStation, E-Commerce, Labels, Logistics, and Order Management.


  The ShipStation catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  ShipStation''s developer surface includes changelog, pricing, authentication, documentation, API reference, getting-started guide, support, and 37 more developer resources.'
plans:
- name: ShipStation Plans Pricing
  plan_count: 10
  slug: shipstation-plans-pricing
- name: ShipStation Price Estimates
  plan_count: 0
  slug: shipstation-price-estimates
random_paper: 6
rate_limits:
- limit_count: 1
  name: ShipStation Rate Limits
  slug: shipstation-rate-limits
rules:
- authorship: generated
  effective_rule_count: 32
  extends:
  - spectral:asyncapi
  name: ShipStation — asyncapi rules
  rule_count: 5
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 4
  slug: shipstation-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: ShipStation — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: shipstation-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: ShipStation API Rules
  rule_count: 13
  severity_counts:
    error: 5
    hint: 0
    info: 3
    warn: 5
  slug: shipstation-rules
score:
  band: strong
  composite: 63.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 60.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.98
  coverage:
    artifact_dirs: 43
    catalog_earned: 87.0
    catalog_earned_first_party: 20.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 78.4
    developer_ergonomics: 54.0
    discoverability: 73.3
    operational_transparency: 59.5
  previous_composite: 63.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 14.3
      total: 35
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/shipstation/shipstation-2026-06-20T193826.png
security:
- kind: authentication
  name: ShipStation Authentication
  slug: shipstation-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ShipStation Domain Security
  slug: shipstation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: shipstation-create-and-ship-order
  slug: shipstation-create-and-ship-order
  url: https://artifacts.apis.io/shipstation/skills/shipstation-create-and-ship-order.md
- name: shipstation-manage-account-images
  slug: shipstation-manage-account-images
  url: https://artifacts.apis.io/shipstation/skills/shipstation-manage-account-images.md
- name: shipstation-shipments-create-and-list
  slug: shipstation-shipments-create-and-list
  url: https://artifacts.apis.io/shipstation/skills/shipstation-shipments-create-and-list.md
- name: shipstation-webhooks-subscribe-and-list
  slug: shipstation-webhooks-subscribe-and-list
  url: https://artifacts.apis.io/shipstation/skills/shipstation-webhooks-subscribe-and-list.md
slug: shipstation
tags:
- ShipStation
- E-Commerce
- Labels
- Logistics
- Order Management
- Shipping
- Warehousing
website: https://www.shipstation.com
---
