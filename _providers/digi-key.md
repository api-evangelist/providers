---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    delegated_identity: documented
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
    pagination_ratio: false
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
  score: 31.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: Digi-Key Agentic Access
  operation_count: 58
  slug: digi-key-agentic-access
  summary_line: 58 operations · 12 acting
api_count: 22
apis:
- baseURL: https://api.digikey.com/Barcoding/v3
  baseurl_source: contract
  description: The Barcoding API from Digi-Key — 4 operation(s) for barcoding.
  name: Digi-Key Barcoding API
  phrasing_intents:
  - id: ProductBarcode
    intent: Convert a legacy product barcode
    question: How do I get the Digi-Key and manufacturer part numbers from a legacy product barcode?
  - id: Product2DBarcode
    intent: Convert a product 2D barcode
    question: How do I read a QR code from a product label to get part numbers?
  - id: PackListBarcode
    intent: Convert a pack list barcode
    question: How do I read the pack list barcode on the lower left of a shipment pack list?
  - id: PackList2DBarcode
    intent: Convert a pack list 2D barcode
    question: How do I read the 2D pack list barcode in the upper right corner?
  phrasing_ops: 4
  slug: digi-key-barcoding-api
- baseURL: http://api.digikey.com/SupplyChain/v1
  baseurl_source: contract
  description: The BondedInventory API from Digi-Key — 5 operation(s) for bondedinventory.
  name: Digi-Key Bonded Inventory API
  phrasing_intents:
  - id: GetLocations
    intent: List bonded inventory locations
    question: Which locations have bonded inventory authorized for my account?
  - id: GetAllProducts
    intent: List all bonded products across locations
    question: What products have bonded inventory across all my locations?
  - id: GetOneLocation
    intent: Get one bonded location
    question: What details are stored for a single bonded location?
  - id: GetLocationProducts
    intent: List bonded products at one location
    question: Which products have bonded inventory at a specific location?
  - id: GetProductByPartNumber
    intent: Get bonded quantity for a part at a location
    question: How much of a specific part is bonded at a location?
  phrasing_ops: 5
  slug: digi-key-bondedinventory-api
- baseURL: https://api.digikey.com/CustomerResource/v1
  baseurl_source: contract
  description: The CustomerResource API from Digi-Key — 1 operation(s) for customerresource.
  name: Digi-Key Customer Resource API
  phrasing_intents:
  - id: AssociatedAccounts
    intent: Look up accounts linked to my customer ID
    question: Which account IDs are linked to my Digi-Key Customer ID?
  phrasing_ops: 1
  slug: digi-key-customerresource-api
- baseURL: https://api.digikey.com/mylists/v1
  baseurl_source: contract
  description: The Lists API from Digi-Key — 5 operation(s) for lists.
  name: Digi-Key Lists API
  phrasing_intents:
  - id: GetListByListId
    intent: Get a list
    question: What items are in one of my lists?
  - id: DeleteList
    intent: Delete a list
    question: How do I delete a list I no longer need?
  - id: Lists
    intent: List my lists
    question: Which lists have I saved?
  - id: CreateList
    intent: Create a list
    question: How do I create a new list to save parts?
  - id: IsValidListName
    intent: Check if a list name is taken
    question: Is a list name already in use by my account?
  - id: UpdateListName
    intent: Rename a list
    question: How do I rename an existing list?
  - id: ValidListName
    intent: Suggest a valid list name
    question: What name would be valid if my preferred list name is taken?
  phrasing_ops: 7
  slug: digi-key-lists-api
- baseURL: https://api.digikey.com/orderstatus/v4
  baseurl_source: contract
  description: The OrderHistory API from Digi-Key — 2 operation(s) for orderhistory.
  name: Digi-Key Order History API
  phrasing_intents:
  - id: SearchOrders
    intent: List orders placed in a date range
    question: What orders did I place last month?
  - id: RetrieveSalesOrder
    intent: Get one order by its ID
    question: How do I look up a single order when I know its ID?
  phrasing_ops: 2
  slug: digi-key-orderhistory-api
