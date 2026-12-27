---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 82
  human_in_the_loop: 2
  name: eBay Agentic Access
  operation_count: 199
  slug: ebay-agentic-access
  summary_line: 199 operations · 82 acting · 2 human-in-the-loop
api_count: 25
apis:
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Advertising_eligibility API from eBay — 1 operation(s) for advertising_eligibility.
  name: eBay Advertising_eligibility API
  phrasing_intents:
  - id: getAdvertisingEligibility
    intent: Check eligibility for eBay advertising programs
    question: Am I eligible to run ads on eBay?
  phrasing_ops: 1
  slug: ebay-advertising-eligibility-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Bidding API from eBay — 2 operation(s) for bidding.
  name: eBay Bidding API
  phrasing_intents:
  - id: getBidding
    intent: Get my bidding on an auction
    question: What is my current bid on an auction item?
  - id: placeProxyBid
    intent: Place a proxy bid on an auction
    question: How do I place a proxy bid on an auction item?
  phrasing_ops: 2
  slug: ebay-bidding-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Category_tree API from eBay — 8 operation(s) for category_tree.
  name: eBay Category_tree API
  phrasing_intents:
  - id: fetchItemAspects
    intent: Get aspects for all leaf categories
    question: What aspects are required for every leaf category in a marketplace?
  - id: getDefaultCategoryTreeId
    intent: Get a marketplace's default category tree
    question: Which category tree is the default for a marketplace?
  - id: getCategoryTree
    intent: Get a full category tree
    question: What does the complete category tree for a marketplace look like?
  - id: getCategorySubtree
    intent: Get a category subtree
    question: What categories sit under a given category in a tree?
  - id: getCategorySuggestions
    intent: Suggest categories for a search
    question: Which categories best match a search term?
  - id: getItemAspectsForCategory
    intent: Get aspects for a leaf category
    question: What aspects are required or recommended for a leaf category?
  - id: getCompatibilityProperties
    intent: Get vehicle compatibility aspects
    question: Which vehicle aspects make a part compatible?
  - id: getCompatibilityPropertyValues
    intent: Get values for a compatibility property
    question: What values are valid for a compatibility property in a category?
  phrasing_ops: 8
  slug: ebay-category-tree-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Charity_org API from eBay — 2 operation(s) for charity_org.
  name: eBay Charity_org API
  phrasing_intents:
  - id: getCharityOrg
    intent: Get a charity organization
    question: How do I look up a charity's details by its ID?
  - id: getCharityOrgs
    intent: Search supported charities
    question: Which charities are supported on eBay?
  phrasing_ops: 2
  slug: ebay-charity-org-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Config API from eBay — 1 operation(s) for config.
  name: eBay Config API
  phrasing_intents:
  - id: getConfig
    intent: Get the Notification API config
    question: What alert email is set on my Notification API config?
  - id: updateConfig
    intent: Set the alert email on the Notification API config
    question: How do I get notification alerts sent to a different email?
  phrasing_ops: 2
  slug: ebay-config-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Country API from eBay — 1 operation(s) for country.
  name: eBay Country API
  phrasing_intents:
  - id: getSalesTaxJurisdictions
    intent: List sales tax jurisdictions for a country
    question: Which sales tax jurisdictions exist in the US?
  phrasing_ops: 1
  slug: ebay-country-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Custom_policy API from eBay — 2 operation(s) for custom_policy.
  name: eBay Custom_policy API
  phrasing_intents:
  - id: getCustomPolicies
    intent: List custom policies
    question: Which custom policies has my seller account defined?
  - id: createCustomPolicy
    intent: Create a custom policy
    question: How do I add a product compliance policy for my items?
  - id: getCustomPolicy
    intent: Get a custom policy
    question: What are the terms of one custom policy?
  - id: updateCustomPolicy
    intent: Update a custom policy
    question: How do I change the label on an existing custom policy?
  phrasing_ops: 4
  slug: ebay-custom-policy-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Customer_service_metric API from eBay — 1 operation(s) for customer_service_metric.
  name: eBay Customer_service_metric API
  phrasing_intents:
  - id: getCustomerServiceMetric
    intent: Get a customer service metric
    question: What is my seller rating for customer service?
  phrasing_ops: 1
  slug: ebay-customer-service-metric-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Customer_service_metric_task API from eBay — 2 operation(s) for customer_service_metric_task.
  name: eBay Customer_service_metric_task API
  phrasing_intents:
  - id: getCustomerServiceMetricTasks
    intent: List customer service metric tasks
    question: Which customer service metric tasks have been created recently?
  - id: createCustomerServiceMetricTask
    intent: Request a customer service metric report
    question: How do I download customer service metrics for a marketplace?
  - id: getCustomerServiceMetricTask
    intent: Get a customer service metric task
    question: What is the status of a customer service metric task?
  phrasing_ops: 3
  slug: ebay-customer-service-metric-task-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Deal_item API from eBay — 1 operation(s) for deal_item.
  name: eBay Deal_item API
  phrasing_intents:
  - id: getDealItems
    intent: Search deal items
    question: Which items are on sale in a particular category?
  phrasing_ops: 1
  slug: ebay-deal-item-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Destination API from eBay — 2 operation(s) for destination.
  name: eBay Destination API
  phrasing_intents:
  - id: getDestinations
    intent: List notification destinations
    question: Which endpoints are receiving my eBay push notifications?
  - id: createDestination
    intent: Create a notification destination
    question: How do I create an endpoint that receives push notifications?
  - id: getDestination
    intent: Get a notification destination
    question: What endpoint and status does a particular destination have?
  - id: updateDestination
    intent: Update a notification destination
    question: How do I change the endpoint of an existing destination?
  - id: deleteDestination
    intent: Delete a notification destination
    question: Can I delete a destination that is still in use?
  phrasing_ops: 5
  slug: ebay-destination-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Event API from eBay — 2 operation(s) for event.
  name: eBay Event API
  phrasing_intents:
  - id: getEvent
    intent: Get details of one eBay event
    question: What coupons and dates apply to a specific eBay event?
  - id: getEvents
    intent: List eBay events
    question: Which eBay events are running on my marketplace?
  phrasing_ops: 2
  slug: ebay-event-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Event_item API from eBay — 1 operation(s) for event_item.
  name: eBay Event_item API
  phrasing_intents:
  - id: getEventItems
    intent: List items in deal events
    question: Which items are on sale in a particular eBay deal event?
  phrasing_ops: 1
  slug: ebay-event-item-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Fulfillment_policy API from eBay — 4 operation(s) for fulfillment_policy.
  name: eBay Fulfillment_policy API
  phrasing_intents:
  - id: createFulfillmentPolicy
    intent: Create a fulfillment policy
    question: How do I set up handling time and shipping options for a new fulfillment policy?
  - id: getFulfillmentPolicy
    intent: Get a fulfillment policy
    question: What handling time and shipping options does a specific fulfillment policy use?
  - id: updateFulfillmentPolicy
    intent: Update a fulfillment policy
    question: How do I change the handling time on an existing fulfillment policy?
  - id: deleteFulfillmentPolicy
    intent: Delete a fulfillment policy
    question: How do I delete a fulfillment policy I no longer offer?
  - id: getFulfillmentPolicies
    intent: List fulfillment policies
    question: Which fulfillment policies are configured for a given marketplace?
  - id: getFulfillmentPolicyByName
    intent: Get a fulfillment policy by name
    question: How do I find a fulfillment policy when I only know its name?
  phrasing_ops: 6
  slug: ebay-fulfillment-policy-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Guest_checkout_session API from eBay — 7 operation(s) for guest_checkout_session.
  name: eBay Guest_checkout_session API
  phrasing_intents:
  - id: applyGuestCoupon
    intent: Apply a coupon to a guest checkout session
    question: How do I apply a coupon code to a guest checkout session?
  - id: getGuestCheckoutSession
    intent: Get a guest checkout session
    question: What does a guest checkout session contain?
  - id: initiateGuestCheckoutSession
    intent: Start a guest checkout session
    question: How do I start a guest checkout session for a guest shopper?
  - id: removeGuestCoupon
    intent: Remove a coupon from a guest checkout session
    question: How do I remove a coupon from a guest checkout session?
  - id: updateGuestQuantity
    intent: Change the quantity of a line item in a guest session
    question: How do I change the quantity of an item in a guest checkout session?
  - id: updateGuestShippingAddress
    intent: Update the shipping address for a guest checkout
    question: Can I change the shipping address before a guest checks out?
  - id: updateGuestShippingOption
    intent: Change the shipping method for a line item
    question: How do I choose a different shipping method for one item in a guest session?
  phrasing_ops: 7
  slug: ebay-guest-checkout-session-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Guest_purchase_order API from eBay — 1 operation(s) for guest_purchase_order.
  name: eBay Guest_purchase_order API
  phrasing_intents:
  - id: getGuestPurchaseOrder
    intent: Get a guest purchase order
    question: What is the status of a guest buyer's purchase order?
  phrasing_ops: 1
  slug: ebay-guest-purchase-order-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Inventory_item API from eBay — 5 operation(s) for inventory_item.
  name: eBay Inventory_item API
  phrasing_intents:
  - id: bulkCreateOrReplaceInventoryItem
    intent: Create or replace many inventory items at once
    question: How do I bulk create inventory items for my whole catalog?
  - id: bulkGetInventoryItem
    intent: Get several inventory items by SKU
    question: Can I fetch multiple inventory item records by SKU in one call?
  - id: bulkUpdatePriceQuantity
    intent: Update price and quantity for many offers
    question: How do I change the price and ship-to-home quantity of several offers at once?
  - id: getInventoryItem
    intent: Get one inventory item by SKU
    question: What does the inventory item record look like for a given SKU?
  - id: createOrReplaceInventoryItem
    intent: Create or replace an inventory item
    question: How do I create an inventory item for a product I sell?
  - id: deleteInventoryItem
    intent: Delete an inventory item and its offers
    question: What happens to offers and listings when I delete an inventory item?
  - id: getInventoryItems
    intent: List all inventory items
    question: Which products do I have in my inventory?
  phrasing_ops: 7
  slug: ebay-inventory-item-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Inventory_item_group API from eBay — 1 operation(s) for inventory_item_group.
  name: eBay Inventory_item_group API
  phrasing_intents:
  - id: getInventoryItemGroup
    intent: Get an inventory item group
    question: How do I look up an inventory item group by its key?
  - id: createOrReplaceInventoryItemGroup
    intent: Create or replace an inventory item group
    question: How do I create an inventory item group for a product with variations?
  - id: deleteInventoryItemGroup
    intent: Delete an inventory item group
    question: How do I delete an inventory item group?
  phrasing_ops: 3
  slug: ebay-inventory-item-group-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Inventory_task API from eBay — 2 operation(s) for inventory_task.
  name: eBay Inventory_task API
  phrasing_intents:
  - id: getInventoryTasks
    intent: List inventory feed tasks
    question: Which active inventory report tasks have I created recently?
  - id: createInventoryTask
    intent: Create an inventory feed task
    question: How do I request an active inventory report for my listings?
  - id: getInventoryTask
    intent: Get an inventory feed task
    question: Has my inventory report task finished?
  phrasing_ops: 3
  slug: ebay-inventory-task-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Item API from eBay — 5 operation(s) for item.
  name: eBay Item API
  phrasing_intents:
  - id: getItem
    intent: Get a single item's details
    question: How do I get the full details of one eBay item by its RESTful ID?
  - id: getItemByLegacyId
    intent: Get an item from a legacy ID
    question: How do I look up a legacy Shopping API item ID and get its RESTful item ID?
  - id: getItems
    intent: Get details for several items
    question: How do I fetch the price and availability of a list of items at once?
  - id: getItemsByItemGroup
    intent: Get all items in an item group
    question: How do I see every size and color variation of a multi-variation item?
  - id: checkCompatibility
    intent: Check if a car part fits a vehicle
    question: How do I check whether a car part is compatible with a specific vehicle?
  phrasing_ops: 5
  slug: ebay-item-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Item_sales API from eBay — 1 operation(s) for item_sales.
  name: eBay Item_sales API
  phrasing_intents:
  - id: search
    intent: Search sold items by keyword or GTIN
    question: How do I find sold items matching a keyword on eBay?
  phrasing_ops: 1
  slug: ebay-item-sales-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Item_summary API from eBay — 2 operation(s) for item_summary.
  name: eBay Item_summary API
  phrasing_intents:
  - id: search
    intent: Search item summaries by keyword or GTIN
    question: How do I find eBay items by keyword or GTIN?
  - id: searchByImage
    intent: Search item summaries by image (experimental)
    question: Can I search for items by uploading a picture?
  phrasing_ops: 2
  slug: ebay-item-summary-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Kyc API from eBay — 1 operation(s) for kyc.
  name: eBay Kyc API
  phrasing_intents:
  - id: getKYC
    intent: Check pending KYC requirements
    question: What KYC requirements are still pending for my account?
  phrasing_ops: 1
  slug: ebay-kyc-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Language API from eBay — 1 operation(s) for language.
  name: eBay Language API
  phrasing_intents:
  - id: translate
    intent: Translate a listing title or description
    question: How do I translate an item title from English into French?
  phrasing_ops: 1
  slug: ebay-language-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Listing API from eBay — 1 operation(s) for listing.
  name: eBay Listing API
  phrasing_intents:
  - id: bulkMigrateListing
    intent: Convert active eBay listings to Inventory objects
    question: How do I turn my existing eBay listings into Inventory API objects?
  phrasing_ops: 1
  slug: ebay-listing-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Listing_recommendation API from eBay — 1 operation(s) for listing_recommendation.
  name: eBay Listing_recommendation API
  phrasing_intents:
  - id: findListingRecommendations
    intent: Get Promoted Listings ad recommendations
    question: How do I get ad campaign recommendations for my listings?
  phrasing_ops: 1
  slug: ebay-listing-recommendation-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Listing_violation API from eBay — 1 operation(s) for listing_violation.
  name: eBay Listing_violation API
  phrasing_intents:
  - id: getListingViolations
    intent: List listing violations
    question: Which of my listings violate eBay policy?
  phrasing_ops: 1
  slug: ebay-listing-violation-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Listing_violation_summary API from eBay — 1 operation(s) for listing_violation_summary.
  name: eBay Listing_violation_summary API
  phrasing_intents:
  - id: getListingViolationsSummary
    intent: Get a summary of listing violations
    question: How many of my listings are violating eBay policy?
  phrasing_ops: 1
  slug: ebay-listing-violation-summary-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Location API from eBay — 5 operation(s) for location.
  name: eBay Location API
  phrasing_intents:
  - id: getInventoryLocation
    intent: Get an inventory location
    question: What address and phone are on file for one of my inventory locations?
  - id: createInventoryLocation
    intent: Create an inventory location
    question: How do I set up a new store location for my inventory?
  - id: deleteInventoryLocation
    intent: Delete an inventory location
    question: Can I permanently remove an inventory location?
  - id: disableInventoryLocation
    intent: Disable an inventory location
    question: Can I stop loading inventory to a location without deleting it?
  - id: enableInventoryLocation
    intent: Enable a disabled inventory location
    question: Can I turn a disabled inventory location back on?
  - id: getInventoryLocations
    intent: List inventory locations
    question: Which inventory locations do I have set up?
  - id: updateInventoryLocation
    intent: Update an inventory location
    question: Can I change the pickup instructions on an existing inventory location?
  phrasing_ops: 7
  slug: ebay-location-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Marketplace API from eBay — 7 operation(s) for marketplace.
  name: eBay Marketplace API
  phrasing_intents:
  - id: getAutomotivePartsCompatibilityPolicies
    intent: Get automotive parts compatibility policies
    question: Which categories in a marketplace require an automotive parts compatibility policy?
  - id: getExtendedProducerResponsibilityPolicies
    intent: Get extended producer responsibility policies
    question: What does extended producer responsibility mean for my categories?
  - id: getHazardousMaterialsLabels
    intent: Get hazardous materials labels
    question: What signal words and pictograms apply to hazardous materials listings?
  - id: getItemConditionPolicies
    intent: Get item condition policies
    question: Which item conditions does a category support?
  - id: getListingStructurePolicies
    intent: Get listing structure policies
    question: Can I list items with variations in a category?
  - id: getNegotiatedPricePolicies
    intent: Get negotiated price policies
    question: Which categories allow best offer?
  - id: getReturnPolicies
    intent: Get return policies
    question: Do I have to include a return policy for a category?
  phrasing_ops: 7
  slug: ebay-marketplace-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Merchandised_product API from eBay — 1 operation(s) for merchandised_product.
  name: eBay Merchandised_product API
  phrasing_intents:
  - id: getMerchandisedProducts
    intent: Get products by a merchandising metric
    question: Which products are best selling in a category?
  phrasing_ops: 1
  slug: ebay-merchandised-product-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Offer API from eBay — 9 operation(s) for offer.
  name: eBay Offer API
  phrasing_intents:
  - id: bulkCreateOffer
    intent: Create up to 25 offers in one call
    question: Can I create many offers for my inventory items in a single request?
  - id: bulkPublishOffer
    intent: Publish up to 25 unpublished offers
    question: Can I publish several unpublished offers as live listings in one call?
  - id: getOffers
    intent: List offers for an inventory item
    question: Which offers exist for a particular inventory item?
  - id: createOffer
    intent: Create an offer for an inventory item
    question: How do I create a new offer for an item in my inventory?
  - id: getOffer
    intent: Get a single offer
    question: What are the details of one specific offer?
  - id: updateOffer
    intent: Update an existing offer
    question: How do I change an existing offer's price or quantity?
  - id: deleteOffer
    intent: Delete an unpublished offer
    question: How do I permanently delete an offer I never published?
  - id: getListingFees
    intent: Estimate listing fees for unpublished offers
    question: How much will it cost to list my unpublished offers?
  phrasing_ops: 12
  slug: ebay-offer-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Onboarding API from eBay — 1 operation(s) for onboarding.
  name: eBay Onboarding API
  phrasing_intents:
  - id: getPaymentsProgramOnboarding
    intent: Check a seller's payments program onboarding status
    question: Has my seller account been onboarded to the new eBay checkout flow?
  phrasing_ops: 1
  slug: ebay-onboarding-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Order API from eBay — 3 operation(s) for order.
  name: eBay Order API
  phrasing_intents:
  - id: getOrder
    intent: Get one order
    question: How do I look up a single order by its ID?
  - id: getOrders
    intent: Search orders
    question: Which orders were created or modified recently?
  - id: issueRefund
    intent: Refund an order
    question: How do I refund a buyer for an order?
  phrasing_ops: 3
  slug: ebay-order-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Order_task API from eBay — 2 operation(s) for order_task.
  name: eBay Order_task API
  phrasing_intents:
  - id: getOrderTasks
    intent: List order download tasks
    question: Which order download tasks have been created in the last week?
  - id: createOrderTask
    intent: Request an order download report
    question: How do I request a report of my orders?
  - id: getOrderTask
    intent: Check an order download task
    question: Has my order download task finished?
  phrasing_ops: 3
  slug: ebay-order-task-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Payment_dispute API from eBay — 9 operation(s) for payment_dispute.
  name: eBay Payment_dispute API
  phrasing_intents:
  - id: getPaymentDispute
    intent: Get a payment dispute
    question: What is the status of a payment dispute I opened?
  - id: fetchEvidenceContent
    intent: Download a payment dispute evidence file
    question: How do I download an evidence file a buyer uploaded in a payment dispute?
  - id: getActivities
    intent: List a payment dispute's activity log
    question: What actions have been taken on a payment dispute over time?
  - id: getPaymentDisputeSummaries
    intent: Search payment disputes
    question: Which payment disputes have been filed against my account?
  - id: contestPaymentDispute
    intent: Contest a payment dispute
    question: How do I fight a payment dispute by the buyer?
  - id: acceptPaymentDispute
    intent: Accept a payment dispute
    question: How do I accept a payment dispute and return the item?
  - id: uploadEvidenceFile
    intent: Upload an evidence file for a dispute
    question: How do I upload a scanned receipt as evidence in a payment dispute?
  - id: addEvidence
    intent: Add evidence files to a dispute
    question: How do I attach a tracking number or receipt to a payment dispute?
  phrasing_ops: 9
  slug: ebay-payment-dispute-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Payment_policy API from eBay — 3 operation(s) for payment_policy.
  name: eBay Payment_policy API
  phrasing_intents:
  - id: getPaymentPolicies
    intent: List payment policies for a marketplace
    question: What payment terms are set for my marketplace?
  - id: createPaymentPolicy
    intent: Create a payment policy
    question: How do I require buyers to pay immediately for fixed-price items?
  - id: getPaymentPolicy
    intent: Get a payment policy
    question: What are the full details of one payment policy?
  - id: updatePaymentPolicy
    intent: Update a payment policy
    question: How do I change the full payment due period on an existing policy?
  - id: deletePaymentPolicy
    intent: Delete a payment policy
    question: How do I remove a payment policy I no longer accept?
  - id: getPaymentPolicyByName
    intent: Look up a payment policy by name
    question: What are the terms of a payment policy called a certain name?
  phrasing_ops: 6
  slug: ebay-payment-policy-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Payments_program API from eBay — 1 operation(s) for payments_program.
  name: eBay Payments_program API
  phrasing_intents:
  - id: getPaymentsProgram
    intent: Check my payments program opt-in
    question: Is my seller account opted in to the new checkout flow?
  phrasing_ops: 1
  slug: ebay-payments-program-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Payout API from eBay — 3 operation(s) for payout.
  name: eBay Payout API
  phrasing_intents:
  - id: getPayout
    intent: Get one seller payout
    question: How do I see the details of a single payout?
  - id: getPayouts
    intent: List seller payouts
    question: Which payouts have been processed recently?
  - id: getPayoutSummary
    intent: Summarize seller payouts
    question: What is the total of all my payouts?
  phrasing_ops: 3
  slug: ebay-payout-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Privilege API from eBay — 1 operation(s) for privilege.
  name: eBay Privilege API
  phrasing_intents:
  - id: getPrivileges
    intent: Get my selling privileges and limits
    question: What selling limits does eBay give me on my account?
  phrasing_ops: 1
  slug: ebay-privilege-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Product API from eBay — 1 operation(s) for product.
  name: eBay Product API
  phrasing_intents:
  - id: getProduct
    intent: Get a catalog product by ePID
    question: How do I get the full details of a product in the eBay catalog by its ePID?
  phrasing_ops: 1
  slug: ebay-product-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Product_compatibility API from eBay — 1 operation(s) for product_compatibility.
  name: eBay Product_compatibility API
  phrasing_intents:
  - id: getProductCompatibility
    intent: List compatible vehicles for an inventory item
    question: Which vehicles is a motor part compatible with?
  - id: createOrReplaceProductCompatibility
    intent: Set compatible vehicles for an inventory item
    question: How do I set the vehicles a motor part fits?
  - id: deleteProductCompatibility
    intent: Remove compatible vehicles from an inventory item
    question: How do I clear the vehicle compatibility list for an item?
  phrasing_ops: 3
  slug: ebay-product-compatibility-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Product_summary API from eBay — 1 operation(s) for product_summary.
  name: eBay Product_summary API
  phrasing_intents:
  - id: search
    intent: Search the eBay catalog for a product
    question: How do I find the eBay catalog product that matches the item I want to sell?
  phrasing_ops: 1
  slug: ebay-product-summary-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Program API from eBay — 3 operation(s) for program.
  name: eBay Program API
  phrasing_intents:
  - id: getOptedInPrograms
    intent: List seller programs I'm in
    question: Which eBay seller programs am I currently opted in to?
  - id: optInToProgram
    intent: Opt in to a seller program
    question: How do I opt in to a new eBay seller program?
  - id: optOutOfProgram
    intent: Opt out of a seller program
    question: How do I opt out of a seller program I joined?
  phrasing_ops: 3
  slug: ebay-program-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Public_key API from eBay — 1 operation(s) for public_key.
  name: eBay Public_key API
  phrasing_intents:
  - id: getPublicKey
    intent: Get a public key for validating notifications
    question: How do I validate the signature on an eBay notification?
  phrasing_ops: 1
  slug: ebay-public-key-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Rate_table API from eBay — 1 operation(s) for rate_table.
  name: eBay Rate_table API
  phrasing_intents:
  - id: getRateTables
    intent: List shipping rate tables
    question: What shipping rate tables does my seller account have?
  phrasing_ops: 1
  slug: ebay-rate-table-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Register API from eBay — 1 operation(s) for register.
  name: eBay Register API
  phrasing_intents:
  - id: registerClient
    intent: Register a third-party financial application
    question: How do I register a new TPP financial application with eBay?
  phrasing_ops: 1
  slug: ebay-register-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Return_policy API from eBay — 3 operation(s) for return_policy.
  name: eBay Return_policy API
  phrasing_intents:
  - id: getReturnPolicies
    intent: List return policies for a marketplace
    question: What return policies are configured for a given marketplace?
  - id: createReturnPolicy
    intent: Create a return policy
    question: How do I set up a return policy that accepts returns?
  - id: getReturnPolicy
    intent: Get a return policy
    question: What are the terms of a specific return policy?
  - id: updateReturnPolicy
    intent: Update a return policy
    question: How do I change the return period on an existing policy?
  - id: deleteReturnPolicy
    intent: Delete a return policy
    question: How do I delete a return policy I no longer use?
  - id: getReturnPolicyByName
    intent: Find a return policy by name
    question: Can I find a return policy by its name?
  phrasing_ops: 6
  slug: ebay-return-policy-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Sales_tax API from eBay — 2 operation(s) for sales_tax.
  name: eBay Sales_tax API
  phrasing_intents:
  - id: getSalesTax
    intent: Get a sales tax rate for a jurisdiction
    question: What is the sales tax rate for a specific US state or Canadian province?
  - id: createOrReplaceSalesTax
    intent: Set a sales tax rate for a jurisdiction
    question: How do I set a sales tax rate for a US state or Canadian province?
  - id: deleteSalesTax
    intent: Delete a sales tax rate for a jurisdiction
    question: Can I remove a sales tax rate I set for a jurisdiction?
  - id: getSalesTaxes
    intent: List all sales tax rates for a country
    question: Which jurisdictions in the US or Canada have a sales tax rate defined?
  phrasing_ops: 4
  slug: ebay-sales-tax-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Schedule API from eBay — 5 operation(s) for schedule.
  name: eBay Schedule API
  phrasing_intents:
  - id: getSchedules
    intent: List report schedules for a feed type
    question: Which report schedules exist for a given feed type?
  - id: createSchedule
    intent: Create a report schedule from a template
    question: How do I subscribe a schedule template to a recurring report?
  - id: getSchedule
    intent: Get a report schedule's details
    question: What are the details and status of one schedule?
  - id: updateSchedule
    intent: Update a report schedule
    question: Can I change when an existing schedule runs?
  - id: deleteSchedule
    intent: Delete a report schedule
    question: How do I stop a recurring report schedule?
  - id: getLatestResultFile
    intent: Download the latest report file from a schedule
    question: Where do I download the most recent Order Report a schedule generated?
  - id: getScheduleTemplate
    intent: Get a schedule template's details
    question: What fields does a schedule template require?
  - id: getScheduleTemplates
    intent: List schedule templates for a feed type
    question: Which schedule templates exist for a feed type?
  phrasing_ops: 8
  slug: ebay-schedule-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Seller_funds_summary API from eBay — 1 operation(s) for seller_funds_summary.
  name: eBay Seller_funds_summary API
  phrasing_intents:
  - id: getSellerFundsSummary
    intent: Get a seller's pending funds
    question: How much money is sitting in my pending funds right now?
  phrasing_ops: 1
  slug: ebay-seller-funds-summary-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Seller_standards_profile API from eBay — 2 operation(s) for seller_standards_profile.
  name: eBay Seller_standards_profile API
  phrasing_intents:
  - id: findSellerStandardsProfiles
    intent: List all seller standards profiles
    question: Which standards profiles does my seller account have across all marketplaces?
  - id: getSellerStandardsProfile
    intent: Get one seller standards profile
    question: What compliance value does my account hold in a specific standards program and cycle?
  phrasing_ops: 2
  slug: ebay-seller-standards-profile-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Shipment API from eBay — 4 operation(s) for shipment.
  name: eBay Shipment API
  phrasing_intents:
  - id: cancelShipment
    intent: Cancel a shipment and refund its cost
    question: How do I cancel a shipment and get the shipping cost refunded?
  - id: createFromShippingQuote
    intent: Create a shipment from a shipping quote
    question: How do I turn a shipping quote into a shipment?
  - id: downloadLabelFile
    intent: Download a shipment's shipping label
    question: Where do I get the shipping label for a shipment?
  - id: getShipment
    intent: Get a shipment's details
    question: What are the details of a particular shipment?
  phrasing_ops: 4
  slug: ebay-shipment-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Shipping_fulfillment API from eBay — 2 operation(s) for shipping_fulfillment.
  name: eBay Shipping_fulfillment API
  phrasing_intents:
  - id: getShippingFulfillments
    intent: List fulfillments for an order
    question: Which packages have been shipped for an order?
  - id: createShippingFulfillment
    intent: Ship a package for an order
    question: How do I record a package shipped for an order?
  - id: getShippingFulfillment
    intent: Get one fulfillment
    question: What carrier and tracking number are on a specific fulfillment?
  phrasing_ops: 3
  slug: ebay-shipping-fulfillment-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Shipping_quote API from eBay — 2 operation(s) for shipping_quote.
  name: eBay Shipping_quote API
  phrasing_intents:
  - id: createShippingQuote
    intent: Get a shipping quote for a package
    question: How much will it cost to ship a package from my warehouse to a buyer?
  - id: getShippingQuote
    intent: Get a shipping quote's rates
    question: What rates are available for a shipping quote I already created?
  phrasing_ops: 2
  slug: ebay-shipping-quote-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Signing_key API from eBay — 2 operation(s) for signing_key.
  name: eBay Signing_key API
  phrasing_intents:
  - id: getSigningKeys
    intent: List my application's signing keys
    question: Which public signing keys are set up for my application?
  - id: createSigningKey
    intent: Create a new signing key pair
    question: How do I generate a new signing key pair for my app?
  - id: getSigningKey
    intent: Get one signing key
    question: What public key and metadata does a specific signing key have?
  phrasing_ops: 3
  slug: ebay-signing-key-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Task API from eBay — 5 operation(s) for task.
  name: eBay Task API
  phrasing_intents:
  - id: getTasks
    intent: List feed upload and download tasks
    question: Which feed tasks have I created recently?
  - id: createTask
    intent: Create a feed upload or download task
    question: How do I start uploading a file for a feed type?
  - id: getInputFile
    intent: Download a file uploaded for a feed task
    question: How do I download the file I uploaded for a feed task?
  - id: getResultFile
    intent: Download a feed task's generated file
    question: Where do I download the generated report file for a feed task?
  - id: getTask
    intent: Get a feed task's status
    question: Has my feed task finished processing yet?
  - id: uploadFile
    intent: Upload a file to a feed task
    question: How do I upload my order file to a feed task?
  phrasing_ops: 6
  slug: ebay-task-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Topic API from eBay — 2 operation(s) for topic.
  name: eBay Topic API
  phrasing_intents:
  - id: getTopic
    intent: Get details of one notification topic
    question: What schema versions and formats does a specific notification topic support?
  - id: getTopics
    intent: List supported notification topics
    question: Which notification topics can my app subscribe to?
  phrasing_ops: 2
  slug: ebay-topic-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Traffic_report API from eBay — 1 operation(s) for traffic_report.
  name: eBay Traffic_report API
  phrasing_intents:
  - id: getTrafficReport
    intent: Get traffic report for a seller's listings
    question: How often have my listings been viewed and purchased?
  phrasing_ops: 1
  slug: ebay-traffic-report-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Transaction API from eBay — 2 operation(s) for transaction.
  name: eBay Transaction API
  phrasing_intents:
  - id: getTransactions
    intent: List monetary transactions
    question: What payments has my eBay account received?
  - id: getTransactionSummary
    intent: Summarize monetary transactions
    question: What is my total payout and how many payments are on hold?
  phrasing_ops: 2
  slug: ebay-transaction-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Transfer API from eBay — 1 operation(s) for transfer.
  name: eBay Transfer API
  phrasing_intents:
  - id: getTransfer
    intent: Get a transfer transaction
    question: How do I look up a seller's transfer transaction?
  phrasing_ops: 1
  slug: ebay-transfer-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The User API from eBay — 1 operation(s) for user.
  name: eBay User API
  phrasing_intents:
  - id: getUser
    intent: Get the authenticated user's profile
    question: How do I get the signed-in user's eBay account profile?
  phrasing_ops: 1
  slug: ebay-user-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Video API from eBay — 3 operation(s) for video.
  name: eBay Video API
  phrasing_intents:
  - id: createVideo
    intent: Create a video
    question: How do I create a video to add to an eBay listing?
  - id: getVideo
    intent: Get a video's metadata and content
    question: How do I retrieve a video's metadata and thumbnail?
  - id: uploadVideo
    intent: Upload a video file
    question: How do I upload the actual video file to a video I created?
  phrasing_ops: 3
  slug: ebay-video-api
