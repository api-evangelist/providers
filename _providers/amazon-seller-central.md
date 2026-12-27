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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 65.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 64
  human_in_the_loop: 0
  name: Amazon Selling Partner API Agentic Access
  operation_count: 152
  slug: amazon-seller-central-agentic-access
  summary_line: 152 operations · 64 acting
api_count: 21
apis:
- description: REST API that lets approved developers and sellers manage Amazon Selling Partner accounts including catalog items, listings, orders, shipments, inventory, pricing, fees, reports, feeds, finances, noti
  name: Amazon Selling Partner API (SP-API)
  slug: sp-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The Catalog API from Amazon Selling Partner API — 2 operation(s) for catalog.
  name: Amazon Selling Partner API Catalog API
  phrasing_intents:
  - id: searchCatalogItems
    intent: Search the Amazon catalog for items
    question: How do I find products in the Amazon catalog by ASIN or UPC?
  - id: getCatalogItem
    intent: Get details for one catalog item
    question: How do I look up a single product's details in the Amazon catalog by ASIN?
  phrasing_ops: 2
  slug: amazon-seller-central-catalog-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The Feeds API from Amazon Selling Partner API — 1 operation(s) for feeds.
  name: Amazon Selling Partner API Feeds API
  phrasing_intents:
  - id: getFeeds
    intent: List product feeds
    question: Which product feeds have I uploaded recently?
  - id: createFeed
    intent: Create a product feed
    question: How do I upload a product feed to Amazon?
  - id: cancelFeed
    intent: Cancel a feed
    question: How do I cancel a feed that hasn't started processing yet?
  - id: getFeed
    intent: Get a product feed
    question: Has my product feed finished processing?
  - id: createFeedDocument
    intent: Create a feed document
    question: How do I upload feed content before creating a feed?
  - id: getFeedDocument
    intent: Get a feed document's download URL
    question: Where do I download the contents of a feed document?
  phrasing_ops: 6
  slug: amazon-seller-central-feeds-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The Finances API from Amazon Selling Partner API — 1 operation(s) for finances.
  name: Amazon Selling Partner API Finances API
  phrasing_intents:
  - id: listTransactions
    intent: List financial transactions
    question: How do I see all the financial transactions posted in a date range?
  - id: listBalances
    intent: Get account balances
    question: What is my current balance across all marketplaces?
  - id: listSummary
    intent: Get a financial summary for a period
    question: How much money did I make in a given settlement period?
  - id: listFinancialEventGroups
    intent: List financial event groups
    question: Which financial event groups opened in a given date range?
  - id: listFinancialEventsByGroupId
    intent: List financial events in an event group
    question: What financial events make up a particular financial event group?
  - id: listFinancialEventsByOrderId
    intent: List financial events for an order
    question: What fees, credits and payments were issued for one order?
  - id: listFinancialEvents
    intent: List financial events across all orders
    question: How do I see every financial event across all my orders?
  phrasing_ops: 7
  slug: amazon-seller-central-finances-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The Listings API from Amazon Selling Partner API — 1 operation(s) for listings.
  name: Amazon Selling Partner API Listings API
  phrasing_intents:
  - id: deleteListingsItem
    intent: Delete a listings item
    question: How do I remove a listing item I no longer sell?
  - id: getListingsItem
    intent: Get a listings item
    question: How do I look up one listing item's details by SKU?
  - id: patchListingsItem
    intent: Partially update a listings item
    question: How do I change just the price or quantity of a listing without resending everything?
  - id: putListingsItem
    intent: Create or fully replace a listings item
    question: How do I create a new listing item for a product type?
  - id: searchListingsItems
    intent: Search listing items
    question: Which listings items does a seller have in a marketplace?
  - id: getListingsRestrictions
    intent: Get listing restrictions for an ASIN
    question: Why can't I list a product in the catalog?
  phrasing_ops: 6
  slug: amazon-seller-central-listings-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The Notifications API from Amazon Selling Partner API — 1 operation(s) for notifications.
  name: Amazon Selling Partner API Notifications API
  phrasing_intents:
  - id: getSubscriptions
    intent: List all subscriptions for a notification type
    question: Which destinations are subscribed to a particular notification type?
  - id: getSubscription
    intent: Get a notification type's latest subscription
    question: What destination is my latest subscription for a notification type sending to?
  - id: createSubscription
    intent: Subscribe a destination to a notification type
    question: How do I start receiving a notification type at my SQS destination?
  - id: getSubscriptionById
    intent: Get a subscription by its ID
    question: How do I look up a notification subscription when I have its ID?
  - id: deleteSubscriptionById
    intent: Delete a notification subscription
    question: How do I stop notifications from going to a destination?
  - id: sendTestNotification
    intent: Send a test notification to a destination
    question: How do I verify my destination receives notifications?
  - id: getDestinations
    intent: List all notification destinations
    question: Which destinations have I created for notifications?
  - id: createDestination
    intent: Create a notification destination
    question: How do I create a destination to receive notifications?
  phrasing_ops: 10
  slug: amazon-seller-central-notifications-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The Reports API from Amazon Selling Partner API — 2 operation(s) for reports.
  name: Amazon Selling Partner API Reports API
  phrasing_intents:
  - id: getReports
    intent: List reports
    question: Which reports have been created for my marketplace?
  - id: createReport
    intent: Request a report
    question: How do I request a daily sales report for my marketplace?
  - id: cancelReport
    intent: Cancel a report
    question: Can I cancel a report that is still in the queue?
  - id: getReport
    intent: Get a report's details
    question: Has my report finished processing?
  - id: getReportSchedules
    intent: List report schedules
    question: Which report schedules are set up for my reports?
  - id: createReportSchedule
    intent: Schedule a recurring report
    question: How do I get a report delivered automatically every day?
  - id: cancelReportSchedule
    intent: Cancel a report schedule
    question: Can I stop a recurring report schedule?
  - id: getReportSchedule
    intent: Get a report schedule
    question: What period and next run time does a report schedule use?
  phrasing_ops: 9
  slug: amazon-seller-central-reports-api
