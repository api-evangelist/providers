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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 25.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Northmill Bank's PSD2 third-party-provider interface, covering Account Information Services (AIS) and Confirmation of Available Funds (CBPII/CAF), with request signing via ES256/RS256 key pairs regist
  name: Northmill Bank Open Banking API for TPPs
  slug: northmill-bank-open-banking-api-for-tpps
- baseURL: https://api.moreflo.com
  baseurl_source: declared
  description: The AccountingSettings API from Northmill — 6 operation(s) for accountingsettings.
  name: Northmill Accounting Settings API
  phrasing_intents:
  - id: AccountingSettings_Get
    intent: List VAT account settings for all stores
    question: Which VAT accounts are set up across my stores?
  - id: getV2StoresByExternalStoreIdSettingsAccountingVat
    intent: Get VAT account settings for one store
    question: What VAT accounts are configured for a single store?
  - id: AccountingSettings_GetIncomeAccounts
    intent: List income account settings for all stores
    question: Which income accounts are set up across my stores?
  - id: getV2StoresByExternalStoreIdSettingsAccountingIncome
    intent: Get income account settings for one store
    question: What income accounts are configured for a single store?
  - id: AccountingSettings_GetOtherAccounts
    intent: List other account settings for all stores
    question: Which other accounts are set up across my stores?
  - id: getV2StoresByExternalStoreIdSettingsAccountingOther
    intent: Get other accounting settings
    question: What other settings are configured for a store's accounting?
  phrasing_ops: 6
  slug: northmill-accountingsettings-api
- baseURL: https://api.moreflo.com
  baseurl_source: declared
  description: The Articles API from Northmill — 10 operation(s) for articles.
  name: Northmill Articles API
  phrasing_intents:
  - id: Articles_Get
    intent: List articles across all stores
    question: How do I list every article across all my stores?
  - id: Articles_Update
    intent: Update articles across all stores
    question: How do I update articles across every store at once?
  - id: Articles_Create
    intent: Create articles across all stores
    question: How do I create articles across all my stores?
  - id: getV2StoresByExternalStoreIdArticles
    intent: List articles for one store
    question: How do I list articles for a single store?
  - id: putV2StoresByExternalStoreIdArticles
    intent: Update articles for one store
    question: How do I update articles for a single store?
  - id: postV2StoresByExternalStoreIdArticles
    intent: Create products at a store
    question: How do I add a product to a store's catalog?
  - id: Articles_IncreaseStock
    intent: Increase stock across all stores
    question: How do I increase stock across every store?
  - id: putV2StoresByExternalStoreIdArticlesIncreasestock
    intent: Increase stock for one store
    question: How do I increase stock for a single store?
  phrasing_ops: 14
  slug: northmill-articles-api
- baseURL: https://api.moreflo.com
  baseurl_source: declared
  description: The ArticlesAvailability API from Northmill — 2 operation(s) for articlesavailability.
  name: Northmill Articles Availability API
  phrasing_intents:
  - id: ArticlesAvailability_Get
    intent: List article availability across stores
    question: Which articles are in stock across all stores?
  - id: getV3StoresByExternalStoreIdArticlesAvailabilities
    intent: Get article availability for one store
    question: What stock does a single store have for each article?
  phrasing_ops: 2
  slug: northmill-articlesavailability-api
- baseURL: https://api.moreflo.com
  baseurl_source: declared
  description: The ArticleSets API from Northmill — 4 operation(s) for articlesets.
  name: Northmill Article Sets API
  phrasing_intents:
  - id: ArticleSets_Get
    intent: List article sets across stores
    question: Which article sets exist across all stores?
  - id: ArticleSets_Update
    intent: Update article sets across stores
    question: How do I update article sets for a store I administer?
  - id: ArticleSets_Create
    intent: Create article sets across stores
    question: Can I create a new article set for a store I manage?
  - id: getV2StoresByExternalStoreIdArticlesets
    intent: List article sets for one store
    question: What article sets does a specific store have?
  - id: putV2StoresByExternalStoreIdArticlesets
    intent: Replace a store's article sets
    question: How do I overwrite the list of article sets on a store?
  - id: postV2StoresByExternalStoreIdArticlesets
    intent: Create article sets on a store
    question: How do I add article sets to one specific store in MoreFlo?
  - id: getV2ArticlesetsByArticleNumber
    intent: Get an article set by article number
    question: How do I look up one article set by its article number?
  - id: getV2StoresByExternalStoreIdArticlesetsByArticleNumber
    intent: Get an article set for one store by article number
    question: How do I fetch an article set for a specific store by article number?
  phrasing_ops: 8
  slug: northmill-articlesets-api