- baseURL: https://api.ebay.com
  baseurl_source: declared
  description: The Subscription API from eBay — 7 operation(s) for subscription.
  name: eBay Subscription API
  phrasing_intents:
  - id: getSubscription
    intent: List my notification subscriptions
    question: Which notification subscriptions does my app have?
  - id: createSubscription
    intent: Subscribe to a notification topic
    question: How do I subscribe my app to a notification topic?
  - id: createSubscriptionFilter
    intent: Filter notifications for a subscription
    question: Can I only receive notifications that match certain criteria?
  - id: getSubscription
    intent: Get one notification subscription
    question: How do I look up a single subscription by its ID?
  - id: updateSubscription
    intent: Update a notification subscription
    question: Can I change the destination of an existing subscription?
  - id: deleteSubscription
    intent: Delete a notification subscription
    question: How do I stop receiving notifications by deleting a subscription?
  - id: getSubscriptionFilter
    intent: Get a subscription's filter
    question: What filter is applied to a subscription?
  - id: deleteSubscriptionFilter
    intent: Remove a subscription's filter
    question: How do I clear the filter on a subscription?
  phrasing_ops: 11
  slug: ebay-subscription-api
artifact_total: 750
collections:
- collection_type: open
  name: eBay Account Advertising_eligibility API
  slug: open-ebay-advertising-eligibility-api
