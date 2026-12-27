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
    error_semantics: documented
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 59.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 65
  human_in_the_loop: 2
  name: Walmart Agentic Access
  operation_count: 155
  slug: walmart-agentic-access
  summary_line: 155 operations · 65 acting · 2 human-in-the-loop
api_count: 27
apis:
- baseURL: https://marketplace.walmartapis.com
  baseurl_source: declared
  description: The Assortment Recommendations API from Walmart — 3 operation(s) for assortment recommendations.
  name: Walmart Assortment Recommendations API
  phrasing_intents:
  - id: getAssortmentRecommendations
    intent: Get assortment recommendations
    question: Which items does Walmart recommend I stock based on demand signals?
  - id: getCategorizationDetailsOfAssortmentRecommendations
    intent: Count brands or categories behind recommendations
    question: How many recommended items are tied to each brand or category?
  - id: rejectAssortmentRecommendations
    intent: Reject assortment recommendations
    question: How do I tell Walmart I won't sell certain recommended items?
  phrasing_ops: 3
  slug: walmart-assortment-recommendations-api
- baseURL: https://marketplace.walmartapis.com
  baseurl_source: declared
  description: The Authorization API from Walmart — 2 operation(s) for authorization.
  name: Walmart Authorization API
  phrasing_intents:
  - id: tokenAPI
    intent: Get an access token
    question: How do I get an access token for a seller's account?
  - id: getTokenDetail
    intent: Check the scopes of an access token
    question: Which API scopes did a seller grant to my app?
  phrasing_ops: 2
  slug: walmart-authorization-api
- baseURL: https://marketplace.walmartapis.com
  baseurl_source: declared
  description: The Feeds API from Walmart — 3 operation(s) for feeds.
  name: Walmart Feeds API
  phrasing_intents:
  - id: getAllFeedStatuses
    intent: Check status of all my bulk upload feeds
    question: How do I check the status of every feed I've uploaded?
  - id: getFeedItemStatus
    intent: Check the status of a single feed
    question: Did a specific bulk feed I uploaded succeed or fail?
  - id: getFeedErrorReport
    intent: Download a feed's error report
    question: How do I download the line-item error report for a failed feed?
  phrasing_ops: 3
  slug: walmart-feeds-api
- baseURL: https://marketplace.walmartapis.com
  baseurl_source: declared
  description: The Fulfillment API from Walmart — 21 operation(s) for fulfillment.
  name: Walmart Fulfillment API
  phrasing_intents:
  - id: updateShipmentQuantity
    intent: Change quantities in an inbound shipment
    question: Can I change the quantity of an item in an inbound shipment before it arrives?
  - id: wercsFeedback
    intent: Review hazmat items on hold for review
    question: Which of my items are on hold for a hazmat review?
  - id: updateShipmentTrackingDetails
    intent: Record tracking for an inbound shipment
    question: How do I tell Walmart when my inbound shipment ships?
  - id: createInboundShipmentLabelV2
    intent: Generate receiving labels for an inbound shipment
    question: How do I get receiving labels for an inbound shipment?
  - id: createFulfillment
    intent: Create a customer fulfillment order
    question: How do I create a customer order for Walmart Fulfillment Services?
  - id: promiseFulfillments
    intent: Get delivery promise details for items
    question: What delivery promise does Walmart give for my items?
  - id: cancelFulfillment
    intent: Cancel a customer fulfillment order
    question: How do I cancel a customer order I already created?
  - id: getInboundShipments
    intent: List inbound shipments
    question: Which inbound shipments have I created?
  phrasing_ops: 23
  slug: walmart-fulfillment-api
- baseURL: https://marketplace.walmartapis.com
  baseurl_source: declared
  description: The Insight API from Walmart — 7 operation(s) for insight.
  name: Walmart Insight API
  phrasing_intents:
  - id: itemsDetailsForListing
    intent: Get listing quality details for items
    question: What is the quality score and content score for each of my items?
  - id: getProSellerBadgeInfo
    intent: Check my Pro Seller badge status
    question: How close am I to getting the Pro Seller badge?
  - id: getUnpublishedItems
    intent: List unpublished items
    question: Which of my items are still unpublished?
  - id: getUnpublishedItemCount
    intent: Count unpublished items
    question: How many of my items are unpublished?
  - id: getTrendingResult
    intent: Get top trending items
    question: What are the top trending items in a department?
  - id: getListingQualityScore
    intent: Get my total listing quality score
    question: What is my overall listing quality score?
  - id: getCategoriesList
    intent: Count items with listing quality issues by category
    question: Which categories have the most items with listing quality issues?
  phrasing_ops: 7
  slug: walmart-insight-api
