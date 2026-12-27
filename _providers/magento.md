---
access_model:
  confidence: medium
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
    pagination_ratio: false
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
  score: 31.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 0
  name: Magento Agentic Access
  operation_count: 38
  slug: magento-agentic-access
  summary_line: 38 operations · 22 acting
api_count: 1
apis:
- description: 'The Adobe Commerce GraphQL API offers a flexible, query-driven interface designed primarily for building headless storefronts and progressive web applications. It exposes a single endpoint and allows '
  name: Magento GraphQL API
  slug: graphql-api
- description: 'The Adobe Commerce SOAP API exposes the same service contracts as the REST API through a WSDL 1.2 interface compliant with WS-I 2.0 Basic Profile. It allows enterprise systems and legacy integrations '
  name: Magento SOAP API
  slug: soap-api
- baseURL: https://api.example.com
  baseurl_source: declared
  description: Adobe Commerce Webhooks enable developers to configure synchronous HTTP callbacks that fire when specific events occur within a Commerce instance, allowing external systems to react in real time to st
  name: Adobe Commerce Webhooks
  slug: webhooks
- description: The Adobe Commerce Admin UI SDK enables App Builder developers to extend the Commerce Admin panel with custom menus, pages, and UI components built as out-of-process applications. Rather than modifyin
  name: Adobe Commerce Admin UI SDK
  slug: admin-ui-sdk
- baseURL: https://api.example.com
  baseurl_source: declared
  description: Adobe Commerce Eventing provides an asynchronous event-driven integration framework that publishes Commerce business events to Adobe I/O Events, enabling App Builder applications and other Adobe Exper
  name: Adobe Commerce Eventing
  slug: events
- baseURL: https://your-store.example.com/rest
  baseurl_source: declared
  description: Endpoints for obtaining integration tokens for admin and customer users. Token-based authentication issues a Bearer token that must be included in the Authorization header of subsequent requests.
  name: magento Authentication API
  phrasing_intents:
  - id: createAdminToken
    intent: Get an admin bearer token
    question: How do I get a bearer token for an admin user?
  - id: createCustomerToken
    intent: Get a customer bearer token
    question: How do I get a bearer token for a logged-in customer?
  phrasing_ops: 2
  slug: magento-authentication-api
- baseURL: https://your-store.example.com/rest
  baseurl_source: declared
  description: Shopping cart and quote management for admin, customer, and guest users, including item management, coupon codes, shipping estimation, and payment information collection.
  name: magento Carts API
  phrasing_intents:
  - id: createCustomerCart
    intent: Create a cart for the logged-in customer
    question: How do I start a new shopping cart as a logged-in shopper?
  - id: addItemToCart
    intent: Add a product to the logged-in customer's cart
    question: How do I add a product to my shopping cart as a logged-in shopper?
  - id: createGuestCart
    intent: Create a cart for a guest shopper
    question: How do I create a shopping cart for a guest shopper who isn't logged in?
  phrasing_ops: 3
  slug: magento-carts-api
- baseURL: https://your-store.example.com/rest
  baseurl_source: declared
  description: Category tree management including creation, retrieval, update, and deletion of catalog categories and their product assignments.
  name: magento Categories API
  phrasing_intents:
  - id: listCategories
    intent: List the category tree
    question: How do I get the full category tree starting from a root category?
  - id: createCategory
    intent: Create a product category
    question: How do I add a new category to the catalog?
  - id: getCategory
    intent: Get a category
    question: What is the name and parent of a category?
  - id: updateCategory
    intent: Update a category
    question: How do I rename an existing category?
  - id: deleteCategory
    intent: Delete a category
    question: How do I permanently remove a category?
  phrasing_ops: 5
  slug: magento-categories-api
- baseURL: https://your-store.example.com/rest
  baseurl_source: declared
  description: Customer account management including registration, profile updates, address management, authentication, and customer group assignment.
  name: magento Customers API
  phrasing_intents:
  - id: createCustomer
    intent: Create a customer account
    question: How do I create a new customer account with an email and password?
  - id: searchCustomers
    intent: Search customers by attributes
    question: How do I find a customer by email address in Magento?
  - id: getCustomer
    intent: Get a customer account
    question: How do I look up a customer's account by ID?
  - id: updateCustomer
    intent: Update a customer account
    question: How do I change a customer's email or name?
  - id: deleteCustomer
    intent: Delete a customer account
    question: How do I permanently delete a customer and all their data?
  phrasing_ops: 5
  slug: magento-customers-api
