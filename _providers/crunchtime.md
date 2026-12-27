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
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    operation_distinctiveness: false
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
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 53
  human_in_the_loop: 0
  name: Crunchtime Agentic Access
  operation_count: 168
  slug: crunchtime-agentic-access
  summary_line: 168 operations · 53 acting
api_count: 4
apis:
- description: The Crunchtime Inventory & Labor API is a REST/JSON web-services API for integrating restaurant back-office data with the Crunchtime platform. It exposes 150+ operations organized by functional area —
  name: Crunchtime Inventory & Labor API
  slug: crunchtime-inventory-labor-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Application User service is used to create and retrieve user profiles where each user is assigned a unique User ID and password for logging in to Enterprise Manager, Net-Chef, or the Teamworx Mana
  name: Crunchtime Application User Service API
  phrasing_intents:
  - id: getAllApplicationUsersV1UsingGET
    intent: List application users in the cruise platform
    question: How do I list application users against the cruise platform v1 API?
  - id: getApplicationUsersByPageV1UsingGET
    intent: List application users page by page (legacy cruise path)
    question: How do I page through application users with the older cruise applicationuser path?
  - id: saveApplicationUsersV1UsingPOST
    intent: Create or update an application user (legacy cruise path)
    question: How do I create a new application user through the older cruise applicationuser path?
  - id: getApplicationuserV1GetAllApplicationUsers
    intent: List application users in the inventory labor platform
    question: How do I list application users against the inventory labor v1 API?
  - id: getApplicationuserV1GetApplicationUsersByPage
    intent: List application users, page by page
    question: How do I list application users page by page?
  - id: postApplicationuserV1SaveApplicationUser
    intent: Create or update an application user
    question: How do I create a new application user?
  phrasing_ops: 6
  slug: crunchtime-application-user-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Authentication Service is allowing to validate user access to a franchisee site using a username and password.
  name: Crunchtime Authentication Service API
  phrasing_intents:
  - id: validateUserUsingPOST
    intent: Validate a user's access to a site
    question: How do I check whether a user can log in to a franchisee site?
  phrasing_ops: 1
  slug: crunchtime-authentication-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: 'The Budgets Service allows you to create and retrieve budgets for each post period at each location. Budget figures for each General Ledger can be entered either as currency values or as percentages. '
  name: Crunchtime Budget Service API
  phrasing_intents:
  - id: getAllBudgetV1UsingGET
    intent: Get all labor budget records for a date
    question: How do I pull every labor budget line for a location on a post date?
  - id: getBudgetByPageV1UsingGET
    intent: Page through labor budget records
    question: Can I fetch budget lines a page at a time?
  - id: saveBudgetUsingPOST
    intent: Create or update labor budget records
    question: How do I create labor budget lines for a location?
  phrasing_ops: 3
  slug: crunchtime-budget-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Category Service allows you to create and retrieve product categories.
  name: Crunchtime Category Service API
  phrasing_intents:
  - id: getAllCategoryV1UsingGET
    intent: List labor categories
    question: What labor categories are set up in Enterprise Manager?
  - id: getCategoryByPageV1UsingGET
    intent: List labor categories page by page
    question: Can I page through labor categories?
  - id: saveCategoryUsingPOST
    intent: Save a labor category
    question: How do I add a new labor category?
  phrasing_ops: 3
  slug: crunchtime-category-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Check Menu Mix Service allows for the import of Check and Item based data from the POS system in order to deplete inventory according to the Recipe configuration in Enterprise Manager. The get cal
  name: Crunchtime Check Menu Mix Service API
  phrasing_intents:
  - id: getAllCheckMenuMixRecordsV1UsingGET
    intent: Get all check-level menu mix sales
    question: How do I pull every recipe-level menu mix sale for a location on a date?
  - id: getCheckMenuMixRecordsByPageV1UsingGET
    intent: Page through check-level menu mix sales
    question: Can I fetch menu mix sales in pages of a fixed size?
  - id: saveCheckMenuMixRecordsV1UsingPOST
    intent: Create or update a menu mix item
    question: How do I create a new menu mix item?
  phrasing_ops: 3
  slug: crunchtime-check-menu-mix-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Commissary Order Service allows you to retrieve commissary orders.
  name: Crunchtime Commissary Order Service API
  phrasing_intents:
  - id: getAllCommissaryOrdersV1UsingGET
    intent: List all commissary orders
    question: What commissary orders have been placed across all locations?
  - id: getCommissaryorderV1GetCommissaryOrdersByPage
    intent: List commissary orders page by page
    question: Can I page through commissary orders instead of loading them all?
  phrasing_ops: 2
  slug: crunchtime-commissary-order-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Company Product Service allows you to create and retrieve the global, above store list of products that can be used elsewhere in the application, including recipe components (see the Recipe Enhanc
  name: Crunchtime Company Product Enhanced Service API
  phrasing_intents:
  - id: getAllCompanyProductsEnhancedV1UsingGET
    intent: List company products (cruise API)
    question: How do I list all company products through the cruise platform API?
  - id: getCompanyProductsEnhancedByPageV1UsingGET
    intent: List company products page by page (cruise API)
    question: How do I page through company products with the cruise platform API?
  - id: saveCompanyProductEnhancedV1UsingPOST
    intent: Create or update a company product (cruise API)
    question: How do I create a company product through the cruise platform API?
  - id: getCompanyproductV1GetAllCompanyProductsEnhanced
    intent: Search company products (companyproduct API)
    question: How do I find a company product by name on the companyproduct API?
  - id: getCompanyproductV1GetCompanyProductsEnhancedByPage
    intent: Search company products page by page (companyproduct API)
    question: How do I page through company products by name on the companyproduct API?
  - id: postCompanyproductV1SaveCompanyProductsEnhanced
    intent: Create or update a company product (companyproduct API)
    question: How do I create a company product through the companyproduct API?
  phrasing_ops: 6
  slug: crunchtime-company-product-enhanced-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Confirm Receipt Standard Service allows you to create and retrieve confirmation receipts.
  name: Crunchtime Confirm Receipt Standard Service API
  phrasing_intents:
  - id: getAllConfirmReceiptStandardV1UsingGET
    intent: List confirm receipt records
    question: How do I list all confirm receipt records for a vendor?
  - id: getConfirmReceiptStandardByPageV1UsingGET
    intent: List confirm receipts page by page
    question: How do I page through confirm receipt records?
  - id: saveConfirmReceiptStandardUsingPOST
    intent: Save confirm receipt details
    question: How do I save a confirm receipt record?
  phrasing_ops: 3
  slug: crunchtime-confirm-receipt-standard-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Currency Ratios Service is used to enter the exchange rates that will to convert monetary values from one currency to another. The "toCurrencyCode" is equal to the base currency in Enterprise Mana
  name: Crunchtime Currency Ratio Service API
  phrasing_intents:
  - id: getAllCurrencyRatioV1UsingGET_1
    intent: List currency exchange ratios (cruise)
    question: What exchange rate is set between two currencies on the cruise site?
  - id: getCurrencyRatioByPageV1UsingGET_1
    intent: Get currency ratios between two currencies
    question: What is the exchange rate between two currencies for a location?
  - id: saveCurrencyRatioUsingPOST_1
    intent: Create or update a cruise currency ratio
    question: How do I set an exchange rate for a location on the cruise site?
  - id: getAllCurrencyRatioV1UsingGET
    intent: Get a single currency ratio
    question: What is the current exchange rate between two currencies?
  - id: getCurrencyRatioByPageV1UsingGET
    intent: Page through currency ratios
    question: How do I page through exchange rates when there are many?
  - id: saveCurrencyRatioUsingPOST
    intent: Record or update a currency exchange rate
    question: How do I record a new currency exchange rate?
  phrasing_ops: 6
  slug: crunchtime-currency-ratio-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Customer Order Enhanced service allows you to create and retrieve customer orders.
  name: Crunchtime Customer Order Enhanced Service API
  phrasing_intents:
  - id: getAllCustomerOrderEnhancedV1UsingGET
    intent: List customer orders with enhanced details
    question: Can I pull every customer order with its enhanced details for a location?
  - id: getCustomerorderenhancedV1GetCustomerOrderEnhancedByPage
    intent: List customer orders page by page
    question: Can I page through customer orders with enhanced details?
  - id: saveCustomerOrderEnhancedUsingPOST
    intent: Create or update a customer order
    question: How do I create a new customer order entry?
  phrasing_ops: 3
  slug: crunchtime-customer-order-enhanced-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Customer Service can be used to create a “Customer” that is an establishment or outlet to which a Crunchtime Location sells or distributes products and/or produced Recipe items. It may be an outle
  name: Crunchtime Customer Service API
  phrasing_intents:
  - id: getAllCustomerRecordsV1UsingGET
    intent: List cruise customer accounts (cruise API)
    question: How do I list all customer accounts in the cruise platform?
  - id: getCustomerRecordsByPageV1UsingGET
    intent: List cruise customers page by page (cruise API)
    question: How do I page through cruise customers with the cruise API?
  - id: saveCustomerRecordsUsingPOST
    intent: Create or update a cruise customer (cruise API)
    question: How do I create a new customer account in the cruise platform?
  - id: getCustomerV1GetAllCustomers
    intent: List customer accounts (customer API)
    question: How do I list all customer accounts with the customer API?
  - id: getCustomerV1GetCustomersByPage
    intent: List customer accounts page by page (customer API)
    question: How do I page through customer accounts with the customer API?
  - id: postCustomerV1SaveCustomers
    intent: Create or update a customer account (customer API)
    question: How do I create a customer account with the customer API?
  phrasing_ops: 6
  slug: crunchtime-customer-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Daily Prep Service allows you to create, update, finalize, cancel, or retrieve daily prep transactions.
  name: Crunchtime Daily Prep Service API
  phrasing_intents:
  - id: getAllDailyPrepsV1UsingGET
    intent: List daily prep transactions
    question: What daily prep transactions exist for a location?
  - id: getDailyPrepsByPageV1UsingGET
    intent: List daily preps page by page
    question: Can I page through daily prep transactions?
  - id: saveDailyPrepsUsingPOST
    intent: Create, update, finalize or cancel daily preps
    question: How do I create daily prep transactions for a location?
  phrasing_ops: 3
  slug: crunchtime-daily-prep-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Electronic Invoice service enables you to upload e-invoice data into Crunchtime.
  name: Crunchtime Electronic Invoice Service API
  phrasing_intents:
  - id: saveElectronicInvoiceUsingPOST
    intent: Upload an e-invoice for vendor orders
    question: How do I upload an electronic invoice for a vendor order?
  phrasing_ops: 1
  slug: crunchtime-electronic-invoice-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Employee Service combines what used to be three Crunchtime Data Pump (CDP) imports into one API call with multiple arrays. The Employee Service is used to create or review an employee in Crunchtim
  name: Crunchtime Employee Service API
  phrasing_intents:
  - id: getEmployeeV1UsingGET
    intent: Get one employee's details
    question: How do I look up a single employee's details by employee number and site?
  - id: getEmployeeNumbersV1UsingGET
    intent: List employee numbers at a location
    question: Which employee numbers are assigned to a given location?
  - id: getEmployeesByPageV1UsingGET
    intent: List employees at a location
    question: How do I page through all employees at a location?
  - id: getSchedulesV1UsingGET
    intent: List employee schedules
    question: What schedules are assigned to employees at a location?
  - id: saveEmployeeV1UsingPOST
    intent: Create or update an employee
    question: How do I add a new employee to the system?
  phrasing_ops: 5
  slug: crunchtime-employee-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The General Ledger services allows the Crunchtime applications to be aligned with the company’s accounting and bookkeeping systems. General Ledger codes and descriptions are associated with P&L groupi
  name: Crunchtime General Ledger Service API
  phrasing_intents:
  - id: getAllGeneralLedgersV1UsingGET
    intent: List general ledger entries (cruise)
    question: Can I pull all general ledger entries from the cruise platform?
  - id: saveGeneralLedgerV1UsingPOST
    intent: Save general ledger entries (cruise)
    question: How do I create or update a general ledger entry on the cruise platform?
  - id: getGeneralledgerV1GetAllGeneralLedgers
    intent: List general ledger entries (inventory)
    question: Can I list general ledger entries from the inventory and labor system?
  - id: postGeneralledgerV1SaveGeneralLedger
    intent: Save general ledger entries (inventory)
    question: How do I create or update a general ledger entry in the inventory and labor system?
  phrasing_ops: 4
  slug: crunchtime-general-ledger-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Hierarchy Service is used to group locations together for reporting purposes. For example, if the company is a national restaurant chain divided into six regions, setting up the hierarchy configur
  name: Crunchtime Hierarchy Service API
  phrasing_intents:
  - id: getHierarchiesV1UsingGET
    intent: List hierarchies (v1)
    question: What hierarchy types exist in the v1 cruise hierarchy service?
  - id: getHierarchyDetailsV1UsingGET
    intent: Get a hierarchy's details (v1)
    question: What does a single hierarchy type contain in the v1 cruise service?
  - id: saveHierarchyV1UsingPOST
    intent: Create, update or delete a hierarchy (v1)
    question: How do I create a new hierarchy with the v1 cruise service?
  - id: getHierarchiesV2UsingGET
    intent: List hierarchies (v2)
    question: What hierarchy types are available in the v2 hierarchy service?
  - id: getHierarchyDetailsV2UsingGET
    intent: Get a hierarchy's details (v2)
    question: What does a specific hierarchy type contain in the v2 service?
  - id: saveHierarchyV2UsingPOST
    intent: Create, update or delete a hierarchy (v2)
    question: How do I create a hierarchy with the v2 service?
  phrasing_ops: 6
  slug: crunchtime-hierarchy-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: 'The Inventory Service combines a series of get and post calls used to update and review the quantity and value of a location stock on hand including: -Inventory Adjustments (Waste) -Value Adjustments '
  name: Crunchtime Inventory Service API
  phrasing_intents:
  - id: getAllInventoryAdjustmentV1UsingGET
    intent: List waste transactions for a date and location
    question: How do I see all waste transactions recorded at a location on a given day?
  - id: getInventoryAdjustmentByPageV1UsingGET
    intent: List waste transaction adjustments by date
    question: How do I pull inventory waste transactions for a location on a given date?
  - id: saveInventoryAdjustmentUsingPOST
    intent: Record a waste transaction
    question: How do I record a waste transaction for a product?
  - id: getAllInventoryValueAdjustmentV1UsingGET
    intent: List inventory value adjustments for a date and location
    question: How do I see all inventory value adjustments recorded at a location?
  - id: getInventoryValueAdjustmentByPageV1UsingGET
    intent: Page through waste adjustments by date and location
    question: Can I get inventory value adjustments one page at a time for a location?
  - id: saveInventoryValueAdjustmentUsingPOST
    intent: Record an inventory value adjustment
    question: How do I record an inventory value adjustment?
  - id: getAllPhysicalInventoryStandardUsingGET
    intent: List physical inventory counts for a date and location
    question: How do I see the physical count of a product at a location?
  - id: getPhysicalInventoryStandardByPageV1UsingGET
    intent: List inventory counts by date
    question: How do I get the recorded physical counts for all products on a date?
  phrasing_ops: 21
  slug: crunchtime-inventory-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Location Product Pricing Service API from Crunchtime — 6 operation(s) for location product pricing service.
  name: Crunchtime Location Product Pricing Service API
  phrasing_intents:
  - id: getAllLocationProductPricingV1UsingGET
    intent: Get product pricing for a location (cruise)
    question: How do I get the price of every product at one location on the cruise platform?
  - id: getLocationProductPricingByPageV1UsingGET
    intent: Get product pricing for a location, paginated (cruise)
    question: Can I page through a location's product pricing on the cruise platform?
  - id: saveLocationProductPricingUsingPOST
    intent: Set or update a product's price at a location (cruise)
    question: How do I set a product's price at a location on the cruise platform?
  - id: getLocationproductpricingV1GetAllLocationProductPricing
    intent: Get product pricing for all locations
    question: Can I pull every product price across all my locations at once?
  - id: getLocationproductpricingV1GetLocationProductPricingByPage
    intent: List a location's product pricing
    question: What are the current prices of products at one location?
  - id: postLocationproductpricingV1SaveLocationProductPricing
    intent: Set or update a product price at a location
    question: How do I set a new price for a product at one location?
  phrasing_ops: 6
  slug: crunchtime-location-product-pricing-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: 'The Locations Service allows you to review and configure general information about each location (restaurant, venue etc.) such as the address and phone number, as well as detailed preference settings '
  name: Crunchtime Location Service API
  phrasing_intents:
  - id: getAllLocationsV1UsingGET
    intent: List all locations (cruise API)
    question: How do I get every location from the cruise location service?
  - id: getLocationsByPageV1UsingGET
    intent: List locations page by page (cruise API)
    question: How do I page through locations with the cruise location service?
  - id: saveLocationV1UsingPOST
    intent: Create or update a location (cruise API)
    question: How do I create a new location with the cruise location service?
  - id: getLocationV1GetAllLocations
    intent: List all locations (legacy location API)
    question: How do I get every location from the legacy location service?
  - id: getLocationV1GetLocationsByPage
    intent: List locations page by page (legacy location API)
    question: How do I page through locations with the legacy location service?
  - id: postLocationV1SaveLocation
    intent: Create or update a location (legacy location API)
    question: How do I create a new location with the legacy location service?
  phrasing_ops: 6
  slug: crunchtime-location-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Nutrition Service is used to create and retrieve data for Nutrition Product records.
  name: Crunchtime Nutrition Service API
  phrasing_intents:
  - id: getAllNutritionV1UsingGET
    intent: List all nutrition records
    question: How do I get every nutrition record on a site?
  - id: getNutritionByPageV1UsingGET
    intent: List nutrition records page by page
    question: Can I page through nutrition records with a page size?
  - id: saveNutritionUsingPOST
    intent: Create or update nutrition records
    question: How do I save a new nutrition record for a menu item?
  phrasing_ops: 3
  slug: crunchtime-nutrition-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Package Type Service offers a way to create, update, and retrieve package type entries.
  name: Crunchtime Package Type Service API
  phrasing_intents:
  - id: getAllPackageTypesV2UsingGET
    intent: List package types
    question: Which package types exist in Enterprise Manager?
  - id: getPackageTypesByPageV2UsingGET
    intent: List package types page by page
    question: Can I page through package types?
  - id: savePackageTypesV2UsingPOST
    intent: Create or update package types
    question: How do I create a new package type?
  phrasing_ops: 3
  slug: crunchtime-package-type-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Purchase by Invoice Service is used to create and retrieve purchasing data that is not directly associated with products. Typically this Service is used to record expenses for services, like month
  name: Crunchtime Pbi Service API
  phrasing_intents:
  - id: getAllPbisV2UsingGET
    intent: List purchase by invoice records for an invoice date
    question: How do I pull all purchase by invoice records for a given invoice date?
  - id: getAttachmentsByPageV2
    intent: List purchase by invoice attachments
    question: Can I list purchase by invoice attachments for a vendor invoice number?
  - id: getAllPbisByPageV2UsingGET
    intent: List purchase by invoice records for an invoice date (paged)
    question: How do I page through PBI records for an invoice date?
  - id: savePbiV2UsingPOST
    intent: Create or update a purchase by invoice record
    question: How do I create a new purchase by invoice record?
  phrasing_ops: 4
  slug: crunchtime-pbi-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Projected Consumption service is used to get Consumption data that has been systematically calculated based on a Location's Suggested Order configuration, or post Projected Consumption, overriding
  name: Crunchtime Projected Consumption Service API
  phrasing_intents:
  - id: getAllProjectedConsumptionV1UsingGET
    intent: List projected consumption for a date
    question: What did a location project for consumption on a given date?
  - id: getProjectedConsumptionByPageV1UsingGET
    intent: Page through projected consumption entries
    question: How do I fetch projected consumption entries a page at a time?
  - id: saveProjectedConsumptionUsingPOST
    intent: Create or update projected consumption
    question: How do I record a projected consumption entry for a location?
  - id: getProjectedconsumptionV1GetAllProjectedConsumption
    intent: List projected consumption for a date
    question: What consumption did a store forecast for each item on a specific day?
  - id: getProjectedconsumptionV1GetProjectedConsumptionByPage
    intent: Get projected consumption by page
    question: Can I page through projected consumption results a few records at a time?
  - id: postProjectedconsumptionV1SaveProjectedConsumption
    intent: Create or update projected consumption
    question: Where do I submit new projected consumption figures for a store?
  phrasing_ops: 6
  slug: crunchtime-projected-consumption-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Purchase Order Service allows you to create and retrieve vendor order records.
  name: Crunchtime Purchase Order Service API
  phrasing_intents:
  - id: getAllPurchaseOrdersV1UsingGET
    intent: List all vendor purchase orders
    question: Which purchase orders have been submitted to vendors?
  - id: getAttachmentsByPageV1UsingGET
    intent: List purchase order attachments
    question: Where can I find the supporting documents attached to a purchase order?
  - id: getPurchaseOrdersByPageV1UsingGET
    intent: List purchase orders page by page
    question: How do I page through purchase orders when there are too many to return in one call?
  - id: savePurchaseOrdersUsingPOST
    intent: Save purchase order rows
    question: How do I submit a batch of purchase order lines to a location?
  phrasing_ops: 4
  slug: crunchtime-purchase-order-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Recipe Service is used to create or extract recipe data including the header and component details. Recipes are created in Crunchtime for the purpose of inventory depletion. They are used to deple
  name: Crunchtime Recipe Enhanced Service API
  phrasing_intents:
  - id: getAllRecipesEnhancedV1UsingGET_1
    intent: List all recipes (v1)
    question: How do I get every recipe from the v1 recipe service?
  - id: getRecipesEnhancedByPageV1UsingGET_1
    intent: Get recipes page by page (v1)
    question: How do I fetch recipes one page at a time with v1?
  - id: saveRecipesUsingPOST_1
    intent: Create or update a recipe (v1)
    question: How do I create a new recipe with the v1 recipe service?
  - id: getAllRecipesEnhancedV2UsingGET
    intent: List all recipes (v2)
    question: How do I list every recipe with the v2 recipe service?
  - id: getRecipesEnhancedByPageV2UsingGET
    intent: Get recipes page by page (v2)
    question: How do I page through recipes with the v2 service?
  - id: saveRecipesV2UsingPOST
    intent: Create or update a recipe (v2)
    question: How do I create a recipe with the v2 recipe service?
  phrasing_ops: 6
  slug: crunchtime-recipe-enhanced-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Recipe Location Service allows you to create and retrieve location specific recipes.
  name: Crunchtime Recipe Location Service API
  phrasing_intents:
  - id: getAllRecipeLocationV1UsingGET
    intent: List recipe locations at a location
    question: Which recipes are available at a specific location?
  - id: getRecipeLocationByPageV1UsingGET
    intent: List recipe locations page by page
    question: Can I page through recipe locations at a location?
  - id: saveRecipeLocationUsingPOST
    intent: Save a recipe location
    question: How do I save the location where a recipe is cooked?
  phrasing_ops: 3
  slug: crunchtime-recipe-location-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Sales Forecasts Service can be used to ensure that Sales Forecasting data aligns between Crunchtime and other systems. You can use the service to get Forecast data that has been systematically cal
  name: Crunchtime Sales Forecast Service API
  phrasing_intents:
  - id: get15MinutesSalesForecastV1UsingGET
    intent: Get a 15-minute sales forecast
    question: What does the 15-minute sales forecast look like for a location?
  - id: get15MinutesSalesForecastByPageV1UsingGET
    intent: Get a 15-minute forecast page by page
    question: Can I page through the 15-minute sales forecast?
  - id: save15MinutesSalesForecastUsingPOST
    intent: Save a 15-minute sales forecast
    question: How do I save a 15-minute sales forecast?
  - id: getDailySalesForecastV1UsingGET
    intent: Get a daily sales forecast
    question: What does the daily sales forecast look like for a location?
  - id: getDailySalesForecastByPageV1UsingGET
    intent: Get a daily forecast page by page
    question: Can I page through the daily sales forecast?
  - id: saveDailySalesForecastUsingPOST
    intent: Save a daily sales forecast
    question: How do I save my daily sales forecast for each location?
  - id: getHourlySalesForecastV1UsingGET
    intent: Get an hourly sales forecast
    question: What does the hourly sales forecast look like for a location?
  - id: getHourlySalesForecastByPageV1UsingGET
    intent: Get hourly sales forecast one page at a time
    question: How do I pull hourly sales forecast data for one location?
  phrasing_ops: 9
  slug: crunchtime-sales-forecast-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: 'The Sales Mix Service is used to align Crunchtime with Daily Sales Information generated in a PointofSale system. The data includes: Sales, Sales Tax, Paid Outs, Non Cash Media, Comps and Discounts an'
  name: Crunchtime Sales Mix Service API
  phrasing_intents:
  - id: getAllSalesMixRecordsV1UsingGET
    intent: Get summarized sales mix data for a location
    question: How do I pull the summarized sales mix by GL for a location on a date?
  - id: getSalesMixRecordsByPageV1UsingGET
    intent: Get paginated sales mix data for a location
    question: Can I page through a location's sales mix data?
  - id: saveSalesMixRecordUsingPOST
    intent: Create or update a sales mix entry
    question: How do I create a new sales mix entry for a location?
  phrasing_ops: 3
  slug: crunchtime-sales-mix-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Scheduled Export service is an API that Crunchtime customers can use to download export files that have been generated via Scheduled Events in Enterprise Manager and convert the file content to JS
  name: Crunchtime Scheduled Export Service API
  phrasing_intents:
  - id: downloadScheduledExportsV1UsingGET
    intent: Download a scheduled export (v1)
    question: How do I download a scheduled export file using the v1 endpoint?
  - id: getAllScheduledExportsV1UsingGET
    intent: List scheduled exports (v1)
    question: Which scheduled exports are waiting to be downloaded?
  - id: markScheduledExportsV1UsingPUT
    intent: Mark a scheduled export as downloaded (v1)
    question: How do I mark a scheduled export as downloaded using the v1 endpoint?
  - id: getScheduledexportV1DownloadScheduledExport
    intent: Download a scheduled export file
    question: How do I download a scheduled export file by batch number and extract history?
  - id: getScheduledexportV1GetAllScheduledExports
    intent: List scheduled exports (legacy v1)
    question: Which scheduled exports exist under the legacy v1 path?
  - id: putScheduledexportV1MarkScheduledExport
    intent: Mark a scheduled export as processed
    question: How do I tell Crunchtime the scheduled export completed successfully?
  - id: downloadScheduledExportsV2UsingGET
    intent: Download a scheduled export (v2)
    question: How do I download a scheduled export with the v2 endpoint?
  phrasing_ops: 7
  slug: crunchtime-scheduled-export-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Storage Location service offers viewing and managing data associated with primary and secondary storage locations.
  name: Crunchtime Storage Location Service API
  phrasing_intents:
  - id: getAllStorageLocationV1UsingGET
    intent: List storage locations for a location
    question: Which storage locations are set up for a prep station at my location?
  - id: getStorageLocationByPageV1UsingGET
    intent: List storage locations for a prep station
    question: What storage locations are assigned to a prep station?
  - id: saveStorageLocationUsingPOST
    intent: Save a storage location
    question: How do I save a new storage location for a location?
  phrasing_ops: 3
  slug: crunchtime-storage-location-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Supplemental Wage Service allows you to get or post Lump Sum or Hourly values to individual employees/positions for various supplemental earnings, such as tip sharing, vacation pay, sick pay, jury
  name: Crunchtime Supplemental Wage Service API
  phrasing_intents:
  - id: getAllSupplementalWageRecordsV1UsingGET
    intent: Get supplemental wages for a location
    question: How do I pull all supplemental wage entries for a location on a labor date?
  - id: getSupplementalWageRecordsByPageUsingGET
    intent: List supplemental wages page by page
    question: Can I page through supplemental wages for a labor date?
  - id: saveSupplementalWageRecordsUsingPOST
    intent: Create a supplemental wage entry
    question: How do I add a supplemental wage for a labor date at a location?
  phrasing_ops: 3
  slug: crunchtime-supplemental-wage-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Time Clock Enhanced service allows you to get or post employee time clock records that typically come from an external payroll or POS system. The post call will contain the original time punch dat
  name: Crunchtime Time Clock Enhanced Service API
  phrasing_intents:
  - id: getAllTimeClockEnhancedRecordsV1UsingGET
    intent: Get time clock records for a date
    question: How do I pull employee time clock records for a single labor date?
  - id: getTimeClockEnhancedRecordsByPageV1UsingGET
    intent: Page through time clock records
    question: Can I fetch time clock records a page at a time?
  - id: saveTimeClockEnhancedRecordsUsingPOST
    intent: Create or update a time clock entry
    question: How do I record an employee's clock-in or clock-out time?
  phrasing_ops: 3
  slug: crunchtime-time-clock-enhanced-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The User Defined Attributes (UDA) Service allows for the retrieval of the location and vendor User-Defined Attributes (UDAs). Location UDAs can be configured at the corporate level or specific to a pa
  name: Crunchtime Uda Service API
  phrasing_intents:
  - id: getUdaLocationsUsingGET
    intent: List UDA locations
    question: Which UDA locations are set up for labor and inventory?
  - id: getUdaVendorsUsingGET
    intent: List UDA vendors
    question: What vendors are configured for UDA labor and inventory?
  phrasing_ops: 2
  slug: crunchtime-uda-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Vendor Location Service enables for quick setup of vendor locations for companies with large amounts of locationspecific information per vendor, such as payment terms, order minimums, email addres
  name: Crunchtime Vendor Location Service API
  phrasing_intents:
  - id: getAllVendorLocationV1UsingGET
    intent: List vendor locations (cruise API)
    question: Which vendors have a location record in the cruise platform?
  - id: getVendorLocationByPageV1UsingGET
    intent: List vendor locations page by page (cruise API)
    question: How do I page through vendor locations in the cruise platform?
  - id: saveVendorLocationV1UsingPOST
    intent: Create or update a vendor location (cruise API)
    question: How do I add a vendor location record to the cruise platform?
  - id: getVendorlocationV1GetAllVendorLocation
    intent: List vendor locations (inventory API)
    question: Which vendors have a location record in the inventory system?
  - id: getVendorlocationV1GetVendorLocationByPage
    intent: List vendor locations page by page (inventory API)
    question: How do I page through vendor locations in the inventory system?
  - id: postVendorlocationV1SaveVendorLocation
    intent: Create or update a vendor location (inventory API)
    question: How do I add a vendor location record to the inventory system?
  phrasing_ops: 6
  slug: crunchtime-vendor-location-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Vendor Payment service allows you to create and retrieve payment information that typically comes from an Accounts Payable system. The Post call will update reconciled Vendor Orders and Purchase b
  name: Crunchtime Vendor Payment Service API
  phrasing_intents:
  - id: getAllVendorPaymentV1UsingGET
    intent: List vendor payments
    question: How do I list all vendor payments for a location?
  - id: getVendorPaymentByPageV1UsingGET
    intent: List vendor payments page by page
    question: How do I page through vendor payments?
  - id: saveVendorPaymentUsingPOST
    intent: Save vendor payment details
    question: How do I save a vendor payment for an inventory or labor transaction?
  phrasing_ops: 3
  slug: crunchtime-vendor-payment-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: Project Read Me - API Descriptions (SOURCE OF TRUTH) Project Read Me - API Descriptions (SOURCE OF TRUTH) 100% 10 Vendor Product Pricing Service 1 of 2 B22 Vendor Product Pricing Service [<<glossary:B
  name: Crunchtime Vendor Product Pricing Service API
  phrasing_intents:
  - id: getAllVendorProductPricingV1UsingGET
    intent: List all vendor product pricing
    question: What vendor product pricing is available across the whole site?
  - id: getVendorProductPricingByPageV1UsingGET
    intent: List vendor product pricing in pages
    question: Can I page through vendor product pricing when there are too many to return in one call?
  phrasing_ops: 2
  slug: crunchtime-vendor-product-pricing-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Vendor Service is used to create/review records of all Vendors that can be used to record expenses in Crunchtime. Typically, a third-party system is the system of record for Vendors and vendor dat
  name: Crunchtime Vendor Service API
  phrasing_intents:
  - id: getAllVendorsV1UsingGET
    intent: List vendors from the cruise platform
    question: Which vendors are on the cruise platform?
  - id: saveVendorV1UsingPOST
    intent: Create or update vendors on the cruise platform
    question: How do I add a new vendor to the cruise platform?
  - id: getVendorV1GetAllVendors
    intent: List all vendors
    question: What vendors exist across all sites?
  - id: postVendorV1SaveVendor
    intent: Create or update vendors
    question: How do I create or update vendors through the vendor endpoint?
  phrasing_ops: 4
  slug: crunchtime-vendor-service-api
artifact_total: 113
common:
- group: auth
  href: https://artifacts.apis.io/crunchtime/security/crunchtime-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crunchtime-domain-security.yml
- group: other
  href: https://artifacts.apis.io/crunchtime/capabilities/crunchtime-capability-edges.yml
  title: Crunchtime Business Capability Map
  type: CapabilityMap
  url: capabilities/crunchtime-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/crunchtime/agentic-access/crunchtime-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/crunchtime-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/crunchtime/rules/crunchtime-rules.yml
  title: ''
  type: Spectral
  url: rules/crunchtime-rules.yml
- group: design
  href: https://artifacts.apis.io/crunchtime/json-ld/crunchtime-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/crunchtime-context.jsonld
- group: design
  href: https://artifacts.apis.io/crunchtime/vocabulary/crunchtime-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/crunchtime-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/crunchtime/data-model/crunchtime-data-model.yml
  title: ''
  type: DataModel
  url: data-model/crunchtime-data-model.yml
- group: other
  href: https://artifacts.apis.io/crunchtime/hosts/crunchtime-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crunchtime-hosts.yml
- group: other
  href: https://artifacts.apis.io/crunchtime/vendors/crunchtime-vendors.yml
  title: ''
  type: Vendors
  url: vendors/crunchtime-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.crunchtime.com/
- group: auth
  title: ''
  type: Security
  url: https://www.crunchtime.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.crunchtime.com/press
- group: company
  title: ''
  type: Website
  url: https://www.crunchtime.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.crunchtime.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.crunchtime.com/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://developer.crunchtime.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.crunchtime.com/docs/getting-started-with-apis
- group: operate
  title: ''
  type: Support
  url: https://crunchtime.zendesk.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.crunchtime.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.crunchtime.com/request-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.crunchtime.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.crunchtime.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.crunchtime.com/security
- group: agent
  href: https://artifacts.apis.io/crunchtime/llms/crunchtime-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crunchtime-llms.txt
- group: auth
  href: https://artifacts.apis.io/crunchtime/authentication/crunchtime-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crunchtime-authentication.yml
- group: design
  href: https://artifacts.apis.io/crunchtime/conventions/crunchtime-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crunchtime-conventions.yml
- group: design
  href: https://artifacts.apis.io/crunchtime/errors/crunchtime-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/crunchtime-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/crunchtime/rate-limits/crunchtime-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crunchtime-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/crunchtime/lifecycle/crunchtime-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crunchtime-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/crunchtime/lifecycle/crunchtime-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/crunchtime-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/crunchtime/changelog/crunchtime-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/crunchtime-changelog.yml
- group: design
  href: https://artifacts.apis.io/crunchtime/conformance/crunchtime-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crunchtime-conformance.yml
- group: auth
  href: https://artifacts.apis.io/crunchtime/security/crunchtime-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crunchtime-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/crunchtime/terms/crunchtime-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crunchtime-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crunchtime/privacy/crunchtime-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crunchtime-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crunchtime/compliance/crunchtime-compliance.yml
  title: ''
  type: Attestations
  url: compliance/crunchtime-compliance.yml
- group: other
  href: https://artifacts.apis.io/crunchtime/eligibility/crunchtime-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crunchtime-eligibility.yml
created: '2026-07-17'
description: Crunchtime (CrunchTime! Information Systems) is an AI-powered restaurant operations management platform used by 850+ multi-unit restaurant brands across 150,000+ locations to run inventory and food-cost control, labor and scheduling, operations execution (tasks, audits, temperature and food-prep labeling), kitchen display (KDS), guest/host-stand management, learning & development, and operational intelligence (Crunchtime Insights and Data Streaming). For integrators, Crunchtime publishes the Inventory & Labor developer hub — a REST/JSON API of 150+ operations (employees, locations, budgets, recipes, purchase orders, inventory counts, schedules, sales/menu-mix and more) served from the net-chef.com web services, authenticated with per-environment API tokens plus a site name and application user. The company merged with QSR Automations to cover the full restaurant food lifecycle and is a Battery Ventures portfolio company.
image: https://www.crunchtime.com/hubfs/2026-Crunchtime-Suite-ftr_@2x.jpg
json_schemas:
- name: ApplicationUserDetailsGet
  property_count: 13
  slug: crunchtime-application-user-details-get
- name: ApplicationUserDetails
  property_count: 13
  slug: crunchtime-application-user-details
- name: BudgetBatchResponseDto
  property_count: 3
  slug: crunchtime-budget-batch-response-dto
- name: BudgetDetailsList
  property_count: 2
  slug: crunchtime-budget-details-list
- name: BudgetDetails
  property_count: 2
  slug: crunchtime-budget-details
- name: CategoryBatchResponseDto
  property_count: 3
  slug: crunchtime-category-batch-response-dto
- name: CategoryDetailsGet
  property_count: 1
  slug: crunchtime-category-details-get
- name: CategoryDetailsList
  property_count: 2
  slug: crunchtime-category-details-list
- name: CesAuthenticationResult
  property_count: 1
  slug: crunchtime-ces-authentication-result
- name: CheckMenuMixBatchResponseDto
  property_count: 3
  slug: crunchtime-check-menu-mix-batch-response-dto
- name: CheckMenuMixDetailsGet
  property_count: 3
  slug: crunchtime-check-menu-mix-details-get
- name: CheckMenuMixDetailsList
  property_count: 2
  slug: crunchtime-check-menu-mix-details-list
- name: CommissaryOrderBatchResponseDto
  property_count: 3
  slug: crunchtime-commissary-order-batch-response-dto
- name: CommissaryOrderDetails
  property_count: 2
  slug: crunchtime-commissary-order-details
- name: CompanyProductEnhancedAutoGenerateDetails
  property_count: 2
  slug: crunchtime-company-product-enhanced-auto-generate-details
- name: CompanyProductEnhancedBatchResponseDto
  property_count: 3
  slug: crunchtime-company-product-enhanced-batch-response-dto
- name: CompanyProductEnhancedDetailsGet
  property_count: 7
  slug: crunchtime-company-product-enhanced-details-get
- name: Company Product Enhanced Details
  property_count: 7
  slug: crunchtime-company-product-enhanced-details
- name: ConfirmReceiptStandardBatchResponseDto
  property_count: 3
  slug: crunchtime-confirm-receipt-standard-batch-response-dto
- name: ConfirmReceiptStandardDetailsList
  property_count: 1
  slug: crunchtime-confirm-receipt-standard-details-list
- name: ConfirmReceiptStandardDetailsRes
  property_count: 1
  slug: crunchtime-confirm-receipt-standard-details-res
- name: CurrencyRatioBatchResponseDto
  property_count: 3
  slug: crunchtime-currency-ratio-batch-response-dto
- name: CurrencyRatioDetailsList
  property_count: 2
  slug: crunchtime-currency-ratio-details-list-2
- name: CurrencyRatioDetailsList
  property_count: 2
  slug: crunchtime-currency-ratio-details-list
- name: CurrencyRatioDetails
  property_count: 1
  slug: crunchtime-currency-ratio-details
- name: CustomerBatchResponseDto
  property_count: 3
  slug: crunchtime-customer-batch-response-dto
- name: CustomerDetailsList
  property_count: 2
  slug: crunchtime-customer-details-list
- name: CustomerDetailsRes
  property_count: 1
  slug: crunchtime-customer-details-res
- name: CustomerOrderAutoGenerateDetails
  property_count: 1
  slug: crunchtime-customer-order-auto-generate-details
- name: CustomerOrderEnhancedBatchResponseDto
  property_count: 3
  slug: crunchtime-customer-order-enhanced-batch-response-dto
- name: CustomerOrderEnhancedDetailsGet
  property_count: 2
  slug: crunchtime-customer-order-enhanced-details-get
- name: CustomerOrderEnhancedDetailsList
  property_count: 2
  slug: crunchtime-customer-order-enhanced-details-list
- name: DailyPrepDto
  property_count: 16
  slug: crunchtime-daily-prep-dto
- name: ElectronicInvoiceDetailsList
  property_count: 2
  slug: crunchtime-electronic-invoice-details-list
- name: EmployeeGet
  property_count: 129
  slug: crunchtime-employee-get
- name: GeneralLedgerDto
  property_count: 13
  slug: crunchtime-general-ledger-dto
- name: GetHierarchyV1DetailsResponse
  property_count: 4
  slug: crunchtime-get-hierarchy-v1-details-response
- name: GetHierarchyV2DetailsResponse
  property_count: 4
  slug: crunchtime-get-hierarchy-v2-details-response
- name: HierarchyV1DetailsList
  property_count: 1
  slug: crunchtime-hierarchy-v1-details-list
- name: HierarchyV1Type
  property_count: 1
  slug: crunchtime-hierarchy-v1-type
- name: HierarchyV2DetailsList
  property_count: 1
  slug: crunchtime-hierarchy-v2-details-list
- name: HierarchyV2Type
  property_count: 1
  slug: crunchtime-hierarchy-v2-type
- name: InventoryLocationTransfersBatchResponseDto
  property_count: 3
  slug: crunchtime-inventory-location-transfers-batch-response-dto
- name: InventoryLocationTransfersDetails
  property_count: 2
  slug: crunchtime-inventory-location-transfers-details
- name: InventoryValueAdjustmentDetailsGet
  property_count: 2
  slug: crunchtime-inventory-value-adjustment-details-get
- name: InventoryValueAdjustmentDetailsList
  property_count: 2
  slug: crunchtime-inventory-value-adjustment-details-list
- name: LocationDetailsGet
  property_count: 12
  slug: crunchtime-location-details-get
- name: LocationProductPricingBatchResponseDto
  property_count: 3
  slug: crunchtime-location-product-pricing-batch-response-dto
- name: LocationProductPricingDetailsList
  property_count: 2
  slug: crunchtime-location-product-pricing-details-list
- name: LocationProductPricingDetails
  property_count: 3
  slug: crunchtime-location-product-pricing-details
- name: NutritionBatchResponseDto
  property_count: 3
  slug: crunchtime-nutrition-batch-response-dto
- name: NutritionDetailsList
  property_count: 2
  slug: crunchtime-nutrition-details-list
- name: PackageTypeDetailsGet
  property_count: 1
  slug: crunchtime-package-type-details-get
- name: PackageTypeV2BatchResponseDto
  property_count: 3
  slug: crunchtime-package-type-v2-batch-response-dto
- name: PackageTypeV2DetailsList
  property_count: 2
  slug: crunchtime-package-type-v2-details-list
- name: PbiAttachmentBatchResponseDto
  property_count: 3
  slug: crunchtime-pbi-attachment-batch-response-dto
- name: PbiBatchResponseDto
  property_count: 3
  slug: crunchtime-pbi-batch-response-dto
- name: PbiDetailsGet
  property_count: 2
  slug: crunchtime-pbi-details-get
- name: PbiDetailsList
  property_count: 2
  slug: crunchtime-pbi-details-list
- name: PhysicalInventoryStandardBatchResponseDto
  property_count: 3
  slug: crunchtime-physical-inventory-standard-batch-response-dto
- name: PhysicalInventoryStandardDetailsList
  property_count: 2
  slug: crunchtime-physical-inventory-standard-details-list
- name: ProjectedConsumptionBatchResponseDto
  property_count: 3
  slug: crunchtime-projected-consumption-batch-response-dto
- name: ProjectedConsumptionDetailsList
  property_count: 2
  slug: crunchtime-projected-consumption-details-list
- name: ProjectedConsumptionDetails
  property_count: 2
  slug: crunchtime-projected-consumption-details
- name: PurchaseOrderHeaderDto
  property_count: 89
  slug: crunchtime-purchase-order-header-dto
- name: recipeEnhancedDetailsGet
  property_count: 8
  slug: crunchtime-recipe-enhanced-details-get
- name: RecipeEnhancedDetailsList
  property_count: 10
  slug: crunchtime-recipe-enhanced-details-list
- name: ScheduledBatchExportFiles
  property_count: 9
  slug: crunchtime-scheduled-batch-export-files
- name: VendorGetDto
  property_count: 58
  slug: crunchtime-vendor-get-dto
jsonld:
- class_count: 120
  name: Crunchtime Context
  property_count: 575
  slug: crunchtime-context
layout: provider
modified: '2026-07-18'
name: Crunchtime
nav: Providers
network: true
overview: 'Crunchtime publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including Application User Service API, Authentication Service API, Budget Service API, and 35 more. Tagged areas include Company, Restaurant Operations, Inventory, Labor & Scheduling, and Food Cost.


  The Crunchtime catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Crunchtime''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 30 more developer resources.'
random_paper: 34
rate_limits:
- limit_count: 4
  name: Crunchtime Rate Limits
  slug: crunchtime-rate-limits
rules:
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Crunchtime API Rules
  rule_count: 18
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 4
  slug: crunchtime-rules
score:
  band: strong
  composite: 63.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.48
  coverage:
    artifact_dirs: 35
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 75.1
    developer_ergonomics: 55.8
    discoverability: 80.4
    operational_transparency: 73.8
  previous_composite: 63.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 37
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/crunchtime/crunchtime-2026-07-25T210820.png
security:
- kind: authentication
  name: Crunchtime Authentication
  slug: crunchtime-authentication
  summary_line: apiKey · 4 schemes
- kind: domain-security
  name: Crunchtime Domain Security
  slug: crunchtime-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: crunchtime
tags:
- Company
- Restaurant Operations
- Inventory
- Labor & Scheduling
- Food Cost
- Kitchen Display
- Point-of-Sale
- Supply Chain
- Hospitality
- REST API
- Food and Beverage
website: https://www.crunchtime.com/
---