- baseURL: https://api-gateway.walmart.com
  baseurl_source: contract
  description: The Inventory API from Walmart — 6 operation(s) for inventory.
  name: Walmart Inventory API
  phrasing_intents:
  - id: getInventory
    intent: Get on-hand inventory for one item at a ship node
    question: How many units of a GTIN are on hand at one ship node?
  - id: putUpdateInventory
    intent: Update on-hand inventory for one item
    question: How do I set the on-hand quantity for a single item?
  - id: postBulkUpdateInventory
    intent: Update inventory for many items in bulk
    question: Can I update inventory for all my items across every ship node in one feed?
  - id: getSingleItemInventory
    intent: Get inventory for an item across ship nodes
    question: What is the inventory count for an item across all ship nodes?
  - id: getMultiNodeInventoryForSkuAndAllShipnodes
    intent: Get an item's inventory across all ship nodes
    question: How much of an item do I have across every ship node?
  - id: updateMultiNodeInventory
    intent: Update an item's inventory per ship node
    question: How do I set different inventory counts for an item at each ship node?
  - id: getMultiNodeInventoryForAllSkuAndAllShipNodes
    intent: Get inventory for all items across all ship nodes
    question: What is the inventory for every item across every ship node?
  - id: getWFSInventory
    intent: Get available-to-sell inventory for WFS items
    question: How much available-to-sell inventory do I have for my WFS items?
  phrasing_ops: 8
  slug: walmart-inventory-api
- baseURL: https://api-gateway.walmart.com
  baseurl_source: contract
  description: The Items API from Walmart — 13 operation(s) for items.
  name: Walmart Items API
  phrasing_intents:
  - id: itemBulkUploads
    intent: Upload items in bulk
    question: How do I bulk upload my items to Walmart?
  - id: updateRichMediaOfItem
    intent: Add rich media to an item
    question: How do I add a video or 360 view to an existing item?
  - id: getAllItems
    intent: List all items
    question: What items do I have in my catalog?
  - id: getAnItemV4
    intent: Get an item by GTIN or SKU (v4)
    question: How do I look up an item by GTIN using the v4 API?
  - id: getAnItem
    intent: Get an item by SKU (v3)
    question: How do I retrieve one item by its SKU with the v3 API?
  - id: getTaxonomyResponse
    intent: Get the product type taxonomy
    question: What product type groups and categories does Walmart use?
  - id: getCatalogSearch
    intent: Search the catalog
    question: How do I search the Walmart catalog for a keyword?
  - id: getItemAssociations
    intent: Get shipping templates for items
    question: Which shipping templates and ship nodes are associated with my items?
  phrasing_ops: 13
  slug: walmart-items-api
- baseURL: https://api-gateway.walmart.com
  baseurl_source: contract
  description: The Lag Time API from Walmart — 2 operation(s) for lag time.
  name: Walmart Lag Time API
  phrasing_intents:
  - id: postCreateAnAccessToken
    intent: Update lag time for many items in bulk
    question: How do I change the lag time for several items across my nodes at once?
  - id: getRetrieveLagTime
    intent: Get lag time for one item at a node
    question: How many days does it take to ship an item from a given ship node?
  phrasing_ops: 2
  slug: walmart-lag-time-api
- baseURL: https://marketplace.walmartapis.com
  baseurl_source: declared
  description: The Listing Quality API from Walmart — 3 operation(s) for listing quality.
  name: Walmart Listing Quality API
  phrasing_intents:
  - id: getProSellerBadgeInfo
    intent: Check my Pro Seller badge status
    question: Do I qualify for the Walmart Pro Seller badge yet?
  - id: getListingQualityScore
    intent: Get my overall listing quality score
    question: What is my overall listing quality score across my whole catalog?
  - id: getCategoriesList
    intent: Count items with listing quality issues
    question: Which categories have the most items with listing quality issues?
  phrasing_ops: 3
  slug: walmart-listing-quality-api
- baseURL: https://marketplace.walmartapis.com
  baseurl_source: declared
  description: The Notifications API from Walmart — 4 operation(s) for notifications.
  name: Walmart Notifications API
  phrasing_intents:
  - id: testNotification
    intent: Send a test notification to a webhook
    question: How do I test that my webhook receives notifications?
  - id: getAllSubscriptions
    intent: List all webhook subscriptions
    question: Which webhook subscriptions have I created?
  - id: createSubscription
    intent: Subscribe to webhook notifications
    question: How do I get notified when an offer is published or unpublished?
  - id: deleteSubscription
    intent: Delete a webhook subscription
    question: How do I stop receiving notifications for a subscription?
  - id: updateSubscription
    intent: Update a webhook subscription
    question: How do I change the URL my webhook notifications are sent to?
  - id: getEventTypes
    intent: List subscribable notification event types
    question: Which events can I subscribe to for order or price changes?
  phrasing_ops: 6
  slug: walmart-notifications-api