- baseURL: https://sellingpartnerapi-eu.amazon.com
  baseurl_source: contract
  description: The Shipping API from Amazon Selling Partner API — 1 operation(s) for shipping.
  name: Amazon Selling Partner API Shipping API
  phrasing_intents:
  - id: getRates
    intent: Get shipping rates for a shipment
    question: What shipping services and prices are available for my packages?
  - id: directPurchaseShipment
    intent: Buy a shipping service for a shipment
    question: Can I buy a shipping service for a shipment without picking a rate first?
  - id: purchaseShipment
    intent: Purchase a shipping service by rate ID
    question: How do I buy a shipping service using the rate ID from getRates?
  - id: oneClickShipment
    intent: Buy a shipping service with service selection
    question: Can I buy a shipping service by specifying service selection criteria?
  - id: getTracking
    intent: Track a purchased shipment
    question: Where is my purchased shipment now?
  - id: getShipmentDocuments
    intent: Get shipping documents for a package
    question: Where do I get the shipping labels and packing slips for a package?
  - id: cancelShipment
    intent: Cancel a purchased shipment
    question: Can I cancel a shipment I already purchased?
  - id: getAdditionalInputs
    intent: Get the schema for extra inputs to buy a rate
    question: What additional inputs does a shipping offering need before I can buy it?
  phrasing_ops: 20
  slug: amazon-seller-central-shipping-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The Tokens API from Amazon Selling Partner API — 1 operation(s) for tokens.
  name: Amazon Selling Partner API Tokens API
  phrasing_intents:
  - id: createRestrictedDataToken
    intent: Get a token to read a customer's PII
    question: How do I get a Restricted Data Token to read a customer's personal information?
  phrasing_ops: 1
  slug: amazon-seller-central-tokens-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The definitions API from Amazon Selling Partner API — 2 operation(s) for definitions.
  name: Amazon Selling Partner API Definitions API
  phrasing_intents:
  - id: searchDefinitionsProductTypes
    intent: Search product type definitions
    question: Which product types have definitions available for my marketplace?
  - id: getDefinitionsProductType
    intent: Get a product type definition
    question: How do I get the JSON schema for a product type?
  phrasing_ops: 2
  slug: amazon-seller-central-definitions-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The fbaInbound API from Amazon Selling Partner API — 36 operation(s) for fbainbound.
  name: Amazon Selling Partner API Fba Inbound API
  phrasing_intents:
  - id: listInboundPlans
    intent: List inbound plans
    question: Which inbound plans have I created for sending inventory to fulfillment centers?
  - id: createInboundPlan
    intent: Create an inbound plan
    question: How do I create an inbound plan to ship inventory to a fulfillment center?
  - id: getInboundPlan
    intent: Get an inbound plan
    question: What are the details of a specific inbound plan?
  - id: listInboundPlanBoxes
    intent: List boxes in an inbound plan
    question: Which boxes are included in an inbound plan?
  - id: cancelInboundPlan
    intent: Cancel an inbound plan
    question: How do I cancel an inbound plan I no longer need?
  - id: listInboundPlanItems
    intent: List items in an inbound plan
    question: Which items are in an inbound plan?
  - id: updateInboundPlanName
    intent: Rename an inbound plan
    question: How do I rename an existing inbound plan?
  - id: listPackingGroupBoxes
    intent: List boxes in a packing group
    question: Which boxes belong to a particular packing group?
  phrasing_ops: 45
  slug: amazon-seller-central-fbainbound-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The fbaInventory API from Amazon Selling Partner API — 4 operation(s) for fbainventory.
  name: Amazon Selling Partner API Fba Inventory API
  phrasing_intents:
  - id: getInventorySummaries
    intent: Get inventory summaries
    question: How much inventory do I have in each fulfillment center?
  - id: createInventoryItem
    intent: Create an inventory item
    question: How do I add a new product to sandbox inventory?
  - id: deleteInventoryItem
    intent: Delete an inventory item
    question: How do I remove a product from sandbox inventory?
  - id: addInventory
    intent: Add inventory to sandbox
    question: How do I top up sandbox inventory for a product?
  phrasing_ops: 4
  slug: amazon-seller-central-fbainventory-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The fbaOutbound API from Amazon Selling Partner API — 12 operation(s) for fbaoutbound.
  name: Amazon Selling Partner API Fba Outbound API
  phrasing_intents:
  - id: getFulfillmentPreview
    intent: Preview shipping costs and delivery dates
    question: How much will it cost to ship these items to a given address, and when will they arrive?
  - id: deliveryOffers
    intent: Get delivery offers with dates and expiration
    question: What delivery options and estimated delivery dates can I offer a customer?
  - id: listAllFulfillmentOrders
    intent: List fulfillment orders
    question: Which fulfillment orders were fulfilled after a certain date?
  - id: createFulfillmentOrder
    intent: Ship items from my FBA inventory
    question: How do I ship items from my FBA inventory to a customer?
  - id: getPackageTrackingDetails
    intent: Track a package in an outbound shipment
    question: Where is a package in my Multi-Channel Fulfillment shipment?
  - id: listReturnReasonCodes
    intent: List return reason codes for a SKU
    question: Why can a customer return a particular SKU?
  - id: createFulfillmentReturn
    intent: Create a fulfillment return
    question: How do I create a return for a customer's order?
  - id: getFulfillmentOrder
    intent: Get a fulfillment order
    question: What are the details of a fulfillment order?
  phrasing_ops: 14
  slug: amazon-seller-central-fbaoutbound-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The fees API from Amazon Selling Partner API — 3 operation(s) for fees.
  name: Amazon Selling Partner API Fees API
  phrasing_intents:
  - id: getMyFeesEstimateForSKU
    intent: Get estimated fees for a seller SKU
    question: What fees would a specific SKU incur on Amazon?
  - id: getMyFeesEstimateForASIN
    intent: Get estimated fees for an ASIN
    question: What fees would an ASIN earn in a given marketplace?
  - id: getMyFeesEstimates
    intent: Estimate fees for several products
    question: Can I get fees estimates for a whole list of products at once?
  phrasing_ops: 3
  slug: amazon-seller-central-fees-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The getOrder API from Amazon Selling Partner API — 1 operation(s) for getorder.
  name: Amazon Selling Partner API Get Order API
  phrasing_intents:
  - id: getOrder
    intent: Get one order
    question: Can I pull a single order by its ID?
  phrasing_ops: 1
  slug: amazon-seller-central-getorder-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The ordersV0 API from Amazon Selling Partner API — 8 operation(s) for ordersv0.
  name: Amazon Selling Partner API Orders V0 API
  phrasing_intents:
  - id: getOrders
    intent: List orders placed in a marketplace
    question: How do I pull all orders from a marketplace created within a date range?
  - id: getOrder
    intent: Get one order
    question: What are the details of a single order?
  - id: getOrderBuyerInfo
    intent: Get the buyer's contact info for an order
    question: Where can I find the buyer's email and phone number for an order?
  - id: getOrderAddress
    intent: Get the shipping address for an order
    question: What shipping address is on a customer's order?
  - id: getOrderItems
    intent: List the items in an order
    question: What products did a customer buy in an order?
  - id: getOrderItemsBuyerInfo
    intent: Get buyer info for each item in an order
    question: Which buyer bought each item in an order?
  - id: getOrderRegulatedInfo
    intent: Get regulated product verification info for an order
    question: Is an order containing regulated products still pending verification?
  - id: updateVerificationStatus
    intent: Approve or reject regulated product verification
    question: How do I approve a regulated order so it can be shipped?
  phrasing_ops: 9
  slug: amazon-seller-central-ordersv0-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The productPricing API from Amazon Selling Partner API — 8 operation(s) for productpricing.
  name: Amazon Selling Partner API Product Pricing API
  phrasing_intents:
  - id: getFeaturedOfferExpectedPriceBatch
    intent: Get the featured offer expected price for a batch
    question: What price would make my offer the featured offer for a batch of products?
  - id: getCompetitiveSummary
    intent: Get featured offer summaries for a batch of ASINs
    question: Which ASINs in my batch have a featured buying option, and what is it?
  - id: getPricing
    intent: Get pricing for a seller's offers
    question: What price should I list my seller offers at in a given marketplace?
  - id: getCompetitivePricing
    intent: Get competitive pricing for a seller's offers
    question: What is the competitive price for my offers in a given marketplace?
  - id: getListingOffers
    intent: Get the lowest-priced offers for a SKU
    question: What is the lowest-priced offer for one of my seller SKUs?
  - id: getItemOffers
    intent: Get the lowest-priced offers for an ASIN
    question: What is the lowest-priced offer for a given ASIN?
  - id: getItemOffersBatch
    intent: Get the lowest-priced offers for a batch of ASINs
    question: Can I get the lowest-priced offers for a batch of ASINs in one request?
  - id: getListingOffersBatch
    intent: Get the lowest-priced offers for a batch of SKUs
    question: Can I get the lowest-priced offers for a batch of seller SKUs in one request?
  phrasing_ops: 8
  slug: amazon-seller-central-productpricing-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The sales API from Amazon Selling Partner API — 1 operation(s) for sales.
  name: Amazon Selling Partner API Sales API
  phrasing_intents:
  - id: getOrderMetrics
    intent: Get order metrics for a time interval
    question: How many orders did I sell in a given week?
  phrasing_ops: 1
  slug: amazon-seller-central-sales-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The searchOrders API from Amazon Selling Partner API — 1 operation(s) for searchorders.
  name: Amazon Selling Partner API Search Orders API
  phrasing_intents:
  - id: searchOrders
    intent: Search orders
    question: How do I find orders created in a date range?
  phrasing_ops: 1
  slug: amazon-seller-central-searchorders-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The sellers API from Amazon Selling Partner API — 2 operation(s) for sellers.
  name: Amazon Selling Partner API Sellers API
  phrasing_intents:
  - id: getMarketplaceParticipations
    intent: List marketplaces a seller can list in
    question: In which marketplaces can I list my products?
  - id: getAccount
    intent: Get seller account and marketplace details
    question: What is my default language and currency?
  phrasing_ops: 2
  slug: amazon-seller-central-sellers-api
