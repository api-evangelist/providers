---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 208
  human_in_the_loop: 10
  name: fabric Agentic Access
  operation_count: 306
  slug: fabric-com-agentic-access
  summary_line: 306 operations · 208 acting · 10 human-in-the-loop
api_count: 16
apis:
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: This endpoint helps perform additional operations for inventory management.
  name: fabric Actions Endpoints API
  slug: fabric-com-actions-endpoints-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: Address endpoints are used to add add, update and remove addresses from the Cart.
  name: fabric Addresses API
  slug: fabric-com-addresses-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: These endpoints help create appeasement requests.
  name: fabric Appeasements API
  slug: fabric-com-appeasements-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: Item attributes are the objective and factual descriptions of items that shoppers see when they browse through your site. Attributes may be technical specifications like size, weight, etc., design spe
  name: fabric Attributes API
  slug: fabric-com-attributes-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: These endpoints allow apps to authenticate themselves or their end users using fabric Identity. The main objective of these endpoints is to provide access tokens to applications, allowing them to invo
  name: fabric Authentication Endpoints API
  slug: fabric-com-authentication-endpoints-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: Set of endpoints to help bulk import of items, bundles, categories and attributes through CSV files
  name: fabric Bulk Import API
  slug: fabric-com-bulk-import-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: These endpoints check eligibility of order cancellation requests and if eligible, processes order cancellation.
  name: fabric Cancellations API
  slug: fabric-com-cancellations-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: The Cart Actions API from fabric — 3 operation(s) for cart actions.
  name: fabric Cart Actions API
  slug: fabric-com-cart-actions-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: Cart adjustment endpoints are used to add, update and remove adjustments at the Cart level.
  name: fabric Cart Adjustments API
  slug: fabric-com-cart-adjustments-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: Cart endpoints are used to do basic cart operations, such as create a cart, add item to the corresponding cart, update items, remove items, delete cart, update status of the cart, and more.
  name: fabric Cart API
  slug: fabric-com-cart-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: Cart fee endpoints are used to add, update and remove fees at the Cart level.
  name: fabric Cart Fees API
  slug: fabric-com-cart-fees-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: Cart endpoints are used to perform basic cart operations, such as create, update, delete and more.
  name: fabric Carts API
  slug: fabric-com-carts-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: Retrieve an import template, import a file to the Catalog Connector, view import and export status, and download a previously processed file.
  name: fabric Catalog Connector Files API
  slug: fabric-com-catalog-connector-files-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: Export data from the Catalog Connector and retrieve the status of previously processed files.
  name: fabric Catalog Connector Jobs API
  slug: fabric-com-catalog-connector-jobs-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: Supports product operations based on Item ID.
  name: fabric Catalog Connector Operations by Item ID API
  slug: fabric-com-catalog-connector-operations-by-item-id-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: Supports product operations based on Product ID.
  name: fabric Catalog Connector Operations by Product ID API
  slug: fabric-com-catalog-connector-operations-by-product-id-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: Supports product operations based on SKU.
  name: fabric Catalog Connector Operations by SKU API
  slug: fabric-com-catalog-connector-operations-by-sku-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: The Categories API from fabric — 2 operation(s) for categories.
  name: fabric Categories API
  slug: fabric-com-categories-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: Categories (also called hierarchies or nodes) are hierarchical structures to organize items and services into intuitive groups. Organizing items in this way simplifies item discovery and lifecycle man
  name: fabric Category API
  slug: fabric-com-category-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: The Checkout Session endpoint lets you create and complete a checkout session, and place an order for the cart items.
  name: fabric Checkout Session API
  slug: fabric-com-checkout-session-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: Counter refers to inventory positions such as, available, in-transit, on-hand, or other custom positions. These endpoints let you read, update, and create custom counters that suit your business use c
  name: fabric Counters API
  slug: fabric-com-counters-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: Coupon endpoints are used to add and remove coupons from the Cart
  name: fabric Coupons API
  slug: fabric-com-coupons-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: Credits are refunds to customers, often in the form of gift cards or credit notes, when customers have made payments with cash or a card that has subsequently expired. Credits are provided during orde
  name: fabric Credits API
  slug: fabric-com-credits-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: These endpoints provide the features for store admins to create and manage customers' addresses.
  name: fabric Customer Address API
  slug: fabric-com-customer-address-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: Customer endpoints are used do basic customer operations, such as update a customer, add attributes and more.
  name: fabric Customer API
  slug: fabric-com-customer-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: These endpoints provide the features for store admins to create and manage customers' details.
  name: fabric Customer Profile API
  slug: fabric-com-customer-profile-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: These endpoints provide the feature for customers or shoppers to independently manage their details in the storefront.
  name: fabric Customer Self API
  slug: fabric-com-customer-self-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: These endpoints deal with potential fraud orders.
  name: fabric Frauds API
  slug: fabric-com-frauds-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: Fulfillment adjustments endpoints are used to add, update and remove adjustments at the Fulfillment level.
  name: fabric Fulfillment Adjustments API
  slug: fabric-com-fulfillment-adjustments-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: Fulfillment fees endpoints are used to add, update and remove fees at the Fulfillment level.
  name: fabric Fulfillment Fees API
  slug: fabric-com-fulfillment-fees-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: Fulfillment endpoints are used to add add, update and remove fulfillments from the Cart.
  name: fabric Fulfillments API
  slug: fabric-com-fulfillments-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: Search for products based on the specified filter conditions.
  name: fabric General Catalog Connector Operations API
  slug: fabric-com-general-catalog-connector-operations-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: XM Global Components API allows you to fetch all the live global component data
  name: fabric Global Components API
  slug: fabric-com-global-components-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: fabric **Inventory** API lets organizations use *Inventory* as a standalone service, which functions as the repository of product availability for order fulfillment. Typically, Storefront Websites uti
  name: fabric Inventory API
  slug: fabric-com-inventory-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: These endpoints help in performing inventory import file config operations
  name: fabric Inventory Import Configs API
  slug: fabric-com-inventory-import-configs-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: Inventory Imports endpoints let you upload and download inventory details, in bulk, using a CSV file to and from AWS (Amazon Web Service) server presigned S3 URL that is generated from the Order servi
  name: fabric Inventory Imports API
  slug: fabric-com-inventory-imports-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: fabric **Invoices** API helps in generating invoices that can be used by any third party system for order fulfillment operation.
  name: fabric Invoices API
  slug: fabric-com-invoices-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: The Item Actions API from fabric — 3 operation(s) for item actions.
  name: fabric Item Actions API
  slug: fabric-com-item-actions-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: Item adjustments endpoints are used to add, update and remove adjustments at the Item level.
  name: fabric Item Adjustments API
  slug: fabric-com-item-adjustments-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: Item fee endpoints are used to add, update and remove fees at the Item level.
  name: fabric Item Fees API
  slug: fabric-com-item-fees-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: Item endpoints are used to add, update and remove items from the Cart.
  name: fabric Items API
  slug: fabric-com-items-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: XM Menu API allows you to fetch menus and their items
  name: fabric Menu API
  slug: fabric-com-menu-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: Network refers to a group of locations having a group of SKUs in each location. These endpoints let you read, create, and manage an inventory-network by location, brand, or any other custom attributes
  name: fabric Networks API
  slug: fabric-com-networks-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: The Optimize API from fabric — 4 operation(s) for optimize.
  name: fabric Optimize API
  slug: fabric-com-optimize-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: Order draft endpoints are used to create an order draft or get a generated order draft.
  name: fabric OrderDrafts API
  slug: fabric-com-orderdrafts-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: These endpoints create orders, update pickup details (for BOPIS scenarios) and get order details.
  name: fabric Orders API
  slug: fabric-com-orders-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: XM Pages API allows you to fetch all the live pages, or a live page by a specific URL
  name: fabric Pages API
  slug: fabric-com-pages-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: Payments endpoints are used to add add, update and remove payments from the Cart.
  name: fabric Payments API
  slug: fabric-com-payments-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: The Platform API from fabric — 1 operation(s) for platform.
  name: fabric Platform API
  slug: fabric-com-platform-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: The Prices API from fabric — 4 operation(s) for prices.
  name: fabric Prices API
  slug: fabric-com-prices-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: '**Product**, a subset of Product Catalog endpoints, aims at making item management more efficient. They create, update, and get items, which may be individual items or collection of items (called bund'
  name: fabric Product API
  slug: fabric-com-product-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: The Promotions API from fabric — 5 operation(s) for promotions.
  name: fabric Promotions API
  slug: fabric-com-promotions-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: The Real-time Pricing Engine API from fabric — 3 operation(s) for real-time pricing engine.
  name: fabric Real-time Pricing Engine API
  slug: fabric-com-real-time-pricing-engine-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: These endpoints help in performing reserved network operations
  name: fabric ReservedNetwork Endpoints API
  slug: fabric-com-reservednetwork-endpoints-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: These endpoints check eligibility of order return or exchanges requests and, if eligible, processes order return or exchanges.
  name: fabric Returns API
  slug: fabric-com-returns-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: fabric **Shipments** API is a multi-tenant service that enables you to manage shipments for existing 'Allocations.' Shipments serve as records of the locations from which an order was fulfilled. Typic
  name: fabric Shipments API
  slug: fabric-com-shipments-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: These endpoints track orders.
  name: fabric Tracking API
  slug: fabric-com-tracking-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: The transfer-shipment-controller API from fabric — 9 operation(s) for transfer-shipment-controller.
  name: fabric Transfer Shipment Controller API
  slug: fabric-com-transfer-shipment-controller-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: Validation endpoints are used to pass in data from fabric and third-party services to perform business logic on the Cart
  name: fabric Validations API
  slug: fabric-com-validations-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: CartPayments endpoints are used to authorize or void payments that are located within the shopping cart.
  name: fabric Cart Payments API
  slug: fabric-com-cart-payments-api