- baseURL: https://api.moreflo.com
  baseurl_source: declared
  description: The BookableResourceEventInstances API from Northmill — 2 operation(s) for bookableresourceeventinstances.
  name: Northmill Bookable Resource Event Instances API
  phrasing_intents:
  - id: BookableResourceEventInstances_Get
    intent: List bookable resource event instances across stores
    question: Can I list all bookable resource event instances across every store?
  - id: getV2StoresByExternalStoreIdBookingsResourceeventinsances
    intent: List bookable resource event instances for one store
    question: Can I list bookable resource event instances for a single store?
  phrasing_ops: 2
  slug: northmill-bookableresourceeventinstances-api
- baseURL: https://api.moreflo.com
  baseurl_source: declared
  description: The BookableResources API from Northmill — 2 operation(s) for bookableresources.
  name: Northmill Bookable Resources API
  phrasing_intents:
  - id: BookableResources_Get
    intent: List bookable resources across stores
    question: Which resources can I book across all stores?
  - id: getV2StoresByExternalStoreIdBookingsResources
    intent: List bookable resources for one store
    question: What resources can be booked at a specific store?
  phrasing_ops: 2
  slug: northmill-bookableresources-api
- baseURL: https://api.moreflo.com
  baseurl_source: declared
  description: The BookingOrders API from Northmill — 6 operation(s) for bookingorders.
  name: Northmill Booking Orders API
  phrasing_intents:
  - id: BookingOrders_Get
    intent: List booking orders across stores
    question: How do I pull all booking orders from every store?
  - id: BookingOrders_Update
    intent: Update booking orders across stores
    question: How do I update booking orders across all stores at once?
  - id: BookingOrders_Create
    intent: Create booking orders across stores
    question: How do I create booking orders for all stores in one request?
  - id: getV2StoresByExternalStoreIdBookingorders
    intent: List a store's booking orders
    question: How do I list booking orders for one store?
  - id: putV2StoresByExternalStoreIdBookingorders
    intent: Replace a store's booking orders
    question: How do I overwrite a store's existing booking orders with a new list?
  - id: postV2StoresByExternalStoreIdBookingorders
    intent: Submit new booking orders for a store
    question: How do I submit a batch of new booking orders for one particular store?
  - id: BookingOrders_GetByExternalReference
    intent: Get a booking order by external reference
    question: How do I find a booking order by its external reference?
  - id: getV2StoresByExternalStoreIdBookingordersByExternalReferenceByExternalReference
    intent: Get a store's booking order by external reference
    question: How do I find one order in a single store by external reference?
  phrasing_ops: 10
  slug: northmill-bookingorders-api
- baseURL: https://api.moreflo.com
  baseurl_source: declared
  description: The Brands API from Northmill — 4 operation(s) for brands.
  name: Northmill Brands API
  phrasing_intents:
  - id: Brands_Get
    intent: List all brands
    question: Which brands are configured in my store?
  - id: Brands_Update
    intent: Replace the list of brands
    question: How do I overwrite the whole list of brands?
  - id: Brands_Create
    intent: Create brands
    question: How do I add new brands to the store?
  - id: getV2StoresByExternalStoreIdBrands
    intent: List a store's brands
    question: What brands does a specific store have?
  - id: putV2StoresByExternalStoreIdBrands
    intent: Replace a store's brand list
    question: How do I replace the brands of one store?
  - id: postV2StoresByExternalStoreIdBrands
    intent: Create brands for a store
    question: How do I add brands to a specific store?
  - id: Brands_Delete
    intent: Delete a brand
    question: How do I delete a brand by its ID?
  - id: deleteV2StoresByExternalStoreIdBrandsById
    intent: Delete a brand from a store
    question: How do I delete a brand from one store?
  phrasing_ops: 8
  slug: northmill-brands-api
- baseURL: https://api.moreflo.com
  baseurl_source: declared
  description: The Campaigns API from Northmill — 4 operation(s) for campaigns.
  name: Northmill Campaigns API
  phrasing_intents:
  - id: Campaigns_Get
    intent: List all campaigns
    question: Which campaigns are set up across my stores?
  - id: Campaigns_Update
    intent: Update article sets across all stores
    question: How do I update article sets for every store at once?
  - id: Campaigns_Create
    intent: Create campaigns across all stores
    question: How do I create campaigns for every store at once?
  - id: getV2StoresByExternalStoreIdCampaigns
    intent: List a store's campaigns
    question: What campaigns are set up for one store?
  - id: putV2StoresByExternalStoreIdCampaigns
    intent: Update a store's article sets
    question: How do I update the article sets for one store?
  - id: postV2StoresByExternalStoreIdCampaigns
    intent: Create campaigns for one store
    question: How do I create campaigns for a single store?
  - id: getV2CampaignsById
    intent: Get a campaign
    question: How do I look up one campaign by ID?
  - id: Campaigns_Delete
    intent: Delete a campaign
    question: How do I delete a campaign?
  phrasing_ops: 10
  slug: northmill-campaigns-api
