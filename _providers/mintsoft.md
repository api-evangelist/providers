---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 69
  human_in_the_loop: 0
  name: Mintsoft Agentic Access
  operation_count: 187
  slug: mintsoft-agentic-access
  summary_line: 187 operations · 69 acting
api_count: 1
apis:
- description: Mintsoft provides a cloud‑based warehouse management API as documented on their Swagger UI.
  name: Mintsoft API
  slug: mintsoft-api
- baseURL: https://api.mintsoft.co.uk
  baseurl_source: declared
  description: Actions around Invoicing.
  name: Mintsoft Accounting API
  phrasing_intents:
  - id: Accounting_ListInvoices
    intent: List confirmed invoices
    question: Which confirmed invoices have been raised for a client?
  - id: Accounting_GetInvoicesAll
    intent: Get all confirmed invoices
    question: Can I pull every confirmed invoice summary at once?
  - id: Accounting_GetInvoices
    intent: Get a confirmed invoice
    question: What are the totals on a specific confirmed invoice?
  - id: Accounting_GetInvoiceOrders
    intent: List an invoice's order charges
    question: Which order charges make up a confirmed invoice?
  - id: Accounting_GetInvoiceItemForOrder
    intent: Find the invoice item for an order
    question: What did an order get charged on the invoice?
  - id: Accounting_AddCourierCost
    intent: Add a courier cost to an invoice item
    question: How do I add a courier cost to an invoice item that failed to price?
  - id: Accounting_GetInvoiceReturns
    intent: List an invoice's return charges
    question: Which return charges are on a confirmed invoice?
  - id: Accounting_GetInvoiceGoodsIn
    intent: List an invoice's goods in charges
    question: Which goods in (ASN) charges are on a confirmed invoice?
  phrasing_ops: 15
  slug: mintsoft-accounting-api
- baseURL: https://api.mintsoft.co.uk
  baseurl_source: declared
  conformant_ops: 1
  description: ASN(Advanced Shipping Notice) - For Advising of Deliveries into the Warehouse
  name: Mintsoft ASN API
  phrasing_intents:
  - id: ASN_CreateASN
    intent: Create an Advanced Shipping Notice
    question: How do I advise a delivery into the warehouse with an Advanced Shipping Notice?
  - id: ASN_GetASN
    intent: Get an Advanced Shipping Notice
    question: What are the latest details of an ASN?
  - id: ASN_UpdateASN
    intent: Update an Advanced Shipping Notice
    question: How do I change the estimated delivery date on an existing ASN?
  - id: ASN_DeleteASN
    intent: Delete an Advanced Shipping Notice
    question: Can I delete an ASN I no longer need?
  - id: ASN_ListASNs
    intent: List Advanced Shipping Notices
    question: Which ASNs are still awaiting put away?
  - id: ASN_UploadConnectAction
    intent: Register a webhook for an ASN
    question: How do I get a webhook called when an ASN is booked in?
  - id: ASN_GetStatuses
    intent: List ASN statuses
    question: What status values can an Advanced Shipping Notice have?
  - id: ASN_GetGoodsInTypes
    intent: List goods-in types
    question: What goods-in types like Pallet or Container are available?
  phrasing_ops: 16
  slug: mintsoft-asn-api
- baseURL: https://api.mintsoft.co.uk
  baseurl_source: declared
  description: Authorise API
  name: Mintsoft Auth API
  phrasing_intents:
  - id: Auth_Post
    intent: Get an API key to call the rest of the API
    question: How do I get an API key to call the rest of the MintSoft API?
  phrasing_ops: 1
  slug: mintsoft-auth-api
- baseURL: https://api.mintsoft.co.uk
  baseurl_source: declared
  conformant_ops: 0
  description: Actions around Batches.
  name: Mintsoft Batch API
  phrasing_intents:
  - id: Batch_CreateBatch
    intent: Create a batch of orders
    question: How do I group several order IDs into one batch?
  - id: Batch_AssignOrderToUser
    intent: Assign one order to a picker
    question: How do I hand a single order over to a specific picker?
  - id: Batch_AssignBatchToUser
    intent: Assign a batch to a picker
    question: How do I assign an entire batch to a picker?
  - id: Batch_ListBatches
    intent: List picking batches
    question: Which picking batches exist in a warehouse?
  - id: Batch_GetBatch
    intent: Get a batch's details
    question: What orders are in a particular batch?
  - id: Batch_UpdateBatchStatus
    intent: Update a batch's status
    question: How do I mark a batch as picked or closed?
  - id: Batch_DespatchBatch
    intent: Despatch a completed batch
    question: How do I despatch a batch that has been fully picked?
  - id: Batch_Templates
    intent: List batch templates
    question: What batch templates are available for creating batches?
  phrasing_ops: 10
  slug: mintsoft-batch-api