- collection_type: open
  name: eBay Account Advertising_eligibility Bidding API
  slug: open-ebay-bidding-api
- collection_type: open
  name: eBay Account Advertising_eligibility Category_tree API
  slug: open-ebay-category-tree-api
- collection_type: open
  name: eBay Account Advertising_eligibility Charity_org API
  slug: open-ebay-charity-org-api
- collection_type: open
  name: eBay Account Advertising_eligibility Config API
  slug: open-ebay-config-api
- collection_type: open
  name: eBay Account Advertising_eligibility Country API
  slug: open-ebay-country-api
- collection_type: open
  name: eBay Account Advertising_eligibility Custom_policy API
  slug: open-ebay-custom-policy-api
- collection_type: open
  name: eBay Account Advertising_eligibility Customer_service_metric API
  slug: open-ebay-customer-service-metric-api
- collection_type: open
  name: eBay Account Advertising_eligibility Customer_service_metric_task API
  slug: open-ebay-customer-service-metric-task-api
- collection_type: open
  name: eBay Account Advertising_eligibility Deal_item API
  slug: open-ebay-deal-item-api
- collection_type: open
  name: eBay Account Advertising_eligibility Destination API
  slug: open-ebay-destination-api
- collection_type: open
  name: eBay Account Advertising_eligibility Event API
  slug: open-ebay-event-api
- collection_type: open
  name: eBay Account Advertising_eligibility Event_item API
  slug: open-ebay-event-item-api
- collection_type: open
  name: eBay Account Advertising_eligibility Fulfillment_policy API
  slug: open-ebay-fulfillment-policy-api
- collection_type: open
  name: eBay Account Advertising_eligibility Guest_checkout_session API
  slug: open-ebay-guest-checkout-session-api
- collection_type: open
  name: eBay Account Advertising_eligibility Guest_purchase_order API
  slug: open-ebay-guest-purchase-order-api
- collection_type: open
  name: eBay Account Advertising_eligibility Inventory_item API
  slug: open-ebay-inventory-item-api
- collection_type: open
  name: eBay Account Advertising_eligibility Inventory_item_group API
  slug: open-ebay-inventory-item-group-api
- collection_type: open
  name: eBay Account Advertising_eligibility Inventory_task API
  slug: open-ebay-inventory-task-api
- collection_type: open
  name: eBay Account Advertising_eligibility Item API
  slug: open-ebay-item-api
- collection_type: open
  name: eBay Account Advertising_eligibility Item_sales API
  slug: open-ebay-item-sales-api
- collection_type: open
  name: eBay Account Advertising_eligibility Item_summary API
  slug: open-ebay-item-summary-api
- collection_type: open
  name: eBay Account Advertising_eligibility Kyc API
  slug: open-ebay-kyc-api
- collection_type: open
  name: eBay Account Advertising_eligibility Language API
  slug: open-ebay-language-api
- collection_type: open
  name: eBay Account Advertising_eligibility Listing API
  slug: open-ebay-listing-api
- collection_type: open
  name: eBay Account Advertising_eligibility Listing_recommendation API
  slug: open-ebay-listing-recommendation-api
- collection_type: open
  name: eBay Account Advertising_eligibility Listing_violation API
  slug: open-ebay-listing-violation-api
- collection_type: open
  name: eBay Account Advertising_eligibility Listing_violation_summary API
  slug: open-ebay-listing-violation-summary-api
- collection_type: open
  name: eBay Account Advertising_eligibility Location API
  slug: open-ebay-location-api
- collection_type: open
  name: eBay Account Advertising_eligibility Marketplace API
  slug: open-ebay-marketplace-api
- collection_type: open
  name: eBay Account Advertising_eligibility Merchandised_product API
  slug: open-ebay-merchandised-product-api
- collection_type: open
  name: eBay Account Advertising_eligibility Offer API
  slug: open-ebay-offer-api
- collection_type: open
  name: eBay Account Advertising_eligibility Onboarding API
  slug: open-ebay-onboarding-api
- collection_type: open
  name: eBay Account Advertising_eligibility Order API
  slug: open-ebay-order-api
- collection_type: open
  name: eBay Account Advertising_eligibility Order_task API
  slug: open-ebay-order-task-api
- collection_type: open
  name: eBay Account Advertising_eligibility Payment_dispute API
  slug: open-ebay-payment-dispute-api
- collection_type: open
  name: eBay Account Advertising_eligibility Payment_policy API
  slug: open-ebay-payment-policy-api
- collection_type: open
  name: eBay Account Advertising_eligibility Payments_program API
  slug: open-ebay-payments-program-api
- collection_type: open
  name: eBay Account Advertising_eligibility Payout API
  slug: open-ebay-payout-api
- collection_type: open
  name: eBay Account Advertising_eligibility Privilege API
  slug: open-ebay-privilege-api
- collection_type: open
  name: eBay Account Advertising_eligibility Product API
  slug: open-ebay-product-api
- collection_type: open
  name: eBay Account Advertising_eligibility Product_compatibility API
  slug: open-ebay-product-compatibility-api