- baseURL: https://api.moreflo.com
  baseurl_source: declared
  description: The CashCards API from Northmill — 2 operation(s) for cashcards.
  name: Northmill Cash Cards API
  phrasing_intents:
  - id: CashCards_Get
    intent: Get the balance on all cash cards
    question: How much money is left on each of my cash cards?
  - id: getV2StoresByExternalStoreIdCashcardsBalance
    intent: Get the balance on a store's cash cards
    question: What is the balance on the cash cards issued to a specific store?
  phrasing_ops: 2
  slug: northmill-cashcards-api
- baseURL: https://api.moreflo.com
  baseurl_source: declared
  description: The CashierUsers API from Northmill — 2 operation(s) for cashierusers.
  name: Northmill Cashier Users API
  phrasing_intents:
  - id: CashierUsers_Get
    intent: List cashier users across stores
    question: Which cashier users exist across all stores?
  - id: CashierUsers_Update
    intent: Update cashier users across stores
    question: How do I update cashier users for a store I administer?
  - id: CashierUsers_Create
    intent: Create cashier users across stores
    question: How do I add a new cashier user to a store?
  - id: getV2StoresByExternalStoreIdCashierusers
    intent: List cashier users for one store
    question: Who are the cashier users for a single store?
  - id: putV2StoresByExternalStoreIdCashierusers
    intent: Update cashier users at a store
    question: How do I change existing cashier users at a store after onboarding?
  - id: postV2StoresByExternalStoreIdCashierusers
    intent: Bulk-create cashier users at a store
    question: How do I onboard many cashier users to a store at once?
  phrasing_ops: 6
  slug: northmill-cashierusers-api
- baseURL: https://api.moreflo.com
  baseurl_source: declared
  description: The Customers API from Northmill — 8 operation(s) for customers.
  name: Northmill Customers API
  phrasing_intents:
  - id: Customers_Update
    intent: Update a customer as multistore admin
    question: Can I update a customer's details through the multistore admin endpoint?
  - id: Customers_Create
    intent: Create a customer as multistore admin
    question: Can I create a new customer through the multistore admin endpoint?
  - id: putV2StoresByExternalStoreIdCustomers
    intent: Update a customer in a store
    question: How do I update a customer record for one of my own stores?
  - id: postV2StoresByExternalStoreIdCustomers
    intent: Create a customer in a store
    question: Can I create a customer record for one of my own stores?
  - id: Customers_Find
    intent: Find a customer
    question: How do I find a customer by email or phone?
  - id: postV2StoresByExternalStoreIdCustomersFind
    intent: Find a customer in a store
    question: How do I find a customer within one specific store?
  - id: Customers_Get
    intent: Get a customer
    question: How do I look up a customer by customer number?
  - id: getV2StoresByExternalStoreIdCustomersGetByCustomerNumber
    intent: Get a customer in a store
    question: How do I look up a customer by number in one of my stores?
  phrasing_ops: 10
  slug: northmill-customers-api
- baseURL: https://api.moreflo.com
  baseurl_source: declared
  description: The Groups API from Northmill — 4 operation(s) for groups.
  name: Northmill Groups API
  phrasing_intents:
  - id: Groups_Get
    intent: List all groups
    question: Which groups exist across my stores?
  - id: Groups_Update
    intent: Replace the list of groups
    question: How do I overwrite the entire list of groups at once?
  - id: Groups_Create
    intent: Create groups
    question: How do I add new groups to the system?
  - id: getV2StoresByExternalStoreIdGroups
    intent: List a store's groups
    question: What groups belong to one of my stores?
  - id: putV2StoresByExternalStoreIdGroups
    intent: Replace a store's group list
    question: How do I replace all groups for one store?
  - id: postV2StoresByExternalStoreIdGroups
    intent: Create groups for a store
    question: How do I add groups to one specific store?
  - id: getV2GroupsById
    intent: Get a group
    question: What are the details of one group?
  - id: Groups_Delete
    intent: Delete a group
    question: How do I delete a group?
  phrasing_ops: 10
  slug: northmill-groups-api
- baseURL: https://api.moreflo.com
  baseurl_source: declared
  description: The Health API from Northmill — 1 operation(s) for health.
  name: Northmill Health API
  phrasing_intents:
  - id: Health_Health
    intent: Check the service health
    question: Is the service up and responding?
  phrasing_ops: 1
  slug: northmill-health-api