- baseURL: https://{customer_name}.login.fabric.inc
  baseurl_source: declared
  description: LineItem endpoints are used to performbasic lineItem operations, such as create, update, delete and more.
  name: fabric Line Items API
  slug: fabric-com-line-items-api
artifact_total: 157
collections:
- collection_type: open
  name: Cart API
  slug: open-fabric-cart
- collection_type: open
  name: Catalog - Connector
  slug: open-fabric-catalog
- collection_type: open
  name: Checkout
  slug: open-fabric-checkout
- collection_type: open
  name: Cart Actions Endpoints API
  slug: open-fabric-com-actions-endpoints-api
- collection_type: open
  name: Cart Actions Endpoints Addresses API
  slug: open-fabric-com-addresses-api
- collection_type: open
  name: Cart Actions Endpoints Appeasements API
  slug: open-fabric-com-appeasements-api
- collection_type: open
  name: Cart Actions Endpoints Attributes API
  slug: open-fabric-com-attributes-api
- collection_type: open
  name: Cart Actions Endpoints Authentication Endpoints API
  slug: open-fabric-com-authentication-endpoints-api
- collection_type: open
  name: Cart Actions Endpoints Bulk Import API
  slug: open-fabric-com-bulk-import-api
- collection_type: open
  name: Cart Actions Endpoints Cancellations API
  slug: open-fabric-com-cancellations-api