- collection_type: open
  name: eBay Account Advertising_eligibility Product_summary API
  slug: open-ebay-product-summary-api
- collection_type: open
  name: eBay Account Advertising_eligibility Program API
  slug: open-ebay-program-api
- collection_type: open
  name: eBay Account Advertising_eligibility Public_key API
  slug: open-ebay-public-key-api
- collection_type: open
  name: eBay Account Advertising_eligibility Rate_table API
  slug: open-ebay-rate-table-api
- collection_type: open
  name: eBay Account Advertising_eligibility Register API
  slug: open-ebay-register-api
- collection_type: open
  name: eBay Account Advertising_eligibility Return_policy API
  slug: open-ebay-return-policy-api
- collection_type: open
  name: eBay Account Advertising_eligibility Sales_tax API
  slug: open-ebay-sales-tax-api
- collection_type: open
  name: eBay Account Advertising_eligibility Schedule API
  slug: open-ebay-schedule-api
- collection_type: open
  name: eBay Account Advertising_eligibility Seller_funds_summary API
  slug: open-ebay-seller-funds-summary-api
- collection_type: open
  name: eBay Account Advertising_eligibility Seller_standards_profile API
  slug: open-ebay-seller-standards-profile-api
- collection_type: open
  name: eBay Account Advertising_eligibility Shipment API
  slug: open-ebay-shipment-api
- collection_type: open
  name: eBay Account Advertising_eligibility Shipping_fulfillment API
  slug: open-ebay-shipping-fulfillment-api
- collection_type: open
  name: eBay Account Advertising_eligibility Shipping_quote API
  slug: open-ebay-shipping-quote-api
- collection_type: open
  name: eBay Account Advertising_eligibility Signing_key API
  slug: open-ebay-signing-key-api
- collection_type: open
  name: eBay Account Advertising_eligibility Subscription API
  slug: open-ebay-subscription-api
- collection_type: open
  name: eBay Account Advertising_eligibility Task API
  slug: open-ebay-task-api
- collection_type: open
  name: eBay Account Advertising_eligibility Topic API
  slug: open-ebay-topic-api
- collection_type: open
  name: eBay Account Advertising_eligibility Traffic_report API
  slug: open-ebay-traffic-report-api
- collection_type: open
  name: eBay Account Advertising_eligibility Transaction API
  slug: open-ebay-transaction-api
- collection_type: open
  name: eBay Account Advertising_eligibility Transfer API
  slug: open-ebay-transfer-api
- collection_type: open
  name: eBay Account Advertising_eligibility User API
  slug: open-ebay-user-api
- collection_type: open
  name: eBay Account Advertising_eligibility Video API
  slug: open-ebay-video-api
common:
- group: operate
  href: https://artifacts.apis.io/ebay/rate-limits/ebay-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ebay-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/ebay/rules/ebay-rules.yml
  title: ''
  type: Spectral
  url: rules/ebay-rules.yml
- group: design
  href: https://artifacts.apis.io/ebay/rules/ebay-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/ebay-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/ebay/json-ld/ebay-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ebay-context.jsonld
- group: design
  href: https://artifacts.apis.io/ebay/vocabulary/ebay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ebay-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ebay/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ebay/data-model/ebay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ebay-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ebay/security/ebay-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/ebay-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/ebay/errors/ebay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ebay-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ebay/conformance/ebay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ebay-conformance.yml
- group: other
  href: https://artifacts.apis.io/ebay/overlays/ebay-advertising-eligibility-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ebay-advertising-eligibility-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/ebay/llms/ebay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ebay-llms.txt
- group: agent
  href: https://artifacts.apis.io/ebay/well-known/ebay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ebay-well-known.yml
- group: other
  href: https://artifacts.apis.io/ebay/hosts/ebay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ebay-hosts.yml
- group: build
  href: https://artifacts.apis.io/ebay/integrations/ebay-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/ebay-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ebay/vendors/ebay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ebay-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ebay/security/ebay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ebay-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/ebay/finops/ebay-finops.yml
  title: ''
  type: FinOps
  url: finops/ebay-finops.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ebay.com/help/selling/fees-credits-invoices/selling-fees?id=4822
- group: commercial
  href: https://artifacts.apis.io/ebay/plans/ebay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ebay-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://ebay.com
- group: other
  href: https://artifacts.apis.io/ebay/capabilities/ebay-capability-edges.yml
  title: eBay Business Capability Map
  type: CapabilityMap
  url: capabilities/ebay-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/ebay/agentic-access/ebay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ebay-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/ebay/security/ebay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ebay-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/ebay/authentication/ebay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ebay-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ebay/scopes/ebay-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ebay-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ebay
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ebay
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.ebay.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.ebay.com/develop/get-started
- group: docs
  title: ''
  type: Guides
  url: https://developer.ebay.com/develop/guides
- group: build
  title: ''
  type: Tools
  url: https://developer.ebay.com/develop/tools
- group: build
  title: ''
  type: SDKs
  url: https://developer.ebay.com/develop/ebay-sdks
- group: other
  title: ''
  type: Widgets
  url: https://developer.ebay.com/develop/widgets
- group: operate
  title: ''
  type: Support
  url: https://developer.ebay.com/my/support/tickets
- group: operate
  title: ''
  type: RateLimits
  url: https://developer.ebay.com/develop/apis/api-call-limits
- group: operate
  title: ''
  type: StatusPage
  url: https://developer.ebay.com/support/api-status
- group: operate
  title: ''
  type: Forums
  url: https://community.ebay.com/t5/Developer-Groups/ct-p/developergroup
- group: commercial
  title: ''
  type: License
  url: https://developer.ebay.com/join/api-license-agreement
- group: operate
  title: ''
  type: FAQ
  url: https://developer.ebay.com/support/faq
- group: company
  title: ''
  type: Blog
  url: https://developer.ebay.com/updates/blog
- group: company
  title: ''
  type: Newsletter
  url: https://developer.ebay.com/updates/newsletter
- group: other
  title: ''
  type: Events
  url: https://developer.ebay.com/grow/events
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ebay/public-api-migration-skills
coverage:
  checked: '2026-12-09'
  detail: Developer documentation pages return empty OpenAPI files and many endpoints are 403, providing no machine‑readable contract.
  evidence:
  - status: 200
    url: https://developer.ebay.com/api-docs/buy/marketplace-insights/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2023-11-09'
description: eBay is a multinational e-commerce corporation that operates a global online marketplace connecting millions of buyers and sellers. The platform enables consumer‑to‑consumer and business‑to‑consumer transactions across a vast array of product categories, including electronics, fashion, collectibles, home goods, and more. Users can purchase items via auction‑style listings or fixed‑price "Buy It Now" options, with robust search, recommendation, and payment features. eBay provides secure payment processing, buyer protection, and seller tools to manage inventory, shipping, and analytics, fostering a trusted environment for global commerce.
finops:
- has_sources: true
  method: derived
  name: eBay Finops
  primary_unit: item sold
  service_category: ''
  slug: ebay-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ebay.png
json_schemas:
- name: AcceptPaymentDisputeRequest
  property_count: 2
  slug: ebay-acceptpaymentdisputerequest
- name: Ad
  property_count: 2
  slug: ebay-ad
- name: AddEvidencePaymentDisputeRequest
  property_count: 3
  slug: ebay-add-evidence-payment-dispute-request
- name: AddEvidencePaymentDisputeResponse
  property_count: 1
  slug: ebay-add-evidence-payment-dispute-response
- name: AddEvidencePaymentDisputeRequest
  property_count: 3
  slug: ebay-addevidencepaymentdisputerequest
- name: AddEvidencePaymentDisputeResponse
  property_count: 1
  slug: ebay-addevidencepaymentdisputeresponse
- name: AdditionalOption
  property_count: 2
  slug: ebay-additionaloption
- name: AdditionalProductIdentity
  property_count: 1
  slug: ebay-additionalproductidentity
- name: AddonService
  property_count: 4
  slug: ebay-addonservice
- name: Address
  property_count: 7
  slug: ebay-address
- name: Adjustment
  property_count: 2
  slug: ebay-adjustment
- name: Amount
  property_count: 2
  slug: ebay-amount
- name: AncestorReference
  property_count: 4
  slug: ebay-ancestorreference
- name: AppliedPromotion
  property_count: 3
  slug: ebay-appliedpromotion
- name: AppointmentDetails
  property_count: 6
  slug: ebay-appointmentdetails
- name: AspectMetadata
  property_count: 1
  slug: ebay-aspect-metadata
- name: Aspect
  property_count: 2
  slug: ebay-aspect
- name: AspectConstraint
  property_count: 10
  slug: ebay-aspectconstraint
- name: AspectDistribution
  property_count: 2
  slug: ebay-aspectdistribution
- name: AspectGroup
  property_count: 2
  slug: ebay-aspectgroup
- name: AspectMetadata
  property_count: 1
  slug: ebay-aspectmetadata
- name: AspectRecommendations
  property_count: 2
  slug: ebay-aspectrecommendations
- name: AspectValue
  property_count: 2
  slug: ebay-aspectvalue
- name: AspectValueDistribution
  property_count: 3
  slug: ebay-aspectvaluedistribution
- name: AttributeNameValue
  property_count: 2
  slug: ebay-attributenamevalue
- name: AuthenticityGuaranteeProgram
  property_count: 2
  slug: ebay-authenticityguaranteeprogram
- name: AuthenticityVerificationProgram
  property_count: 2
  slug: ebay-authenticityverificationprogram
- name: AuthorizationRevocationData
  property_count: 5
  slug: ebay-authorizationrevocationdata
- name: AutoCorrections
  property_count: 1
  slug: ebay-autocorrections
- name: AutomotivePartsCompatibilityPolicyResponse
  property_count: 2
  slug: ebay-automotive-parts-compatibility-policy-response
- name: AutomotivePartsCompatibilityPolicy
  property_count: 5
  slug: ebay-automotivepartscompatibilitypolicy
- name: AutomotivePartsCompatibilityPolicyResponse
  property_count: 2
  slug: ebay-automotivepartscompatibilitypolicyresponse
- name: Availability
  property_count: 2
  slug: ebay-availability
- name: AvailabilityDistribution
  property_count: 3
  slug: ebay-availabilitydistribution
- name: AvailabilityWithAll
  property_count: 2
  slug: ebay-availabilitywithall
- name: AvailableCoupon
  property_count: 6
  slug: ebay-availablecoupon
- name: BalanceAdjustment
  property_count: 2
  slug: ebay-balanceadjustment
- name: BaseCategoryTree
  property_count: 2
  slug: ebay-base-category-tree
- name: BaseResponse
  property_count: 1
  slug: ebay-base-response
- name: BaseCategoryTree
  property_count: 2
  slug: ebay-basecategorytree
- name: BaseResponse
  property_count: 1
  slug: ebay-baseresponse
- name: BenchmarkMetadata
  property_count: 1
  slug: ebay-benchmarkmetadata
- name: BestSellingProductResponse
  property_count: 2
  slug: ebay-best-selling-product-response
- name: BestOffer
  property_count: 3
  slug: ebay-bestoffer
- name: BestSellingProductResponse
  property_count: 2
  slug: ebay-bestsellingproductresponse
- name: Bidding
  property_count: 9
  slug: ebay-bidding
- name: BidPercentages
  property_count: 2
  slug: ebay-bidpercentages
- name: BulkMigrateListingResponse
  property_count: 1
  slug: ebay-bulk-migrate-listing-response
- name: BulkMigrateListing
  property_count: 1
  slug: ebay-bulk-migrate-listing
- name: BulkPriceQuantityResponse
  property_count: 1
  slug: ebay-bulk-price-quantity-response
- name: BulkPriceQuantity
  property_count: 1
  slug: ebay-bulk-price-quantity
- name: BulkEbayOfferDetailsWithKeys
  property_count: 1
  slug: ebay-bulkebayofferdetailswithkeys
- name: BulkGetInventoryItem
  property_count: 1
  slug: ebay-bulkgetinventoryitem
- name: BulkGetInventoryItemResponse
  property_count: 1
  slug: ebay-bulkgetinventoryitemresponse
- name: BulkInventoryItem
  property_count: 1
  slug: ebay-bulkinventoryitem
- name: BulkInventoryItemResponse
  property_count: 1
  slug: ebay-bulkinventoryitemresponse
- name: BulkMigrateListing
  property_count: 1
  slug: ebay-bulkmigratelisting
- name: BulkMigrateListingResponse
  property_count: 1
  slug: ebay-bulkmigratelistingresponse
- name: BulkOffer
  property_count: 1
  slug: ebay-bulkoffer
- name: BulkOfferResponse
  property_count: 1
  slug: ebay-bulkofferresponse
- name: BulkPriceQuantity
  property_count: 1
  slug: ebay-bulkpricequantity
- name: BulkPriceQuantityResponse
  property_count: 1
  slug: ebay-bulkpricequantityresponse
- name: BulkPublishResponse
  property_count: 1
  slug: ebay-bulkpublishresponse
- name: BusinessAccount
  property_count: 8
  slug: ebay-businessaccount
- name: Buyer
  property_count: 1
  slug: ebay-buyer
- name: BuyingOptionDistribution
  property_count: 3
  slug: ebay-buyingoptiondistribution