- baseURL: https://sellingpartnerapi-na.amazon.com
  baseurl_source: declared
  description: The shipment API from Amazon Selling Partner API — 1 operation(s) for shipment.
  name: Amazon Selling Partner API Shipment API
  phrasing_intents:
  - id: updateShipmentStatus
    intent: Update an order's shipment status
    question: How do I mark an order as shipped?
  phrasing_ops: 1
  slug: amazon-seller-central-shipment-api
- description: Amazon's first-party remote MCP server for Seller Central (streamable HTTP), announced at Amazon Accelerate on 2026-09-23 and in beta for US stores. Sellers authorize access through the Seller Central
  name: Amazon Selling Partner Connector (MCP)
  slug: selling-partner-connector-mcp
artifact_total: 141
collections:
- collection_type: open
  name: Selling Partner API for Items Catalog API
  slug: open-amazon-seller-central-catalog-api
- collection_type: open
  name: Selling Partner API for Product Type Definitions API
  slug: open-amazon-seller-central-definitions-api
- collection_type: open
  name: Selling Partner API for operations. Fba Inbound API
  slug: open-amazon-seller-central-fbainbound-api
- collection_type: open
  name: Selling Partner Fba Inventory API
  slug: open-amazon-seller-central-fbainventory-api
- collection_type: open
  name: Selling Partner APIs for Fulfillment Outbound Fba Outbound API
  slug: open-amazon-seller-central-fbaoutbound-api