- baseURL: https://your-store.example.com/rest
  baseurl_source: declared
  description: Multi-source inventory management including sources, stocks, stock-source links, and source item quantity management.
  name: magento Inventory API
  phrasing_intents:
  - id: listInventorySources
    intent: List configured inventory sources
    question: Which inventory sources are set up in my multi-source inventory?
  - id: createInventorySource
    intent: Create an inventory source
    question: How do I add a new fulfillment location as an inventory source?
  - id: getInventorySource
    intent: Get an inventory source
    question: What are the address and enabled status of one inventory source?
  - id: updateInventorySource
    intent: Update an inventory source
    question: How do I change the address or carrier links on an existing inventory source?
  - id: listSourceItems
    intent: List product quantities at inventory sources
    question: What stock levels does each inventory source hold for my products?
  - id: updateSourceItems
    intent: Synchronize stock levels across inventory sources
    question: How do I sync stock levels from my warehouse system into Magento?
  phrasing_ops: 6
  slug: magento-inventory-api
- baseURL: https://your-store.example.com/rest
  baseurl_source: declared
  description: Invoice management for orders including invoice creation, retrieval, and payment capture operations.
  name: magento Invoices API
  phrasing_intents:
  - id: listInvoices
    intent: List order invoices
    question: Which invoices have been issued for a given order?
  - id: getInvoice
    intent: Get an invoice
    question: What are the totals and line items on a specific invoice?
  - id: createInvoice
    intent: Invoice an order
    question: How do I invoice an order for only some of its items?
  phrasing_ops: 3
  slug: magento-invoices-api
- baseURL: https://your-store.example.com/rest
  baseurl_source: declared
  description: Sales order management including order retrieval, status updates, comment posting, cancellation, and order item management.
  name: magento Orders API
  phrasing_intents:
  - id: listOrders
    intent: List sales orders
    question: Which orders have been placed on my Magento store?
  - id: createOrder
    intent: Create a sales order
    question: How do I create an order without going through checkout?
  - id: getOrder
    intent: Get a sales order
    question: What are the line items and totals of a specific order?
  - id: cancelOrder
    intent: Cancel a sales order
    question: Can I cancel an order that has already been invoiced?
  - id: addOrderComment
    intent: Add a comment to an order
    question: Can I add a comment to an order that the customer can see?
  phrasing_ops: 5
  slug: magento-orders-api
- baseURL: https://your-store.example.com/rest
  baseurl_source: declared
  description: Catalog product management including creation, retrieval, update, and deletion of simple, configurable, virtual, bundled, and grouped products. Supports product attributes, media, pricing rules, and c
  name: magento Products API
  phrasing_intents:
  - id: listProducts
    intent: List products
    question: How do I find simple products in my catalog?
  - id: createProduct
    intent: Create a product
    question: How do I add a new simple product to the catalog?
  - id: getProduct
    intent: Get a product by SKU
    question: How do I look up one product's full details from its SKU?
  - id: updateProduct
    intent: Update a product
    question: How do I change the price of an existing product?
  - id: deleteProduct
    intent: Delete a product
    question: How do I permanently remove a product from the catalog?
  phrasing_ops: 5
  slug: magento-products-api
- baseURL: https://your-store.example.com/rest
  baseurl_source: declared
  description: Shipment management for orders including shipment creation, retrieval, tracking number management, and shipment comments.
  name: magento Shipments API
  phrasing_intents:
  - id: createShipment
    intent: Create a shipment for an order
    question: How do I record that an order has been dispatched?
  - id: getShipment
    intent: Get a shipment
    question: What tracking details are on a shipment?
  phrasing_ops: 2
  slug: magento-shipments-api
- baseURL: https://your-store.example.com/rest
  baseurl_source: declared
  description: Store configuration retrieval including store groups, store views, websites, and configuration settings.
  name: magento Stores API
  phrasing_intents:
  - id: listStoreConfigs
    intent: List store configuration settings
    question: What base URL, locale and timezone are set for each store view?
  phrasing_ops: 1
  slug: magento-stores-api
- baseURL: https://your-store.example.com/rest
  baseurl_source: declared
  description: Tax configuration management including tax rates, tax rules, and tax classes used for order tax calculation.
  name: magento Tax API
  phrasing_intents:
  - id: listTaxRates
    intent: List tax rates
    question: What tax rates are configured in the store?
  phrasing_ops: 1
  slug: magento-tax-api