- name: CancelRequest
  property_count: 6
  slug: ebay-cancelrequest
- name: CancelStatus
  property_count: 3
  slug: ebay-cancelstatus
- name: Category
  property_count: 2
  slug: ebay-category
- name: CategorySubtree
  property_count: 3
  slug: ebay-category-subtree
- name: CategorySuggestionResponse
  property_count: 3
  slug: ebay-category-suggestion-response
- name: CategoryTree
  property_count: 4
  slug: ebay-category-tree
- name: CategoryAspect
  property_count: 2
  slug: ebay-categoryaspect
- name: CategoryDistribution
  property_count: 4
  slug: ebay-categorydistribution
- name: CategorySubtree
  property_count: 3
  slug: ebay-categorysubtree
- name: CategorySuggestion
  property_count: 4
  slug: ebay-categorysuggestion
- name: CategorySuggestionResponse
  property_count: 3
  slug: ebay-categorysuggestionresponse
- name: CategoryTree
  property_count: 4
  slug: ebay-categorytree
- name: CategoryTreeNode
  property_count: 5
  slug: ebay-categorytreenode
- name: CategoryType
  property_count: 2
  slug: ebay-categorytype
- name: Charge
  property_count: 8
  slug: ebay-charge
- name: CharityOrg
  property_count: 8
  slug: ebay-charity-org
- name: Charity
  property_count: 2
  slug: ebay-charity
- name: CharitySearchResponse
  property_count: 7
  slug: ebay-charity-search-response
- name: CharityOrg
  property_count: 8
  slug: ebay-charityorg
- name: CharitySearchResponse
  property_count: 7
  slug: ebay-charitysearchresponse
- name: ClientDetails
  property_count: 12
  slug: ebay-client-details
- name: ClientSettings
  property_count: 6
  slug: ebay-client-settings
- name: ClientDetails
  property_count: 12
  slug: ebay-clientdetails
- name: ClientSettings
  property_count: 6
  slug: ebay-clientsettings
- name: CommonDescriptions
  property_count: 2
  slug: ebay-commondescriptions
- name: CompactCustomPolicyResponse
  property_count: 4
  slug: ebay-compactcustompolicyresponse
- name: CompatibilityPayload
  property_count: 1
  slug: ebay-compatibility-payload
- name: CompatibilityResponse
  property_count: 2
  slug: ebay-compatibility-response
- name: Compatibility
  property_count: 2
  slug: ebay-compatibility
- name: CompatibilityPayload
  property_count: 1
  slug: ebay-compatibilitypayload
- name: CompatibilityProperty
  property_count: 3
  slug: ebay-compatibilityproperty
- name: CompatibilityPropertyValue
  property_count: 1
  slug: ebay-compatibilitypropertyvalue
- name: CompatibilityResponse
  property_count: 2
  slug: ebay-compatibilityresponse
- name: CompatibleProduct
  property_count: 4
  slug: ebay-compatibleproduct
- name: ComplianceSummary
  property_count: 1
  slug: ebay-compliance-summary
- name: ComplianceDetail
  property_count: 6
  slug: ebay-compliancedetail
- name: ComplianceSummary
  property_count: 1
  slug: ebay-compliancesummary
- name: ComplianceSummaryInfo
  property_count: 3
  slug: ebay-compliancesummaryinfo
- name: ComplianceViolation
  property_count: 5
  slug: ebay-complianceviolation
- name: ConditionDescriptor
  property_count: 2
  slug: ebay-conditiondescriptor
- name: ConditionDescriptorValue
  property_count: 2
  slug: ebay-conditiondescriptorvalue
- name: ConditionDistribution
  property_count: 4
  slug: ebay-conditiondistribution
- name: Config
  property_count: 1
  slug: ebay-config
- name: Contact
  property_count: 2
  slug: ebay-contact
- name: ContactAddress
  property_count: 7
  slug: ebay-contactaddress
- name: ContestPaymentDisputeRequest
  property_count: 3
  slug: ebay-contest-payment-dispute-request
- name: ContestPaymentDisputeRequest
  property_count: 3
  slug: ebay-contestpaymentdisputerequest
- name: ConvertedAmount
  property_count: 4
  slug: ebay-convertedamount
- name: CoreItem
  property_count: 68
  slug: ebay-coreitem
- name: CorrectiveRecommendations
  property_count: 2
  slug: ebay-correctiverecommendations
- name: CountryPolicy
  property_count: 2
  slug: ebay-countrypolicy
- name: CouponRequest
  property_count: 1
  slug: ebay-coupon-request
- name: Coupon
  property_count: 2
  slug: ebay-coupon
- name: CouponConstraint
  property_count: 1
  slug: ebay-couponconstraint
- name: CouponRequest
  property_count: 1
  slug: ebay-couponrequest
- name: CreateGuestCheckoutSessionRequestV2
  property_count: 3
  slug: ebay-create-guest-checkout-session-request-v2
- name: CreateInventoryTaskRequest
  property_count: 3
  slug: ebay-create-inventory-task-request
- name: CreateOrderTaskRequest
  property_count: 3
  slug: ebay-create-order-task-request
- name: CreateServiceMetricsTaskRequest
  property_count: 3
  slug: ebay-create-service-metrics-task-request
- name: CreateShipmentFromQuoteRequest
  property_count: 6
  slug: ebay-create-shipment-from-quote-request
- name: CreateSigningKeyRequest
  property_count: 1
  slug: ebay-create-signing-key-request
- name: CreateSubscriptionFilterRequest
  property_count: 1
  slug: ebay-create-subscription-filter-request
- name: CreateSubscriptionRequest
  property_count: 4
  slug: ebay-create-subscription-request
- name: CreateTaskRequest
  property_count: 2
  slug: ebay-create-task-request
- name: CreateUserScheduleRequest
  property_count: 9
  slug: ebay-create-user-schedule-request
- name: CreateVideoRequest
  property_count: 4
  slug: ebay-create-video-request
- name: CreateGuestCheckoutSessionRequestV2
  property_count: 3
  slug: ebay-createguestcheckoutsessionrequestv2
- name: CreateInventoryTaskRequest
  property_count: 3
  slug: ebay-createinventorytaskrequest
- name: CreateOrderTaskRequest
  property_count: 3
  slug: ebay-createordertaskrequest
- name: CreateServiceMetricsTaskRequest
  property_count: 3
  slug: ebay-createservicemetricstaskrequest
- name: CreateShipmentFromQuoteRequest
  property_count: 6
  slug: ebay-createshipmentfromquoterequest
- name: CreateSigningKeyRequest
  property_count: 1
  slug: ebay-createsigningkeyrequest
- name: CreateSubscriptionFilterRequest
  property_count: 1
  slug: ebay-createsubscriptionfilterrequest
- name: CreateSubscriptionRequest
  property_count: 4
  slug: ebay-createsubscriptionrequest
- name: CreateTaskRequest
  property_count: 2
  slug: ebay-createtaskrequest
- name: CreateUserScheduleRequest
  property_count: 9
  slug: ebay-createuserschedulerequest
- name: CreateVideoRequest
  property_count: 4
  slug: ebay-createvideorequest
- name: CustomPolicyCreateRequest
  property_count: 4
  slug: ebay-custom-policy-create-request
- name: CustomPolicyRequest
  property_count: 3
  slug: ebay-custom-policy-request
- name: CustomPolicyResponse
  property_count: 7
  slug: ebay-custom-policy-response
- name: CustomPolicy
  property_count: 5
  slug: ebay-custom-policy
- name: CustomerServiceMetricTaskCollection
  property_count: 7
  slug: ebay-customer-service-metric-task-collection
- name: CustomerServiceMetricsFilterCriteria
  property_count: 4
  slug: ebay-customerservicemetricsfiltercriteria
- name: CustomerServiceMetricTaskCollection
  property_count: 7
  slug: ebay-customerservicemetrictaskcollection
- name: CustomPolicy
  property_count: 5
  slug: ebay-custompolicy
- name: CustomPolicyCreateRequest
  property_count: 4
  slug: ebay-custompolicycreaterequest
- name: CustomPolicyRequest
  property_count: 3
  slug: ebay-custompolicyrequest
- name: CustomPolicyResponse
  property_count: 7
  slug: ebay-custompolicyresponse
- name: Cycle
  property_count: 3
  slug: ebay-cycle
- name: DateRange
  property_count: 2
  slug: ebay-daterange
- name: DealItemSearchResponse
  property_count: 7
  slug: ebay-deal-item-search-response
- name: DealItem
  property_count: 23
  slug: ebay-dealitem
- name: DealItemSearchResponse
  property_count: 7
  slug: ebay-dealitemsearchresponse
- name: Definition
  property_count: 3
  slug: ebay-definition
- name: DeliveryConfig
  property_count: 2
  slug: ebay-deliveryconfig
- name: DeliveryCost
  property_count: 5
  slug: ebay-deliverycost
- name: Deposit
  property_count: 3
  slug: ebay-deposit
- name: DestinationRequest
  property_count: 3
  slug: ebay-destination-request
- name: Destination
  property_count: 4
  slug: ebay-destination
- name: DestinationSearchResponse
  property_count: 5
  slug: ebay-destination-search-response
- name: DestinationRequest
  property_count: 3
  slug: ebay-destinationrequest
- name: DestinationSearchResponse
  property_count: 5
  slug: ebay-destinationsearchresponse
- name: Dimension
  property_count: 3
  slug: ebay-dimension
- name: DimensionMetric
  property_count: 2
  slug: ebay-dimensionmetric
- name: Dimensions
  property_count: 4
  slug: ebay-dimensions
- name: DisputeSummaryResponse
  property_count: 7
  slug: ebay-dispute-summary-response
- name: DisputeAmount
  property_count: 5
  slug: ebay-disputeamount
- name: DisputeEvidence
  property_count: 8
  slug: ebay-disputeevidence
- name: DisputeSummaryResponse
  property_count: 7
  slug: ebay-disputesummaryresponse
- name: Distribution
  property_count: 2
  slug: ebay-distribution
- name: EbayOfferDetailsWithAll
  property_count: 24
  slug: ebay-ebay-offer-details-with-all
- name: EbayOfferDetailsWithId
  property_count: 18
  slug: ebay-ebay-offer-details-with-id
- name: EbayOfferDetailsWithKeys
  property_count: 21
  slug: ebay-ebay-offer-details-with-keys
- name: EbayCollectAndRemitTax
  property_count: 4
  slug: ebay-ebaycollectandremittax
- name: EbayCollectedCharges
  property_count: 1
  slug: ebay-ebaycollectedcharges
- name: EbayFulfillmentProgram
  property_count: 1
  slug: ebay-ebayfulfillmentprogram
- name: EbayInternationalShipping
  property_count: 1
  slug: ebay-ebayinternationalshipping
- name: EbayOfferDetailsWithAll
  property_count: 24
  slug: ebay-ebayofferdetailswithall
- name: EbayOfferDetailsWithId
  property_count: 18
  slug: ebay-ebayofferdetailswithid
- name: EbayOfferDetailsWithKeys
  property_count: 21
  slug: ebay-ebayofferdetailswithkeys
- name: EbayShipping
  property_count: 1
  slug: ebay-ebayshipping
- name: EbayTaxReference
  property_count: 2
  slug: ebay-ebaytaxreference
- name: EbayVaultProgram
  property_count: 1
  slug: ebay-ebayvaultprogram
- name: EconomicOperator
  property_count: 9
  slug: ebay-economicoperator
- name: EnergyEfficiencyLabel
  property_count: 3
  slug: ebay-energyefficiencylabel
- name: Error
  property_count: 9
  slug: ebay-error
- name: ErrorParameter
  property_count: 2
  slug: ebay-errorparameter
- name: EstimatedAvailability
  property_count: 6
  slug: ebay-estimatedavailability
- name: EvaluationCycle
  property_count: 4
  slug: ebay-evaluationcycle
- name: EventItemSearchResponse
  property_count: 7
  slug: ebay-event-item-search-response
- name: Event
  property_count: 10
  slug: ebay-event
- name: EventSearchResponse
  property_count: 7
  slug: ebay-event-search-response
- name: EventItem
  property_count: 19
  slug: ebay-eventitem
- name: EventItemSearchResponse
  property_count: 7
  slug: ebay-eventitemsearchresponse
- name: EventSearchResponse
  property_count: 7
  slug: ebay-eventsearchresponse
- name: EvidenceRequest
  property_count: 5
  slug: ebay-evidencerequest
- name: ExtendedProducerResponsibilityPolicyResponse
  property_count: 2
  slug: ebay-extended-producer-responsibility-policy-response
- name: ExtendedContact
  property_count: 5
  slug: ebay-extendedcontact
- name: ExtendedProducerResponsibility
  property_count: 5
  slug: ebay-extendedproducerresponsibility
- name: ExtendedProducerResponsibilityPolicy
  property_count: 3
  slug: ebay-extendedproducerresponsibilitypolicy
- name: ExtendedProducerResponsibilityPolicyResponse
  property_count: 2
  slug: ebay-extendedproducerresponsibilitypolicyresponse
- name: Fee
  property_count: 4
  slug: ebay-fee
- name: FeeJurisdiction
  property_count: 2
  slug: ebay-feejurisdiction