- collection_type: open
  name: Selling Partner Feeds API
  slug: open-amazon-seller-central-feeds-api
- collection_type: open
  name: Selling Partner API for Product Fees API
  slug: open-amazon-seller-central-fees-api
- collection_type: open
  name: Amazon Seller Central Finances API
  slug: open-amazon-seller-central-finances-api
- collection_type: open
  name: Selling Partner API for Orders Get Order API
  slug: open-amazon-seller-central-getorder-api
- collection_type: open
  name: Amazon Seller Central Listings API
  slug: open-amazon-seller-central-listings-api
- collection_type: open
  name: Selling Partner Notifications API
  slug: open-amazon-seller-central-notifications-api
- collection_type: open
  name: Selling Partner API for Orders Orders V0 API
  slug: open-amazon-seller-central-ordersv0-api
- collection_type: open
  name: Amazon Seller Central Product Pricing API
  slug: open-amazon-seller-central-productpricing-api
- collection_type: open
  name: Selling Partner Reports API
  slug: open-amazon-seller-central-reports-api
- collection_type: open
  name: Selling Partner Sales API
  slug: open-amazon-seller-central-sales-api
- collection_type: open
  name: Selling Partner API for Orders Search Orders API
  slug: open-amazon-seller-central-searchorders-api
- collection_type: open
  name: Selling Partner Sellers API
  slug: open-amazon-seller-central-sellers-api
- collection_type: open
  name: Selling Partner API for Orders Shipment API
  slug: open-amazon-seller-central-shipment-api