- baseURL: https://api-gateway.walmart.com
  baseurl_source: contract
  description: The On Request Reports API from Walmart — 3 operation(s) for on request reports.
  name: Walmart On Request Reports API
  phrasing_intents:
  - id: createReportRequest
    intent: Request an on-demand report
    question: How do I request an inventory or product data report on demand?
  - id: getAllReportRequests
    intent: List on-demand report requests
    question: Which on-demand reports have I requested recently?
  - id: retrieveReportRequestStatus
    intent: Check an on-demand report request
    question: Has my on-demand report finished processing?
  - id: downloadReportUrl
    intent: Get the download link for a report
    question: Where do I download the report once it's ready?
  phrasing_ops: 4
  slug: walmart-on-request-reports-api
- baseURL: https://marketplace.walmartapis.com
  baseurl_source: declared
  description: The Orders API from Walmart — 7 operation(s) for orders.
  name: Walmart Orders API
  phrasing_intents:
  - id: shippingUpdates
    intent: Ship order lines and charge the customer
    question: How do I mark an order's lines as shipped and charge the customer?
  - id: refundOrderLines
    intent: Refund shipped order lines
    question: How do I refund items a customer already received?
  - id: cancelOrderLines
    intent: Cancel order lines
    question: How do I cancel an order line a customer hasn't received yet?
  - id: acknowledgeOrders
    intent: Acknowledge an order
    question: How do I acknowledge an order so fulfillment can begin?
  - id: getAllOrders
    intent: List all orders
    question: What orders have been created in the last 180 days?
  - id: getAnOrder
    intent: Get one order
    question: What are the details of a specific order?
  - id: getAllReleasedOrders
    intent: List orders ready for fulfillment
    question: Which orders has Walmart released to me for processing?
  phrasing_ops: 7
  slug: walmart-orders-api
- baseURL: https://api-gateway.walmart.com
  baseurl_source: declared
  description: The Pre-Generated Reports API from Walmart — 1 operation(s) for pre-generated reports.
  name: Walmart Pre-Generated Reports API
  phrasing_intents:
  - id: getGenerateItemReport
    intent: Generate a drop ship vendor item report
    question: How do drop ship vendors get a report of all their items set up on Walmart?
  phrasing_ops: 1
  slug: walmart-pre-generated-reports-api
- baseURL: https://marketplace.walmartapis.com
  baseurl_source: declared
  description: The Prices API from Walmart — 8 operation(s) for prices.
  name: Walmart Prices API
  phrasing_intents:
  - id: updateStrategy
    intent: Update a repricing strategy
    question: How do I change the rules of an existing repricing strategy?
  - id: deleteStrategy
    intent: Delete a repricing strategy
    question: How do I remove a repricing strategy I no longer use?
  - id: getRepricerIncentive
    intent: List items on repricing incentive
    question: Which items are on the repricing incentive?
  - id: updateRepricerIncentive
    intent: Assign incentive items to repricer
    question: How do I add items to the repricing incentive?
  - id: updatePrice
    intent: Update a product's regular price
    question: How do I change the regular price of a product?
  - id: getRepricerFeed
    intent: Add or remove items from a repricing strategy
    question: How do I add a product to a repricing strategy?
  - id: createStrategy
    intent: Create a repricing strategy
    question: How do I create a new repricing strategy?
  - id: priceBulkUploads
    intent: Update prices in bulk
    question: How do I update prices for thousands of products at once?
  phrasing_ops: 10
  slug: walmart-prices-api
- baseURL: https://marketplace.walmartapis.com
  baseurl_source: declared
  description: The Promotions API from Walmart — 3 operation(s) for promotions.
  name: Walmart Promotions API
  phrasing_intents:
  - id: updatePromotionalPrices
    intent: Set or update a promotional price
    question: How do I mark an item as on sale with a promotional price?
  - id: updateBulkPromotionalPrice
    intent: Update promotional prices for many SKUs
    question: Can I push promotional price changes for several SKUs in one feed?
  - id: getPromotionalPrices
    intent: Get promotional prices for a SKU
    question: What promotional prices are set for a particular SKU?
  phrasing_ops: 3
  slug: walmart-promotions-api