- name: FeesSummaryResponse
  property_count: 1
  slug: ebay-feessummaryresponse
- name: FeeSummary
  property_count: 3
  slug: ebay-feesummary
- name: FileEvidence
  property_count: 1
  slug: ebay-fileevidence
- name: FileInfo
  property_count: 4
  slug: ebay-fileinfo
- name: FindListingRecommendationRequest
  property_count: 1
  slug: ebay-find-listing-recommendation-request
- name: FindSellerStandardsProfilesResponse
  property_count: 1
  slug: ebay-find-seller-standards-profiles-response
- name: FindListingRecommendationRequest
  property_count: 1
  slug: ebay-findlistingrecommendationrequest
- name: FindSellerStandardsProfilesResponse
  property_count: 1
  slug: ebay-findsellerstandardsprofilesresponse
- name: FormatAllocation
  property_count: 2
  slug: ebay-formatallocation
- name: FulfillmentPolicyRequest
  property_count: 11
  slug: ebay-fulfillment-policy-request
- name: FulfillmentPolicyResponse
  property_count: 7
  slug: ebay-fulfillment-policy-response
- name: FulfillmentPolicy
  property_count: 12
  slug: ebay-fulfillment-policy
- name: FulfillmentPolicy
  property_count: 12
  slug: ebay-fulfillmentpolicy
- name: FulfillmentPolicyRequest
  property_count: 11
  slug: ebay-fulfillmentpolicyrequest
- name: FulfillmentPolicyResponse
  property_count: 7
  slug: ebay-fulfillmentpolicyresponse
- name: FulfillmentStartInstruction
  property_count: 8
  slug: ebay-fulfillmentstartinstruction
- name: FundingSource
  property_count: 3
  slug: ebay-fundingsource
- name: GeoCoordinates
  property_count: 2
  slug: ebay-geocoordinates
- name: GetCompatibilityPropertyValuesResponse
  property_count: 1
  slug: ebay-get-compatibility-property-values-response
- name: GetCustomerServiceMetricResponse
  property_count: 3
  slug: ebay-get-customer-service-metric-response
- name: GetCategoriesAspectResponse
  property_count: 3
  slug: ebay-getcategoriesaspectresponse
- name: GetCompatibilityMetadataResponse
  property_count: 1
  slug: ebay-getcompatibilitymetadataresponse
- name: GetCompatibilityPropertyValuesResponse
  property_count: 1
  slug: ebay-getcompatibilitypropertyvaluesresponse
- name: GetCustomerServiceMetricResponse
  property_count: 3
  slug: ebay-getcustomerservicemetricresponse
- name: GetInventoryItem
  property_count: 1
  slug: ebay-getinventoryitem
- name: GetInventoryItemResponse
  property_count: 5
  slug: ebay-getinventoryitemresponse
- name: GiftDetails
  property_count: 3
  slug: ebay-giftdetails
- name: GuestCheckoutSessionResponseV2
  property_count: 6
  slug: ebay-guest-checkout-session-response-v2
- name: GuestPurchaseOrderV2
  property_count: 8
  slug: ebay-guest-purchase-order-v2
- name: GuestCheckoutSessionResponseV2
  property_count: 6
  slug: ebay-guestcheckoutsessionresponsev2
- name: GuestPurchaseOrderV2
  property_count: 8
  slug: ebay-guestpurchaseorderv2
- name: HazardousMaterialDetailsResponse
  property_count: 3
  slug: ebay-hazardous-material-details-response
- name: HazardousMaterialDetailsResponse
  property_count: 3
  slug: ebay-hazardousmaterialdetailsresponse
- name: HazardousMaterialsLabels
  property_count: 5
  slug: ebay-hazardousmaterialslabels
- name: HazardPictogram
  property_count: 3
  slug: ebay-hazardpictogram
- name: HazardStatement
  property_count: 2
  slug: ebay-hazardstatement
- name: Hazmat
  property_count: 4
  slug: ebay-hazmat
- name: Header
  property_count: 2
  slug: ebay-header
- name: Image
  property_count: 3
  slug: ebay-image
- name: ImportChargesV2
  property_count: 2
  slug: ebay-importchargesv2
- name: ImportTax
  property_count: 2
  slug: ebay-importtax
- name: IndividualAccount
  property_count: 6
  slug: ebay-individualaccount
- name: InfoFromBuyer
  property_count: 3
  slug: ebay-infofrombuyer
- name: InputStream
  property_count: 0
  slug: ebay-input-stream
- name: InputStream
  property_count: 0
  slug: ebay-inputstream
- name: InternationalReturnOverrideType
  property_count: 4
  slug: ebay-internationalreturnoverridetype
- name: Interval
  property_count: 2
  slug: ebay-interval
- name: InventoryItemGroup
  property_count: 9
  slug: ebay-inventory-item-group
- name: InventoryItem
  property_count: 6
  slug: ebay-inventory-item
- name: InventoryItemWithSkuLocaleGroupid
  property_count: 10
  slug: ebay-inventory-item-with-sku-locale-groupid
- name: InventoryItems
  property_count: 7
  slug: ebay-inventory-items
- name: InventoryLocationFull
  property_count: 10
  slug: ebay-inventory-location-full
- name: InventoryLocationResponse
  property_count: 11
  slug: ebay-inventory-location-response
- name: InventoryLocation
  property_count: 7
  slug: ebay-inventory-location
- name: InventoryTaskCollection
  property_count: 7
  slug: ebay-inventory-task-collection
- name: InventoryTask
  property_count: 9
  slug: ebay-inventory-task
- name: InventoryFilterCriteria
  property_count: 1
  slug: ebay-inventoryfiltercriteria
- name: InventoryItem
  property_count: 6
  slug: ebay-inventoryitem
- name: InventoryItemGroup
  property_count: 9
  slug: ebay-inventoryitemgroup
- name: InventoryItemListing
  property_count: 2
  slug: ebay-inventoryitemlisting
- name: InventoryItemResponse
  property_count: 5
  slug: ebay-inventoryitemresponse
- name: InventoryItems
  property_count: 7
  slug: ebay-inventoryitems
- name: InventoryItemWithSkuLocale
  property_count: 8
  slug: ebay-inventoryitemwithskulocale
- name: InventoryItemWithSkuLocaleGroupid
  property_count: 10
  slug: ebay-inventoryitemwithskulocalegroupid
- name: InventoryItemWithSkuLocaleGroupKeys
  property_count: 9
  slug: ebay-inventoryitemwithskulocalegroupkeys
- name: InventoryLocation
  property_count: 7
  slug: ebay-inventorylocation
- name: InventoryLocationFull
  property_count: 10
  slug: ebay-inventorylocationfull
- name: InventoryLocationResponse
  property_count: 11
  slug: ebay-inventorylocationresponse
- name: InventoryTask
  property_count: 9
  slug: ebay-inventorytask
- name: InventoryTaskCollection
  property_count: 7
  slug: ebay-inventorytaskcollection
- name: IssueRefundRequest
  property_count: 4
  slug: ebay-issue-refund-request
- name: IssueRefundRequest
  property_count: 4
  slug: ebay-issuerefundrequest
- name: ItemConditionPolicyResponse
  property_count: 2
  slug: ebay-item-condition-policy-response
- name: ItemGroup
  property_count: 3
  slug: ebay-item-group
- name: Item
  property_count: 78
  slug: ebay-item
- name: ItemAvailabilityData
  property_count: 9
  slug: ebay-itemavailabilitydata
- name: ItemCondition
  property_count: 5
  slug: ebay-itemcondition
- name: ItemConditionDescriptor
  property_count: 5
  slug: ebay-itemconditiondescriptor
- name: ItemConditionDescriptorConstraint
  property_count: 6
  slug: ebay-itemconditiondescriptorconstraint
- name: ItemConditionDescriptorValue
  property_count: 5
  slug: ebay-itemconditiondescriptorvalue
- name: ItemConditionDescriptorValueConstraint
  property_count: 2
  slug: ebay-itemconditiondescriptorvalueconstraint
- name: ItemConditionPolicy
  property_count: 4
  slug: ebay-itemconditionpolicy
- name: ItemConditionPolicyResponse
  property_count: 2
  slug: ebay-itemconditionpolicyresponse
- name: ItemGroup
  property_count: 3
  slug: ebay-itemgroup
- name: ItemGroupSummary
  property_count: 6
  slug: ebay-itemgroupsummary
- name: ItemLocation
  property_count: 3
  slug: ebay-itemlocation
- name: ItemLocationImpl
  property_count: 7
  slug: ebay-itemlocationimpl
- name: ItemPriceRevisionData
  property_count: 10
  slug: ebay-itempricerevisiondata
- name: ItemReturnTerms
  property_count: 8
  slug: ebay-itemreturnterms
- name: Items
  property_count: 3
  slug: ebay-items
- name: ItemSales
  property_count: 22
  slug: ebay-itemsales
- name: ItemSummary
  property_count: 43
  slug: ebay-itemsummary
- name: KycResponse
  property_count: 1
  slug: ebay-kyc-response
- name: KycCheck
  property_count: 5
  slug: ebay-kyccheck
- name: KycResponse
  property_count: 1
  slug: ebay-kycresponse
- name: LegacyReference
  property_count: 2
  slug: ebay-legacyreference
- name: LegalAddress
  property_count: 8
  slug: ebay-legaladdress
- name: LineItem
  property_count: 25
  slug: ebay-lineitem
- name: LineItemFulfillmentInstructions
  property_count: 4
  slug: ebay-lineitemfulfillmentinstructions
- name: LineItemInput
  property_count: 2
  slug: ebay-lineiteminput
- name: LineItemProperties
  property_count: 3
  slug: ebay-lineitemproperties
- name: LineItemReference
  property_count: 2
  slug: ebay-lineitemreference
- name: LineItemRefund
  property_count: 4
  slug: ebay-lineitemrefund
- name: LinkedOrderLineItem
  property_count: 8
  slug: ebay-linkedorderlineitem
- name: ListingStructurePolicyResponse
  property_count: 2
  slug: ebay-listing-structure-policy-response
- name: ListingDetails
  property_count: 4
  slug: ebay-listingdetails
- name: ListingPolicies
  property_count: 10
  slug: ebay-listingpolicies
- name: ListingRecommendation
  property_count: 2
  slug: ebay-listingrecommendation
- name: ListingStructurePolicy
  property_count: 3
  slug: ebay-listingstructurepolicy
- name: ListingStructurePolicyResponse
  property_count: 2
  slug: ebay-listingstructurepolicyresponse
- name: LocationResponse
  property_count: 7
  slug: ebay-location-response
- name: Location
  property_count: 2
  slug: ebay-location
- name: LocationDetails
  property_count: 2
  slug: ebay-locationdetails
- name: LocationResponse
  property_count: 7
  slug: ebay-locationresponse
- name: MarketingPrice
  property_count: 4
  slug: ebay-marketingprice
- name: MarketingRecommendation
  property_count: 2
  slug: ebay-marketingrecommendation
- name: MarketplaceAccountDeletionData
  property_count: 3
  slug: ebay-marketplaceaccountdeletiondata
- name: MarketPriceDetail
  property_count: 3
  slug: ebay-marketpricedetail
- name: MerchandisedProduct
  property_count: 8
  slug: ebay-merchandisedproduct
- name: Metadata
  property_count: 2
  slug: ebay-metadata
- name: MetadataHeader
  property_count: 2
  slug: ebay-metadataheader
- name: MetadataRecord
  property_count: 2
  slug: ebay-metadatarecord
- name: Metric
  property_count: 4
  slug: ebay-metric
- name: MetricBenchmark
  property_count: 4
  slug: ebay-metricbenchmark
- name: MetricDistribution
  property_count: 2
  slug: ebay-metricdistribution
- name: MigrateListing
  property_count: 1
  slug: ebay-migratelisting
- name: MigrateListingResponse
  property_count: 7
  slug: ebay-migratelistingresponse
- name: Moderation
  property_count: 1
  slug: ebay-moderation
- name: MonetaryTransaction
  property_count: 4
  slug: ebay-monetarytransaction
- name: NameValueList
  property_count: 2
  slug: ebay-namevaluelist
- name: NameValuePair
  property_count: 2
  slug: ebay-namevaluepair
- name: NegotiatedPricePolicy
  property_count: 5
  slug: ebay-negotiatedpricepolicy
- name: NegotiatedPricePolicyResponse
  property_count: 2
  slug: ebay-negotiatedpricepolicyresponse
- name: Notification
  property_count: 5
  slug: ebay-notification
- name: OfferResponse
  property_count: 2
  slug: ebay-offer-response
- name: OfferKeysWithId
  property_count: 1
  slug: ebay-offerkeyswithid
- name: OfferKeyWithId
  property_count: 1
  slug: ebay-offerkeywithid
- name: OfferPriceQuantity
  property_count: 3
  slug: ebay-offerpricequantity
- name: OfferResponse
  property_count: 2
  slug: ebay-offerresponse
- name: OfferResponseWithListingId
  property_count: 5
  slug: ebay-offerresponsewithlistingid
- name: Offers
  property_count: 7
  slug: ebay-offers
- name: OfferSkuResponse
  property_count: 7
  slug: ebay-offerskuresponse