- collection_type: open
  name: Amazon Shipping API
  slug: open-amazon-seller-central-shipping-api
- collection_type: open
  name: Selling Partner Tokens API
  slug: open-amazon-seller-central-tokens-api
common:
- group: operate
  href: https://artifacts.apis.io/amazon-seller-central/rate-limits/amazon-seller-central-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/amazon-seller-central-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/amazon-seller-central/sandbox/amazon-seller-central-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/amazon-seller-central-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/amazon-seller-central/finops/amazon-seller-central-finops.yml
  title: ''
  type: FinOps
  url: finops/amazon-seller-central-finops.yml
- group: build
  href: https://artifacts.apis.io/amazon-seller-central/integrations/amazon-seller-central-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amazon-seller-central-integration-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer-docs.amazon/sp-api/docs/selling-partner-api-onboarding-overview
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.amazon.com/en-US/home
- group: commercial
  href: https://artifacts.apis.io/amazon-seller-central/plans/amazon-seller-central-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/amazon-seller-central-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/amazon-seller-central/llms/amazon-seller-central-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amazon-seller-central-llms.txt
- group: build
  href: https://artifacts.apis.io/amazon-seller-central/mcp/amazon-seller-central-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/amazon-seller-central-tool-crosswalk.yml
- group: design
  href: https://artifacts.apis.io/amazon-seller-central/rules/amazon-seller-central-rules.yml
  title: ''
  type: Spectral
  url: rules/amazon-seller-central-rules.yml
- group: design
  href: https://artifacts.apis.io/amazon-seller-central/json-ld/amazon-seller-central-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/amazon-seller-central-context.jsonld
- group: design
  href: https://artifacts.apis.io/amazon-seller-central/vocabulary/amazon-seller-central-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/amazon-seller-central-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/amazon-seller-central/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/amazon-seller-central/data-model/amazon-seller-central-data-model.yml
  title: ''
  type: DataModel
  url: data-model/amazon-seller-central-data-model.yml
- group: design
  href: https://artifacts.apis.io/amazon-seller-central/conventions/amazon-seller-central-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/amazon-seller-central-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-seller-central/conventions/amazon-seller-central-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amazon-seller-central-conventions.yml
- group: design
  href: https://artifacts.apis.io/amazon-seller-central/errors/amazon-seller-central-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/amazon-seller-central-problem-types.yml
- group: design
  href: https://artifacts.apis.io/amazon-seller-central/conformance/amazon-seller-central-conformance.yml
  title: ''
  type: Conformance
  url: conformance/amazon-seller-central-conformance.yml
- group: agent
  href: https://artifacts.apis.io/amazon-seller-central/mcp/amazon-seller-central-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/amazon-seller-central-mcp.yml
- group: agent
  href: https://artifacts.apis.io/amazon-seller-central/well-known/amazon-seller-central-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amazon-seller-central-well-known.yml
- group: other
  href: https://artifacts.apis.io/amazon-seller-central/hosts/amazon-seller-central-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amazon-seller-central-hosts.yml
- group: other
  href: https://artifacts.apis.io/amazon-seller-central/vendors/amazon-seller-central-vendors.yml
  title: ''
  type: Vendors
  url: vendors/amazon-seller-central-vendors.yml
- group: other
  href: https://artifacts.apis.io/amazon-seller-central/capabilities/amazon-seller-central-capability-edges.yml
  title: Amazon Selling Partner API Business Capability Map
  type: CapabilityMap
  url: capabilities/amazon-seller-central-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/amazon-seller-central/agentic-access/amazon-seller-central-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/amazon-seller-central-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/amazon-seller-central/security/amazon-seller-central-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amazon-seller-central-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/amazon-seller-central/authentication/amazon-seller-central-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amazon-seller-central-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://developer.amazonservices.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer-docs.amazon.com/sp-api
- group: commercial
  title: ''
  type: Pricing
  url: https://sell.amazon.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://sellercentral.amazon.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://developer-docs.amazon.com/llms.txt
- group: design
  href: https://artifacts.apis.io/amazon-seller-central/webhooks/amazon-seller-central-notifications.yml
  title: SP-API Notifications (SQS / EventBridge) event catalog
  type: Webhooks
  url: webhooks/amazon-seller-central-notifications.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developer-docs.amazon.com/sp-api/reference
- group: operate
  title: ''
  type: ChangeLog
  url: https://developer-docs.amazon.com/sp-api/changelog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/amzn
- group: build
  title: 'Selling Partner Agentic Toolkit (Claude plugin: MCP config + 11 Agent Skills)'
  type: GitHubRepository
  url: https://github.com/amzn/selling-partner-agentic-toolkit
- group: build
  title: Official SP-API OpenAPI models
  type: GitHubRepository
  url: https://github.com/amzn/selling-partner-api-models
