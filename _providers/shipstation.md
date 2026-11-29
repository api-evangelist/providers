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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: verified
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: false
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.9
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: ShipStation Agentic Access
  operation_count: 37
  slug: shipstation-agentic-access
  summary_line: 37 operations · 18 acting
api_count: 1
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
- baseURL: https://ssapi.shipstation.com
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
- baseURL: https://ssapi.shipstation.com
  baseurl_source: spec
  description: Manage product records
  name: ShipStation Products API
  phrasing_intents:
  - id: listProducts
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
- baseURL: https://ssapi.shipstation.com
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
- baseURL: https://ssapi.shipstation.com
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
- baseURL: https://ssapi.shipstation.com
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
artifact_total: 93
asyncapis:
- description: AsyncAPI description of the ShipStation V1 outbound webhook surface. ShipStation delivers event notifications by issuing HTTP POST requests with a JSON body to a `target_url` that the customer registe
  name: ShipStation Webhooks
  slug: shipstation-webhooks-asyncapi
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
  title: ''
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
- name: Carrier
  property_count: 8
  slug: shipstation-carrier
- name: CarrierService
  property_count: 6
  slug: shipstation-carrierservice
- name: Customer
  property_count: 14
  slug: shipstation-customer
- name: CustomerPaginatedList
  property_count: 4
  slug: shipstation-customerpaginatedlist
- name: Dimensions
  property_count: 4
  slug: shipstation-dimensions
- name: Fulfillment
  property_count: 11
  slug: shipstation-fulfillment
- name: FulfillmentPaginatedList
  property_count: 4
  slug: shipstation-fulfillmentpaginatedlist
- name: Label
  property_count: 11
  slug: shipstation-label
- name: LabelCreateRequest
  property_count: 12
  slug: shipstation-labelcreaterequest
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
- name: Product
  property_count: 31
  slug: shipstation-product
- name: ProductPaginatedList
  property_count: 4
  slug: shipstation-productpaginatedlist
- name: Rate
  property_count: 4
  slug: shipstation-rate
- name: RateRequest
  property_count: 12
  slug: shipstation-raterequest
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
overview: 'ShipStation publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Accounts API, Carriers API, Customers API, and 8 more. Tagged areas include ShipStation, E-Commerce, Labels, Logistics, and Order Management.


  The ShipStation catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  ShipStation''s developer surface includes pricing, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 15 more developer resources.'
plans:
- name: ShipStation Plans Pricing
  plan_count: 10
  slug: shipstation-plans-pricing
- name: ShipStation Price Estimates
  plan_count: 0
  slug: shipstation-price-estimates
random_paper: 10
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
  composite: 54.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 15.1
      score: 18.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 52.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.57
  coverage:
    artifact_dirs: 31
    catalog_earned: 84.0
    catalog_earned_first_party: 20.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 27.3
    contract_quality: 73.0
    developer_ergonomics: 48.8
    discoverability: 66.7
    operational_transparency: 23.8
  previous_composite: 54.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.6
  schema_version: 0.30.0
  scored_at: '2026-11-28'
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