- baseURL: https://marketplace.walmartapis.com
  baseurl_source: declared
  description: The Reports API from Walmart — 7 operation(s) for reports.
  name: Walmart Reports API
  phrasing_intents:
  - id: getReconReport
    intent: Download a legacy reconciliation report
    question: Can I download a reconciliation report for a past date?
  - id: getAvailableV1ReconReportAsJson
    intent: Get reconciliation records as JSON
    question: Can I get reconciliation transaction details as JSON for a date range?
  - id: getReconReportV1
    intent: Download a reconciliation report (v1)
    question: Can I download a v1 reconciliation report for a specific date?
  - id: getAvailableReconReportDates
    intent: List legacy reconciliation report dates
    question: Which dates are listed by the legacy recon report date endpoint?
  - id: getAvailableV1ReconReportDates
    intent: List v1 reconciliation report dates
    question: Which dates have v1 reconciliation reports ready for my seller account?
  - id: getPartnerStatement
    intent: Get the current payment statement report
    question: Where can I get my current cycle payment statement?
  - id: getPartnerPerformance
    intent: Get the current performance report
    question: Where can I get my current cycle performance report?
  phrasing_ops: 7
  slug: walmart-reports-api
- baseURL: https://marketplace.walmartapis.com
  baseurl_source: declared
  description: The Returns/Refunds API from Walmart — 3 operation(s) for returns/refunds.
  name: Walmart Returns/Refunds API
  phrasing_intents:
  - id: issueRefund
    intent: Refund a return order
    question: How do I issue a refund against a return order?
  - id: bulkItemOverrideFeed
    intent: Override return settings for items
    question: How do I set global return rules for my items?
  - id: getReturns
    intent: List return orders
    question: What return orders have been initiated recently?
  phrasing_ops: 3
  slug: walmart-returns-refunds-api
- baseURL: https://marketplace.walmartapis.com
  baseurl_source: declared
  description: The Reviews API from Walmart — 3 operation(s) for reviews.
  name: Walmart Reviews API
  phrasing_intents:
  - id: bulkUpdateItemStatus
    intent: Enroll or disenroll items in review acceleration
    question: How do I get a product enrolled in the Reviews Accelerator post-purchase program?
  - id: getIrpItems
    intent: Search products eligible for review acceleration
    question: Which of my products are eligible for the Reviews Accelerator post-purchase program?
  - id: getIrpCategories
    intent: List categories of review accelerator products
    question: What categories contain products enrolled in review acceleration?
  phrasing_ops: 3
  slug: walmart-reviews-api
- baseURL: https://marketplace.walmartapis.com
  baseurl_source: declared
  description: The Rules API from Walmart — 14 operation(s) for rules.
  name: Walmart Rules API
  phrasing_intents:
  - id: inactivateRule
    intent: Inactivate a rule
    question: How do I deactivate a rule that is no longer needed?
  - id: getAllExceptions
    intent: List rule exceptions
    question: Which items have been defined as exceptions to my rules?
  - id: deleteExceptions
    intent: Remove override exceptions
    question: How do I bring an item back to two-day delivery?
  - id: createOverrideExceptions
    intent: Add an override exception
    question: How do I exclude a SKU from two-day delivery?
  - id: changeAssortmentType
    intent: Enable or disable two-day assortment
    question: How do I turn on two-day assortment for my items?
  - id: activateRule
    intent: Activate an inactive rule
    question: How do I activate a rule that is in submitted or inactive state?
  - id: updateShippingAreaToRule
    intent: Define shipping coverage areas for rules
    question: How do I set the coverage area for items held outside fulfillment centers?
  - id: getAllRules
    intent: List all item rules
    question: What item rules have been defined for my store?
  phrasing_ops: 17
  slug: walmart-rules-api
- baseURL: https://marketplace.walmartapis.com
  baseurl_source: declared
  description: The Settings API from Walmart — 11 operation(s) for settings.
  name: Walmart Settings API
  phrasing_intents:
  - id: getShippingTemplateDetails
    intent: Get a shipping template
    question: What carrier and handling details does a shipping template contain?
  - id: updateShippingTemplates
    intent: Update a shipping template
    question: How do I change the shipping methods on an existing template?
  - id: deleteShippingTemplateDetails
    intent: Delete a shipping template
    question: Can I delete a shipping template I no longer use?
  - id: getAllFulfillmentCenters
    intent: List fulfillment centers
    question: Which fulfillment centers does my account have?
  - id: updateFulfillmentCenter
    intent: Enable or disable a fulfillment center
    question: How do I turn a fulfillment center on or off?
  - id: createFulfillmentCenter
    intent: Create a fulfillment center
    question: How do I add a new fulfillment center to my account?
  - id: getAccountLevelSettings
    intent: Get account-level shipping settings
    question: What account-wide shipping settings does my Walmart seller account have?
  - id: updateAccountLevelSettings
    intent: Update account-level shipping settings
    question: How do I change the account-level shipping settings?
  phrasing_ops: 18
  slug: walmart-settings-api