artifact_total: 93
asyncapis:
- description: Adobe Commerce Eventing provides an asynchronous event-driven integration framework that publishes Commerce business events to Adobe I/O Events, enabling App Builder applications and other Adobe Exper
  name: Adobe Commerce Eventing
  slug: magento-events-asyncapi
- description: Adobe Commerce Webhooks enable developers to configure synchronous HTTP callbacks that fire when specific events occur within a Commerce instance, allowing external systems to react in real time to st
  name: Adobe Commerce Webhooks
  slug: magento-webhooks-asyncapi
collections:
- collection_type: open
  name: Magento REST Authentication API
  slug: open-magento-authentication-api
- collection_type: open
  name: Magento REST Authentication Carts API
  slug: open-magento-carts-api
- collection_type: open
  name: Magento REST Authentication Categories API
  slug: open-magento-categories-api
- collection_type: open
  name: Magento REST Authentication Customers API
  slug: open-magento-customers-api
- collection_type: open
  name: Magento REST Authentication Inventory API
  slug: open-magento-inventory-api
- collection_type: open
  name: Magento REST Authentication Invoices API
  slug: open-magento-invoices-api
- collection_type: open
  name: Magento REST Authentication Orders API
  slug: open-magento-orders-api
- collection_type: open
  name: Magento REST Authentication Products API
  slug: open-magento-products-api
- collection_type: open
  name: Magento REST API
  slug: open-magento-rest-api
- collection_type: open
  name: Magento REST Authentication Shipments API
  slug: open-magento-shipments-api
- collection_type: open
  name: Magento REST Authentication Stores API
  slug: open-magento-stores-api
- collection_type: open
  name: Magento REST Authentication Tax API
  slug: open-magento-tax-api
common:
- group: commercial
  href: https://artifacts.apis.io/magento/plans/magento-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/magento-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/magento/rate-limits/magento-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/magento-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/magento/finops/magento-finops.yml
  title: ''
  type: FinOps
  url: finops/magento-finops.yml
- group: other
  href: https://artifacts.apis.io/magento/capabilities/magento-capability-edges.yml
  title: Magento Business Capability Map
  type: CapabilityMap
  url: capabilities/magento-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/magento/agentic-access/magento-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/magento-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/magento/security/magento-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/magento-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/magento/security/magento-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magento-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/magento/authentication/magento-authentication.yml
  title: ''
  type: Authentication
  url: authentication/magento-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/magento
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/adobe-commerce
- group: design
  href: https://artifacts.apis.io/magento/json-ld/magento-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/magento-context.jsonld
- group: docs
  href: https://artifacts.apis.io/magento/json-schema/magento-order-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/magento-order-schema.json
- group: docs
  href: https://artifacts.apis.io/magento/json-schema/magento-product-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/magento-product-schema.json
- group: company
  title: ''
  type: Website
  url: https://business.adobe.com/products/magento/magento-commerce.html
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/magento/magento2-phpstorm-plugin
description: Overview of the Adobe Commerce and Magento Open Source REST API documentation.
features:
- 'Magento Open Source: free, self-hosted PHP commerce platform'
- 'Adobe Commerce: $22K-$125K+/year custom by AOV/GMV'
- 'Adobe Commerce Cloud: managed cloud with Fastly + AWS + New Relic'
- REST API and GraphQL API
- OAuth 2.0 + admin/customer/integration tokens
- Asynchronous and bulk APIs
- Webhooks for catalog, order, customer events
- B2B features (company accounts, quotes, requisitions)
- PWA Studio for headless storefronts
- Page Builder (drag-and-drop content)
- Adobe Sensei AI for product recommendations
- Multi-store, multi-warehouse, multi-currency
- Built-in Elasticsearch/OpenSearch
- Magento Marketplace for extensions
- Composer-based dependency management
- Cloud edition includes Fastly CDN, New Relic APM, AWS hosting
finops:
- has_sources: true
  method: generated
  name: Magento Finops
  primary_unit: ''
  service_category: E-Commerce Platform
  slug: magento-finops
  template: false
graphqls:
- description: 'The Adobe Commerce GraphQL API offers a flexible, query-driven interface designed primarily for building headless storefronts and progressive web applications. It exposes a single endpoint and allows '
  name: magento GraphQL API
  slug: magento-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/magento.png