created: '2026-05-11'
description: 'The Amazon Selling Partner API (SP-API) is the modern REST-based API that enables Amazon sellers, vendors, and third-party developers to programmatically access Seller Central data and operations including catalog management, orders, inventory, pricing, fulfillment, reports, finances, notifications, and advertising. SP-API uses Login with Amazon (LWA) OAuth 2.0 access tokens for authentication and replaces the legacy Amazon Marketplace Web Service (MWS). Since September 2026 Amazon also offers an agent surface: the Amazon Selling Partner Connector, a first-party remote MCP server at https://sellingpartner-ai.amazon.com/mcp (beta, US stores, Seller Central OAuth, write actions drafted for seller approval), and the Selling Partner Agentic Toolkit of provider-published Agent Skills.'
finops:
- has_sources: true
  method: derived
  name: Amazon Selling Partner API Finops
  primary_unit: item sold
  service_category: ''
  slug: amazon-seller-central-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amazon-seller-central.png
json_schemas:
- name: AddInventoryRequest
  property_count: 1
  slug: amazon-seller-central-add-inventory-request
- name: AddInventoryResponse
  property_count: 1
  slug: amazon-seller-central-add-inventory-response
- name: CompetitiveSummaryBatchRequest
  property_count: 1
  slug: amazon-seller-central-competitive-summary-batch-request
- name: CompetitiveSummaryBatchResponse
  property_count: 1
  slug: amazon-seller-central-competitive-summary-batch-response
- name: ConfirmShipmentRequest
  property_count: 3
  slug: amazon-seller-central-confirm-shipment-request
- name: CreateClaimRequest
  property_count: 6
  slug: amazon-seller-central-create-claim-request
- name: CreateDestinationRequest
  property_count: 2
  slug: amazon-seller-central-create-destination-request
- name: CreateDestinationResponse
  property_count: 2
  slug: amazon-seller-central-create-destination-response
- name: CreateFeedDocumentResponse
  property_count: 2
  slug: amazon-seller-central-create-feed-document-response
- name: CreateFeedResponse
  property_count: 1
  slug: amazon-seller-central-create-feed-response
- name: CreateFeedSpecification
  property_count: 4
  slug: amazon-seller-central-create-feed-specification
- name: CreateFulfillmentOrderRequest
  property_count: 17
  slug: amazon-seller-central-create-fulfillment-order-request
- name: CreateFulfillmentReturnRequest
  property_count: 1
  slug: amazon-seller-central-create-fulfillment-return-request
- name: CreateInboundPlanRequest
  property_count: 4
  slug: amazon-seller-central-create-inbound-plan-request
- name: CreateInventoryItemRequest
  property_count: 3
  slug: amazon-seller-central-create-inventory-item-request
- name: CreateInventoryItemResponse
  property_count: 1
  slug: amazon-seller-central-create-inventory-item-response
- name: CreateMarketplaceItemLabelsRequest
  property_count: 7
  slug: amazon-seller-central-create-marketplace-item-labels-request
- name: CreateReportScheduleSpecification
  property_count: 5
  slug: amazon-seller-central-create-report-schedule-specification
- name: CreateReportSpecification
  property_count: 5
  slug: amazon-seller-central-create-report-specification
- name: CreateRestrictedDataTokenRequest
  property_count: 2
  slug: amazon-seller-central-create-restricted-data-token-request
- name: CreateRestrictedDataTokenResponse
  property_count: 2
  slug: amazon-seller-central-create-restricted-data-token-response
- name: CreateSubscriptionRequest
  property_count: 3
  slug: amazon-seller-central-create-subscription-request
- name: CreateSubscriptionResponse
  property_count: 2
  slug: amazon-seller-central-create-subscription-response
- name: DeleteInventoryItemResponse
  property_count: 1
  slug: amazon-seller-central-delete-inventory-item-response
- name: DirectPurchaseRequest
  property_count: 6
  slug: amazon-seller-central-direct-purchase-request
- name: FeedDocument
  property_count: 3
  slug: amazon-seller-central-feed-document
- name: Feed
  property_count: 8
  slug: amazon-seller-central-feed
- name: GenerateShipmentContentUpdatePreviewsRequest
  property_count: 2
  slug: amazon-seller-central-generate-shipment-content-update-previews-request
- name: GenerateTransportationOptionsRequest
  property_count: 2
  slug: amazon-seller-central-generate-transportation-options-request
- name: GetAccountResponse
  property_count: 2
  slug: amazon-seller-central-get-account-response
- name: GetFeaturedOfferExpectedPriceBatchRequest
  property_count: 1
  slug: amazon-seller-central-get-featured-offer-expected-price-batch-request
- name: GetFeaturedOfferExpectedPriceBatchResponse
  property_count: 1
  slug: amazon-seller-central-get-featured-offer-expected-price-batch-response
- name: GetFeedsResponse
  property_count: 2
  slug: amazon-seller-central-get-feeds-response