- baseURL: https://marketplace.walmartapis.com
  baseurl_source: declared
  description: The Ship with Walmart API from Walmart — 7 operation(s) for ship with walmart.
  name: Walmart Ship with Walmart API
  phrasing_intents:
  - id: createLabel
    intent: Create a shipping label
    question: How do I get a printed shipping label for a purchase order?
  - id: getShippingEstimate
    intent: Estimate shipping costs
    question: What will it cost to ship my package to a customer?
  - id: getLabel
    intent: Get shipping labels for a purchase order
    question: Where can I download the shipping labels I created for an order?
  - id: getCarriers
    intent: List carriers supported by Ship With Walmart
    question: Which carriers can I buy shipping from through Ship With Walmart?
  - id: getLabelByTrackingAndCarrier
    intent: Download a label by tracking number
    question: How do I download a shipping label when I know the tracking number and carrier?
  - id: discardLabel
    intent: Discard a shipping label
    question: How do I cancel a shipping label I no longer need?
  - id: getCIForCarrierAndTrackingNumber
    intent: Download a commercial invoice
    question: Where do I get the commercial invoice for an international shipment?
  - id: getCarrierPackageTypes
    intent: List package types for a carrier
    question: What package types does a specific carrier support?
  phrasing_ops: 8
  slug: walmart-ship-with-walmart-api
- baseURL: https://marketplace.walmartapis.com
  baseurl_source: declared
  description: The Utilities API from Walmart — 4 operation(s) for utilities.
  name: Walmart Utilities API
  phrasing_intents:
  - id: getTaxonomyResponse
    intent: List item categories by spec version
    question: Which categories and sub-categories are available for a given item spec version?
  - id: getDepartmentList
    intent: Get the department taxonomy
    question: What departments are available for product lookup in the utilities API?
  - id: getCategories
    intent: List categories in a department
    question: What categories are in a particular department?
  - id: getApiPlatformStatus
    intent: Get the API platform status
    question: Is the Walmart marketplace API platform up?
  phrasing_ops: 4
  slug: walmart-utilities-api
artifact_total: 79
asyncapis:
- description: AsyncAPI 2.6 description of the Walmart Marketplace Notifications surface — also known as Walmart's seller webhooks / push notifications. Walmart POSTs a JSON payload describing an event to a seller-d
  name: Walmart Marketplace Notifications (Webhooks)
  slug: walmart-marketplace-notifications-asyncapi
- description: ''
  name: Walmart Webhooks
  slug: walmart-webhooks
collections:
- collection_type: open
  name: Walmart Cost Management Assortment Recommendations API
  slug: open-walmart-assortment-recommendations-api
- collection_type: open
  name: Walmart Cost Management Assortment Recommendations Authorization API
  slug: open-walmart-authorization-api
- collection_type: open
  name: Walmart Cost Management Assortment Recommendations DSV Cost API
  slug: open-walmart-dsv-cost-api
- collection_type: open
  name: Walmart Cost Management Assortment Recommendations DSV Orders API
  slug: open-walmart-dsv-orders-api
- collection_type: open
  name: Walmart Cost Management Assortment Recommendations Feeds API
  slug: open-walmart-feeds-api
- collection_type: open
  name: Walmart Cost Management Assortment Recommendations Fulfillment API
  slug: open-walmart-fulfillment-api
- collection_type: open
  name: Walmart Cost Management Assortment Recommendations Insight API
  slug: open-walmart-insight-api
- collection_type: open
  name: Walmart Cost Management Assortment Recommendations Inventory API
  slug: open-walmart-inventory-api
- collection_type: open
  name: Walmart Cost Management Assortment Recommendations Items API
  slug: open-walmart-items-api
- collection_type: open
  name: Walmart Cost Management Assortment Recommendations Lag Time API
  slug: open-walmart-lag-time-api
- collection_type: open
  name: Walmart Cost Management Assortment Recommendations Listing Quality API
  slug: open-walmart-listing-quality-api