- baseURL: https://api.moreflo.com
  baseurl_source: declared
  description: The Locations API from Northmill — 4 operation(s) for locations.
  name: Northmill Locations API
  phrasing_intents:
  - id: Locations_Get
    intent: List all locations
    question: How do I get every store location in my account?
  - id: Locations_Update
    intent: Replace all locations
    question: How do I replace the whole list of locations in one call?
  - id: Locations_Create
    intent: Create locations
    question: How do I add new locations to my account?
  - id: getV2StoresByExternalStoreIdLocations
    intent: List a store's locations
    question: How do I see the locations of one store?
  - id: putV2StoresByExternalStoreIdLocations
    intent: Replace a store's location list
    question: How do I replace all the locations a store is listed against?
  - id: postV2StoresByExternalStoreIdLocations
    intent: Create locations for a store
    question: How do I add locations to one specific store by its external ID?
  - id: Locations_Delete
    intent: Delete a location
    question: How do I delete a single location by its ID?
  - id: deleteV2StoresByExternalStoreIdLocationsById
    intent: Delete a location from a store
    question: How do I delete a location from one specific store?
  phrasing_ops: 8
  slug: northmill-locations-api
- baseURL: https://api.moreflo.com
  baseurl_source: declared
  description: The OnlineSolutions API from Northmill — 10 operation(s) for onlinesolutions.
  name: Northmill Online Solutions API
  phrasing_intents:
  - id: OnlineSolutions_GetOnlinePaymentMethods
    intent: List online payment methods
    question: Which payment methods are available for online orders?
  - id: getV2StoresByExternalStoreIdOnlinePaymentmethods
    intent: List a store's online payment methods
    question: What online payment methods does a specific store accept?
  - id: OnlineSolutions_GetCateringSettings
    intent: Get catering settings
    question: What catering settings are configured for online catering?
  - id: getV2StoresByExternalStoreIdOnlineCateringSettings
    intent: Get a store's catering settings
    question: What catering settings apply to a specific store?
  - id: OnlineSolutions_GetExpressOrderSettings
    intent: Get express order settings
    question: What express order settings are configured for online ordering?
  - id: getV2StoresByExternalStoreIdOnlineExpressorderSettings
    intent: Get a store's express order settings
    question: What express order settings apply to a specific store?
  - id: OnlineSolutions_GetSelfscanSettings
    intent: Get selfscan settings
    question: What selfscan settings are configured for online ordering?
  - id: getV2StoresByExternalStoreIdOnlineSelfscanSettings
    intent: Get a store's selfscan settings
    question: What selfscan settings apply to a specific store?
  phrasing_ops: 10
  slug: northmill-onlinesolutions-api
- baseURL: https://api.moreflo.com
  baseurl_source: declared
  description: The Orders API from Northmill — 6 operation(s) for orders.
  name: Northmill Orders API
  phrasing_intents:
  - id: Orders_Update
    intent: Update a list of orders
    question: How do I update several orders in one request?
  - id: Orders_Create
    intent: Create orders
    question: How do I create new orders?
  - id: putV2StoresByExternalStoreIdOrders
    intent: Sync a batch of orders for a store
    question: How do I push a list of orders into a store's order list at once?
  - id: postV2StoresByExternalStoreIdOrders
    intent: Create orders in a specific store
    question: How do I submit a new batch of orders into one particular store?
  - id: Orders_GetByExternalReference
    intent: Get an order by external reference
    question: How do I look up an order by its external reference?
  - id: getV2StoresByExternalStoreIdOrdersByExternalReferenceByExternalReference
    intent: Get an order by external reference for a store
    question: How do I get an order by external reference for one store?
  - id: Orders_Get
    intent: Get an order by external reference
    question: How do I look up a single order using its external reference?
  - id: getV2StoresByExternalStoreIdOrdersByIdById
    intent: Get a store order by external reference
    question: How do I fetch one order from a multistore account by its external reference?
  phrasing_ops: 8
  slug: northmill-orders-api
- baseURL: https://api.moreflo.com
  baseurl_source: declared
  description: The OrdersV3 API from Northmill — 6 operation(s) for ordersv3.
  name: Northmill Orders V3 API
  phrasing_intents:
  - id: OrdersV3_List
    intent: List orders modified since a date
    question: Which orders have been modified since a given date?
  - id: OrdersV3_Update
    intent: Update a list of orders
    question: How do I update several orders in one request?
  - id: OrdersV3_Create
    intent: Create orders
    question: How do I create new orders?
  - id: getV3StoresByExternalStoreIdOrders
    intent: List a store's orders modified since a date
    question: Which orders does a particular store have?
  - id: putV3StoresByExternalStoreIdOrders
    intent: Update a store's list of orders
    question: How do I update several orders for one store?
  - id: postV3StoresByExternalStoreIdOrders
    intent: Create orders for a store
    question: How do I create orders for a specific store?
  - id: OrdersV3_GetByExternalReference
    intent: Get an order by external reference
    question: How do I look up an order by its external reference?
  - id: getV3StoresByExternalStoreIdOrdersByExternalReferenceByExternalReference
    intent: Get a store order by external reference
    question: How do I fetch one order from a store by external reference?
  phrasing_ops: 10
  slug: northmill-ordersv3-api