- name: GetFulfillmentPreviewRequest
  property_count: 7
  slug: amazon-seller-central-get-fulfillment-preview-request
- name: GetFulfillmentPreviewResponse
  property_count: 2
  slug: amazon-seller-central-get-fulfillment-preview-response
- name: GetInventorySummariesResponse
  property_count: 3
  slug: amazon-seller-central-get-inventory-summaries-response
- name: GetMarketplaceParticipationsResponse
  property_count: 2
  slug: amazon-seller-central-get-marketplace-participations-response
- name: GetMyFeesEstimateRequest
  property_count: 1
  slug: amazon-seller-central-get-my-fees-estimate-request
- name: GetMyFeesEstimateResponse
  property_count: 2
  slug: amazon-seller-central-get-my-fees-estimate-response
- name: GetMyFeesEstimatesRequest
  property_count: 0
  slug: amazon-seller-central-get-my-fees-estimates-request
- name: GetOffersResponse
  property_count: 2
  slug: amazon-seller-central-get-offers-response
- name: GetOrderAddressResponse
  property_count: 2
  slug: amazon-seller-central-get-order-address-response
- name: GetOrderBuyerInfoResponse
  property_count: 2
  slug: amazon-seller-central-get-order-buyer-info-response
- name: GetOrderItemsBuyerInfoResponse
  property_count: 2
  slug: amazon-seller-central-get-order-items-buyer-info-response
- name: GetOrderItemsResponse
  property_count: 2
  slug: amazon-seller-central-get-order-items-response
- name: GetOrderMetricsResponse
  property_count: 2
  slug: amazon-seller-central-get-order-metrics-response
- name: GetOrderRegulatedInfoResponse
  property_count: 2
  slug: amazon-seller-central-get-order-regulated-info-response
- name: GetOrderResponse
  property_count: 1
  slug: amazon-seller-central-get-order-response
- name: GetPricingResponse
  property_count: 2
  slug: amazon-seller-central-get-pricing-response
- name: GetRatesRequest
  property_count: 13
  slug: amazon-seller-central-get-rates-request
- name: GetReportsResponse
  property_count: 2
  slug: amazon-seller-central-get-reports-response
- name: GetSubscriptionByIdResponse
  property_count: 2
  slug: amazon-seller-central-get-subscription-by-id-response
- name: GetSubscriptionsResponse
  property_count: 2
  slug: amazon-seller-central-get-subscriptions-response
- name: InboundPlan
  property_count: 10
  slug: amazon-seller-central-inbound-plan
- name: Item
  property_count: 11
  slug: amazon-seller-central-item
- name: ItemSearchResults
  property_count: 4
  slug: amazon-seller-central-item-search-results
- name: LinkCarrierAccountRequest
  property_count: 4
  slug: amazon-seller-central-link-carrier-account-request
- name: ListAllFulfillmentOrdersResponse
  property_count: 2
  slug: amazon-seller-central-list-all-fulfillment-orders-response
- name: ListBalancesResponse
  property_count: 2
  slug: amazon-seller-central-list-balances-response
- name: ListFinancialEventGroupsResponse
  property_count: 2
  slug: amazon-seller-central-list-financial-event-groups-response
- name: ListFinancialEventsResponse
  property_count: 2
  slug: amazon-seller-central-list-financial-events-response
- name: ListTransactionsResponse
  property_count: 1
  slug: amazon-seller-central-list-transactions-response
- name: ListingsItemPatchRequest
  property_count: 2
  slug: amazon-seller-central-listings-item-patch-request
- name: ListingsItemPutRequest
  property_count: 3
  slug: amazon-seller-central-listings-item-put-request
- name: ListingsItemSubmissionResponse
  property_count: 5
  slug: amazon-seller-central-listings-item-submission-response
- name: OneClickShipmentRequest
  property_count: 13
  slug: amazon-seller-central-one-click-shipment-request
- name: ProductTypeDefinition
  property_count: 10
  slug: amazon-seller-central-product-type-definition
- name: ProductTypeList
  property_count: 2
  slug: amazon-seller-central-product-type-list
- name: PurchaseShipmentRequest
  property_count: 5
  slug: amazon-seller-central-purchase-shipment-request
- name: ReportDocument
  property_count: 3
  slug: amazon-seller-central-report-document
- name: ReportSchedule
  property_count: 6
  slug: amazon-seller-central-report-schedule
- name: Report
  property_count: 11
  slug: amazon-seller-central-report
- name: RestrictionList
  property_count: 1
  slug: amazon-seller-central-restriction-list
- name: SearchOrdersResponse
  property_count: 4
  slug: amazon-seller-central-search-orders-response
- name: Shipment
  property_count: 15
  slug: amazon-seller-central-shipment
- name: SummaryResponse
  property_count: 2
  slug: amazon-seller-central-summary-response