- baseURL: https://api.mintsoft.co.uk
  baseurl_source: declared
  description: Client API
  name: Mintsoft Client API
  phrasing_intents:
  - id: Client_Get
    intent: List clients
    question: Which clients are set up in the account?
  - id: Client_CreateClient
    intent: Create a client
    question: How do I add a new client with a VAT number and customs details?
  - id: Client_UpdateClient
    intent: Update a client
    question: How do I change an existing client's VAT number?
  - id: Client_SubClients
    intent: List sub-clients
    question: Which sub-clients belong to my master client?
  - id: Client_AddSubClient
    intent: Add a sub-client
    question: How do I add a new sub-client under a master client?
  phrasing_ops: 5
  slug: mintsoft-client-api
- baseURL: https://api.mintsoft.co.uk
  baseurl_source: declared
  description: Actions around Couriers.
  name: Mintsoft Courier API
  phrasing_intents:
  - id: Courier_GetCourierServices
    intent: List courier services available to my account
    question: Which courier services can I use with my account?
  - id: Courier_GetCourierService
    intent: Get a courier service by ID
    question: How do I look up one courier service by its ID?
  - id: Courier_GetCourierServiceTypes
    intent: List courier service types
    question: What courier service types are defined for my account?
  - id: Courier_GetExternalCourierServiceNames
    intent: List external names mapped to a courier service
    question: Which channel names map to a given courier service?
  phrasing_ops: 4
  slug: mintsoft-courier-api
- baseURL: https://api.mintsoft.co.uk
  baseurl_source: declared
  description: Actions around Orders.
  name: Mintsoft Order API
  phrasing_intents:
  - id: Order_GetOrderStatuses
    intent: List order statuses
    question: What order statuses can an order be in?
  - id: Order_GetOrderDocumentTypes
    intent: List order document types
    question: What types of documents can be generated for an order?
  - id: Order_GetOrderDocumentPaperSizes
    intent: List order document paper sizes
    question: What paper sizes can order documents be printed on?
  - id: Order_GetOrderShipmentTrackingEventsStatuses
    intent: List tracking event statuses
    question: What statuses can a shipment tracking event have?
  - id: Order_ListTrackingEvents
    intent: List shipment tracking events
    question: What shipment tracking events have happened across my orders?
  - id: Order_CreateOrder
    intent: Create an order
    question: How do I create a new order with items and a shipping address?
  - id: Order_Get
    intent: Get an order
    question: How do I view one order's details?
  - id: Order_UpdateOrder
    intent: Update an order's details
    question: How do I change the shipping address on an existing order?
  phrasing_ops: 55
  slug: mintsoft-order-api
- baseURL: https://api.mintsoft.co.uk
  baseurl_source: declared
  description: Controls the endpoints for Order Rules. All endpoints require an admin user in the AdminOrderRules role.
  name: Mintsoft Order Rules API
  phrasing_intents:
  - id: OrderRules_GetOrderRules
    intent: List order rules
    question: Which order rules are configured for a client?
  - id: OrderRules_UpdateOrderRule
    intent: Update an existing order rule
    question: How do I change the warehouse an order rule applies to?
  - id: OrderRules_AddOrderRule
    intent: Add a new order rule
    question: How do I create an order rule that blocks orders from a specific channel?
  - id: OrderRules_DeleteOrderRule
    intent: Delete an order rule
    question: How do I remove an order rule I no longer use?
  - id: OrderRules_MarkOrderRuleActive
    intent: Activate an order rule
    question: How do I turn an inactive order rule back on?
  - id: OrderRules_MarkOrderRuleInactive
    intent: Deactivate an order rule
    question: How do I pause an order rule without deleting it?
  - id: OrderRules_AddOrderRuleCondition
    intent: Add a condition to an order rule
    question: How do I make an order rule check the customer's country?
  - id: OrderRules_DeleteOrderRuleCondition
    intent: Remove one condition from an order rule
    question: How do I take out a single condition from an order rule?
  phrasing_ops: 11
  slug: mintsoft-orderrules-api