- collection_type: open
  name: Endpoints Cart Actions API
  slug: open-fabric-com-cart-actions-api
- collection_type: open
  name: Cart Actions Endpoints Cart Adjustments API
  slug: open-fabric-com-cart-adjustments-api
- collection_type: open
  name: Actions Endpoints Cart API
  slug: open-fabric-com-cart-api
- collection_type: open
  name: Cart Actions Endpoints Cart Fees API
  slug: open-fabric-com-cart-fees-api
- collection_type: open
  name: Cart Actions Endpoints CartPayments API
  slug: open-fabric-com-cartpayments-api
- collection_type: open
  name: Cart Actions Endpoints Carts API
  slug: open-fabric-com-carts-api
- collection_type: open
  name: Cart Actions Endpoints Catalog Connector Files API
  slug: open-fabric-com-catalog-connector-files-api
- collection_type: open
  name: Cart Actions Endpoints Catalog Connector Jobs API
  slug: open-fabric-com-catalog-connector-jobs-api
- collection_type: open
  name: Cart Actions Endpoints Catalog Connector Operations by Item ID API
  slug: open-fabric-com-catalog-connector-operations-by-item-id-api
- collection_type: open
  name: Cart Actions Endpoints Catalog Connector Operations by Product ID API
  slug: open-fabric-com-catalog-connector-operations-by-product-id-api