- baseURL: https://api.digikey.com/OrderManagement/v1
  baseurl_source: declared
  description: The OrderManagement API from Digi-Key — 8 operation(s) for ordermanagement.
  name: Digi-Key Order Management API
  phrasing_intents:
  - id: SalesOrderById
    intent: Get a sales order by ID
    question: How do I look up a sales order by its Digi-Key order ID?
  - id: SalesOrdersByPoNumber
    intent: Find sales orders by purchase order number
    question: Can I find the sales orders attached to a purchase order number?
  - id: ChangeEligibility
    intent: Check if a sales order can be changed
    question: Is a sales order still eligible to be changed?
  - id: NextAvailableDeliveryDate
    intent: Estimate the earliest delivery date
    question: When is the earliest I can expect my order to be delivered?
  - id: SalesOrderDetails
    intent: List the line items of a sales order
    question: What products are on a sales order and how many of each?
  - id: SalesOrderDetailById
    intent: Get one line item of a sales order
    question: Can I fetch a single product line from a sales order?
  - id: SalesOrderSchedules
    intent: List delivery schedules for a line item
    question: Which shipments are planned for a product line on my order?
  - id: ReplaceSchedule
    intent: Replace all delivery schedules for a line item
    question: Can I overwrite every planned shipment for a product line?
  phrasing_ops: 10
  slug: digi-key-ordermanagement-api
- baseURL: https://api.digikey.com/Ordering/v3
  baseurl_source: contract
  description: The Orders API from Digi-Key — 1 operation(s) for orders.
  name: Digi-Key Orders API
  phrasing_intents:
  - id: Order
    intent: Place a new order
    question: How do I place a new order with Digi-Key?
  phrasing_ops: 1
  slug: digi-key-orders-api
- baseURL: https://api.digikey.com/packinglist
  baseurl_source: contract
  description: The PackList API from Digi-Key — 3 operation(s) for packlist.
  name: Digi-Key Pack List API
  phrasing_intents:
  - id: GetPackingList
    intent: Get the packing list for an invoice
    question: Where do I get the packing list for a Digi-Key invoice?
  - id: GetPackingListBySalesOrderId
    intent: List packing lists for a sales order
    question: What packing lists were created for one sales order?
  - id: GetPackingListByPoNumber
    intent: List packing lists for a purchase order
    question: Which packing lists were created against a purchase order?
  phrasing_ops: 3
  slug: digi-key-packlist-api
- baseURL: https://api.digikey.com/mylists/v1
  baseurl_source: contract
  description: The Parts API from Digi-Key — 2 operation(s) for parts.
  name: Digi-Key Parts API
  phrasing_intents:
  - id: GetPartFromListByUniqueId
    intent: Get a part from a shopping list
    question: How do I look up one part by its unique ID in a list?
  - id: UpdatePartFromListByUniqueId
    intent: Update a part in a shopping list
    question: How do I change the notes or reference designator on a part in my list?
  - id: DeletePartFromListByUniqueId
    intent: Remove a part from a shopping list
    question: How do I remove a part from my shopping list by its unique ID?
  - id: GetPartsByListId
    intent: List all parts in a shopping list
    question: What parts are in my shopping list?
  - id: AddPartsToListId
    intent: Add parts to a shopping list
    question: How do I add new parts to a shopping list?
  phrasing_ops: 5
  slug: digi-key-parts-api
- baseURL: https://api.digikey.com/ChangeNotifications/v3
  baseurl_source: contract
  description: The Pcn API from Digi-Key — 1 operation(s) for pcn.
  name: Digi-Key Pcn API
  phrasing_intents:
  - id: ProductChangeNotifications
    intent: Get change notifications for a product
    question: What has changed on a product I'm watching?
  phrasing_ops: 1
  slug: digi-key-pcn-api