- name: OperatingHours
  property_count: 2
  slug: ebay-operatinghours
- name: Order
  property_count: 20
  slug: ebay-order
- name: OrderSearchPagedCollection
  property_count: 8
  slug: ebay-order-search-paged-collection
- name: OrderTaskCollection
  property_count: 7
  slug: ebay-order-task-collection
- name: OrderTask
  property_count: 9
  slug: ebay-order-task
- name: OrderFilterCriteria
  property_count: 3
  slug: ebay-orderfiltercriteria
- name: OrderLineItem
  property_count: 4
  slug: ebay-orderlineitem
- name: OrderLineItems
  property_count: 2
  slug: ebay-orderlineitems
- name: OrderLineItemV2
  property_count: 18
  slug: ebay-orderlineitemv2
- name: OrderRefund
  property_count: 5
  slug: ebay-orderrefund
- name: OrderSearchPagedCollection
  property_count: 8
  slug: ebay-ordersearchpagedcollection
- name: OrderTask
  property_count: 9
  slug: ebay-ordertask
- name: OrderTaskCollection
  property_count: 7
  slug: ebay-ordertaskcollection
- name: PackageSpecification
  property_count: 2
  slug: ebay-packagespecification
- name: PackageWeightAndSize
  property_count: 4
  slug: ebay-packageweightandsize
- name: PagedComplianceViolationCollection
  property_count: 7
  slug: ebay-paged-compliance-violation-collection
- name: PagedListingRecommendationCollection
  property_count: 7
  slug: ebay-paged-listing-recommendation-collection
- name: PagedComplianceViolationCollection
  property_count: 7
  slug: ebay-pagedcomplianceviolationcollection
- name: PagedListingRecommendationCollection
  property_count: 7
  slug: ebay-pagedlistingrecommendationcollection
- name: PayloadDetail
  property_count: 4
  slug: ebay-payloaddetail
- name: PaymentDispute
  property_count: 20
  slug: ebay-payment-dispute
- name: PaymentPolicyRequest
  property_count: 9
  slug: ebay-payment-policy-request
- name: PaymentPolicyResponse
  property_count: 7
  slug: ebay-payment-policy-response
- name: PaymentPolicy
  property_count: 10
  slug: ebay-payment-policy
- name: Payment
  property_count: 6
  slug: ebay-payment
- name: PaymentDispute
  property_count: 20
  slug: ebay-paymentdispute
- name: PaymentDisputeActivity
  property_count: 3
  slug: ebay-paymentdisputeactivity
- name: PaymentDisputeActivityHistory
  property_count: 1
  slug: ebay-paymentdisputeactivityhistory
- name: PaymentDisputeOutcomeDetail
  property_count: 6
  slug: ebay-paymentdisputeoutcomedetail
- name: PaymentDisputeSummary
  property_count: 9
  slug: ebay-paymentdisputesummary
- name: PaymentHold
  property_count: 6
  slug: ebay-paymenthold
- name: PaymentMethod
  property_count: 3
  slug: ebay-paymentmethod
- name: PaymentMethodBrand
  property_count: 2
  slug: ebay-paymentmethodbrand
- name: PaymentPolicy
  property_count: 10
  slug: ebay-paymentpolicy
- name: PaymentPolicyRequest
  property_count: 9
  slug: ebay-paymentpolicyrequest
- name: PaymentPolicyResponse
  property_count: 7
  slug: ebay-paymentpolicyresponse
- name: PaymentsProgramOnboardingResponse
  property_count: 2
  slug: ebay-payments-program-onboarding-response
- name: PaymentsProgramResponse
  property_count: 4
  slug: ebay-payments-program-response
- name: PaymentsProgramOnboardingResponse
  property_count: 2
  slug: ebay-paymentsprogramonboardingresponse
- name: PaymentsProgramOnboardingSteps
  property_count: 3
  slug: ebay-paymentsprogramonboardingsteps
- name: PaymentsProgramResponse
  property_count: 4
  slug: ebay-paymentsprogramresponse
- name: PaymentSummary
  property_count: 3
  slug: ebay-paymentsummary
- name: Payout
  property_count: 14
  slug: ebay-payout
- name: PayoutSummaryResponse
  property_count: 3
  slug: ebay-payout-summary-response
- name: PayoutDetails
  property_count: 2
  slug: ebay-payoutdetails
- name: PayoutInstrument
  property_count: 4
  slug: ebay-payoutinstrument
- name: Payouts
  property_count: 7
  slug: ebay-payouts
- name: PayoutSummaryResponse
  property_count: 3
  slug: ebay-payoutsummaryresponse
- name: Phone
  property_count: 2
  slug: ebay-phone
- name: PhoneNumber
  property_count: 1
  slug: ebay-phonenumber
- name: PickupAtLocationAvailability
  property_count: 4
  slug: ebay-pickupatlocationavailability
- name: PickupOptionSummary
  property_count: 1
  slug: ebay-pickupoptionsummary
- name: PickupSlot
  property_count: 4
  slug: ebay-pickupslot
- name: PickupStep
  property_count: 1
  slug: ebay-pickupstep
- name: Pictogram
  property_count: 3
  slug: ebay-pictogram
- name: PLACampaignBudgetStatusData
  property_count: 3
  slug: ebay-placampaignbudgetstatusdata
- name: PlaceProxyBidRequest
  property_count: 2
  slug: ebay-place-proxy-bid-request
- name: PlaceProxyBidResponse
  property_count: 1
  slug: ebay-place-proxy-bid-response
- name: PlaceProxyBidRequest
  property_count: 2
  slug: ebay-placeproxybidrequest
- name: PlaceProxyBidResponse
  property_count: 1
  slug: ebay-placeproxybidresponse
- name: Play
  property_count: 2
  slug: ebay-play
- name: PostSaleAuthenticationProgram
  property_count: 2
  slug: ebay-postsaleauthenticationprogram
- name: PriceQuantity
  property_count: 3
  slug: ebay-pricequantity
- name: PriceQuantityResponse
  property_count: 5
  slug: ebay-pricequantityresponse
- name: PricingSummary
  property_count: 8
  slug: ebay-pricingsummary
- name: PricingSummaryV2
  property_count: 10
  slug: ebay-pricingsummaryv2
- name: PriorityListingRevisionData
  property_count: 7
  slug: ebay-prioritylistingrevisiondata
- name: Product
  property_count: 9
  slug: ebay-product
- name: ProductSearchResponse
  property_count: 8
  slug: ebay-product-search-response
- name: ProductFamilyProperties
  property_count: 5
  slug: ebay-productfamilyproperties
- name: ProductIdentifier
  property_count: 3
  slug: ebay-productidentifier
- name: ProductIdentity
  property_count: 2
  slug: ebay-productidentity
- name: ProductRecommendation
  property_count: 1
  slug: ebay-productrecommendation
- name: ProductSearchResponse
  property_count: 8
  slug: ebay-productsearchresponse
- name: ProductSummary
  property_count: 13
  slug: ebay-productsummary
- name: Program
  property_count: 1
  slug: ebay-program
- name: Programs
  property_count: 1
  slug: ebay-programs
- name: Promotion
  property_count: 3
  slug: ebay-promotion
- name: ProxyBid
  property_count: 2
  slug: ebay-proxybid
- name: PublicKey
  property_count: 3
  slug: ebay-public-key
- name: PublicKey
  property_count: 3
  slug: ebay-publickey
- name: PublishByInventoryItemGroupRequest
  property_count: 2
  slug: ebay-publish-by-inventory-item-group-request
- name: PublishByInventoryItemGroupRequest
  property_count: 2
  slug: ebay-publishbyinventoryitemgrouprequest
- name: PublishResponse
  property_count: 2
  slug: ebay-publishresponse
- name: PurchasedRate
  property_count: 15
  slug: ebay-purchasedrate
- name: QuerySigningKeysResponse
  property_count: 1
  slug: ebay-query-signing-keys-response
- name: QuerySigningKeysResponse
  property_count: 1
  slug: ebay-querysigningkeysresponse
- name: Rate
  property_count: 14
  slug: ebay-rate
- name: RateTableResponse
  property_count: 1
  slug: ebay-rate-table-response
- name: RateTable
  property_count: 4
  slug: ebay-ratetable
- name: RateTableResponse
  property_count: 1
  slug: ebay-ratetableresponse
- name: RatingAspect
  property_count: 4
  slug: ebay-ratingaspect
- name: RatingAspectDistribution
  property_count: 3
  slug: ebay-ratingaspectdistribution
- name: RatingHistogram
  property_count: 2
  slug: ebay-ratinghistogram
- name: Recipient
  property_count: 2
  slug: ebay-recipient
- name: RecipientAccountReference
  property_count: 2
  slug: ebay-recipientaccountreference
- name: Record
  property_count: 2
  slug: ebay-record
- name: Reference
  property_count: 2
  slug: ebay-reference
- name: Refinement
  property_count: 5
  slug: ebay-refinement
- name: Refund
  property_count: 2
  slug: ebay-refund
- name: RefundItem
  property_count: 3
  slug: ebay-refunditem
- name: Region
  property_count: 2
  slug: ebay-region
- name: RegionalProductCompliancePolicies
  property_count: 1
  slug: ebay-regionalproductcompliancepolicies
- name: RegionalTakeBackPolicies
  property_count: 1
  slug: ebay-regionaltakebackpolicies
- name: RegionSet
  property_count: 2
  slug: ebay-regionset
- name: Regulatory
  property_count: 4
  slug: ebay-regulatory
- name: RelevanceIndicator
  property_count: 1
  slug: ebay-relevanceindicator
- name: Report
  property_count: 7
  slug: ebay-report
- name: ReturnPolicyRequest
  property_count: 13
  slug: ebay-return-policy-request
- name: ReturnPolicyResponse
  property_count: 2
  slug: ebay-return-policy-response
- name: ReturnPolicy
  property_count: 14
  slug: ebay-return-policy
- name: ReturnAddress
  property_count: 9
  slug: ebay-returnaddress
- name: ReturnPolicy
  property_count: 14
  slug: ebay-returnpolicy
- name: ReturnPolicyDetails
  property_count: 6
  slug: ebay-returnpolicydetails
- name: ReturnPolicyRequest
  property_count: 13
  slug: ebay-returnpolicyrequest
- name: ReturnPolicyResponse
  property_count: 7
  slug: ebay-returnpolicyresponse
- name: ReviewRating
  property_count: 3
  slug: ebay-reviewrating
- name: SalesHistoryPagedCollection
  property_count: 8
  slug: ebay-sales-history-paged-collection
- name: SalesTaxJurisdictions
  property_count: 1
  slug: ebay-sales-tax-jurisdictions
- name: SalesTax
  property_count: 4
  slug: ebay-sales-tax
- name: SalesHistoryPagedCollection
  property_count: 8
  slug: ebay-saleshistorypagedcollection
- name: SalesTax
  property_count: 4
  slug: ebay-salestax
- name: SalesTaxBase
  property_count: 2
  slug: ebay-salestaxbase
- name: SalesTaxes
  property_count: 1
  slug: ebay-salestaxes
- name: SalesTaxJurisdiction
  property_count: 1
  slug: ebay-salestaxjurisdiction
- name: SalesTaxJurisdictions
  property_count: 1
  slug: ebay-salestaxjurisdictions
- name: ScheduleTemplateCollection
  property_count: 7
  slug: ebay-schedule-template-collection
- name: ScheduleTemplateResponse
  property_count: 6
  slug: ebay-schedule-template-response
- name: ScheduleTemplateCollection
  property_count: 7
  slug: ebay-scheduletemplatecollection
- name: ScheduleTemplateResponse
  property_count: 6
  slug: ebay-scheduletemplateresponse
- name: SearchByImageRequest
  property_count: 1
  slug: ebay-search-by-image-request
- name: SearchPagedCollection
  property_count: 10
  slug: ebay-search-paged-collection
- name: SearchByImageRequest
  property_count: 1
  slug: ebay-searchbyimagerequest
- name: SearchPagedCollection
  property_count: 10
  slug: ebay-searchpagedcollection
- name: SellerEligibilityMultiProgramResponse
  property_count: 1
  slug: ebay-seller-eligibility-multi-program-response
- name: SellerFundsSummaryResponse
  property_count: 4
  slug: ebay-seller-funds-summary-response
- name: Seller
  property_count: 4
  slug: ebay-seller
- name: SellerActionsToRelease
  property_count: 1
  slug: ebay-selleractionstorelease
- name: SellerCustomPolicy
  property_count: 3
  slug: ebay-sellercustompolicy
- name: SellerDetail
  property_count: 6
  slug: ebay-sellerdetail
- name: SellerEligibilityMultiProgramResponse
  property_count: 1
  slug: ebay-sellereligibilitymultiprogramresponse
- name: SellerEligibilityResponse
  property_count: 3
  slug: ebay-sellereligibilityresponse
- name: SellerFundsSummaryResponse
  property_count: 4
  slug: ebay-sellerfundssummaryresponse
- name: SellerLegalInfo
  property_count: 13
  slug: ebay-sellerlegalinfo
- name: SellingPrivileges
  property_count: 2
  slug: ebay-selling-privileges
- name: SellingLimit
  property_count: 2
  slug: ebay-sellinglimit
- name: SellingPrivileges
  property_count: 2
  slug: ebay-sellingprivileges