- collection_type: open
  name: Cart Actions Endpoints Catalog Connector Operations by SKU API
  slug: open-fabric-com-catalog-connector-operations-by-sku-api
- collection_type: open
  name: Cart Actions Endpoints Categories API
  slug: open-fabric-com-categories-api
- collection_type: open
  name: Cart Actions Endpoints Category API
  slug: open-fabric-com-category-api
- collection_type: open
  name: Cart Actions Endpoints Checkout Session API
  slug: open-fabric-com-checkout-session-api
- collection_type: open
  name: Cart Actions Endpoints Counters API
  slug: open-fabric-com-counters-api
- collection_type: open
  name: Cart Actions Endpoints Coupons API
  slug: open-fabric-com-coupons-api
- collection_type: open
  name: Cart Actions Endpoints Credits API
  slug: open-fabric-com-credits-api
- collection_type: open
  name: Cart Actions Endpoints Customer Address API
  slug: open-fabric-com-customer-address-api
- collection_type: open
  name: Cart Actions Endpoints Customer API
  slug: open-fabric-com-customer-api
- collection_type: open
  name: Cart Actions Endpoints Customer Profile API
  slug: open-fabric-com-customer-profile-api
- collection_type: open
  name: Cart Actions Endpoints Customer Self API
  slug: open-fabric-com-customer-self-api
- collection_type: open
  name: Cart Actions Endpoints Frauds API
  slug: open-fabric-com-frauds-api
- collection_type: open
  name: Cart Actions Endpoints Fulfillment Adjustments API
  slug: open-fabric-com-fulfillment-adjustments-api
- collection_type: open
  name: Cart Actions Endpoints Fulfillment Fees API
  slug: open-fabric-com-fulfillment-fees-api
- collection_type: open
  name: Cart Actions Endpoints Fulfillments API
  slug: open-fabric-com-fulfillments-api
- collection_type: open
  name: Cart Actions Endpoints General Catalog Connector Operations API
  slug: open-fabric-com-general-catalog-connector-operations-api
- collection_type: open
  name: Cart Actions Endpoints Global Components API
  slug: open-fabric-com-global-components-api
- collection_type: open
  name: Cart Actions Endpoints Inventory API
  slug: open-fabric-com-inventory-api
- collection_type: open
  name: Cart Actions Endpoints Inventory Import Configs API
  slug: open-fabric-com-inventory-import-configs-api
- collection_type: open
  name: Cart Actions Endpoints Inventory Imports API
  slug: open-fabric-com-inventory-imports-api
- collection_type: open
  name: Cart Actions Endpoints Invoices API
  slug: open-fabric-com-invoices-api
- collection_type: open
  name: Cart Actions Endpoints Item Actions API
  slug: open-fabric-com-item-actions-api
- collection_type: open
  name: Cart Actions Endpoints Item Adjustments API
  slug: open-fabric-com-item-adjustments-api
- collection_type: open
  name: Cart Actions Endpoints Item Fees API
  slug: open-fabric-com-item-fees-api
- collection_type: open
  name: Cart Actions Endpoints Items API
  slug: open-fabric-com-items-api
- collection_type: open
  name: Cart Actions Endpoints LineItems API
  slug: open-fabric-com-lineitems-api
- collection_type: open
  name: Cart Actions Endpoints Menu API
  slug: open-fabric-com-menu-api
- collection_type: open
  name: Cart Actions Endpoints Networks API
  slug: open-fabric-com-networks-api
- collection_type: open
  name: Cart Actions Endpoints Optimize API
  slug: open-fabric-com-optimize-api
- collection_type: open
  name: Cart Actions Endpoints OrderDrafts API
  slug: open-fabric-com-orderdrafts-api
- collection_type: open
  name: Cart Actions Endpoints Orders API
  slug: open-fabric-com-orders-api
- collection_type: open
  name: Cart Actions Endpoints Pages API
  slug: open-fabric-com-pages-api
- collection_type: open
  name: Cart Actions Endpoints Payments API
  slug: open-fabric-com-payments-api
- collection_type: open
  name: Cart Actions Endpoints Platform API
  slug: open-fabric-com-platform-api