- collection_type: open
  name: Walmart Cost Management Assortment Recommendations Notifications API
  slug: open-walmart-notifications-api
- collection_type: open
  name: Walmart Cost Management Assortment Recommendations On-Request Report API
  slug: open-walmart-on-request-report-api
- collection_type: open
  name: Walmart Cost Management Assortment Recommendations On Request Reports API
  slug: open-walmart-on-request-reports-api
- collection_type: open
  name: Walmart Cost Management Assortment Recommendations Orders API
  slug: open-walmart-orders-api
- collection_type: open
  name: Walmart Cost Management Assortment Recommendations Pre-Generated Reports API
  slug: open-walmart-pre-generated-reports-api
- collection_type: open
  name: Walmart Cost Management Assortment Recommendations Prices API
  slug: open-walmart-prices-api
- collection_type: open
  name: Walmart Cost Management Assortment Recommendations Promotions API
  slug: open-walmart-promotions-api
- collection_type: open
  name: Walmart Cost Management Assortment Recommendations Reports API
  slug: open-walmart-reports-api
- collection_type: open
  name: Walmart Cost Management Assortment Recommendations Returns/Refunds API
  slug: open-walmart-returns-refunds-api
- collection_type: open
  name: Walmart Cost Management Assortment Recommendations Rules API
  slug: open-walmart-rules-api
- collection_type: open
  name: Walmart Cost Management Assortment Recommendations Settings API
  slug: open-walmart-settings-api
- collection_type: open
  name: Walmart Cost Management Assortment Recommendations Ship with Walmart API
  slug: open-walmart-ship-with-walmart-api
- collection_type: open
  name: Walmart Cost Management Assortment Recommendations Utilities API
  slug: open-walmart-utilities-api
common:
- group: commercial
  href: https://artifacts.apis.io/walmart/finops/walmart-finops.yml
  title: ''
  type: FinOps
  url: finops/walmart-finops.yml
- group: other
  href: https://artifacts.apis.io/walmart/overlays/walmart-dsv-cost-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/walmart-dsv-cost-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/walmart/overlays/walmart-dsv-orders-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/walmart-dsv-orders-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/walmart/overlays/walmart-on-request-report-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/walmart-on-request-report-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.walmart.com/
- group: other
  href: https://artifacts.apis.io/walmart/capabilities/walmart-capability-edges.yml
  title: Walmart Business Capability Map
  type: CapabilityMap
  url: capabilities/walmart-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/walmart/agentic-access/walmart-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/walmart-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/walmart/security/walmart-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/walmart-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/walmart/security/walmart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/walmart-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/walmart/authentication/walmart-authentication.yml
  title: ''
  type: Authentication
  url: authentication/walmart-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/walmartlabs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/walmart
- group: start
  title: ''
  type: Portal
  url: https://developer.walmart.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.walmart.com/us-marketplace/docs/introduction-to-marketplace-apis
- group: start
  title: ''
  type: Sandbox
  url: https://developer.walmart.com/us-marketplace/docs/walmart-api-sandbox
- group: other
  title: ''
  type: Whats New
  url: https://developer.walmart.com/us-marketplace/page/whats-new
- group: operate
  title: ''
  type: Support
  url: https://developer.walmart.com/us-marketplace/docs/troubleshooting-and-support
- group: operate
  title: ''
  type: FAQ
  url: https://developer.walmart.com/us-marketplace/docs/frequently-asked-questions-faqs
- group: operate
  title: ''
  type: StatusPage
  url: https://developer.walmart.com/api-status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.walmart.com/us-marketplace/page/terms-and-conditions
- group: other
  title: ''
  type: Summary
  url: ''
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.walmart.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.walmart.com/us-marketplace/reference/getallorders
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.walmart.com/us-marketplace/page/getting-started
- group: company
  title: ''
  type: Blog
  url: https://tech.walmart.com/content/walmart-global-tech/en_us/blog.html
- group: build
  title: ''
  type: Postman
  url: https://developer.walmart.com/us-marketplace/page/walmart-api-postman-collection
- group: commercial
  title: ''
  type: Pricing
  url: https://marketplace.walmart.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://marketplace.walmart.com/apply/
- group: start
  title: ''
  type: Login
  url: https://developer.walmart.com/account/generateKey
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corporate.walmart.com/privacy-security
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.walmart.com/us-marketplace/docs/walmart-marketplace-api-deprecation-guide
- group: operate
  href: https://artifacts.apis.io/walmart/changelog/walmart-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/walmart-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://corporate.walmart.com/article/responsible-disclosure-policy