- baseURL: https://api.digikey.com/quoting/v4
  baseurl_source: contract
  description: The Quotes API from Digi-Key — 3 operation(s) for quotes.
  name: Digi-Key Quotes API
  phrasing_intents:
  - id: CreateQuote
    intent: Create a quote
    question: How do I start a new quote for a customer?
  - id: AllQuotes
    intent: List my quotes
    question: Which quotes have I created?
  - id: AddProductsToQuote
    intent: Add products to a quote
    question: How do I add parts to an existing quote?
  - id: ProductsFromQuote
    intent: List the products in a quote
    question: What parts are in a particular quote?
  - id: GetQuote
    intent: Get a quote's details
    question: How do I see the details of one quote?
  phrasing_ops: 5
  slug: digi-key-quotes-api
- baseURL: https://api.digikey.com/products/v4
  baseurl_source: contract
  description: The Product Search API from Digi-Key — 14 operation(s) for product search.
  name: Digi-Key Product Search API
  phrasing_intents:
  - id: KeywordSearch
    intent: Search products by keyword or part number
    question: How do I find a part by its manufacturer part number?
  - id: ProductPricing
    intent: Get pricing for a product
    question: What does a part cost in my currency?
  - id: ProductDetails
    intent: Get full details for a product
    question: Where can I read the full description and specs of a part?
  - id: PackageTypeByQuantity
    intent: Find packaging for a quantity (deprecated)
    question: Which packaging type should I use for a given quantity?
  - id: Manufacturers
    intent: List product manufacturers
    question: Which manufacturers are available in the product catalog?
  - id: Media
    intent: Get media for a product
    question: Where can I find images and videos for a part?
  - id: Categories
    intent: List product categories
    question: What product categories are in the catalog?
  - id: CategoriesById
    intent: Get a product category
    question: What are the details of one product category?
  phrasing_ops: 14
  slug: digi-key-product-search-api
artifact_total: 58
common:
- group: other
  href: https://artifacts.apis.io/digi-key/capabilities/digi-key-capability-edges.yml
  title: Digi-Key Business Capability Map
  type: CapabilityMap
  url: capabilities/digi-key-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/digi-key/json-ld/digi-key-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/digi-key-context.jsonld
- group: other
  href: https://artifacts.apis.io/digi-key/overlays/digi-key-b2bapi-order-management-api-ordermanagement-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/digi-key-b2bapi-order-management-api-ordermanagement-v1-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/digi-key/agentic-access/digi-key-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/digi-key-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/digi-key/rate-limits/digi-key-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/digi-key-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/digi-key/rules/digi-key-rules.yml
  title: ''
  type: Spectral
  url: rules/digi-key-rules.yml
- group: design
  href: https://artifacts.apis.io/digi-key/vocabulary/digi-key-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/digi-key-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/digi-key/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/digi-key/data-model/digi-key-data-model.yml
  title: ''
  type: DataModel
  url: data-model/digi-key-data-model.yml
- group: operate
  href: https://artifacts.apis.io/digi-key/changelog/digi-key-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/digi-key-changelog.yml
- group: design
  href: https://artifacts.apis.io/digi-key/conventions/digi-key-conventions.yml
  title: ''
  type: Conventions
  url: conventions/digi-key-conventions.yml
- group: start
  href: https://artifacts.apis.io/digi-key/sandbox/digi-key-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/digi-key-sandbox.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.digikey.com/changelog
- group: design
  href: https://artifacts.apis.io/digi-key/lifecycle/digi-key-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/digi-key-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/digi-key/errors/digi-key-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/digi-key-problem-types.yml
- group: design
  href: https://artifacts.apis.io/digi-key/conformance/digi-key-conformance.yml
  title: ''
  type: Conformance
  url: conformance/digi-key-conformance.yml
- group: other
  href: https://artifacts.apis.io/digi-key/hosts/digi-key-hosts.yml
  title: ''
  type: Hosts
  url: hosts/digi-key-hosts.yml
- group: other
  href: https://artifacts.apis.io/digi-key/vendors/digi-key-vendors.yml
  title: ''
  type: Vendors
  url: vendors/digi-key-vendors.yml