- collection_type: open
  name: Cart Actions Endpoints Prices API
  slug: open-fabric-com-prices-api
- collection_type: open
  name: Cart Actions Endpoints Product API
  slug: open-fabric-com-product-api
- collection_type: open
  name: Cart Actions Endpoints Promotions API
  slug: open-fabric-com-promotions-api
- collection_type: open
  name: Cart Actions Endpoints Real-time Pricing Engine API
  slug: open-fabric-com-real-time-pricing-engine-api
- collection_type: open
  name: Cart Actions Endpoints ReservedNetwork Endpoints API
  slug: open-fabric-com-reservednetwork-endpoints-api
- collection_type: open
  name: Cart Actions Endpoints Returns API
  slug: open-fabric-com-returns-api
- collection_type: open
  name: Cart Actions Endpoints Shipments API
  slug: open-fabric-com-shipments-api
- collection_type: open
  name: Cart Actions Endpoints Tracking API
  slug: open-fabric-com-tracking-api
- collection_type: open
  name: Cart Actions Endpoints transfer-shipment-controller API
  slug: open-fabric-com-transfer-shipment-controller-api
- collection_type: open
  name: Cart Actions Endpoints Validations API
  slug: open-fabric-com-validations-api
- collection_type: open
  name: Customers
  slug: open-fabric-customers
- collection_type: open
  name: Experiences v2 (XM v2)
  slug: open-fabric-experiences
- collection_type: open
  name: Authentication v3
  slug: open-fabric-identity
- collection_type: open
  name: fabric Inventory API
  slug: open-fabric-inventory
- collection_type: open
  name: Orders - Invoices API
  slug: open-fabric-invoices
- collection_type: open
  name: Offers - Prices
  slug: open-fabric-offers-prices
- collection_type: open
  name: Offers - Real-time Pricing Engine
  slug: open-fabric-offers-pricing
- collection_type: open
  name: Offers - Promotions
  slug: open-fabric-offers-promotions
- collection_type: open
  name: fabric Orders API
  slug: open-fabric-orders
- collection_type: open
  name: Product Catalog
  slug: open-fabric-pim
- collection_type: open
  name: fabric Orders API
  slug: open-fabric-product-agent
- collection_type: open
  name: Orders - Shipments API
  slug: open-fabric-shipments
- collection_type: open
  name: Cart Orchestrator API
  slug: open-fabric-shopperxp
common:
- group: company
  title: ''
  type: Website
  url: https://www.fabric.inc/
- group: other
  href: https://artifacts.apis.io/fabric-com/capabilities/fabric-com-capability-edges.yml
  title: fabric Business Capability Map
  type: CapabilityMap
  url: capabilities/fabric-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fabric-com/agentic-access/fabric-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fabric-com-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/fabric-com/security/fabric-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fabric-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/fabric-com/authentication/fabric-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fabric-com-authentication.yml
- group: start
  title: ''
  type: Signup
  url: https://fabric.inc/request-demo
- group: start
  title: fabric Developer Knowledge Base
  type: Portal
  url: https://developer.fabric.inc/home
- group: docs
  title: fabric v3 API Reference
  type: Documentation
  url: https://developer.fabric.inc/v3/api-reference
- group: docs
  title: fabric Developer Docs (llms.txt index)
  type: Documentation
  url: https://developer.fabric.inc/llms.txt
- group: auth
  title: fabric Identity / OAuth2
  type: Authentication
  url: https://developer.fabric.inc/v3/api-reference/identity
- group: operate
  title: fabric Release Notes
  type: ChangeLog
  url: https://developer.fabric.inc/release-notes
- group: company
  title: fabric Blog
  type: Blog
  url: https://fabric.inc/blog
- group: company
  title: About fabric
  type: About
  url: https://fabric.inc/company/about
- group: operate
  title: Contact fabric
  type: ContactUs
  url: https://fabric.inc/contact-us
- group: build
  title: FabricCommerce on GitHub
  type: GitHub
  url: https://github.com/FabricCommerce
- group: build
  title: Public Postman Collections
  type: Postman
  url: https://github.com/FabricCommerce/public-fabric-api-postman-collections
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fabricinc
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/fabriccommerce
- group: company
  title: fabric News
  type: PressRoom
  url: https://fabric.inc/news