- baseURL: https://api.moreflo.com
  baseurl_source: declared
  description: The Receipts API from Northmill — 4 operation(s) for receipts.
  name: Northmill Receipts API
  phrasing_intents:
  - id: Receipts_Get
    intent: Get a receipt
    question: Can I fetch one receipt by its id?
  - id: getV2StoresByExternalStoreIdReceiptsById
    intent: Get a receipt for a multistore admin
    question: How does a multistore admin look up a receipt in one of their stores?
  - id: getV2Receipts
    intent: List receipts
    question: Which receipts were created in MoreFlo after a certain date?
  - id: Receipts_CreateReceipt
    intent: Create a receipt
    question: How do I create a receipt from a cash register?
  - id: getV2StoresByExternalStoreIdReceipts
    intent: List receipts for a multistore admin
    question: How does a multistore admin list receipts across their stores?
  - id: postV2StoresByExternalStoreIdReceipts
    intent: Create a receipt for a multistore admin
    question: How does a multistore admin create a receipt in one of their stores?
  phrasing_ops: 6
  slug: northmill-receipts-api
- baseURL: https://api.moreflo.com
  baseurl_source: declared
  description: The Sales API from Northmill — 2 operation(s) for sales.
  name: Northmill Sales API
  phrasing_intents:
  - id: Sales_Get
    intent: List article sale events across stores
    question: How do I pull all article sale events since a certain date?
  - id: getV2StoresByExternalStoreIdSalesArticles
    intent: List article sale events for one store
    question: How do I get article sale events for a single store?
  phrasing_ops: 2
  slug: northmill-sales-api
- baseURL: https://api.moreflo.com
  baseurl_source: declared
  description: The Settings API from Northmill — 4 operation(s) for settings.
  name: Northmill Settings API
  phrasing_intents:
  - id: Settings_Get
    intent: Get the store settings
    question: What are the default settings for my store?
  - id: getV2StoresByExternalStoreIdSettings
    intent: Get a store's settings
    question: How do I read the settings of one specific store?
  - id: Settings_GetBookingSettings
    intent: Get booking settings for my store
    question: What booking settings does my Northmill store have?
  - id: getV2StoresByExternalStoreIdBookingsSettings
    intent: Get a store's booking settings
    question: Which booking settings apply to a particular store?
  phrasing_ops: 4
  slug: northmill-settings-api
- baseURL: https://api.moreflo.com
  baseurl_source: declared
  description: The Sms API from Northmill — 2 operation(s) for sms.
  name: Northmill Sms API
  phrasing_intents:
  - id: Sms_SendSms
    intent: Send a single SMS to a number
    question: How do I send a one-off text message to a customer's phone number?
  - id: postV2SmsByExternalStoreIdSingle
    intent: Send a single SMS for a store
    question: Can I send an SMS to a store's phone number through my own store ID?
  phrasing_ops: 2
  slug: northmill-sms-api
- baseURL: https://api.moreflo.com
  baseurl_source: declared
  description: The Stores API from Northmill — 2 operation(s) for stores.
  name: Northmill Stores API
  phrasing_intents:
  - id: Stores_Get
    intent: List stores
    question: Which stores are set up in MoreFlo?
  - id: Stores_Create
    intent: Create a store
    question: How do I add a new store with its own username prefix and currency?
  - id: getV2StoresByExternalStoreId
    intent: Get a store by external ID
    question: How do I look up a single store using its external store ID?
  - id: Stores_Update
    intent: Update a store
    question: How do I change the address or currency of an existing store?
  phrasing_ops: 4
  slug: northmill-stores-api
- baseURL: https://api.moreflo.com
  baseurl_source: declared
  description: The Suppliers API from Northmill — 4 operation(s) for suppliers.
  name: Northmill Suppliers API
  phrasing_intents:
  - id: Suppliers_Get
    intent: List all suppliers
    question: Which suppliers are registered in my store?
  - id: Suppliers_Update
    intent: Replace the supplier list
    question: How do I overwrite the whole list of suppliers?
  - id: Suppliers_Create
    intent: Add suppliers
    question: How do I add new suppliers to the account?
  - id: getV2StoresByExternalStoreIdSuppliers
    intent: List a store's suppliers
    question: Which suppliers belong to one of my stores?
  - id: putV2StoresByExternalStoreIdSuppliers
    intent: Replace a store's supplier list
    question: How do I set which suppliers a store works with?
  - id: postV2StoresByExternalStoreIdSuppliers
    intent: Add suppliers to a store
    question: How do I add suppliers to one store?
  - id: Suppliers_Delete
    intent: Delete a supplier
    question: How do I remove a supplier from the account?
  - id: deleteV2StoresByExternalStoreIdSuppliersById
    intent: Delete a store's supplier
    question: How do I remove a supplier from one store?
  phrasing_ops: 8
  slug: northmill-suppliers-api