- group: build
  href: https://artifacts.apis.io/digi-key/packages/digi-key-packages.yml
  title: ''
  type: SDKs
  url: packages/digi-key-packages.yml
- group: build
  href: https://artifacts.apis.io/digi-key/packages/digi-key-packages.yml
  title: ''
  type: Packages
  url: packages/digi-key-packages.yml
- group: auth
  href: https://artifacts.apis.io/digi-key/authentication/digi-key-authentication.yml
  title: ''
  type: Authentication
  url: authentication/digi-key-authentication.yml
- group: auth
  href: https://artifacts.apis.io/digi-key/scopes/digi-key-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/digi-key-scopes.yml
- group: auth
  href: https://artifacts.apis.io/digi-key/security/digi-key-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/digi-key-domain-security.yml
- group: other
  title: ''
  type: PublicAPIsListing
  url: https://github.com/public-apis/public-apis
- group: company
  title: ''
  type: Website
  url: https://www.digikey.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.digikey.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.digikey.com/documentation
- group: docs
  title: ''
  type: APIReference
  url: https://developer.digikey.com/products
- group: operate
  title: ''
  type: Support
  url: https://developer.digikey.com/support
- group: operate
  title: ''
  type: FAQ
  url: https://developer.digikey.com/faq
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer.digikey.com/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Digi-Key
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.digikey.com/api-user-agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.digikey.com/en/help/Privacy
- group: commercial
  href: https://artifacts.apis.io/digi-key/terms/digi-key-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/digi-key-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/digi-key/privacy/digi-key-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/digi-key-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/digi-key/deprecation/digi-key-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/digi-key-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/digi-key/eligibility/digi-key-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/digi-key-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/digi-key/data-license/digi-key-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/digi-key-data-license.yml
created: '2026-05-28'
description: DigiKey is a global distributor of electronic components. Its developer portal (developer.digikey.com) publishes OAuth 2.0 REST APIs on api.digikey.com for product search, pricing and inventory (Product Information V4), product change notifications, quoting, ordering, order status and order management, MyLists, supply chain (consigned inventory locations), barcode decoding and packing lists, with a sandbox at sandbox-api.digikey.com.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/digi-key.png
json_schemas:
- name: AccountAssociationResponse
  property_count: 2
  slug: digi-key-account-association-response
- name: AddProductToQuote
  property_count: 3
  slug: digi-key-add-product-to-quote
- name: AddProductsToQuoteResponse
  property_count: 3
  slug: digi-key-add-products-to-quote-response
- name: BondedInventoryProductResponse
  property_count: 18
  slug: digi-key-bonded-inventory-product-response
- name: CreateListRequest
  property_count: 6
  slug: digi-key-create-list-request
- name: CreateQuoteRequest
  property_count: 1
  slug: digi-key-create-quote-request
- name: CustomerLocationResponse
  property_count: 4
  slug: digi-key-customer-location-response
- name: DigiReelPricing
  property_count: 7
  slug: digi-key-digi-reel-pricing
- name: InvoicePackingList
  property_count: 5
  slug: digi-key-invoice-packing-list
- name: KeywordRequest
  property_count: 5
  slug: digi-key-keyword-request
- name: KeywordResponse
  property_count: 6
  slug: digi-key-keyword-response
- name: ListData
  property_count: 19
  slug: digi-key-list-data
- name: ListPart
  property_count: 41
  slug: digi-key-list-part
- name: OrderRequest
  property_count: 14
  slug: digi-key-order-request
- name: OrderResponse
  property_count: 2
  slug: digi-key-order-response
- name: PackListBarcodeResponse
  property_count: 4
  slug: digi-key-pack-list-barcode-response
- name: PackageTypeByQuantityResponse
  property_count: 3
  slug: digi-key-package-type-by-quantity-response
- name: PartsByListIdResponse
  property_count: 2
  slug: digi-key-parts-by-list-id-response