- group: commercial
  href: https://artifacts.apis.io/fabric-com/plans/fabric-com-plans-pricing.yml
  title: API Commons Plans
  type: Plans
  url: plans/fabric-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/fabric-com/rate-limits/fabric-com-rate-limits.yml
  title: API Commons Rate Limits
  type: RateLimits
  url: rate-limits/fabric-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fabric-com/finops/fabric-com-finops.yml
  title: API Commons FinOps
  type: FinOps
  url: finops/fabric-com-finops.yml
- group: design
  href: https://artifacts.apis.io/fabric-com/vocabulary/fabric-com-vocabulary.yml
  title: fabric Vocabulary
  type: Vocabulary
  url: vocabulary/fabric-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fabric-com/json-ld/fabric-com-context.jsonld
  title: fabric JSON-LD Context
  type: JSONLD
  url: json-ld/fabric-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/fabric-com/rules/fabric-com-rules.yml
  title: fabric Spectral Ruleset
  type: SpectralRules
  url: rules/fabric-com-rules.yml
created: '2026-05-25'
description: fabric is a composable, headless commerce platform. Its API covers catalog and product information management, pricing and promotions, cart and checkout, orders and order management, inventory, customers and addresses, and returns and appeasements.
examples:
- key_count: 2
  name: Fabric Create Cart Example
  slug: fabric-create-cart-example
- key_count: 2
  name: Fabric Evaluate Cart Pricing Example
  slug: fabric-evaluate-cart-pricing-example
- key_count: 2
  name: Fabric Toggle Promotion Example
  slug: fabric-toggle-promotion-example
- key_count: 2
  name: Fabric Update Order Status Example
  slug: fabric-update-order-status-example
finops:
- has_sources: false
  method: generated
  name: fabric Finops
  primary_unit: ''
  service_category: ''
  slug: fabric-com-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fabric-com.png
json_schemas:
- name: fabric Cart
  property_count: 8
  slug: fabric-cart
- name: fabric Order
  property_count: 14
  slug: fabric-order
- name: fabric Product
  property_count: 10
  slug: fabric-product
- name: fabric Promotion
  property_count: 12
  slug: fabric-promotion
json_structures:
- name: Fabric Order Structure
  property_count: 0
  slug: fabric-order-structure
- name: Fabric Product Structure
  property_count: 0
  slug: fabric-product-structure
jsonld:
- class_count: 32
  name: Fabric Com Context
  property_count: 5
  slug: fabric-com-context
layout: provider
modified: '2026-09-15'
name: fabric
nav: Providers
network: true
overview: 'fabric publishes 16 API contracts, indexed on the [APIs.io](https://apis.io/) network as 61 APIs, including Actions Endpoints API, Addresses API, Appeasements API, and 58 more. Tagged areas include Commerce, Composable Commerce, Headless Commerce, E-Commerce, and Retail.


  The fabric catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  fabric''s developer surface includes authentication, signup flow, developer portal, documentation, changelog, engineering blog, GitHub presence, and 18 more developer resources.'
plans:
- name: fabric Plans Pricing
  plan_count: 2
  slug: fabric-com-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 0
  name: fabric Rate Limits
  slug: fabric-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: fabric — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: fabric-com-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: fabric API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: fabric-com-rules
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 19.5
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 35.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.77
  coverage:
    artifact_dirs: 24
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 23.5
    contract_quality: 66.1
    developer_ergonomics: 25.6
    discoverability: 71.4
    operational_transparency: 4.8
  previous_composite: 36.8
  provenance:
    agentic_access: derived
    contracts:
      callable: 90.2
      derived: 0
      marker_coverage: 21.3
      total: 61
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/fabric-com/fabric-com-2026-06-20T181000.png
security:
- kind: authentication
  name: fabric Authentication
  slug: fabric-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: fabric Domain Security
  slug: fabric-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fabric-com
tags:
- Commerce
- Composable Commerce
- Headless Commerce
- E-Commerce
- Retail
- Cart
- Catalog
- Product Information Management
- OMS
- Inventory
- Offers
- Pricing
- Promotions
- Checkout
- Identity
- Experience
- Agentic Commerce
website: https://www.fabric.inc/
---