- name: UpdateFulfillmentOrderRequest
  property_count: 12
  slug: amazon-seller-central-update-fulfillment-order-request
- name: UpdateShipmentStatusRequest
  property_count: 3
  slug: amazon-seller-central-update-shipment-status-request
jsonld:
- class_count: 120
  name: Amazon Seller Central Context
  property_count: 200
  slug: amazon-seller-central-context
layout: provider
mcp_servers:
- description: 'Amazon''s first-party remote MCP server, the Amazon Selling Partner Connector, at https://sellingpartner-ai.amazon.com/mcp (streamable HTTP). Announced at Amazon Accelerate on 2026-09-23 alongside the '
  name: Amazon Selling Partner API MCP Server
  slug: amazon-selling-partner
modified: '2026-09-24'
name: Amazon Selling Partner API
nav: Providers
network: true
overview: 'Amazon Selling Partner API publishes 21 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Catalog API, Feeds API, Finances API, and 19 more. Tagged areas include E-Commerce, Marketplace, Selling Partner, Amazon, and Seller Central.


  The Amazon Selling Partner API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Amazon Selling Partner API''s developer surface includes sandbox, getting-started guide, authentication, documentation, pricing, signup flow, API reference, and 30 more developer resources.'
plans:
- name: Amazon Selling Partner API Plans Pricing
  plan_count: 3
  slug: amazon-seller-central-plans-pricing
- name: Amazon Selling Partner API Price Estimates
  plan_count: 0
  slug: amazon-seller-central-price-estimates
random_paper: 8
rate_limits:
- limit_count: 1
  name: Amazon Selling Partner API Rate Limits
  slug: amazon-seller-central-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Amazon Selling Partner API API Rules
  rule_count: 66
  severity_counts:
    error: 50
    hint: 0
    info: 3
    warn: 13
  slug: amazon-seller-central-rules
score:
  band: developing
  composite: 46.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 44.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.49
  coverage:
    artifact_dirs: 35
    catalog_earned: 88.8
    catalog_earned_first_party: 20.0
    catalog_gap: 26.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 61.1
    developer_ergonomics: 23.3
    discoverability: 80.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 25.0
      total: 20
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/amazon-seller-central/amazon-seller-central-2026-06-20T171817.png
security:
- kind: authentication
  name: Amazon Selling Partner API Authentication
  slug: amazon-seller-central-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Amazon Selling Partner API Domain Security
  slug: amazon-seller-central-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 11
skills:
- name: fba-inbound-management
  slug: amazon-seller-central-fba-inbound-management
  url: https://artifacts.apis.io/amazon-seller-central/skills/amazon-seller-central-fba-inbound-management.md
- name: invite-secondary-users
  slug: amazon-seller-central-invite-secondary-users
  url: https://artifacts.apis.io/amazon-seller-central/skills/amazon-seller-central-invite-secondary-users.md
- name: listing-buyability
  slug: amazon-seller-central-listing-buyability
  url: https://artifacts.apis.io/amazon-seller-central/skills/amazon-seller-central-listing-buyability.md
- name: listing-compliance
  slug: amazon-seller-central-listing-compliance
  url: https://artifacts.apis.io/amazon-seller-central/skills/amazon-seller-central-listing-compliance.md
- name: listing-issues
  slug: amazon-seller-central-listing-issues
  url: https://artifacts.apis.io/amazon-seller-central/skills/amazon-seller-central-listing-issues.md
- name: listing-searchability
  slug: amazon-seller-central-listing-searchability
  url: https://artifacts.apis.io/amazon-seller-central/skills/amazon-seller-central-listing-searchability.md
- name: listing-troubleshooter
  slug: amazon-seller-central-listing-troubleshooter
  url: https://artifacts.apis.io/amazon-seller-central/skills/amazon-seller-central-listing-troubleshooter.md
- name: seller-analytics
  slug: amazon-seller-central-seller-analytics
  url: https://artifacts.apis.io/amazon-seller-central/skills/amazon-seller-central-seller-analytics.md
- name: sp-api-knowledge
  slug: amazon-seller-central-sp-api-knowledge
  url: https://artifacts.apis.io/amazon-seller-central/skills/amazon-seller-central-sp-api-knowledge.md
- name: stockout-prevention
  slug: amazon-seller-central-stockout-prevention
  url: https://artifacts.apis.io/amazon-seller-central/skills/amazon-seller-central-stockout-prevention.md
- name: support-case-helper
  slug: amazon-seller-central-support-case-helper
  url: https://artifacts.apis.io/amazon-seller-central/skills/amazon-seller-central-support-case-helper.md
slug: amazon-seller-central
tags:
- E-Commerce
- Marketplace
- Selling Partner
- Amazon
- Seller Central
- Catalog
- Order
- Inventory
- Fulfillment
- MCP
- Agent Skills
website: https://developer.amazonservices.com/
---