- baseURL: https://api.mintsoft.co.uk
  baseurl_source: declared
  description: Products
  name: Mintsoft Product API
  phrasing_intents:
  - id: Product_CreateProduct
    intent: Create a product
    question: How do I add a new product with its SKU and weight?
  - id: Product_UpdateProduct
    intent: Update a product
    question: How do I change the price or cost of an existing product?
  - id: Product_Get
    intent: Get a product's details
    question: What are the details of a particular product?
  - id: Product_DeleteProduct
    intent: Delete a product
    question: How do I delete a product that is still in stock?
  - id: Product_UpdateProductPrices
    intent: Add or update product prices
    question: How do I set the price for a product?
  - id: Product_DeleteProductPrices
    intent: Delete product prices
    question: How do I remove a price from a product?
  - id: Product_ListProducts
    intent: List products
    question: Which products do I have in stock?
  - id: Product_CreateBundle
    intent: Create a bundle
    question: How do I create a bundle of products?
  phrasing_ops: 31
  slug: mintsoft-product-api
- baseURL: https://api.mintsoft.co.uk
  baseurl_source: declared
  description: Actions around reference data.
  name: Mintsoft Ref Data API
  phrasing_intents:
  - id: RefData_Countries
    intent: List countries
    question: Which countries are in the reference data?
  - id: RefData_Currencies
    intent: List currencies
    question: Which currencies are supported?
  - id: RefData_PickingTypes
    intent: List picking types
    question: Which picking types are available?
  - id: RefData_PricingTypes
    intent: List product price types
    question: Which price types are available for products?
  phrasing_ops: 4
  slug: mintsoft-refdata-api
- baseURL: https://api.mintsoft.co.uk
  baseurl_source: declared
  description: Actions around product replenishment points.
  name: Mintsoft Replen Point API
  phrasing_intents:
  - id: ReplenPoint_ListReplenPoints
    intent: List replenishment points
    question: Which replenishment points exist for a product?
  - id: ReplenPoint_AddReplenPoint
    intent: Add a replenishment point
    question: How do I set up a replenishment point for a product?
  - id: ReplenPoint_UpdateReplenPoint
    intent: Update a replenishment point
    question: Can I change the replenishment point on an existing replenishment point?
  - id: ReplenPoint_DeleteReplenPoint
    intent: Delete a replenishment point
    question: How do I remove a replenishment point?
  phrasing_ops: 4
  slug: mintsoft-replenpoint-api
- baseURL: https://api.mintsoft.co.uk
  baseurl_source: declared
  description: Actions around Reports.
  name: Mintsoft Reports API
  phrasing_intents:
  - id: Reports_CourierDespatchReport
    intent: Report parcels despatched by courier
    question: How many parcels did a courier despatch between two dates?
  - id: Reports_ProductsInLocationReport
    intent: Report products in a warehouse location
    question: Which products are in a given location of a warehouse?
  - id: Reports_ProductUsageReport
    intent: Report stock movements for a product
    question: How much stock of a product moved into or out of a warehouse?
  phrasing_ops: 3
  slug: mintsoft-reports-api
- baseURL: https://api.mintsoft.co.uk
  baseurl_source: declared
  description: Actions around Returns.
  name: Mintsoft Return API
  phrasing_intents:
  - id: Return_GetReturnReasons
    intent: List return reasons
    question: What reasons can a customer give for returning an item?
  - id: Return_GetReturn
    intent: Get a return
    question: What is the status of a specific return?
  - id: Return_GetReturnItems
    intent: List items on a return
    question: Which items are included in a return?
  - id: Return_GetReturnsOnDate
    intent: List returns updated on a date
    question: Which returns were last updated on a given day?
  - id: Return_CreateReturn
    intent: Create a return for an order
    question: How do I start a return for an order?
  - id: Return_CreateExternalReturn
    intent: Create an external return
    question: Can I create a return not linked to any order?
  - id: Return_AddReturnItem
    intent: Add an item to a return
    question: How do I add a product to an existing return?
  - id: Return_AllocateItemLocation
    intent: Allocate a return item to a location
    question: How do I assign a returned item to a warehouse location?
  phrasing_ops: 10
  slug: mintsoft-return-api