- group: design
  href: https://artifacts.apis.io/walmart/lifecycle/walmart-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/walmart-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/walmart/rate-limits/walmart-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/walmart-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/walmart/plans/walmart-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/walmart-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/walmart/errors/walmart-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/walmart-problem-types.yml
- group: design
  href: https://artifacts.apis.io/walmart/conventions/walmart-conventions.yml
  title: ''
  type: Conventions
  url: conventions/walmart-conventions.yml
- group: design
  href: https://artifacts.apis.io/walmart/conformance/walmart-conformance.yml
  title: ''
  type: Conformance
  url: conformance/walmart-conformance.yml
- group: agent
  href: https://artifacts.apis.io/walmart/mcp/walmart-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/walmart-mcp.yml
- group: agent
  href: https://artifacts.apis.io/walmart/well-known/walmart-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/walmart-well-known.yml
- group: auth
  href: https://artifacts.apis.io/walmart/well-known/walmart-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/walmart-security.txt
- group: agent
  href: https://artifacts.apis.io/walmart/llms/walmart-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/walmart-llms.txt
- group: agent
  href: https://artifacts.apis.io/walmart/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/walmart/data-model/walmart-data-model.yml
  title: ''
  type: DataModel
  url: data-model/walmart-data-model.yml
- group: build
  href: https://artifacts.apis.io/walmart/packages/walmart-packages.yml
  title: ''
  type: Packages
  url: packages/walmart-packages.yml
- group: docs
  href: https://artifacts.apis.io/walmart/asyncapi/walmart-marketplace-notifications-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/walmart-marketplace-notifications-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/walmart/asyncapi/walmart-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/walmart-webhooks.yml
- group: other
  href: https://artifacts.apis.io/walmart/overlays/walmart-orders-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/walmart-orders-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/walmart/examples/walmart-marketplace-orders-listOrders-example.json
  title: ''
  type: Examples
  url: examples/walmart-marketplace-orders-listOrders-example.json
- group: commercial
  href: https://artifacts.apis.io/walmart/terms/walmart-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/walmart-terms-of-service.yml
- group: operate
  href: https://artifacts.apis.io/walmart/deprecation/walmart-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/walmart-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/walmart/eligibility/walmart-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/walmart-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/walmart/ai-preferences/walmart-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/walmart-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/walmart/data-license/walmart-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/walmart-data-license.yml
created: 2023/11/15
description: Walmart is a multinational retail corporation that operates a chain of hypermarkets, discount department stores, and grocery stores. The company is known for offering a wide range of products at competitive prices, attracting customers from all walks of life. Walmart also provides various convenience services, such as pharmacy, optical, and financial services, making it a one-stop shop for many consumers. The Walmart Marketplace APIs enable third-party sellers to list and sell products, manage orders, inventory, pricing, fulfillment, and reporting on Walmart.com.
examples:
- key_count: 2
  name: Walmart Marketplace Inventory Updateinventory Example
  slug: walmart-marketplace-inventory-updateInventory-example
- key_count: 2
  name: Walmart Marketplace Orders Listorders Example
  slug: walmart-marketplace-orders-listOrders-example
features:
- Remote MCP server live at https://developer.walmart.com/mcp (OAuth 2.1 + PKCE, scopes openapi_read/offline_access)
- 202 per-operation rate limits published, token-bucket, allotted per seller; headers x-current-token-count + X-Next-Replenishment-Time
- Formal four-state API deprecation guide (Active/Legacy/Deprecated/Sunset) with published sunset dates
- Dated changelog, 51 entries, roughly weekly, written at operation and property granularity
- No idempotency mechanism anywhere in the surface — writes are not replay-safe
- No maintained first-party SDK; both walmartlabs repos are archived (2019, 2020). Walmart directs developers to OpenAPI Generator
- GS1 GTIN-14 is a first-class item identifier declared in the contract, with a GTIN Exemption API for products without one
- 'No API metering: access follows an approved seller account; referral fees 6-15% by category, no setup or monthly fee'
finops:
- has_sources: true
  method: derived
  name: Walmart Finops
  primary_unit: sale
  service_category: ''
  slug: walmart-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/walmart.png
json_schemas:
- name: Walmart Marketplace Inventory
  property_count: 3
  slug: walmart-inventory
- name: Walmart Marketplace Order
  property_count: 6
  slug: walmart-order
json_structures:
- name: Walmart Order Structure
  property_count: 0
  slug: walmart-order-structure
jsonld:
- class_count: 6
  name: Walmart Context
  property_count: 17
  slug: walmart-context