- baseURL: https://api.moreflo.com
  baseurl_source: declared
  description: The TicketOrders API from Northmill — 6 operation(s) for ticketorders.
  name: Northmill Ticket Orders API
  phrasing_intents:
  - id: TicketOrders_Update
    intent: Update ticket orders for a store
    question: How do I update ticket orders for a single store?
  - id: TicketOrders_Create
    intent: Create ticket orders for a store
    question: How do I create ticket orders for a single store?
  - id: putV2StoresByExternalStoreIdTicketorders
    intent: Replace a store's ticket orders
    question: How do I push a new list of ticket orders into a store?
  - id: postV2StoresByExternalStoreIdTicketorders
    intent: Submit new ticket orders to a store
    question: What do I need to send to submit a batch of ticket orders into a store?
  - id: TicketOrders_GetByExternalReference
    intent: Get a ticket order by external reference
    question: How do I look up a ticket order by its external reference?
  - id: getV2StoresByExternalStoreIdTicketordersByExternalReferenceByExternalReference
    intent: Get a ticket order by external reference for a store
    question: How do I get a ticket order by external reference for one store?
  - id: TicketOrders_Get
    intent: Get a ticket order by its external ID
    question: What does a ticket order look like when I only have its external ID?
  - id: getV2StoresByExternalStoreIdTicketordersByIdById
    intent: Get a ticket order at a store
    question: How do I get a ticket order at a specific store?
  phrasing_ops: 8
  slug: northmill-ticketorders-api
- baseURL: https://api.moreflo.com
  baseurl_source: declared
  description: The Vouchers API from Northmill — 4 operation(s) for vouchers.
  name: Northmill Vouchers API
  phrasing_intents:
  - id: Vouchers_Get
    intent: List vouchers across all stores
    question: Which vouchers have been issued across my stores?
  - id: Vouchers_Update
    intent: Update vouchers across all stores
    question: How do I update vouchers for every store at once?
  - id: Vouchers_Create
    intent: Create vouchers across all stores
    question: How do I create vouchers for all stores?
  - id: getV2StoresByExternalStoreIdVouchers
    intent: List vouchers for one store
    question: What vouchers exist for a single store?
  - id: putV2StoresByExternalStoreIdVouchers
    intent: Update vouchers for one store
    question: How do I update vouchers for a single store?
  - id: postV2StoresByExternalStoreIdVouchers
    intent: Create vouchers for one store
    question: How do I create vouchers for a single store?
  - id: getV2VouchersByIdById
    intent: Get a voucher by ID
    question: How do I look up one voucher by its ID?
  - id: getV2StoresByExternalStoreIdVouchersByIdById
    intent: Get a voucher for one store by ID
    question: How do I fetch a voucher for a single store by ID?
  phrasing_ops: 8
  slug: northmill-vouchers-api
- baseURL: https://api.moreflo.com
  baseurl_source: declared
  description: The WebHookCategories API from Northmill — 2 operation(s) for webhookcategories.
  name: Northmill Web Hook Categories API
  phrasing_intents:
  - id: WebHookCategories_Get
    intent: List webhook categories
    question: Which webhook categories can I subscribe to?
  - id: getV2StoresByExternalStoreIdWebhookcategories
    intent: List a store's webhook categories
    question: What webhook categories does one store subscribe to?
  phrasing_ops: 2
  slug: northmill-webhookcategories-api
- baseURL: https://api.moreflo.com
  baseurl_source: declared
  description: The WebHooks API from Northmill — 4 operation(s) for webhooks.
  name: Northmill Web Hooks API
  phrasing_intents:
  - id: WebHooks_Get
    intent: List webhooks for a multistore admin
    question: How do I list all webhooks across my multistore account?
  - id: WebHooks_Update
    intent: Update webhooks for a multistore admin
    question: How do I update the webhook settings for my multistore account?
  - id: WebHooks_Create
    intent: Create webhooks for a multistore admin
    question: How do I register new webhooks for my multistore account?
  - id: getV2StoresByExternalStoreIdWebhooks
    intent: List a store's webhooks
    question: What webhooks are set up for one of my stores?
  - id: putV2StoresByExternalStoreIdWebhooks
    intent: Update a store's webhooks
    question: How do I change the webhook endpoints for one store?
  - id: postV2StoresByExternalStoreIdWebhooks
    intent: Create webhooks for a store
    question: How do I add a webhook to one store?
  - id: getV2WebhooksById
    intent: Get a webhook
    question: How do I look up one webhook by ID?
  - id: WebHooks_Delete
    intent: Delete a webhook
    question: How do I remove a webhook I no longer need?
  phrasing_ops: 10
  slug: northmill-webhooks-api