- baseURL: https://api.mintsoft.co.uk
  baseurl_source: declared
  description: Actions around Warehouses.
  name: Mintsoft Warehouse API
  phrasing_intents:
  - id: Warehouse_GetLocationTypes
    intent: List location types
    question: What location types are available for a warehouse?
  - id: Warehouse_GetWarehouses
    intent: List warehouses
    question: Which warehouses can I access?
  - id: Warehouse_GetLocations
    intent: List a warehouse's locations
    question: What locations are in a warehouse?
  - id: Warehouse_GetLocation
    intent: Get a warehouse location
    question: How do I look up one location in a warehouse?
  - id: Warehouse_LookupLocationId
    intent: Look up a warehouse location by name
    question: How do I find a location's ID by its name?
  - id: Warehouse_StockMovements
    intent: List stock movements in a warehouse
    question: What stock movements have happened in a warehouse?
  - id: Warehouse_StockMovement
    intent: Book a stock movement
    question: How do I book a stock movement into or out of a location?
  - id: Warehouse_BulkStockMovement
    intent: Perform several stock movements at once
    question: Can I book many stock movements with the same action in one call?
  phrasing_ops: 18
  slug: mintsoft-warehouse-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/mintsoft/capabilities/mintsoft-capability-edges.yml
  title: Mintsoft Business Capability Map
  type: CapabilityMap
  url: capabilities/mintsoft-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/mintsoft/plans/mintsoft-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mintsoft-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/mintsoft/hosts/mintsoft-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mintsoft-hosts.yml
- group: other
  href: https://artifacts.apis.io/mintsoft/vendors/mintsoft-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mintsoft-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.mintsoft.com/Security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developer.mintsoft.co.uk/Home/Privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.mintsoft.co.uk/Identity/Account/Login?ReturnUrl=%2F
- group: docs
  title: ''
  type: APIReference
  url: https://api.mintsoft.co.uk/swagger/ui/index
- group: auth
  href: https://artifacts.apis.io/mintsoft/security/mintsoft-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mintsoft-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mintsoft.co.uk/
- group: docs
  title: ''
  type: Documentation
  url: https://www.mintsoft.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.mintsoft.com/pricing/
- group: build
  title: ''
  type: Integrations
  url: https://www.mintsoft.com/integrations/
- group: other
  href: https://artifacts.apis.io/mintsoft/privacy/mintsoft-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mintsoft-privacy-policy.yml
coverage:
  checked: '2026-10-27'
  detail: Swagger UI at https://api.mintsoft.co.uk/swagger/ui/index renders JavaScript and does not expose a raw OpenAPI document.
  evidence:
  - status: 200
    url: https://api.mintsoft.co.uk/swagger/ui/index
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-27'
description: Mintsoft provides cloud‑based warehouse management software designed for 3PLs, retailers and e‑commerce brands. Their platform automates inventory control, order processing, shipping, and reporting, with AI‑powered tools to streamline fulfilment operations. Mintsoft’s solutions include mobile picking apps, batch scheduling, white‑label client portals, and integrations with accounting and shopping‑cart systems, helping businesses optimise warehouse efficiency and scale across multiple channels.
image: https://www.mintsoft.com/media/uzipw5de/mintsoft_logo_dark.svg
layout: provider
modified: '2026-10-27'
name: Mintsoft
nav: Providers
network: true
overview: 'Mintsoft publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Accounting API, ASN API, Auth API, and 12 more. Tagged areas include Warehouse, Logistics, Software-as-a-Service, E-Commerce, and Fulfilment.


  The Mintsoft catalog on APIs.io includes 1 Spectral governance ruleset.


  Mintsoft''s developer surface includes API reference, documentation, pricing, and 11 more developer resources.'
plans:
- name: Mintsoft Plans Pricing
  plan_count: 2
  slug: mintsoft-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Mintsoft Rate Limits
  slug: mintsoft-rate-limits
rules:
- authorship: generated
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Mintsoft API Rules
  rule_count: 8
  severity_counts:
    error: 6
    hint: 0
    info: 1
    warn: 1
  slug: mintsoft-rules
score:
  band: thin
  composite: 37.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 35.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.96
  coverage:
    artifact_dirs: 31
    catalog_earned: 44.5
    catalog_earned_first_party: 8.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 31.8
    contract_quality: 49.1
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 37.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/mintsoft/mintsoft-2026-11-03T135643.png
security:
- kind: authentication
  name: Mintsoft Authentication
  slug: mintsoft-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Mintsoft Domain Security
  slug: mintsoft-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 1
skills:
- name: list-invoices
  slug: mintsoft-list-invoices
  url: https://artifacts.apis.io/mintsoft/skills/mintsoft-list-invoices.md
slug: mintsoft
tags:
- Warehouse
- Logistics
- Software-as-a-Service
- E-Commerce
- Fulfilment
- Company
website: https://mintsoft.co.uk/
---