json_schemas:
- name: Address
  property_count: 10
  slug: magento-address
- name: AdminTokenRequest
  property_count: 2
  slug: magento-admintokenrequest
- name: CartItem
  property_count: 7
  slug: magento-cartitem
- name: CartItemRequest
  property_count: 1
  slug: magento-cartitemrequest
- name: Category
  property_count: 12
  slug: magento-category
- name: CategoryRequest
  property_count: 1
  slug: magento-categoryrequest
- name: CategoryTree
  property_count: 1
  slug: magento-categorytree
- name: CustomAttribute
  property_count: 2
  slug: magento-customattribute
- name: Customer
  property_count: 11
  slug: magento-customer
- name: CustomerRequest
  property_count: 2
  slug: magento-customerrequest
- name: CustomerSearchResults
  property_count: 3
  slug: magento-customersearchresults
- name: CustomerTokenRequest
  property_count: 2
  slug: magento-customertokenrequest
- name: Error
  property_count: 2
  slug: magento-error
- name: InventorySource
  property_count: 11
  slug: magento-inventorysource
- name: InventorySourceRequest
  property_count: 1
  slug: magento-inventorysourcerequest
- name: InventorySourceSearchResults
  property_count: 2
  slug: magento-inventorysourcesearchresults
- name: Invoice
  property_count: 7
  slug: magento-invoice
- name: InvoiceRequest
  property_count: 3
  slug: magento-invoicerequest
- name: InvoiceSearchResults
  property_count: 2
  slug: magento-invoicesearchresults
- name: Magento Order
  property_count: 28
  slug: magento-order
- name: OrderCommentRequest
  property_count: 1
  slug: magento-ordercommentrequest
- name: OrderItem
  property_count: 10
  slug: magento-orderitem
- name: OrderRequest
  property_count: 1
  slug: magento-orderrequest
- name: OrderSearchResults
  property_count: 3
  slug: magento-ordersearchresults
- name: Magento Product
  property_count: 17
  slug: magento-product
- name: ProductRequest
  property_count: 2
  slug: magento-productrequest
- name: ProductSearchResults
  property_count: 3
  slug: magento-productsearchresults
- name: Shipment
  property_count: 5
  slug: magento-shipment
- name: ShipmentRequest
  property_count: 1
  slug: magento-shipmentrequest
- name: SourceItem
  property_count: 4
  slug: magento-sourceitem
- name: SourceItemSearchResults
  property_count: 2
  slug: magento-sourceitemsearchresults
- name: SourceItemUpdateRequest
  property_count: 1
  slug: magento-sourceitemupdaterequest
- name: StoreConfig
  property_count: 12
  slug: magento-storeconfig
- name: TaxRate
  property_count: 6
  slug: magento-taxrate
- name: TaxRateSearchResults
  property_count: 2
  slug: magento-taxratesearchresults
json_structures:
- name: Magento Structure
  property_count: 0
  slug: magento-structure
jsonld:
- class_count: 0
  name: Magento Context
  property_count: 8
  slug: magento-context
layout: provider
modified: '2026-09-16'
name: Magento
nav: Providers
network: true
overview: 'Magento publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 16 APIs, including Adobe Commerce Webhooks, Adobe Commerce Eventing, Authentication API, and 13 more. Tagged areas include E-Commerce, Catalog, Headless Commerce, and Magento.


  The Magento catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Magento''s developer surface includes authentication and 14 more developer resources.'
plans:
- name: Magento Plans Pricing
  plan_count: 3
  slug: magento-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 3
  name: Magento Rate Limits
  slug: magento-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: Magento — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 8
  slug: magento-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Magento — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: magento-jsonschema-spectral-rules
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.05
  coverage:
    artifact_dirs: 24
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 64.3
    developer_ergonomics: 27.2
    discoverability: 42.9
    operational_transparency: 21.4
  previous_composite: 32.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/magento/magento-2026-06-20T184844.png
security:
- kind: authentication
  name: Magento Authentication
  slug: magento-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Magento Domain Security
  slug: magento-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Magento Vulnerability Disclosure
  slug: magento-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: magento
tags:
- E-Commerce
- Catalog
- Headless Commerce
- Magento
website: https://business.adobe.com/products/magento/magento-commerce.html
---