- baseURL: https://api.token.io
  baseurl_source: declared
  description: The Account Codes API from Northmill — 4 operation(s) for account codes.
  name: Northmill Account Codes API
  phrasing_intents:
  - id: AccountCodes_Get
    intent: List account codes across stores
    question: What account codes are set up across all my stores?
  - id: AccountCodes_Update
    intent: Update account codes across stores
    question: How do I update account codes for every store at once?
  - id: AccountCodes_Create
    intent: Create account codes across stores
    question: Can I create account codes for all stores in one call?
  - id: getV2StoresByExternalStoreIdAccountcodes
    intent: List a store's account codes
    question: Which bank account codes are set up for a given store?
  - id: putV2StoresByExternalStoreIdAccountcodes
    intent: Update account codes for one store
    question: How do I update account codes for a single store?
  - id: postV2StoresByExternalStoreIdAccountcodes
    intent: Create account codes for one store
    question: Can I create account codes for a single store?
  - id: getV2AccountcodesById
    intent: Get an account code
    question: What are the details of one account code?
  - id: AccountCodes_Delete
    intent: Delete an account code
    question: How do I delete an account code?
  phrasing_ops: 10
  slug: northmill-account-codes-api
- baseURL: https://api.token.io
  baseurl_source: declared
  description: The Service Orders API from Northmill — 4 operation(s) for service orders.
  name: Northmill Service Orders API
  phrasing_intents:
  - id: ServiceOrders_Get
    intent: List service orders across all stores
    question: Can I pull every service order from all stores in one call?
  - id: ServiceOrders_Update
    intent: Update a list of service orders
    question: How do I bulk update service orders for a multistore admin?
  - id: ServiceOrders_Create
    intent: Create service orders
    question: How do I create service orders for a multistore admin?
  - id: getV2StoresByExternalStoreIdServiceorders
    intent: List a store's service orders
    question: Can I list only the service orders for one store?
  - id: putV2StoresByExternalStoreIdServiceorders
    intent: Update a store's service orders
    question: How do I bulk update service orders for a single store?
  - id: postV2StoresByExternalStoreIdServiceorders
    intent: Create a service order
    question: How do I create a service order for a store?
  - id: getV2ServiceordersById
    intent: Get a service order by id
    question: How do I look up one service order by its external id?
  - id: getV2StoresByExternalStoreIdServiceordersById
    intent: Get a store's service order by id
    question: How do I fetch one service order from a specific store?
  phrasing_ops: 8
  slug: northmill-service-orders-api
artifact_total: 42
asyncapis:
- description: ''
  name: Northmill Flo Webhooks
  slug: northmill-flo-webhooks
common:
- group: other
  href: https://artifacts.apis.io/northmill/capabilities/northmill-capability-edges.yml
  title: Northmill Business Capability Map
  type: CapabilityMap
  url: capabilities/northmill-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/northmill/overlays/northmill-flo-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/northmill-flo-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/northmill/security/northmill-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/northmill-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/northmill/security/northmill-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/northmill-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.northmill.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.moreflo.com/swagger/ui/index
- group: docs
  title: ''
  type: APIReference
  url: https://api.moreflo.com/swagger/docs/v2
- group: operate
  title: ''
  type: Support
  url: https://www.northmill.com/se/foretag/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.northmill.com/se/foretag/hjalp/
- group: company
  title: ''
  type: Blog
  url: https://www.northmill.com/se/blogg/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.northmill.com/se/foretag/vara-priser/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.northmill.com/se/foretag/villkor/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.northmill.com/se/integritetspolicy/
- group: start
  title: ''
  type: SignUp
  url: https://www.northmill.com/se/foretag/app/portal/login
- group: operate
  title: ''
  type: StatusPage
  url: https://www.northmill.com/se/foretag/hjalp/uppdateringar/driftstatus/
- group: auth
  title: ''
  type: Compliance
  url: https://www.northmill.com/se-en/about-us/corporate-governance/
- group: auth
  title: ''
  type: Security
  url: https://www.northmill.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/northmill/well-known/northmill-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/northmill-security.txt
- group: agent
  href: https://artifacts.apis.io/northmill/well-known/northmill-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/northmill-well-known.yml