- name: ServiceMetricsTask
  property_count: 8
  slug: ebay-service-metrics-task
- name: ServiceMetricsTask
  property_count: 8
  slug: ebay-servicemetricstask
- name: SetFulfillmentPolicyResponse
  property_count: 13
  slug: ebay-set-fulfillment-policy-response
- name: SetPaymentPolicyResponse
  property_count: 11
  slug: ebay-set-payment-policy-response
- name: SetReturnPolicyResponse
  property_count: 15
  slug: ebay-set-return-policy-response
- name: SetFulfillmentPolicyResponse
  property_count: 13
  slug: ebay-setfulfillmentpolicyresponse
- name: SetPaymentPolicyResponse
  property_count: 11
  slug: ebay-setpaymentpolicyresponse
- name: SetReturnPolicyResponse
  property_count: 15
  slug: ebay-setreturnpolicyresponse
- name: Shipment
  property_count: 13
  slug: ebay-shipment
- name: ShipmentCancellation
  property_count: 2
  slug: ebay-shipmentcancellation
- name: ShippingAddressImpl
  property_count: 9
  slug: ebay-shipping-address-impl
- name: ShippingFulfillmentDetails
  property_count: 4
  slug: ebay-shipping-fulfillment-details
- name: ShippingFulfillmentPagedCollection
  property_count: 3
  slug: ebay-shipping-fulfillment-paged-collection
- name: ShippingFulfillment
  property_count: 5
  slug: ebay-shipping-fulfillment
- name: ShippingQuoteRequest
  property_count: 4
  slug: ebay-shipping-quote-request
- name: ShippingQuote
  property_count: 9
  slug: ebay-shipping-quote
- name: ShippingAddress
  property_count: 9
  slug: ebay-shippingaddress
- name: ShippingAddressImpl
  property_count: 9
  slug: ebay-shippingaddressimpl
- name: ShippingCostOverride
  property_count: 5
  slug: ebay-shippingcostoverride
- name: ShippingDetail
  property_count: 4
  slug: ebay-shippingdetail
- name: ShippingFulfillment
  property_count: 5
  slug: ebay-shippingfulfillment
- name: ShippingFulfillmentDetails
  property_count: 4
  slug: ebay-shippingfulfillmentdetails
- name: ShippingFulfillmentPagedCollection
  property_count: 3
  slug: ebay-shippingfulfillmentpagedcollection
- name: ShippingOption
  property_count: 9
  slug: ebay-shippingoption
- name: ShippingOptionSummary
  property_count: 5
  slug: ebay-shippingoptionsummary
- name: ShippingQuote
  property_count: 9
  slug: ebay-shippingquote
- name: ShippingQuoteRequest
  property_count: 4
  slug: ebay-shippingquoterequest
- name: ShippingService
  property_count: 10
  slug: ebay-shippingservice
- name: ShippingStep
  property_count: 4
  slug: ebay-shippingstep
- name: ShipToLocation
  property_count: 2
  slug: ebay-shiptolocation
- name: ShipToLocationAvailability
  property_count: 2
  slug: ebay-shiptolocationavailability
- name: ShipToLocationAvailabilityWithAll
  property_count: 3
  slug: ebay-shiptolocationavailabilitywithall
- name: ShipToLocations
  property_count: 2
  slug: ebay-shiptolocations
- name: ShipToRegion
  property_count: 3
  slug: ebay-shiptoregion
- name: SignalWord
  property_count: 2
  slug: ebay-signalword
- name: SigningKey
  property_count: 7
  slug: ebay-signing-key
- name: SigningKey
  property_count: 7
  slug: ebay-signingkey
- name: SimpleAmount
  property_count: 2
  slug: ebay-simpleamount
- name: SpecialHours
  property_count: 2
  slug: ebay-specialhours
- name: Specification
  property_count: 2
  slug: ebay-specification
- name: StandardsProfile
  property_count: 6
  slug: ebay-standards-profile
- name: StandardsProfile
  property_count: 6
  slug: ebay-standardsprofile
- name: StreamingOutput
  property_count: 0
  slug: ebay-streaming-output
- name: StreamingOutput
  property_count: 0
  slug: ebay-streamingoutput
- name: SubscriptionFilter
  property_count: 5
  slug: ebay-subscription-filter
- name: SubscriptionResponse
  property_count: 5
  slug: ebay-subscription-response
- name: Subscription
  property_count: 5
  slug: ebay-subscription
- name: SubscriptionFilter
  property_count: 5
  slug: ebay-subscriptionfilter
- name: SubscriptionPayloadDetail
  property_count: 3
  slug: ebay-subscriptionpayloaddetail
- name: SubscriptionResponse
  property_count: 5
  slug: ebay-subscriptionresponse
- name: SubscriptionSearchResponse
  property_count: 5
  slug: ebay-subscriptionsearchresponse
- name: SupportedConfiguration
  property_count: 3
  slug: ebay-supportedconfiguration
- name: TargetLocation
  property_count: 2
  slug: ebay-targetlocation
- name: TaskCollection
  property_count: 7
  slug: ebay-task-collection
- name: Task
  property_count: 8
  slug: ebay-task
- name: TaskCollection
  property_count: 7
  slug: ebay-taskcollection
- name: Tax
  property_count: 2
  slug: ebay-tax
- name: TaxAddress
  property_count: 4
  slug: ebay-taxaddress
- name: TaxDetail
  property_count: 3
  slug: ebay-taxdetail
- name: Taxes
  property_count: 6
  slug: ebay-taxes
- name: TaxIdentifier
  property_count: 3
  slug: ebay-taxidentifier
- name: TaxJurisdiction
  property_count: 2
  slug: ebay-taxjurisdiction
- name: Terms
  property_count: 2
  slug: ebay-terms
- name: TimeDuration
  property_count: 2
  slug: ebay-timeduration
- name: Topic
  property_count: 8
  slug: ebay-topic
- name: TopicSearchResponse
  property_count: 5
  slug: ebay-topic-search-response
- name: TopicSearchResponse
  property_count: 5
  slug: ebay-topicsearchresponse
- name: TrackingInfo
  property_count: 2
  slug: ebay-trackinginfo
- name: Transaction
  property_count: 21
  slug: ebay-transaction
- name: TransactionSummaryResponse
  property_count: 36
  slug: ebay-transaction-summary-response
- name: Transactions
  property_count: 7
  slug: ebay-transactions
- name: TransactionSummaryResponse
  property_count: 36
  slug: ebay-transactionsummaryresponse
- name: Transfer
  property_count: 5
  slug: ebay-transfer
- name: TransferDetail
  property_count: 3
  slug: ebay-transferdetail
- name: TranslateRequest
  property_count: 4
  slug: ebay-translate-request
- name: TranslateRequest
  property_count: 4
  slug: ebay-translaterequest
- name: TranslateResponse
  property_count: 3
  slug: ebay-translateresponse
- name: Translation
  property_count: 2
  slug: ebay-translation
- name: TypedNameValue
  property_count: 3
  slug: ebay-typednamevalue
- name: UpdateEvidencePaymentDisputeRequest
  property_count: 4
  slug: ebay-update-evidence-payment-dispute-request
- name: UpdateQuantity
  property_count: 2
  slug: ebay-update-quantity
- name: UpdateShippingOption
  property_count: 2
  slug: ebay-update-shipping-option
- name: UpdateSubscriptionRequest
  property_count: 3
  slug: ebay-update-subscription-request
- name: UpdateUserScheduleRequest
  property_count: 7
  slug: ebay-update-user-schedule-request
- name: UpdateEvidencePaymentDisputeRequest
  property_count: 4
  slug: ebay-updateevidencepaymentdisputerequest
- name: UpdateQuantity
  property_count: 2
  slug: ebay-updatequantity
- name: UpdateShippingOption
  property_count: 2
  slug: ebay-updateshippingoption
- name: UpdateSubscriptionRequest
  property_count: 3
  slug: ebay-updatesubscriptionrequest
- name: UpdateUserScheduleRequest
  property_count: 7
  slug: ebay-updateuserschedulerequest
- name: UploadSummary
  property_count: 2
  slug: ebay-uploadsummary
- name: UserResponse
  property_count: 7
  slug: ebay-user-response
- name: UserScheduleCollection
  property_count: 7
  slug: ebay-user-schedule-collection
- name: UserScheduleResponse
  property_count: 14
  slug: ebay-user-schedule-response
- name: User
  property_count: 2
  slug: ebay-user
- name: UserConsent
  property_count: 1
  slug: ebay-userconsent
- name: UserResponse
  property_count: 7
  slug: ebay-userresponse
- name: UserScheduleCollection
  property_count: 7
  slug: ebay-userschedulecollection
- name: UserScheduleResponse
  property_count: 14
  slug: ebay-userscheduleresponse
- name: Value
  property_count: 2
  slug: ebay-value
- name: ValueConstraint
  property_count: 2
  slug: ebay-valueconstraint
- name: VariationDetails
  property_count: 2
  slug: ebay-variationdetails
- name: VariesBy
  property_count: 2
  slug: ebay-variesby
- name: VatDetail
  property_count: 2
  slug: ebay-vatdetail
- name: Version
  property_count: 2
  slug: ebay-version
- name: Video
  property_count: 11
  slug: ebay-video
- name: Weight
  property_count: 2
  slug: ebay-weight
- name: WithdrawByInventoryItemGroupRequest
  property_count: 2
  slug: ebay-withdrawbyinventoryitemgrouprequest
- name: WithdrawResponse
  property_count: 2
  slug: ebay-withdrawresponse
json_structures:
- name: eBay Structure
  property_count: 0
  slug: ebay-structure
jsonld:
- class_count: 120
  name: Ebay Context
  property_count: 289
  slug: ebay-context
layout: provider
modified: '2026-09-16'
name: eBay
nav: Providers
network: true
overview: 'eBay publishes 25 API contracts, indexed on the [APIs.io](https://apis.io/) network as 64 APIs, including Advertising_eligibility API, Bidding API, Category_tree API, and 61 more. Tagged areas include Auctions, Commerce, Product, Marketplace, and Fortune 500.


  The eBay catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  eBay''s developer surface includes pricing, authentication, getting-started guide, tooling, support, FAQ, engineering blog, and 37 more developer resources.'
plans:
- name: eBay Plans Pricing
  plan_count: 15
  slug: ebay-plans-pricing
- name: eBay Price Estimates
  plan_count: 0
  slug: ebay-price-estimates
press:
- date: ''
  title: eBay Hires Jan Pedersen as Chief Scientist, Artificial ...
  url: https://www.prnewswire.com/news-releases/ebay-hires-jan-pedersen-as-chief-scientist-artificial-intelligence-300597618.html
- date: ''
  title: EBay rolls out conversational AI shopping agent
  url: https://www.customerexperiencedive.com/news/ebay-rolls-out-conversational-ai-shopping-agent/747298/
- date: ''
  title: Artificial intelligence is **leading a resurgence** for eBay's ...
  url: https://www.facebook.com/ABC12WJRT/posts/artificial-intelligence-is-leading-a-resurgence-for-ebays-business/1259964542829855/
- date: ''
  title: Innovation Stories - eBay Inc.
  url: https://innovation.ebayinc.com/stories/
- date: ''
  title: Inside eBay's Quest to Become an AI Leader
  url: https://www.wsj.com/articles/inside-ebays-quest-to-become-an-ai-leader-32e7fa45
random_paper: 17
rate_limits:
- limit_count: 5
  name: eBay Rate Limits
  slug: ebay-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: eBay — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: ebay-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: eBay API Rules
  rule_count: 73
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 16
  slug: ebay-rules
scopes:
- name: eBay Scopes
  scope_count: 27
  slug: ebay-scopes
  summary_line: 27 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 61.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.82
      facet: regulatory
      mean: 15.1
      score: 33.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 56.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.27
  coverage:
    artifact_dirs: 40
    catalog_earned: 87.0
    catalog_earned_first_party: 12.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 31.8
    contract_quality: 75.9
    developer_ergonomics: 62.1
    discoverability: 71.4
    operational_transparency: 50.0
  previous_composite: 61.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 91.5
      derived: 0
      marker_coverage: 47.9
      total: 71
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/ebay/ebay-2026-07-25T212757.png
security:
- kind: authentication
  name: eBay Authentication
  slug: ebay-authentication
  summary_line: oauth2 · 3 schemes
- kind: domain-security
  name: eBay Domain Security
  slug: ebay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: eBay Vulnerability Disclosure
  slug: ebay-vulnerability-disclosure
  summary_line: no policy recorded
skill_count: 3
skills:
- name: ebay-customer-service-metric-task-create-and-get
  slug: ebay-customer-service-metric-task-create-and-get
  url: https://artifacts.apis.io/ebay/skills/ebay-customer-service-metric-task-create-and-get.md
- name: ebay-refund-order
  slug: ebay-refund-order
  url: https://artifacts.apis.io/ebay/skills/ebay-refund-order.md
- name: ebay-shipment-process
  slug: ebay-shipment-process
  url: https://artifacts.apis.io/ebay/skills/ebay-shipment-process.md
slug: ebay
tags:
- Auctions
- Commerce
- Product
- Marketplace
- Fortune 500
website: https://ebay.com
---
