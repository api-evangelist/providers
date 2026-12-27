---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
  score: 28.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 53
  human_in_the_loop: 0
  name: Crunchtime Information Systems Agentic Access
  operation_count: 168
  slug: crunchtime-information-systems-agentic-access
  summary_line: 168 operations · 53 acting
api_count: 4
apis:
- description: REST data-integration API for Crunchtime's Inventory Management, Labor & Scheduling, and Cruise products. GET and POST operations move employees, locations, budgets, categories, products, recipes, sal
  name: Crunchtime Inventory & Labor APIs
  slug: crunchtime-inventory-labor-apis
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Authentication Service is allowing to validate user access to a franchisee site using a username and password.
  name: Crunchtime Information Systems Authentication Service API
  phrasing_intents:
  - id: validateUserUsingPOST
    intent: Validate a user's login to a site
    question: How do I check a franchisee user's login credentials for a site?
  phrasing_ops: 1
  slug: crunchtime-information-systems-authentication-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: 'The Budgets Service allows you to create and retrieve budgets for each post period at each location. Budget figures for each General Ledger can be entered either as currency values or as percentages. '
  name: Crunchtime Information Systems Budget Service API
  phrasing_intents:
  - id: getAllBudgetV1UsingGET
    intent: Get all labor budget records for a date
    question: How do I pull every labor budget line for a location on a post date?
  - id: getBudgetByPageV1UsingGET
    intent: Page through labor budget records
    question: How do I fetch budget records a page at a time?
  - id: saveBudgetUsingPOST
    intent: Create or update labor budget records
    question: How do I create labor budget lines for a location?
  phrasing_ops: 3
  slug: crunchtime-information-systems-budget-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Category Service allows you to create and retrieve product categories.
  name: Crunchtime Information Systems Category Service API
  phrasing_intents:
  - id: getAllCategoryV1UsingGET
    intent: List all labor and inventory categories
    question: What labor and inventory categories exist in Crunchtime?
  - id: getCategoryByPageV1UsingGET
    intent: List categories page by page
    question: How do I page through categories when there are many?
  - id: saveCategoryUsingPOST
    intent: Save or update a category
    question: How do I add a new labor or inventory category?
  phrasing_ops: 3
  slug: crunchtime-information-systems-category-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Check Menu Mix Service allows for the import of Check and Item based data from the POS system in order to deplete inventory according to the Recipe configuration in Enterprise Manager. The get cal
  name: Crunchtime Information Systems Check Menu Mix Service API
  phrasing_intents:
  - id: getAllCheckMenuMixRecordsV1UsingGET
    intent: Get check-level menu mix data
    question: How do I pull recipe-level menu mix data for a check?
  - id: getCheckMenuMixRecordsByPageV1UsingGET
    intent: Paginate menu mix records
    question: Can I page through menu mix records for a date?
  - id: saveCheckMenuMixRecordsV1UsingPOST
    intent: Save or update menu mix items
    question: How do I create a new menu mix item?
  phrasing_ops: 3
  slug: crunchtime-information-systems-check-menu-mix-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Commissary Order Service allows you to retrieve commissary orders.
  name: Crunchtime Information Systems Commissary Order Service API
  phrasing_intents:
  - id: getAllCommissaryOrdersV1UsingGET
    intent: List all commissary orders
    question: Can I pull every commissary order in one call?
  - id: getCommissaryorderV1GetCommissaryOrdersByPage
    intent: List commissary orders page by page
    question: Can I page through commissary orders instead of pulling them all at once?
  phrasing_ops: 2
  slug: crunchtime-information-systems-commissary-order-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Confirm Receipt Standard Service allows you to create and retrieve confirmation receipts.
  name: Crunchtime Information Systems Confirm Receipt Standard Service API
  phrasing_intents:
  - id: getAllConfirmReceiptStandardV1UsingGET
    intent: List confirm receipt records
    question: Which items have been confirmed received at a location?
  - id: getConfirmReceiptStandardByPageV1UsingGET
    intent: List confirm receipts page by page
    question: Can I page through confirm receipt records?
  - id: saveConfirmReceiptStandardUsingPOST
    intent: Save confirm receipt details
    question: How do I record that a shipment was confirmed received?
  phrasing_ops: 3
  slug: crunchtime-information-systems-confirm-receipt-standard-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Customer Order Enhanced service allows you to create and retrieve customer orders.
  name: Crunchtime Information Systems Customer Order Enhanced Service API
  phrasing_intents:
  - id: getAllCustomerOrderEnhancedV1UsingGET
    intent: List customer orders with enhanced details
    question: Can I pull every customer order with its full details for a location?
  - id: getCustomerorderenhancedV1GetCustomerOrderEnhancedByPage
    intent: List customer orders page by page
    question: Can I page through customer orders a few at a time?
  - id: saveCustomerOrderEnhancedUsingPOST
    intent: Create or update a customer order
    question: How do I create a new customer order?
  phrasing_ops: 3
  slug: crunchtime-information-systems-customer-order-enhanced-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Daily Prep Service allows you to create, update, finalize, cancel, or retrieve daily prep transactions.
  name: Crunchtime Information Systems Daily Prep Service API
  phrasing_intents:
  - id: getAllDailyPrepsV1UsingGET
    intent: List daily prep transactions for a location
    question: How do I pull every daily prep transaction recorded at a location?
  - id: getDailyPrepsByPageV1UsingGET
    intent: List daily prep transactions page by page
    question: Can I page through daily prep transactions for a location?
  - id: saveDailyPrepsUsingPOST
    intent: Save, finalize or cancel daily prep records
    question: How do I save daily prep transactions for a location in Crunchtime?
  phrasing_ops: 3
  slug: crunchtime-information-systems-daily-prep-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Electronic Invoice service enables you to upload e-invoice data into Crunchtime.
  name: Crunchtime Information Systems Electronic Invoice Service API
  phrasing_intents:
  - id: saveElectronicInvoiceUsingPOST
    intent: Upload an e-invoice for vendor orders
    question: How do I upload an electronic invoice for a vendor order?
  phrasing_ops: 1
  slug: crunchtime-information-systems-electronic-invoice-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Employee Service combines what used to be three Crunchtime Data Pump (CDP) imports into one API call with multiple arrays. The Employee Service is used to create or review an employee in Crunchtim
  name: Crunchtime Information Systems Employee Service API
  phrasing_intents:
  - id: getEmployeeV1UsingGET
    intent: Get one employee's details
    question: How do I look up a single employee's record by employee number and site?
  - id: getEmployeeNumbersV1UsingGET
    intent: List employee numbers at a location
    question: Which employee numbers are assigned to a given location?
  - id: getEmployeesByPageV1UsingGET
    intent: List employees at a location
    question: How do I page through employees at a location?
  - id: getSchedulesV1UsingGET
    intent: List employee schedules
    question: What schedules are assigned to employees at a location?
  - id: saveEmployeeV1UsingPOST
    intent: Create or update an employee
    question: How do I add a new employee to the system?
  phrasing_ops: 5
  slug: crunchtime-information-systems-employee-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Nutrition Service is used to create and retrieve data for Nutrition Product records.
  name: Crunchtime Information Systems Nutrition Service API
  phrasing_intents:
  - id: getAllNutritionV1UsingGET
    intent: List all nutrition details
    question: How do I get every nutrition record on the site?
  - id: getNutritionByPageV1UsingGET
    intent: List nutrition details across pages
    question: Can I page through nutrition records instead of loading them all at once?
  - id: saveNutritionUsingPOST
    intent: Create or update nutrition records
    question: How do I add a new nutrition record for a menu item?
  phrasing_ops: 3
  slug: crunchtime-information-systems-nutrition-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Package Type Service offers a way to create, update, and retrieve package type entries.
  name: Crunchtime Information Systems Package Type Service API
  phrasing_intents:
  - id: getAllPackageTypesV2UsingGET
    intent: List package types
    question: What package types are set up for inventory, purchasing or recipes?
  - id: getPackageTypesByPageV2UsingGET
    intent: List package types page by page
    question: How do I page through package types when there are many?
  - id: savePackageTypesV2UsingPOST
    intent: Create or update package types
    question: How do I add a new package type for inventory or recipes?
  phrasing_ops: 3
  slug: crunchtime-information-systems-package-type-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Purchase by Invoice Service is used to create and retrieve purchasing data that is not directly associated with products. Typically this Service is used to record expenses for services, like month
  name: Crunchtime Information Systems Pbi Service API
  phrasing_intents:
  - id: getAllPbisV2UsingGET
    intent: List purchase by invoice records for an invoice date
    question: How do I pull all purchase by invoice records for a given invoice date?
  - id: getAttachmentsByPageV2
    intent: List purchase by invoice attachments by page
    question: How do I page through purchase by invoice attachments for a vendor?
  - id: getAllPbisByPageV2UsingGET
    intent: List PBI records for one page
    question: How do I pull one page of PBI records for a location and invoice date?
  - id: savePbiV2UsingPOST
    intent: Create or update a purchase by invoice record
    question: How do I create a new purchase by invoice record?
  phrasing_ops: 4
  slug: crunchtime-information-systems-pbi-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Purchase Order Service allows you to create and retrieve vendor order records.
  name: Crunchtime Information Systems Purchase Order Service API
  phrasing_intents:
  - id: getAllPurchaseOrdersV1UsingGET
    intent: List all purchase orders
    question: Which purchase orders have been submitted to vendors?
  - id: getAttachmentsByPageV1UsingGET
    intent: List purchase order attachments
    question: Where can I find the attachments for a purchase order?
  - id: getPurchaseOrdersByPageV1UsingGET
    intent: List purchase orders page by page
    question: Can I page through purchase orders instead of loading them all at once?
  - id: savePurchaseOrdersUsingPOST
    intent: Save purchase order rows
    question: How do I save a batch of purchase order rows?
  phrasing_ops: 4
  slug: crunchtime-information-systems-purchase-order-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Recipe Location Service allows you to create and retrieve location specific recipes.
  name: Crunchtime Information Systems Recipe Location Service API
  phrasing_intents:
  - id: getAllRecipeLocationV1UsingGET
    intent: List recipe locations for a location
    question: Which recipes are available at a specific location?
  - id: getRecipeLocationByPageV1UsingGET
    intent: List recipe locations page by page
    question: Can I page through recipe locations for a location?
  - id: saveRecipeLocationUsingPOST
    intent: Save recipe location settings
    question: How do I set which ingredients a recipe uses at a location?
  phrasing_ops: 3
  slug: crunchtime-information-systems-recipe-location-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Sales Forecasts Service can be used to ensure that Sales Forecasting data aligns between Crunchtime and other systems. You can use the service to get Forecast data that has been systematically cal
  name: Crunchtime Information Systems Sales Forecast Service API
  phrasing_intents:
  - id: get15MinutesSalesForecastV1UsingGET
    intent: Get a 15-minute sales forecast
    question: What does the 15-minute sales forecast predict for a location this week?
  - id: get15MinutesSalesForecastByPageV1UsingGET
    intent: Get a 15-minute forecast page by page
    question: Can I page through a 15-minute forecast with a page number?
  - id: save15MinutesSalesForecastUsingPOST
    intent: Save a 15-minute sales forecast
    question: How do I save a 15-minute forecast for several locations?
  - id: getDailySalesForecastV1UsingGET
    intent: Get a daily sales forecast
    question: What does the daily sales forecast look like for a location?
  - id: getDailySalesForecastByPageV1UsingGET
    intent: Get a daily forecast page by page
    question: Can I page through a daily forecast with a page number?
  - id: saveDailySalesForecastUsingPOST
    intent: Save a daily sales forecast
    question: How do I save a daily forecast for several locations?
  - id: getHourlySalesForecastV1UsingGET
    intent: Get an hourly sales forecast
    question: What does the hourly sales forecast predict for a location?
  - id: getHourlySalesForecastByPageV1UsingGET
    intent: Get an hourly sales forecast by page
    question: What are my hourly sales forecasts for a date range?
  phrasing_ops: 9
  slug: crunchtime-information-systems-sales-forecast-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: 'The Sales Mix Service is used to align Crunchtime with Daily Sales Information generated in a PointofSale system. The data includes: Sales, Sales Tax, Paid Outs, Non Cash Media, Comps and Discounts an'
  name: Crunchtime Information Systems Sales Mix Service API
  phrasing_intents:
  - id: getAllSalesMixRecordsV1UsingGET
    intent: Get a location's sales mix for a day
    question: How do I pull the daily sales mix for a location by GL?
  - id: getSalesMixRecordsByPageV1UsingGET
    intent: Page through a location's sales mix
    question: Can I page through a location's sales mix by page number?
  - id: saveSalesMixRecordUsingPOST
    intent: Record or update a location's sales mix
    question: How do I track what a restaurant location sold during a shift?
  phrasing_ops: 3
  slug: crunchtime-information-systems-sales-mix-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Storage Location service offers viewing and managing data associated with primary and secondary storage locations.
  name: Crunchtime Information Systems Storage Location Service API
  phrasing_intents:
  - id: getAllStorageLocationV1UsingGET
    intent: List storage locations for a location
    question: Which storage locations exist for a prep station location?
  - id: getStorageLocationByPageV1UsingGET
    intent: List storage locations page by page
    question: Can I page through storage locations for a location?
  - id: saveStorageLocationUsingPOST
    intent: Save a storage location
    question: How do I add a storage location for a prep station?
  phrasing_ops: 3
  slug: crunchtime-information-systems-storage-location-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Supplemental Wage Service allows you to get or post Lump Sum or Hourly values to individual employees/positions for various supplemental earnings, such as tip sharing, vacation pay, sick pay, jury
  name: Crunchtime Information Systems Supplemental Wage Service API
  phrasing_intents:
  - id: getAllSupplementalWageRecordsV1UsingGET
    intent: Get supplemental wages for a location
    question: How do I pull supplemental wage records for one location on a labor date?
  - id: getSupplementalWageRecordsByPageUsingGET
    intent: Page through supplemental wages
    question: How do I fetch supplemental wages a page at a time?
  - id: saveSupplementalWageRecordsUsingPOST
    intent: Record supplemental wages for a location
    question: How do I add extra wages for a location's labor?
  phrasing_ops: 3
  slug: crunchtime-information-systems-supplemental-wage-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Time Clock Enhanced service allows you to get or post employee time clock records that typically come from an external payroll or POS system. The post call will contain the original time punch dat
  name: Crunchtime Information Systems Time Clock Enhanced Service API
  phrasing_intents:
  - id: getAllTimeClockEnhancedRecordsV1UsingGET
    intent: Get a location's time clock entries for a day
    question: How do I pull every employee's time clock record for one location on a given labor date?
  - id: getTimeClockEnhancedRecordsByPageV1UsingGET
    intent: Get time clock entries for a location page by page
    question: Can I page through a location's time clock entries for a labor date?
  - id: saveTimeClockEnhancedRecordsUsingPOST
    intent: Create or update a time clock entry
    question: How do I record an employee's clock-in or clock-out for a labor date?
  phrasing_ops: 3
  slug: crunchtime-information-systems-time-clock-enhanced-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The User Defined Attributes (UDA) Service allows for the retrieval of the location and vendor User-Defined Attributes (UDAs). Location UDAs can be configured at the corporate level or specific to a pa
  name: Crunchtime Information Systems Uda Service API
  phrasing_intents:
  - id: getUdaLocationsUsingGET
    intent: List UDA locations
    question: Which UDA locations are set up for a site?
  - id: getUdaVendorsUsingGET
    intent: List UDA vendors
    question: Which vendors are configured for UDA?
  phrasing_ops: 2
  slug: crunchtime-information-systems-uda-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Vendor Payment service allows you to create and retrieve payment information that typically comes from an Accounts Payable system. The Post call will update reconciled Vendor Orders and Purchase b
  name: Crunchtime Information Systems Vendor Payment Service API
  phrasing_intents:
  - id: getAllVendorPaymentV1UsingGET
    intent: List vendor payments
    question: Which vendor payments were issued on a given check date?
  - id: getVendorPaymentByPageV1UsingGET
    intent: List vendor payments page by page
    question: Can I page through vendor payments a few at a time?
  - id: saveVendorPaymentUsingPOST
    intent: Save vendor payment details
    question: How do I record payment details for a vendor?
  phrasing_ops: 3
  slug: crunchtime-information-systems-vendor-payment-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: Project Read Me - API Descriptions (SOURCE OF TRUTH) Project Read Me - API Descriptions (SOURCE OF TRUTH) 100% 10 Vendor Product Pricing Service 1 of 2 B22 Vendor Product Pricing Service [<<glossary:B
  name: Crunchtime Information Systems Vendor Product Pricing Service API
  phrasing_intents:
  - id: getAllVendorProductPricingV1UsingGET
    intent: List all vendor product pricing
    question: What vendor products are priced across all markets right now?
  - id: getVendorProductPricingByPageV1UsingGET
    intent: Page through vendor product pricing
    question: Can I page through vendor product pricing for a market?
  phrasing_ops: 2
  slug: crunchtime-information-systems-vendor-product-pricing-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Application User service is used to create and retrieve user profiles where each user is assigned a unique User ID and password for logging in to Enterprise Manager, Net-Chef, or the Teamworx Mana
  name: Crunchtime Information Systems Application User Service API
  phrasing_intents:
  - id: getAllApplicationUsersV1UsingGET
    intent: List application users with basic details
    question: Which application users are active at a site?
  - id: getApplicationUsersByPageV1UsingGET
    intent: Page through application users with details
    question: Can I page through every application user with full details?
  - id: saveApplicationUsersV1UsingPOST
    intent: Create or update an application user (cruise path)
    question: How do I create a new application user at a site using the cruise path?
  - id: getAllApplicationUsersV1UsingGET
    intent: List application users (applicationuser path)
    question: Which application users exist at a site using the applicationuser path?
  - id: getApplicationUsersByPageV1UsingGET
    intent: Page through application users on the main inventory API
    question: Can I page through application users from the main inventory API endpoint?
  - id: saveApplicationUsersV1UsingPOST
    intent: Create or update an application user
    question: Can I create a new application user?
  phrasing_ops: 6
  slug: crunchtime-information-systems-application-user-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Company Product Service allows you to create and retrieve the global, above store list of products that can be used elsewhere in the application, including recipe components (see the Recipe Enhanc
  name: Crunchtime Information Systems Company Product Enhanced Service API
  phrasing_intents:
  - id: getAllCompanyProductsEnhancedV1UsingGET
    intent: List all company products with optional details
    question: Which company products are set up across our company?
  - id: getCompanyProductsEnhancedByPageV1UsingGET
    intent: List company products one page at a time
    question: How do I page through enhanced company product records when there are too many for one response?
  - id: saveCompanyProductEnhancedV1UsingPOST
    intent: Create or update a company product (cruise platform)
    question: How do I create a company product on the cruise platform?
  - id: getAllCompanyProductsEnhancedV1UsingGET
    intent: Search company products (company product service)
    question: How do I find company products by name or category?
  - id: getCompanyProductsEnhancedByPageV1UsingGET
    intent: Search company products by category
    question: Which company products belong to a product category?
  - id: saveCompanyProductEnhancedV1UsingPOST
    intent: Create or update company products (company product service)
    question: How do I create a company product in the company product service?
  phrasing_ops: 6
  slug: crunchtime-information-systems-company-product-enhanced-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Currency Ratios Service is used to enter the exchange rates that will to convert monetary values from one currency to another. The "toCurrencyCode" is equal to the base currency in Enterprise Mana
  name: Crunchtime Information Systems Currency Ratio Service API
  phrasing_intents:
  - id: getAllCurrencyRatioV1UsingGET_1
    intent: List currency exchange ratios (cruise)
    question: What exchange rates are set up for a location on the cruise platform?
  - id: getCurrencyRatioByPageV1UsingGET_1
    intent: List cruise currency ratios page by page
    question: Can I page through cruise currency ratios with a page number?
  - id: saveCurrencyRatioUsingPOST_1
    intent: Set a cruise currency exchange rate
    question: How do I set the exchange rate for a location on the cruise platform?
  - id: getAllCurrencyRatioV1UsingGET
    intent: Get a single currency exchange rate
    question: What is the current exchange rate between two currencies?
  - id: getCurrencyRatioByPageV1UsingGET
    intent: List currency ratios page by page
    question: Can I page through all currency exchange rates?
  - id: saveCurrencyRatioUsingPOST
    intent: Save or update a currency exchange ratio
    question: How do I set the exchange rate between two currencies?
  phrasing_ops: 6
  slug: crunchtime-information-systems-currency-ratio-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Customer Service can be used to create a “Customer” that is an establishment or outlet to which a Crunchtime Location sells or distributes products and/or produced Recipe items. It may be an outle
  name: Crunchtime Information Systems Customer Service API
  phrasing_intents:
  - id: getAllCustomerRecordsV1UsingGET
    intent: List cruise customers
    question: How do I list all cruise customers at a location?
  - id: getCustomerRecordsByPageV1UsingGET
    intent: List cruise customers page by page
    question: How do I page through cruise customers?
  - id: saveCustomerRecordsUsingPOST
    intent: Create or update a cruise customer
    question: How do I create a new cruise customer?
  - id: getAllCustomerRecordsV1UsingGET
    intent: List inventory-labor customers
    question: How do I list all inventory-labor customers?
  - id: getCustomerRecordsByPageV1UsingGET
    intent: List inventory-labor customers page by page
    question: How do I page through inventory-labor customers?
  - id: saveCustomerRecordsUsingPOST
    intent: Create or update an inventory-labor customer
    question: How do I create a new inventory-labor customer?
  phrasing_ops: 6
  slug: crunchtime-information-systems-customer-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The General Ledger services allows the Crunchtime applications to be aligned with the company’s accounting and bookkeeping systems. General Ledger codes and descriptions are associated with P&L groupi
  name: Crunchtime Information Systems General Ledger Service API
  phrasing_intents:
  - id: getAllGeneralLedgersV1UsingGET
    intent: List general ledger entries (cruise)
    question: Can I pull all the general ledger entries for the cruise site?
  - id: saveGeneralLedgerV1UsingPOST
    intent: Create or update a general ledger entry (cruise)
    question: How do I post a new general ledger entry to the cruise platform?
  - id: getAllGeneralLedgersV1UsingGET
    intent: List all inventory and labor general ledger entries
    question: What general ledger entries exist in the inventory and labor system?
  - id: saveGeneralLedgerV1UsingPOST
    intent: Create or update a general ledger entry (inventory)
    question: How do I create a new ledger entry in the inventory system?
  phrasing_ops: 4
  slug: crunchtime-information-systems-general-ledger-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Hierarchy Service is used to group locations together for reporting purposes. For example, if the company is a national restaurant chain divided into six regions, setting up the hierarchy configur
  name: Crunchtime Information Systems Hierarchy Service API
  phrasing_intents:
  - id: getHierarchiesV1UsingGET
    intent: List hierarchies (v1)
    question: Which hierarchies are defined in the v1 cruise platform API?
  - id: getHierarchyDetailsV1UsingGET
    intent: Get a hierarchy's details (v1)
    question: What does a specific hierarchy contain, per the v1 cruise platform API?
  - id: saveHierarchyV1UsingPOST
    intent: Create, update or delete a hierarchy (v1)
    question: How do I create a new hierarchy with the v1 cruise platform API?
  - id: getHierarchiesV2UsingGET
    intent: List hierarchies (v2)
    question: Which hierarchies exist in the v2 API?
  - id: getHierarchyDetailsV2UsingGET
    intent: Get a hierarchy's details (v2)
    question: What does a specific hierarchy contain, per the v2 API?
  - id: saveHierarchyV2UsingPOST
    intent: Create, update or delete a hierarchy (v2)
    question: How do I create a hierarchy with the v2 API?
  phrasing_ops: 6
  slug: crunchtime-information-systems-hierarchy-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: 'The Inventory Service combines a series of get and post calls used to update and review the quantity and value of a location stock on hand including: -Inventory Adjustments (Waste) -Value Adjustments '
  name: Crunchtime Information Systems Inventory Service API
  phrasing_intents:
  - id: getAllInventoryAdjustmentV1UsingGET
    intent: List waste transactions by date and location
    question: How do I pull inventory waste transactions for a location on a given day?
  - id: getInventoryAdjustmentByPageV1UsingGET
    intent: Page through waste transactions by date and location
    question: Can I page through inventory waste transactions for a location?
  - id: saveInventoryAdjustmentUsingPOST
    intent: Create or update an inventory adjustment
    question: How do I record a waste transaction in inventory?
  - id: getAllInventoryValueAdjustmentV1UsingGET
    intent: List inventory value adjustments by date and location
    question: How do I list inventory value adjustments for a location?
  - id: getInventoryValueAdjustmentByPageV1UsingGET
    intent: Get a cruise inventory value adjustment
    question: How do I see waste transactions between the cruise ships for a date?
  - id: saveInventoryValueAdjustmentUsingPOST
    intent: Record or update a cruise inventory value adjustment
    question: How do I log a waste transaction for the cruise ships?
  - id: getAllPhysicalInventoryStandardUsingGET
    intent: List physical inventory counts by date and location
    question: How do I get the physical count of a product at a location?
  - id: getPhysicalInventoryStandardByPageV1UsingGET
    intent: Page through physical inventory counts by date and location
    question: Can I page through a location's physical inventory counts?
  phrasing_ops: 21
  slug: crunchtime-information-systems-inventory-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Location Product Pricing Service API from Crunchtime Information Systems, for location product pricing service.
  name: Crunchtime Information Systems Location Product Pricing Service API
  phrasing_intents:
  - id: getAllLocationProductPricingV1UsingGET
    intent: Get all product pricing for a location
    question: How do I pull every product price for a cruise location?
  - id: getLocationProductPricingByPageV1UsingGET
    intent: Get product pricing for a location, page by page
    question: Can I page through a location's product pricing?
  - id: saveLocationProductPricingUsingPOST
    intent: Set or update a product's price at a location
    question: How do I set a product's price at a cruise location?
  - id: getAllLocationProductPricingV1UsingGET
    intent: Get all product pricing for a location (legacy)
    question: What does the older legacy endpoint return for a location's product pricing?
  - id: getLocationProductPricingByPageV1UsingGET
    intent: Get product pricing for a location, page by page (legacy)
    question: Can I page through a location's product pricing with the legacy endpoint?
  - id: saveLocationProductPricingUsingPOST
    intent: Save a product's price at a location
    question: How do I set a product price for a location?
  phrasing_ops: 6
  slug: crunchtime-information-systems-location-product-pricing-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: 'The Locations Service allows you to review and configure general information about each location (restaurant, venue etc.) such as the address and phone number, as well as detailed preference settings '
  name: Crunchtime Information Systems Location Service API
  phrasing_intents:
  - id: getAllLocationsV1UsingGET
    intent: List all cruise locations
    question: How do I get every location from the cruise platform?
  - id: getLocationsByPageV1UsingGET
    intent: List cruise locations page by page
    question: How do I page through cruise locations when there are many?
  - id: saveLocationV1UsingPOST
    intent: Create or update a cruise location
    question: How do I create a new location on the cruise platform?
  - id: getAllLocationsV1UsingGET
    intent: List all locations
    question: How do I get every location from the main location service?
  - id: getLocationsByPageV1UsingGET
    intent: Search and list locations
    question: Which company locations are active or closed?
  - id: saveLocationV1UsingPOST
    intent: Create or update a location
    question: How do I add a new company location?
  phrasing_ops: 6
  slug: crunchtime-information-systems-location-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Projected Consumption service is used to get Consumption data that has been systematically calculated based on a Location's Suggested Order configuration, or post Projected Consumption, overriding
  name: Crunchtime Information Systems Projected Consumption Service API
  phrasing_intents:
  - id: getAllProjectedConsumptionV1UsingGET
    intent: Get all projected consumption entries
    question: How do I pull every projected consumption entry for a location on a date?
  - id: getProjectedConsumptionByPageV1UsingGET
    intent: Get projected consumption by page
    question: How do I page through projected consumption entries for a location?
  - id: saveProjectedConsumptionUsingPOST
    intent: Create or update projected consumption
    question: How do I create a projected consumption entry for a location?
  - id: getAllProjectedConsumptionV1UsingGET
    intent: Get all projected consumption (legacy path)
    question: Is there an older path that returns all projected consumption entries for a location?
  - id: getProjectedConsumptionByPageV1UsingGET
    intent: Get projected consumption by page (legacy path)
    question: Is there an older path that pages projected consumption entries for a location?
  - id: saveProjectedConsumptionUsingPOST
    intent: Create or update projected consumption (legacy path)
    question: Is there an older path that creates or updates projected consumption?
  phrasing_ops: 6
  slug: crunchtime-information-systems-projected-consumption-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Recipe Service is used to create or extract recipe data including the header and component details. Recipes are created in Crunchtime for the purpose of inventory depletion. They are used to deple
  name: Crunchtime Information Systems Recipe Enhanced Service API
  phrasing_intents:
  - id: getAllRecipesEnhancedV1UsingGET_1
    intent: List enhanced recipes (v1)
    question: Can I get every enhanced recipe for a cruise location?
  - id: getRecipesEnhancedByPageV1UsingGET_1
    intent: List recipes page by page (v1)
    question: Can I page through recipes with the v1 cruise recipe endpoint?
  - id: saveRecipesUsingPOST_1
    intent: Save enhanced recipes (v1)
    question: How do I create or update recipes through the v1 endpoint?
  - id: getAllRecipesEnhancedV2UsingGET
    intent: List all recipes (v2)
    question: How do I get every recipe from the v2 recipe endpoint?
  - id: getRecipesEnhancedByPageV2UsingGET
    intent: List recipes page by page (v2)
    question: Can I page through recipes with the v2 recipe endpoint?
  - id: saveRecipesV2UsingPOST
    intent: Save enhanced recipes (v2)
    question: How do I save enhanced recipes with the v2 endpoint?
  phrasing_ops: 6
  slug: crunchtime-information-systems-recipe-enhanced-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Scheduled Export service is an API that Crunchtime customers can use to download export files that have been generated via Scheduled Events in Enterprise Manager and convert the file content to JS
  name: Crunchtime Information Systems Scheduled Export Service API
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
  - id: downloadScheduledExportsV1UsingGET
    intent: Download a scheduled export (v1, legacy path)
    question: Is there an older path to download scheduled exports?
  - id: getAllScheduledExportsV1UsingGET
    intent: List scheduled exports (v1, legacy path)
    question: Can I list scheduled exports using the older scheduledexport path?
  - id: markScheduledExportsV1UsingPUT
    intent: Mark scheduled exports as processed
    question: How do I flag scheduled exports as processed after downloading them?
  - id: downloadScheduledExportsV2UsingGET
    intent: Download a scheduled export (v2)
    question: How do I download a scheduled export with its file content in the response?
  phrasing_ops: 7
  slug: crunchtime-information-systems-scheduled-export-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Vendor Location Service enables for quick setup of vendor locations for companies with large amounts of locationspecific information per vendor, such as payment terms, order minimums, email addres
  name: Crunchtime Information Systems Vendor Location Service API
  phrasing_intents:
  - id: getAllVendorLocationV1UsingGET
    intent: List vendor locations (cruise path)
    question: Which vendors are located at a given location code?
  - id: getVendorLocationByPageV1UsingGET
    intent: List vendor locations by page (cruise path)
    question: Can I page through vendor location records?
  - id: saveVendorLocationV1UsingPOST
    intent: Create or update a vendor location (cruise path)
    question: How do I add a vendor location for a location code?
  - id: getAllVendorLocationV1UsingGET
    intent: List vendor locations by vendor or location code
    question: Which locations does a particular vendor code serve in Crunchtime?
  - id: getVendorLocationByPageV1UsingGET
    intent: List vendor locations by page
    question: Can I page through many vendor locations?
  - id: saveVendorLocationV1UsingPOST
    intent: Create or update a vendor location
    question: How do I add a vendor location?
  phrasing_ops: 6
  slug: crunchtime-information-systems-vendor-location-service-api
- baseURL: https://webservices.net-chef.com
  baseurl_source: declared
  description: The Vendor Service is used to create/review records of all Vendors that can be used to record expenses in Crunchtime. Typically, a third-party system is the system of record for Vendors and vendor dat
  name: Crunchtime Information Systems Vendor Service API
  phrasing_intents:
  - id: getAllVendorsV1UsingGET
    intent: List vendors from the cruise platform
    question: How do I list vendors from the cruise platform?
  - id: saveVendorV1UsingPOST
    intent: Create or update vendors via the cruise vendor path
    question: How do I create a new vendor with the cruise vendor endpoint?
  - id: getAllVendorsV1UsingGET
    intent: List all vendors
    question: Can I get every vendor in the inventory and labor system?
  - id: saveVendorV1UsingPOST
    intent: Create or update vendors via the inventory vendor path
    question: How do I create or update vendors through the inventory vendor path?
  phrasing_ops: 4
  slug: crunchtime-information-systems-vendor-service-api
artifact_total: 144
common:
- group: other
  href: https://artifacts.apis.io/crunchtime-information-systems/overlays/crunchtime-information-systems-application-user-service-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/crunchtime-information-systems-application-user-service-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/crunchtime-information-systems/capabilities/crunchtime-information-systems-capability-edges.yml
  title: Crunchtime Information Systems Business Capability Map
  type: X-CapabilityMap
  url: capabilities/crunchtime-information-systems-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/crunchtime-information-systems/agentic-access/crunchtime-information-systems-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/crunchtime-information-systems-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/crunchtime-information-systems/rules/crunchtime-information-systems-rules.yml
  title: ''
  type: Spectral
  url: rules/crunchtime-information-systems-rules.yml
- group: design
  href: https://artifacts.apis.io/crunchtime-information-systems/json-ld/crunchtime-information-systems-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/crunchtime-information-systems-context.jsonld
- group: design
  href: https://artifacts.apis.io/crunchtime-information-systems/vocabulary/crunchtime-information-systems-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/crunchtime-information-systems-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/crunchtime-information-systems/data-model/crunchtime-information-systems-data-model.yml
  title: ''
  type: DataModel
  url: data-model/crunchtime-information-systems-data-model.yml
- group: design
  href: https://artifacts.apis.io/crunchtime-information-systems/errors/crunchtime-information-systems-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/crunchtime-information-systems-problem-types.yml
- group: design
  href: https://artifacts.apis.io/crunchtime-information-systems/conformance/crunchtime-information-systems-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crunchtime-information-systems-conformance.yml
- group: other
  href: https://artifacts.apis.io/crunchtime-information-systems/hosts/crunchtime-information-systems-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/crunchtime-information-systems-hosts.yml
- group: other
  href: https://artifacts.apis.io/crunchtime-information-systems/vendors/crunchtime-information-systems-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/crunchtime-information-systems-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.crunchtime.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://status.crunchtime.com/
- group: auth
  title: ''
  type: Security
  url: https://www.crunchtime.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.crunchtime.com/privacy-policy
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
- group: build
  title: ''
  type: Integrations
  url: https://www.crunchtime.com/integrations
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.crunchtime.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.crunchtime.com/
- group: agent
  href: https://artifacts.apis.io/crunchtime-information-systems/llms/crunchtime-information-systems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crunchtime-information-systems-llms.txt
- group: auth
  href: https://artifacts.apis.io/crunchtime-information-systems/authentication/crunchtime-information-systems-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crunchtime-information-systems-authentication.yml
- group: design
  href: https://artifacts.apis.io/crunchtime-information-systems/conventions/crunchtime-information-systems-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crunchtime-information-systems-conventions.yml
- group: operate
  href: https://artifacts.apis.io/crunchtime-information-systems/changelog/crunchtime-information-systems-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/crunchtime-information-systems-changelog.yml
- group: start
  href: https://artifacts.apis.io/crunchtime-information-systems/sandbox/crunchtime-information-systems-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/crunchtime-information-systems-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/crunchtime-information-systems/mcp/crunchtime-information-systems-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/crunchtime-information-systems-mcp.yml
- group: agent
  href: https://artifacts.apis.io/crunchtime-information-systems/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/crunchtime-information-systems/security/crunchtime-information-systems-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/crunchtime-information-systems-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/crunchtime-information-systems/security/crunchtime-information-systems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crunchtime-information-systems-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/crunchtime-information-systems/terms/crunchtime-information-systems-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crunchtime-information-systems-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crunchtime-information-systems/privacy/crunchtime-information-systems-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crunchtime-information-systems-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crunchtime-information-systems/eligibility/crunchtime-information-systems-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crunchtime-information-systems-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/crunchtime-information-systems/data-license/crunchtime-information-systems-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crunchtime-information-systems-data-license.yml
created: '2026-07-17'
description: Crunchtime (Crunchtime Information Systems) is a Boston-based provider of AI-powered operations-management software for multi-unit restaurants, founded in 1995 and serving 850+ restaurant brands across 150,000+ locations. Its platform unifies inventory management, labor scheduling, kitchen/operations execution, and analytics. Crunchtime publishes a public developer hub for its Inventory & Labor and Cruise data-integration REST APIs, letting partners and customers push and pull employees, locations, budgets, products, recipes, sales/menu mix, purchase orders, inventory counts, time clock, and forecasting data. Backed by Battery Ventures.
image: https://logo.clearbit.com/crunchtime.com
json_schemas:
- name: ApplicationUserDetailsGet
  property_count: 13
  slug: crunchtime-information-systems-application-user-details-get
- name: ApplicationUserDetails
  property_count: 13
  slug: crunchtime-information-systems-application-user-details
- name: BaseLocationDto
  property_count: 4
  slug: crunchtime-information-systems-base-location-dto
- name: BaseVendorDto
  property_count: 4
  slug: crunchtime-information-systems-base-vendor-dto
- name: BudgetBatchResponseDto
  property_count: 3
  slug: crunchtime-information-systems-budget-batch-response-dto
- name: BudgetDetailsList
  property_count: 2
  slug: crunchtime-information-systems-budget-details-list
- name: BudgetDetails
  property_count: 2
  slug: crunchtime-information-systems-budget-details
- name: CategoryBatchResponseDto
  property_count: 3
  slug: crunchtime-information-systems-category-batch-response-dto
- name: CategoryDetailsGet
  property_count: 1
  slug: crunchtime-information-systems-category-details-get
- name: CategoryDetailsList
  property_count: 2
  slug: crunchtime-information-systems-category-details-list
- name: CesAuthenticationResult
  property_count: 1
  slug: crunchtime-information-systems-ces-authentication-result
- name: CheckMenuMixBatchResponseDto
  property_count: 3
  slug: crunchtime-information-systems-check-menu-mix-batch-response-dto
- name: CheckMenuMixDetailsGet
  property_count: 3
  slug: crunchtime-information-systems-check-menu-mix-details-get
- name: CheckMenuMixDetailsList
  property_count: 2
  slug: crunchtime-information-systems-check-menu-mix-details-list
- name: CommissaryOrderBatchResponseDto
  property_count: 3
  slug: crunchtime-information-systems-commissary-order-batch-response-dto
- name: CommissaryOrderDetails
  property_count: 2
  slug: crunchtime-information-systems-commissary-order-details
- name: CompanyProductEnhancedAutoGenerateDetails
  property_count: 2
  slug: crunchtime-information-systems-company-product-enhanced-auto-generate-details
- name: CompanyProductEnhancedBatchResponseDto
  property_count: 3
  slug: crunchtime-information-systems-company-product-enhanced-batch-response-dto
- name: CompanyProductEnhancedDetailsGet
  property_count: 7
  slug: crunchtime-information-systems-company-product-enhanced-details-get
- name: Company Product Enhanced Details
  property_count: 7
  slug: crunchtime-information-systems-company-product-enhanced-details
- name: ConfirmReceiptStandardBatchResponseDto
  property_count: 3
  slug: crunchtime-information-systems-confirm-receipt-standard-batch-response-dto
- name: ConfirmReceiptStandardDetailsList
  property_count: 1
  slug: crunchtime-information-systems-confirm-receipt-standard-details-list
- name: ConfirmReceiptStandardDetailsRes
  property_count: 1
  slug: crunchtime-information-systems-confirm-receipt-standard-details-res
- name: CurrencyRatioBatchResponseDto
  property_count: 3
  slug: crunchtime-information-systems-currency-ratio-batch-response-dto
- name: CurrencyRatioDetailsList
  property_count: 2
  slug: crunchtime-information-systems-currency-ratio-details-list-2
- name: CurrencyRatioDetailsList
  property_count: 2
  slug: crunchtime-information-systems-currency-ratio-details-list
- name: CurrencyRatioDetails
  property_count: 1
  slug: crunchtime-information-systems-currency-ratio-details
- name: CustomerBatchResponseDto
  property_count: 3
  slug: crunchtime-information-systems-customer-batch-response-dto
- name: CustomerDetailsList
  property_count: 2
  slug: crunchtime-information-systems-customer-details-list
- name: CustomerDetailsRes
  property_count: 1
  slug: crunchtime-information-systems-customer-details-res
- name: CustomerOrderAutoGenerateDetails
  property_count: 1
  slug: crunchtime-information-systems-customer-order-auto-generate-details
- name: CustomerOrderEnhancedBatchResponseDto
  property_count: 3
  slug: crunchtime-information-systems-customer-order-enhanced-batch-response-dto
- name: CustomerOrderEnhancedDetailsGet
  property_count: 2
  slug: crunchtime-information-systems-customer-order-enhanced-details-get
- name: CustomerOrderEnhancedDetailsList
  property_count: 2
  slug: crunchtime-information-systems-customer-order-enhanced-details-list
- name: DailyPrepDto
  property_count: 16
  slug: crunchtime-information-systems-daily-prep-dto
- name: ElectronicInvoiceDetailsList
  property_count: 2
  slug: crunchtime-information-systems-electronic-invoice-details-list
- name: EmployeeGet
  property_count: 129
  slug: crunchtime-information-systems-employee-get
- name: GeneralLedgerDto
  property_count: 13
  slug: crunchtime-information-systems-general-ledger-dto
- name: GetHierarchyV1DetailsResponse
  property_count: 4
  slug: crunchtime-information-systems-get-hierarchy-v1-details-response
- name: GetHierarchyV2DetailsResponse
  property_count: 4
  slug: crunchtime-information-systems-get-hierarchy-v2-details-response
- name: HierarchyV1DetailsList
  property_count: 1
  slug: crunchtime-information-systems-hierarchy-v1-details-list
- name: HierarchyV1Type
  property_count: 1
  slug: crunchtime-information-systems-hierarchy-v1-type
- name: HierarchyV2DetailsList
  property_count: 1
  slug: crunchtime-information-systems-hierarchy-v2-details-list
- name: HierarchyV2Type
  property_count: 1
  slug: crunchtime-information-systems-hierarchy-v2-type
- name: InventoryLocationTransfersBatchResponseDto
  property_count: 3
  slug: crunchtime-information-systems-inventory-location-transfers-batch-response-dto
- name: InventoryLocationTransfersDetails
  property_count: 2
  slug: crunchtime-information-systems-inventory-location-transfers-details
- name: InventoryValueAdjustmentDetailsGet
  property_count: 2
  slug: crunchtime-information-systems-inventory-value-adjustment-details-get
- name: InventoryValueAdjustmentDetailsList
  property_count: 2
  slug: crunchtime-information-systems-inventory-value-adjustment-details-list
- name: LocationDetailsGet
  property_count: 12
  slug: crunchtime-information-systems-location-details-get
- name: LocationProductPricingBatchResponseDto
  property_count: 3
  slug: crunchtime-information-systems-location-product-pricing-batch-response-dto
- name: LocationProductPricingDetailsList
  property_count: 2
  slug: crunchtime-information-systems-location-product-pricing-details-list
- name: LocationProductPricingDetails
  property_count: 3
  slug: crunchtime-information-systems-location-product-pricing-details
- name: NutritionBatchResponseDto
  property_count: 3
  slug: crunchtime-information-systems-nutrition-batch-response-dto
- name: NutritionDetailsList
  property_count: 2
  slug: crunchtime-information-systems-nutrition-details-list
- name: PackageTypeDetailsGet
  property_count: 1
  slug: crunchtime-information-systems-package-type-details-get
- name: PackageTypeV2BatchResponseDto
  property_count: 3
  slug: crunchtime-information-systems-package-type-v2-batch-response-dto
- name: PackageTypeV2DetailsList
  property_count: 2
  slug: crunchtime-information-systems-package-type-v2-details-list
- name: PbiAttachmentBatchResponseDto
  property_count: 3
  slug: crunchtime-information-systems-pbi-attachment-batch-response-dto
- name: PbiBatchResponseDto
  property_count: 3
  slug: crunchtime-information-systems-pbi-batch-response-dto
- name: PbiDetailsGet
  property_count: 2
  slug: crunchtime-information-systems-pbi-details-get
- name: PbiDetailsList
  property_count: 2
  slug: crunchtime-information-systems-pbi-details-list
- name: PhysicalInventoryStandardBatchResponseDto
  property_count: 3
  slug: crunchtime-information-systems-physical-inventory-standard-batch-response-dto
- name: PhysicalInventoryStandardDetailsList
  property_count: 2
  slug: crunchtime-information-systems-physical-inventory-standard-details-list
- name: ProjectedConsumptionBatchResponseDto
  property_count: 3
  slug: crunchtime-information-systems-projected-consumption-batch-response-dto
- name: ProjectedConsumptionDetailsList
  property_count: 2
  slug: crunchtime-information-systems-projected-consumption-details-list
- name: ProjectedConsumptionDetails
  property_count: 2
  slug: crunchtime-information-systems-projected-consumption-details
- name: PurchaseOrderHeaderDto
  property_count: 89
  slug: crunchtime-information-systems-purchase-order-header-dto
- name: recipeEnhancedDetailsGet
  property_count: 8
  slug: crunchtime-information-systems-recipe-enhanced-details-get
- name: RecipeEnhancedDetailsList
  property_count: 10
  slug: crunchtime-information-systems-recipe-enhanced-details-list
- name: RecipeLocationBatchResponseDto
  property_count: 3
  slug: crunchtime-information-systems-recipe-location-batch-response-dto
- name: RecipeLocationDetailsGet
  property_count: 2
  slug: crunchtime-information-systems-recipe-location-details-get
- name: RecipeLocationDetailsList
  property_count: 2
  slug: crunchtime-information-systems-recipe-location-details-list
- name: SalesForecastBatchResponseDto
  property_count: 3
  slug: crunchtime-information-systems-sales-forecast-batch-response-dto
- name: SalesForecastDayDetailsList
  property_count: 1
  slug: crunchtime-information-systems-sales-forecast-day-details-list
- name: SalesForecastDto
  property_count: 5
  slug: crunchtime-information-systems-sales-forecast-dto
- name: SalesMixBatchResponseDto
  property_count: 3
  slug: crunchtime-information-systems-sales-mix-batch-response-dto
- name: SalesMixDetailsGet
  property_count: 2
  slug: crunchtime-information-systems-sales-mix-details-get
- name: SalesMixDetailsList
  property_count: 2
  slug: crunchtime-information-systems-sales-mix-details-list
- name: ScheduledBatchExportFiles
  property_count: 9
  slug: crunchtime-information-systems-scheduled-batch-export-files
- name: StorageLocationBatchResponseDto
  property_count: 3
  slug: crunchtime-information-systems-storage-location-batch-response-dto
- name: StorageLocationDetailsList
  property_count: 2
  slug: crunchtime-information-systems-storage-location-details-list
- name: StorageLocationDetails
  property_count: 1
  slug: crunchtime-information-systems-storage-location-details
- name: SupplementalWageBatchResponseDto
  property_count: 3
  slug: crunchtime-information-systems-supplemental-wage-batch-response-dto
- name: SupplementalWageDetailsList
  property_count: 2
  slug: crunchtime-information-systems-supplemental-wage-details-list
- name: SupplementalWageDetails
  property_count: 2
  slug: crunchtime-information-systems-supplemental-wage-details
- name: TimeClockEnhancedBatchResponseDto
  property_count: 3
  slug: crunchtime-information-systems-time-clock-enhanced-batch-response-dto
- name: TimeClockEnhancedDetailsGet
  property_count: 2
  slug: crunchtime-information-systems-time-clock-enhanced-details-get
- name: TimeClockEnhancedDetailsList
  property_count: 1
  slug: crunchtime-information-systems-time-clock-enhanced-details-list
- name: VendorGetDto
  property_count: 58
  slug: crunchtime-information-systems-vendor-get-dto
- name: VendorLocationBatchResponseDto
  property_count: 3
  slug: crunchtime-information-systems-vendor-location-batch-response-dto
- name: VendorLocationDetailsList
  property_count: 2
  slug: crunchtime-information-systems-vendor-location-details-list
- name: VendorLocationDetails
  property_count: 5
  slug: crunchtime-information-systems-vendor-location-details
- name: VendorPaymentBatchResponseDto
  property_count: 3
  slug: crunchtime-information-systems-vendor-payment-batch-response-dto
- name: VendorPaymentDetails
  property_count: 1
  slug: crunchtime-information-systems-vendor-payment-details
- name: VendorProductPricingBatchResponseDto
  property_count: 3
  slug: crunchtime-information-systems-vendor-product-pricing-batch-response-dto
jsonld:
- class_count: 120
  name: Crunchtime Information Systems Context
  property_count: 575
  slug: crunchtime-information-systems-context
layout: provider
modified: '2026-07-18'
name: Crunchtime Information Systems
nav: Providers
network: true
overview: 'Crunchtime Information Systems publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including Authentication Service API, Budget Service API, Category Service API, and 35 more. Tagged areas include Company, Restaurant, Food Service, Hospitality, and Inventory.


  The Crunchtime Information Systems catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Crunchtime Information Systems'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, authentication, and 33 more developer resources.'
random_paper: 26
rate_limits:
- limit_count: 0
  name: Crunchtime Information Systems Rate Limits
  slug: crunchtime-information-systems-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Crunchtime Information Systems API Rules
  rule_count: 67
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 17
  slug: crunchtime-information-systems-rules
score:
  band: strong
  composite: 59.6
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
    base: 57.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.61
  coverage:
    artifact_dirs: 37
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -2.7
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 74.3
    developer_ergonomics: 64.5
    discoverability: 80.4
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 62.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 37
    mcp: derived
    skills: derived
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
screenshot: https://apis.io/screenshots/crunchtime-information-systems/crunchtime-information-systems-2026-07-25T210822.png
security:
- kind: authentication
  name: Crunchtime Information Systems Authentication
  slug: crunchtime-information-systems-authentication
  summary_line: apiKey · 4 schemes
- kind: domain-security
  name: Crunchtime Information Systems Domain Security
  slug: crunchtime-information-systems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Crunchtime Information Systems Trust Center
  slug: crunchtime-information-systems-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 4
skills:
- name: Incrementally pull changed records
  slug: crunchtime-information-systems-incremental-pull
  url: https://artifacts.apis.io/crunchtime-information-systems/skills/crunchtime-information-systems-incremental-pull.md
- name: Onboard a new employee
  slug: crunchtime-information-systems-onboard-employee
  url: https://artifacts.apis.io/crunchtime-information-systems/skills/crunchtime-information-systems-onboard-employee.md
- name: sync-physical-inventory-counts
  slug: crunchtime-information-systems-sync-inventory
  url: https://artifacts.apis.io/crunchtime-information-systems/skills/crunchtime-information-systems-sync-inventory.md
- name: Terminate an employee
  slug: crunchtime-information-systems-terminate-employee
  url: https://artifacts.apis.io/crunchtime-information-systems/skills/crunchtime-information-systems-terminate-employee.md
slug: crunchtime-information-systems
tags:
- Company
- Restaurant
- Food Service
- Hospitality
- Inventory
- Labor Scheduling
- Operations Management
- Back Office
- Supply Chain
website: https://www.crunchtime.com/
---