- group: auth
  href: https://artifacts.apis.io/northmill/authentication/northmill-authentication.yml
  title: ''
  type: Authentication
  url: authentication/northmill-authentication.yml
- group: design
  href: https://artifacts.apis.io/northmill/conventions/northmill-conventions.yml
  title: ''
  type: Conventions
  url: conventions/northmill-conventions.yml
- group: design
  href: https://artifacts.apis.io/northmill/conventions/northmill-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/northmill-conventions.yml
- group: design
  href: https://artifacts.apis.io/northmill/conformance/northmill-conformance.yml
  title: ''
  type: Conformance
  url: conformance/northmill-conformance.yml
- group: design
  href: https://artifacts.apis.io/northmill/lifecycle/northmill-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/northmill-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/northmill/changelog/northmill-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/northmill-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/northmill/plans/northmill-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/northmill-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/northmill/rate-limits/northmill-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/northmill-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/northmill/packages/northmill-packages.yml
  title: ''
  type: Packages
  url: packages/northmill-packages.yml
- group: start
  href: https://artifacts.apis.io/northmill/sandbox/northmill-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/northmill-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/northmill/mcp/northmill-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/northmill-mcp.yml
- group: agent
  href: https://artifacts.apis.io/northmill/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/northmill/llms/northmill-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/northmill-llms.txt
- group: other
  href: https://artifacts.apis.io/northmill/privacy/northmill-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/northmill-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/northmill/compliance/northmill-compliance.yml
  title: ''
  type: Attestations
  url: compliance/northmill-compliance.yml
created: '2026-08-26'
description: Northmill Bank AB is a Swedish technology-driven bank, founded in Stockholm in 2006 and licensed by Finansinspektionen in 2019, that serves roughly 600,000 private customers and 2,500 businesses across Sweden, Norway and Finland with savings accounts, cards, personal and business lending, business accounts, Swish and card acquiring. Through its Northmill Flo business unit (formerly MoreFlo, acquired and rebranded) it also ships point-of-sale, booking, checkout and e-commerce products for retail and hospitality merchants. Its public developer surface is the Flo API - a Swagger 2.0 REST contract published at api.moreflo.com with 199 operations over articles, stock, orders, receipts, customers, bookings, campaigns, vouchers, SMS and webhooks - alongside a PSD2 open-banking interface for third-party providers documented under the Northmill Bank brand and delivered on Token.io infrastructure.
finops:
- has_sources: true
  method: derived
  name: Northmill Finops
  primary_unit: ränta
  service_category: ''
  slug: northmill-finops
  template: false
image: https://www.northmill.com/icon.png
layout: provider
modified: '2026-08-26'
name: Northmill
nav: Providers
network: true
overview: 'Northmill publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 31 APIs, including Accounting Settings API, Articles API, Articles Availability API, and 28 more. Tagged areas include Banking, Payments, Point-of-Sale, Retail, and Open Banking.


  The Northmill catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Northmill''s developer surface includes documentation, API reference, support, engineering blog, pricing, signup flow, authentication, and 27 more developer resources.'
plans:
- name: Northmill Plans Pricing
  plan_count: 25
  slug: northmill-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Northmill Rate Limits
  slug: northmill-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Northmill API Rules
  rule_count: 49
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 8
  slug: northmill-rules
score:
  band: strong
  composite: 55.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.55
      facet: regulatory
      mean: 20.4
      score: 30.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.16
  coverage:
    artifact_dirs: 35
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 18.2
    contract_quality: 49.9
    developer_ergonomics: 52.9
    discoverability: 66.1
    operational_transparency: 45.2
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 55.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 30
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 30.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/northmill/northmill-2026-09-02T150801.png
security:
- kind: authentication
  name: Northmill Authentication
  slug: northmill-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Northmill Domain Security
  slug: northmill-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Northmill Vulnerability Disclosure
  slug: northmill-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: northmill-order-lifecycle
  slug: northmill-order-lifecycle
  url: https://artifacts.apis.io/northmill/skills/northmill-order-lifecycle.md
- name: northmill-subscribe-to-receipts
  slug: northmill-subscribe-to-receipts
  url: https://artifacts.apis.io/northmill/skills/northmill-subscribe-to-receipts.md
- name: northmill-sync-catalog-and-stock
  slug: northmill-sync-catalog-and-stock
  url: https://artifacts.apis.io/northmill/skills/northmill-sync-catalog-and-stock.md
slug: northmill
tags:
- Banking
- Payments
- Point-of-Sale
- Retail
- Open Banking
- Sweden
- Fintech
- Webhook
- E-Commerce
- Lending
- Nordic
website: https://www.northmill.com/
---