layout: provider
mcp_servers:
- description: Walmart runs a first-party remote MCP server on its developer portal at https://developer.walmart.com/mcp. It answers JSON-RPC over HTTP and is guarded by OAuth 2.1 (authorization-code + PKCE S256, dy
  name: Walmart Developer Portal MCP Server
  slug: walmart-developer-portal-mcp-server
modified: '2026-08-27'
name: Walmart
nav: Providers
network: true
overview: 'Walmart publishes 27 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Assortment Recommendations API, Authorization API, Feeds API, and 19 more. Tagged areas include Walmart, Commerce, Retail, Fortune 100, and Marketplace.


  The Walmart catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Walmart''s developer surface includes authentication, developer portal, documentation, sandbox, support, FAQ, API reference, and 47 more developer resources.'
plans:
- name: Walmart Plans Pricing
  plan_count: 8
  slug: walmart-plans-pricing
- name: Walmart Price Estimates
  plan_count: 0
  slug: walmart-price-estimates
press:
- date: ''
  title: Walmart is restructuring its staff to focus on expansion of AI ...
  url: https://www.facebook.com/fox6news/posts/walmart-is-restructuring-its-staff-to-focus-on-expansion-of-ai-and-tech-initiati/1558661845847300/
- date: ''
  title: Walmart Unveils New AI-Powered Tools To Empower 1.5 ...
  url: https://corporate.walmart.com/news/2025/06/24/walmart-unveils-new-ai-powered-tools-to-empower-1-5-million-associates
- date: ''
  title: Walmart Reveals Plan for Scaling Artificial Intelligence ...
  url: https://corporate.walmart.com/news/2024/10/09/walmart-reveals-plan-for-scaling-artificial-intelligence-generative-ai-augmented-reality-and-immersive-commerce-experiences
- date: ''
  title: Walmart and Google Turn AI Discovery Into Effortless ...
  url: https://corporate.walmart.com/news/2026/01/11/walmart-and-google-turn-ai-discovery-into-effortless-shopping-experiences
- date: ''
  title: Walmart Partners with OpenAI to Create AI-First Shopping ...
  url: https://corporate.walmart.com/news/2025/10/14/walmart-partners-with-openai-to-create-ai-first-shopping-experiences
random_paper: 0
rate_limits:
- limit_count: 202
  name: Walmart Rate Limits
  slug: walmart-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Walmart — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: walmart-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Walmart API Rules
  rule_count: 10
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 6
  slug: walmart-rules
score:
  band: exemplar
  composite: 69.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 66.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 69.4
  coverage:
    artifact_dirs: 46
    catalog_earned: 82.5
    catalog_earned_first_party: 24.0
    catalog_gap: 32.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 31.8
    contract_quality: 63.3
    developer_ergonomics: 59.9
    discoverability: 73.3
    operational_transparency: 90.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 69.4
  provenance:
    agentic_access: derived
    conformance: first-party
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
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/walmart/walmart-2026-06-20T201220.png
security:
- kind: authentication
  name: Walmart Authentication
  slug: walmart-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Walmart Domain Security
  slug: walmart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Walmart Vulnerability Disclosure
  slug: walmart-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 6
skills:
- name: walmart-inventory-sync
  slug: walmart-inventory-sync
  url: https://artifacts.apis.io/walmart/skills/walmart-inventory-sync.md
- name: walmart-item-onboarding
  slug: walmart-item-onboarding
  url: https://artifacts.apis.io/walmart/skills/walmart-item-onboarding.md
- name: walmart-order-cancel-refund
  slug: walmart-order-cancel-refund
  url: https://artifacts.apis.io/walmart/skills/walmart-order-cancel-refund.md
- name: walmart-order-fulfillment
  slug: walmart-order-fulfillment
  url: https://artifacts.apis.io/walmart/skills/walmart-order-fulfillment.md
- name: walmart-returns-refunds
  slug: walmart-returns-refunds
  url: https://artifacts.apis.io/walmart/skills/walmart-returns-refunds.md
- name: walmart-webhook-subscriptions
  slug: walmart-webhook-subscriptions
  url: https://artifacts.apis.io/walmart/skills/walmart-webhook-subscriptions.md
slug: walmart
tags:
- Walmart
- Commerce
- Retail
- Fortune 100
- Marketplace
- E-Commerce
- Order
- Inventory
- Fulfillment
- Supply Chain
- Seller APIs
- Webhook
- MCP
- Agentic Commerce
website: https://www.walmart.com/
---