- name: PcnResponse
  property_count: 2
  slug: digi-key-pcn-response
- name: PoNumberPackList
  property_count: 2
  slug: digi-key-po-number-pack-list
- name: PricingOptionsForQuantityResponse
  property_count: 11
  slug: digi-key-pricing-options-for-quantity-response
- name: ProductBarcodeResponse
  property_count: 5
  slug: digi-key-product-barcode-response
- name: ProductPricingResponse
  property_count: 5
  slug: digi-key-product-pricing-response
- name: Product2DBarcodeResponse
  property_count: 11
  slug: digi-key-product2-dbarcode-response
- name: ProductsFromQuoteResponse
  property_count: 2
  slug: digi-key-products-from-quote-response
- name: QuoteResponse
  property_count: 1
  slug: digi-key-quote-response
- name: QuotesResponse
  property_count: 2
  slug: digi-key-quotes-response
- name: RequestedPart
  property_count: 12
  slug: digi-key-requested-part
- name: SalesOrderDetailView
  property_count: 11
  slug: digi-key-sales-order-detail-view
- name: SalesOrderEligibilityView
  property_count: 3
  slug: digi-key-sales-order-eligibility-view
- name: SalesOrderPackList
  property_count: 2
  slug: digi-key-sales-order-pack-list
- name: SalesOrderScheduleForUpdate
  property_count: 2
  slug: digi-key-sales-order-schedule-for-update
- name: SalesOrderSchedulesView
  property_count: 5
  slug: digi-key-sales-order-schedules-view
- name: SalesOrder
  property_count: 12
  slug: digi-key-sales-order
- name: SalesOrderView
  property_count: 6
  slug: digi-key-sales-order-view
- name: SchedulePatchView
  property_count: 2
  slug: digi-key-schedule-patch-view
jsonld:
- class_count: 115
  name: Digi Key Context
  property_count: 374
  slug: digi-key-context
layout: provider
modified: '2026-10-19'
name: Digi-Key
nav: Providers
network: true
overview: 'Digi-Key publishes 22 API contracts, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Barcoding API, Bonded Inventory API, Customer Resource API, and 9 more. Tagged areas include Shopping, Public APIs, Electronic Components, Distribution, and Ordering.


  The Digi-Key catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Digi-Key''s developer surface includes changelog, sandbox, authentication, documentation, API reference, support, FAQ, and 32 more developer resources.'
plans:
- name: Digi-Key Plans Pricing
  plan_count: 0
  slug: digi-key-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 9
  name: Digi-Key Rate Limits
  slug: digi-key-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Digi-Key API Rules
  rule_count: 13
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 2
  slug: digi-key-rules
scopes:
- name: Digi-Key Scopes
  scope_count: 1
  slug: digi-key-scopes
  summary_line: 1 scope · authorizationCode/clientCredentials
score:
  band: strong
  composite: 54.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 51.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.91
  coverage:
    artifact_dirs: 39
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 65.2
    developer_ergonomics: 57.6
    discoverability: 71.4
    operational_transparency: 59.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: first-party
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
    score: 22.2
screenshot: https://apis.io/screenshots/digi-key/digi-key-2026-07-25T212002.png
security:
- kind: authentication
  name: Digi-Key Authentication
  slug: digi-key-authentication
  summary_line: apiKey/oauth2 · 3 schemes
- kind: domain-security
  name: Digi-Key Domain Security
  slug: digi-key-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: digi-key-find-part-pricing
  slug: digi-key-find-part-pricing
  url: https://artifacts.apis.io/digi-key/skills/digi-key-find-part-pricing.md
- name: digi-key-quote-and-order
  slug: digi-key-quote-and-order
  url: https://artifacts.apis.io/digi-key/skills/digi-key-quote-and-order.md
slug: digi-key
tags:
- Shopping
- Public APIs
- Electronic Components
- Distribution
- Ordering
- Product Search
- Pricing
- Inventory
- Supply Chain
website: https://www.digikey.com/
---
