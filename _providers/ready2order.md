---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
  score: 29.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: Account Token
  name: Ready2order Account Token API
  phrasing_intents:
  - id: accountTokenRevoke
    intent: Revoke the current account token
    question: How do I invalidate the API token I'm currently using?
  phrasing_ops: 1
  slug: ready2order-account-token-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: The Accounting Financial Year API from Ready2order — 2 operation(s) for accounting financial year.
  name: Ready2order Accounting Financial Year API
  phrasing_intents:
  - id: accountingFinancialYearGetAll
    intent: List accounting financial years
    question: What accounting financial years exist in ready2order?
  - id: accountingFinancialYearFindById
    intent: Get an accounting financial year
    question: How do I look up one financial year by its ID?
  phrasing_ops: 2
  slug: ready2order-accounting-financial-year-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: The Bill API from Ready2order — 6 operation(s) for bill.
  name: Ready2order Bill API
  phrasing_intents:
  - id: billGetAll
    intent: List bills
    question: How do I list all bills in ready2order?
  - id: billCreateBill
    intent: Create a bill
    question: How do I create a bill for a customer?
  - id: billCountAllBills
    intent: Count all bills
    question: How many bills exist in ready2order?
  - id: billFindById
    intent: Get a bill
    question: How do I look up one bill by its ID?
  - id: billDelete
    intent: Cancel a bill
    question: How do I cancel a bill and create a storno?
  - id: billPrint
    intent: Print a bill
    question: How do I send a bill to a printer?
  - id: billPdf
    intent: Get a bill's PDF
    question: How do I get the PDF of a bill?
  phrasing_ops: 7
  slug: ready2order-bill-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: The Bill Type API from Ready2order — 2 operation(s) for bill type.
  name: Ready2order Bill Type API
  phrasing_intents:
  - id: billTypeGetAll
    intent: List bill types
    question: What bill types are available for my account?
  - id: billTypeFindById
    intent: Get a bill type by id
    question: How do I look up one bill type by its id?
  phrasing_ops: 2
  slug: ready2order-bill-type-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: The Country API from Ready2order — 2 operation(s) for country.
  name: Ready2order Country API
  phrasing_intents:
  - id: countryGetAll
    intent: List all countries
    question: Which countries are available for my integrations?
  - id: countryFindById
    intent: Find a country by id
    question: How do I look up a country by its id?
  phrasing_ops: 2
  slug: ready2order-country-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: <!-- markdownlint-disable MD041 MD033 MD051 github-internal-links relative-links -- tag description snippet, not a standalone document; the tag name serves as the heading in the API docs --> Coupons a
  name: Ready2order Coupon API
  phrasing_intents:
  - id: couponGetAll
    intent: List vouchers
    question: Which vouchers are available in ready2order?
  - id: couponCreate
    intent: Create a voucher
    question: How do I create a new voucher?
  - id: couponFindById
    intent: Get a voucher
    question: What is the current balance of a voucher?
  - id: couponUpdateById
    intent: Update a voucher
    question: How do I change a voucher's validity dates or customer assignment?
  - id: couponDeleteById
    intent: Delete a voucher
    question: How do I delete a voucher?
  - id: couponChargeById
    intent: Add value to a voucher
    question: How do I top up a voucher's balance?
  - id: couponRedeemById
    intent: Redeem value from a voucher
    question: How do I spend a voucher?
  phrasing_ops: 7
  slug: ready2order-coupon-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: <!-- markdownlint-disable MD041 MD051 github-internal-links relative-links -- tag description snippet, not a standalone document; the tag name serves as the heading in the API docs --> Coupon categori
  name: Ready2order Coupon Category API
  phrasing_intents:
  - id: couponCategoryGetPaginated
    intent: List coupon categories
    question: What coupon categories are set up for my account?
  - id: couponCategoryCreate
    intent: Create a coupon category
    question: How do I group coupons into categories?
  - id: couponCategoryFindById
    intent: Get a coupon category
    question: What name and description does a coupon category have?
  - id: couponCategoryUpdate
    intent: Update a coupon category
    question: Can I rename an existing coupon category?
  - id: couponCategoryDeleteById
    intent: Delete a coupon category
    question: How do I delete a coupon category?
  phrasing_ops: 5
  slug: ready2order-coupon-category-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: The Currency API from Ready2order — 2 operation(s) for currency.
  name: Ready2order Currency API
  phrasing_intents:
  - id: currencyGetCurrencies
    intent: List currencies available for payments
    question: Which currencies can I accept payments in?
  - id: currencyGetCurrency
    intent: Get a currency
    question: What are the details of a specific currency?
  phrasing_ops: 2
  slug: ready2order-currency-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: The Customer API from Ready2order — 3 operation(s) for customer.
  name: Ready2order Customer API
  phrasing_intents:
  - id: customerGetAll
    intent: List all customers
    question: How do I get every customer in my ready2order account?
  - id: customerCreate
    intent: Create a customer
    question: How do I add a new customer to ready2order?
  - id: customerFindById
    intent: Get a customer by ID
    question: How do I look up one customer's details by ID?
  - id: customerUpdate
    intent: Update a customer
    question: How do I change an existing customer's phone number?
  - id: customerDelete
    intent: Delete a customer
    question: How do I delete a customer from ready2order?
  - id: customerMergeCustomers
    intent: Merge customers into one
    question: How do I merge several customers into a single one?
  phrasing_ops: 6
  slug: ready2order-customer-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: The Customer Group API from Ready2order — 2 operation(s) for customer group.
  name: Ready2order Customer Group API
  phrasing_intents:
  - id: customerGroupGetAllCustomerGroups
    intent: List customer groups
    question: What customer groups are set up for my account?
  - id: customerGroupCreateCustomerGroup
    intent: Create a customer group
    question: How do I group customers together?
  - id: customerGroupGetCustomerGroupById
    intent: Get a customer group
    question: What is the name and description of a customer group?
  - id: customerGroupUpdateCustomerGroup
    intent: Update a customer group
    question: Can I rename an existing customer group?
  - id: customerGroupDeleteCustomerGroup
    intent: Delete a customer group
    question: How do I remove a customer group?
  phrasing_ops: 5
  slug: ready2order-customer-group-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: <!-- markdownlint-disable MD041 -- tag description snippet, not a standalone document; the tag name serves as the heading in the API docs --> A daily report represents a business day at the point of s
  name: Ready2order Daily Report API
  phrasing_intents:
  - id: dailyReportOpen
    intent: Open a new daily report
    question: How do I open a daily report for the day?
  - id: dailyReportClose
    intent: Close the daily report
    question: How do I close the daily report and finalise the day?
  - id: dailyReportStatus
    intent: Check whether a daily report is open
    question: Is there a daily report open right now?
  phrasing_ops: 3
  slug: ready2order-daily-report-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: Device
  name: Ready2order Device API
  phrasing_intents:
  - id: deviceList
    intent: List devices
    question: Which devices are connected to my ready2order account?
  phrasing_ops: 1
  slug: ready2order-device-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: <!-- markdownlint-disable MD041 MD051 github-internal-links relative-links -- tag description snippet, not a standalone document; the tag name serves as the heading in the API docs --> Discounts are p
  name: Ready2order Discount API
  phrasing_intents:
  - id: discountGetAll
    intent: List all discounts
    question: Which discounts are set up on my account?
  - id: discountCreate
    intent: Create a discount
    question: How do I add a new discount to a discount group?
  - id: discountFindById
    intent: Get a discount
    question: What is the value and unit of a specific discount?
  - id: discountUpdate
    intent: Update a discount
    question: Can I change the value of an existing discount?
  - id: discountDelete
    intent: Delete a discount
    question: How do I remove a discount I no longer use?
  phrasing_ops: 5
  slug: ready2order-discount-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: <!-- markdownlint-disable MD041 MD051 github-internal-links relative-links -- tag description snippet, not a standalone document; the tag name serves as the heading in the API docs --> Discount groups
  name: Ready2order Discount Group API
  phrasing_intents:
  - id: discountGroupGetAllDiscountGroups
    intent: List discount groups
    question: What discount groups exist in my account?
  - id: discountGroupCreateDiscountGroup
    intent: Create a discount group
    question: How do I create a discount group before I can create discounts?
  - id: discountGroupGetDiscountGroup
    intent: Get a discount group
    question: How do I look up one discount group by its ID?
  - id: discountGroupUpdateDiscountGroup
    intent: Update a discount group
    question: How do I rename an existing discount group?
  - id: discountGroupDeleteDiscountGroup
    intent: Delete a discount group
    question: How do I delete a discount group?
  phrasing_ops: 5
  slug: ready2order-discount-group-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: The Export API from Ready2order — 4 operation(s) for export.
  name: Ready2order Export API
  phrasing_intents:
  - id: exportExportCashbookV3
    intent: Export the cashbook for a date range
    question: Can I export the cashbook as a file for a given period?
  - id: exportExportAccountancy
    intent: Export accountancy data for a date
    question: Can I export accountancy data for a single day?
  - id: exportExportCashbook
    intent: Export the cashbook for a date range
    question: Can I export the cashbook for a month or year?
  - id: exportExportSales
    intent: Export sales data for a month and year
    question: Can I export sales data for a specific month and year?
  phrasing_ops: 4
  slug: ready2order-export-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: The Grant Access Token API from Ready2order — 2 operation(s) for grant access token.
  name: Ready2order Grant Access Token API
  phrasing_intents:
  - id: grantAccessTokenCreateGrantAccessToken
    intent: Request a grant access token
    question: How do I start the ready2order authorization flow for a merchant?
  - id: grantAccessTokenGetGrantAccessTokenStatus
    intent: Check a grant access token's status
    question: Has the merchant accepted the access grant token?
  phrasing_ops: 2
  slug: ready2order-grant-access-token-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: The Job Status API from Ready2order — 1 operation(s) for job status.
  name: Ready2order Job Status API
  phrasing_intents:
  - id: jobStatusGetStatusById
    intent: Get a job status by ID
    question: How do I check the status of a specific job by its ID?
  phrasing_ops: 1
  slug: ready2order-job-status-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: The Language API from Ready2order — 2 operation(s) for language.
  name: Ready2order Language API
  phrasing_intents:
  - id: languageGetAll
    intent: List all languages
    question: Which languages does ready2order support?
  - id: languageFindById
    intent: Look up a language by ID
    question: How do I get the name of a language from its ID?
  phrasing_ops: 2
  slug: ready2order-language-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: The Legal Form API from Ready2order — 2 operation(s) for legal form.
  name: Ready2order Legal Form API
  phrasing_intents:
  - id: legalFormGetAll
    intent: List all legal forms
    question: Which legal forms are available in ready2order?
  - id: legalFormFindById
    intent: Get a legal form by id
    question: How do I fetch one legal form by its id?
  phrasing_ops: 2
  slug: ready2order-legal-form-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: The Order API from Ready2order — 2 operation(s) for order.
  name: Ready2order Order API
  phrasing_intents:
  - id: orderGetAllPaginated
    intent: List orders
    question: How do I see all orders on a table?
  - id: orderCreate
    intent: Create an order
    question: How do I create a new order for a table?
  - id: orderTransfer
    intent: Move unbilled order items between tables
    question: How do I move orders from one table to another?
  phrasing_ops: 3
  slug: ready2order-order-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: The Payment Method API from Ready2order — 2 operation(s) for payment method.
  name: Ready2order Payment Method API
  phrasing_intents:
  - id: paymentMethodGetAll
    intent: List payment methods
    question: What payment methods are set up on my account?
  - id: paymentMethodCreatePaymentMethod
    intent: Create a payment method
    question: How do I add a new payment method to an account?
  - id: paymentMethodFindById
    intent: Get a payment method
    question: How do I look up one payment method by ID?
  - id: paymentMethodUpdatePaymentMethod
    intent: Update a payment method
    question: Can I change the name of an existing payment method?
  - id: paymentMethodDeletePaymentMethod
    intent: Delete a payment method
    question: How do I remove a payment method from an account?
  phrasing_ops: 5
  slug: ready2order-payment-method-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: The Payment Method Type API from Ready2order — 2 operation(s) for payment method type.
  name: Ready2order Payment Method Type API
  phrasing_intents:
  - id: paymentMethodTypeGetAll
    intent: List all payment method types
    question: Which payment method types can I accept?
  - id: paymentMethodTypeFindById
    intent: Get a payment method type
    question: How do I look up one payment method type by ID?
  phrasing_ops: 2
  slug: ready2order-payment-method-type-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: The Print Job API from Ready2order — 2 operation(s) for print job.
  name: Ready2order Print Job API
  phrasing_intents:
  - id: printJobGetNotPrinted
    intent: List print jobs waiting to print
    question: Which print jobs are still waiting to be printed?
  - id: printJobCreate
    intent: Print a logo on a product
    question: How do I print a logo on a product?
  - id: printJobDeleteById
    intent: Delete a print job
    question: How do I remove a print job?
  phrasing_ops: 3
  slug: ready2order-print-job-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: <!-- markdownlint-disable MD041 MD051 github-internal-links relative-links -- tag description snippet, not a standalone document; the tag name serves as the heading in the API docs --> Printers repres
  name: Ready2order Printer API
  phrasing_intents:
  - id: printerGetAll
    intent: List printers registered to the account
    question: Which printers are registered to my account?
  - id: printerFindById
    intent: Get a printer by ID
    question: How do I look up one printer by its ID?
  - id: printerTestPrint
    intent: Send a test page to the default printer
    question: How do I send a test page to my default printer?
  phrasing_ops: 3
  slug: ready2order-printer-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: <!-- markdownlint-disable MD041 MD051 github-internal-links relative-links -- tag description snippet, not a standalone document; the tag name serves as the heading in the API docs --> A printer profi
  name: Ready2order Printer Profile API
  phrasing_intents:
  - id: printerProfileGetAll
    intent: List printer profiles
    question: Which printer profiles are configured for my account?
  phrasing_ops: 1
  slug: ready2order-printer-profile-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: <!-- markdownlint-disable MD041 MD051 github-internal-links relative-links -- tag description snippet, not a standalone document; the tag name serves as the heading in the API docs --> Products are th
  name: Ready2order Product API
  phrasing_intents:
  - id: productCreateBatch
    intent: Create products in bulk
    question: How do I add many products to ready2order in one request?
  - id: productUpdateStockInBatch
    intent: Update stock for several products
    question: How do I update stock levels for many products at once?
  - id: productGetAll
    intent: List products
    question: What products are in my ready2order account?
  - id: productCreate
    intent: Create a product
    question: How do I add a new product with a price and VAT?
  - id: productFindById
    intent: Get a product
    question: How do I look up one product by its ID?
  - id: productUpdate
    intent: Update a product
    question: How do I change a product's price or description?
  - id: productDelete
    intent: Delete a product
    question: How do I remove a product from ready2order?
  - id: productGetStockByItemNumber
    intent: Get stock by item number
    question: How do I check stock for a product when I only have its item number?
  phrasing_ops: 20
  slug: ready2order-product-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: The Product Group API from Ready2order — 3 operation(s) for product group.
  name: Ready2order Product Group API
  phrasing_intents:
  - id: productGroupGetAllPaginated
    intent: List product groups
    question: Which product groups exist in ready2order?
  - id: productGroupCreate
    intent: Create a product group
    question: How do I create a new product group?
  - id: productGroupFindById
    intent: Get a product group
    question: What are the details of one product group?
  - id: productGroupUpdateById
    intent: Update a product group
    question: How do I rename or deactivate a product group?
  - id: productGroupDeleteById
    intent: Delete a product group
    question: How do I delete a product group?
  - id: productGroupFindWithProductsById
    intent: Get a product group with its products
    question: Which products belong to a product group?
  phrasing_ops: 6
  slug: ready2order-product-group-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: The Storno API from Ready2order — 2 operation(s) for storno.
  name: Ready2order Storno API
  phrasing_intents:
  - id: stornoGetAll
    intent: List storno records
    question: Which storno records have been created in ready2order?
  - id: stornoCreate
    intent: Create a storno record
    question: How do I create a new storno record?
  - id: stornoFindById
    intent: Get a storno record
    question: What are the details of one storno record?
  - id: stornoUpdateById
    intent: Update a storno record
    question: How do I rename an existing storno record?
  - id: stornoDeleteById
    intent: Delete a storno record
    question: How do I delete a storno record?
  phrasing_ops: 5
  slug: ready2order-storno-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: The Table API from Ready2order — 2 operation(s) for table.
  name: Ready2order Table API
  phrasing_intents:
  - id: tableGetAll
    intent: List tables
    question: Which tables are set up in ready2order?
  - id: tableCreate
    intent: Create a table
    question: How do I add a new table to a location?
  - id: tableFindById
    intent: Get a table
    question: What are the details of one table?
  - id: tableUpdateById
    intent: Update a table
    question: Can I rename an existing table?
  - id: tableDeleteById
    intent: Delete a table
    question: How do I remove a table?
  phrasing_ops: 5
  slug: ready2order-table-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: The Table Area API from Ready2order — 2 operation(s) for table area.
  name: Ready2order Table Area API
  phrasing_intents:
  - id: tableAreaGetAll
    intent: List table areas
    question: Which table areas are set up in my ready2order account?
  - id: tableAreaCreate
    intent: Create a table area
    question: How do I add a new table area for guests?
  - id: tableAreaFindById
    intent: Get a table area
    question: What are the settings of one table area?
  - id: tableAreaUpdateById
    intent: Update a table area
    question: How do I rename an existing table area?
  - id: tableAreaDeleteById
    intent: Delete a table area
    question: How do I remove a table area?
  phrasing_ops: 5
  slug: ready2order-table-area-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: The Terminal Transaction API from Ready2order — 3 operation(s) for terminal transaction.
  name: Ready2order Terminal Transaction API
  phrasing_intents:
  - id: terminalTransactionInit
    intent: Start a terminal transaction
    question: How do I start a new payment on a terminal?
  - id: terminalTransactionTriggerBillCreation
    intent: Create a bill from a terminal transaction
    question: How do I generate a bill from a terminal transaction?
  - id: terminalTransactionStatus
    intent: Check a terminal transaction's status
    question: Has a terminal transaction been paid yet?
  - id: terminalTransactionAbort
    intent: Abort a terminal transaction
    question: How do I cancel a terminal payment before it is paid?
  phrasing_ops: 4
  slug: ready2order-terminal-transaction-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: Units
  name: Ready2order Units API
  phrasing_intents:
  - id: unitsGetAll
    intent: List product units
    question: What units are available for my products?
  phrasing_ops: 1
  slug: ready2order-units-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: The User API from Ready2order — 3 operation(s) for user.
  name: Ready2order User API
  phrasing_intents:
  - id: userGetAll
    intent: List users
    question: Which users are set up in ready2order?
  - id: userCreate
    intent: Create a user
    question: How do I add a new user with a password?
  - id: userFindById
    intent: Get a user
    question: What are the details of one user?
  - id: userUpdateById
    intent: Update a user
    question: How do I change a user's password or printer?
  - id: userDeleteById
    intent: Delete a user
    question: How do I remove a user account?
  - id: userUpdatePasswordById
    intent: Change a user's password
    question: How do I reset a user's password?
  - id: userGetSignInToken
    intent: Get a sign-in token for a user
    question: How do I generate a sign-in token for a user?
  phrasing_ops: 7
  slug: ready2order-user-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: The User Roles API from Ready2order — 1 operation(s) for user roles.
  name: Ready2order User Roles API
  phrasing_intents:
  - id: userRolesGetAll
    intent: List user roles
    question: Which roles can users be assigned in ready2order?
  phrasing_ops: 1
  slug: ready2order-user-roles-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: <!-- markdownlint-disable MD041 MD051 github-internal-links relative-links -- tag description snippet, not a standalone document; the tag name serves as the heading in the API docs --> VAT rates defin
  name: Ready2order Vat Rate API
  phrasing_intents:
  - id: vatRateGetAll
    intent: List VAT rates
    question: Which VAT rates are configured for my account?
  phrasing_ops: 1
  slug: ready2order-vat-rate-api
- baseURL: https://api.ready2order.com/v1
  baseurl_source: declared
  description: <!-- markdownlint-disable MD041 MD051 github-internal-links relative-links -- tag description snippet, not a standalone document; the tag name serves as the heading in the API docs --> Webhooks push e
  name: Ready2order Webhook API
  phrasing_intents:
  - id: webhookFind
    intent: Get the webhook URL
    question: What URL is my account's webhook currently set to?
  - id: webhookUpdateWebhookUrl
    intent: Set the webhook URL
    question: How do I point my account's webhook at a new URL?
  - id: webhookFindWebhookEvents
    intent: List webhook events
    question: Which event types are currently enabled on my account's webhook?
  - id: webhookUpdateWebhookEvent
    intent: Add or remove webhook events
    question: How do I start receiving a new event type on my webhook?
  phrasing_ops: 4
  slug: ready2order-webhook-api
artifact_total: 83
asyncapis:
- description: ''
  name: Ready2Order Webhooks
  slug: ready2order-webhooks
collections:
- collection_type: open
  name: ready2order Public Account Token API
  slug: open-ready2order-account-token-api
- collection_type: open
  name: ready2order Public Account Token Accounting Financial Year API
  slug: open-ready2order-accounting-financial-year-api
- collection_type: open
  name: ready2order Public Account Token Bill API
  slug: open-ready2order-bill-api
- collection_type: open
  name: ready2order Public Account Token Bill Type API
  slug: open-ready2order-bill-type-api
- collection_type: open
  name: ready2order Public Account Token Country API
  slug: open-ready2order-country-api
- collection_type: open
  name: ready2order Public Account Token Coupon API
  slug: open-ready2order-coupon-api
- collection_type: open
  name: ready2order Public Account Token Coupon Category API
  slug: open-ready2order-coupon-category-api
- collection_type: open
  name: ready2order Public Account Token Currency API
  slug: open-ready2order-currency-api
- collection_type: open
  name: ready2order Public Account Token Customer API
  slug: open-ready2order-customer-api
- collection_type: open
  name: ready2order Public Account Token Customer Group API
  slug: open-ready2order-customer-group-api
- collection_type: open
  name: ready2order Public Account Token Daily Report API
  slug: open-ready2order-daily-report-api
- collection_type: open
  name: ready2order Public Account Token Device API
  slug: open-ready2order-device-api
- collection_type: open
  name: ready2order Public Account Token Discount API
  slug: open-ready2order-discount-api
- collection_type: open
  name: ready2order Public Account Token Discount Group API
  slug: open-ready2order-discount-group-api
- collection_type: open
  name: ready2order Public Account Token Export API
  slug: open-ready2order-export-api
- collection_type: open
  name: ready2order Public Account Token Grant Access Token API
  slug: open-ready2order-grant-access-token-api
- collection_type: open
  name: ready2order Public Account Token Job Status API
  slug: open-ready2order-job-status-api
- collection_type: open
  name: ready2order Public Account Token Language API
  slug: open-ready2order-language-api
- collection_type: open
  name: ready2order Public Account Token Legal Form API
  slug: open-ready2order-legal-form-api
- collection_type: open
  name: ready2order Public Account Token Order API
  slug: open-ready2order-order-api
- collection_type: open
  name: ready2order Public Account Token Payment Method API
  slug: open-ready2order-payment-method-api
- collection_type: open
  name: ready2order Public Account Token Payment Method Type API
  slug: open-ready2order-payment-method-type-api
- collection_type: open
  name: ready2order Public Account Token Print Job API
  slug: open-ready2order-print-job-api
- collection_type: open
  name: ready2order Public Account Token Printer API
  slug: open-ready2order-printer-api
- collection_type: open
  name: ready2order Public Account Token Printer Profile API
  slug: open-ready2order-printer-profile-api
- collection_type: open
  name: ready2order Public Account Token Product API
  slug: open-ready2order-product-api
- collection_type: open
  name: ready2order Public Account Token Product Group API
  slug: open-ready2order-product-group-api
- collection_type: open
  name: ready2order Public Account Token Storno API
  slug: open-ready2order-storno-api
- collection_type: open
  name: ready2order Public Account Token Table API
  slug: open-ready2order-table-api
- collection_type: open
  name: ready2order Public Account Token Table Area API
  slug: open-ready2order-table-area-api
- collection_type: open
  name: ready2order Public Account Token Terminal Transaction API
  slug: open-ready2order-terminal-transaction-api
- collection_type: open
  name: ready2order Public Account Token Units API
  slug: open-ready2order-units-api
- collection_type: open
  name: ready2order Public Account Token User API
  slug: open-ready2order-user-api
- collection_type: open
  name: ready2order Public Account Token User Roles API
  slug: open-ready2order-user-roles-api
- collection_type: open
  name: ready2order Public Account Token Vat Rate API
  slug: open-ready2order-vat-rate-api
- collection_type: open
  name: ready2order Public Account Token Webhook API
  slug: open-ready2order-webhook-api
common:
- group: operate
  href: https://artifacts.apis.io/ready2order/rate-limits/ready2order-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ready2order-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ready2order/plans/ready2order-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ready2order-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.ready2order.com/
- group: other
  href: https://artifacts.apis.io/ready2order/capabilities/ready2order-capability-edges.yml
  title: Ready2order Business Capability Map
  type: CapabilityMap
  url: capabilities/ready2order-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ready2order.com/en/api/
- group: docs
  title: ''
  type: Documentation
  url: https://ready2order.com/api/doc
- group: docs
  title: ''
  type: APIReference
  url: https://ready2order.com/api/doc
- group: operate
  title: ''
  type: Support
  url: https://support.ready2order.com/l/en
- group: commercial
  title: ''
  type: Pricing
  url: https://ready2order.com/en/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://ready2order.com/en/signup/start/
- group: start
  title: ''
  type: Login
  url: https://ready2order.com/en/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ready2order.com/en/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ready2order.com/en/privacy-policy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ready2order
- group: docs
  href: https://artifacts.apis.io/ready2order/openapi/_original/ready2order-openapi-original.json
  title: ''
  type: OpenAPI
  url: openapi/_original/ready2order-openapi-original.json
- group: other
  href: https://artifacts.apis.io/ready2order/overlays/ready2order-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/ready2order-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/ready2order/authentication/ready2order-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ready2order-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ready2order/security/ready2order-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ready2order-domain-security.yml
- group: design
  href: https://artifacts.apis.io/ready2order/conventions/ready2order-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ready2order-conventions.yml
- group: design
  href: https://artifacts.apis.io/ready2order/errors/ready2order-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ready2order-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ready2order/lifecycle/ready2order-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ready2order-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ready2order/conformance/ready2order-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ready2order-conformance.yml
- group: design
  href: https://artifacts.apis.io/ready2order/data-model/ready2order-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ready2order-data-model.yml
- group: agent
  href: https://artifacts.apis.io/ready2order/well-known/ready2order-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ready2order-well-known.yml
- group: build
  href: https://artifacts.apis.io/ready2order/packages/ready2order-packages.yml
  title: ''
  type: Packages
  url: packages/ready2order-packages.yml
- group: build
  href: https://artifacts.apis.io/ready2order/packages/ready2order-packages.yml
  title: ''
  type: SDKs
  url: packages/ready2order-packages.yml
- group: agent
  href: https://artifacts.apis.io/ready2order/mcp/ready2order-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/ready2order-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ready2order/llms/ready2order-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ready2order-llms.txt
- group: design
  href: https://artifacts.apis.io/ready2order/asyncapi/ready2order-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/ready2order-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/ready2order/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/ready2order/terms/ready2order-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ready2order-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ready2order/privacy/ready2order-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ready2order-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ready2order/eligibility/ready2order-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ready2order-eligibility.yml
created: '2026-07-17'
description: ready2order is an Austrian cloud point-of-sale (POS) system for small businesses in gastronomy, retail, and services, running on tablets, phones, computers, and dedicated terminals. Its Public API (v1) lets integrations manage the full POS surface — products and product groups, stock, orders and tables, bills/invoices, customers and customer groups, coupons, discounts, payment methods, printing, daily reports, and accounting exports — secured with a Bearer Account Token and kept in sync through 17 push webhook events. The platform is tax-office compliant for Austria, Germany, and Switzerland. Surfaced as a portfolio company of Speedinvest and enriched into the API Evangelist network from its published OpenAPI and developer documentation.
finops:
- has_sources: true
  method: derived
  name: Ready2order Finops
  primary_unit: hardware
  service_category: ''
  slug: ready2order-finops
  template: false
image: https://ready2order.com/favicon.ico
layout: provider
modified: '2026-07-20'
name: Ready2order
nav: Providers
network: true
overview: 'Ready2order publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 36 APIs, including Account Token API, Accounting Financial Year API, Bill API, and 33 more. Tagged areas include Company, Point-of-Sale, Payments, Retail, and Gastronomy.


  The Ready2order catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Ready2order''s developer surface includes documentation, API reference, support, pricing, signup flow, authentication, and 27 more developer resources.'
plans:
- name: Ready2order Plans Pricing
  plan_count: 13
  slug: ready2order-plans-pricing
- name: Ready2order Price Estimates
  plan_count: 0
  slug: ready2order-price-estimates
random_paper: 3
rate_limits:
- limit_count: 1
  name: Ready2order Rate Limits
  slug: ready2order-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Ready2order API Rules
  rule_count: 56
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 5
  slug: ready2order-rules
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.1
      facet: regulatory
      mean: 19.5
      score: 20.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.97
  coverage:
    artifact_dirs: 34
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 60.7
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 31.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - austria
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 54.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 36
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ready2order/ready2order-2026-08-17T081455.png
security:
- kind: authentication
  name: Ready2order Authentication
  slug: ready2order-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Ready2order Domain Security
  slug: ready2order-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Create customers and issue bills
  slug: ready2order-invoice-and-customer
  url: https://artifacts.apis.io/ready2order/skills/ready2order-invoice-and-customer.md
- name: Manage the ready2order product catalog
  slug: ready2order-manage-catalog
  url: https://artifacts.apis.io/ready2order/skills/ready2order-manage-catalog.md
- name: Subscribe to ready2order webhook events
  slug: ready2order-webhook-sync
  url: https://artifacts.apis.io/ready2order/skills/ready2order-webhook-sync.md
slug: ready2order
tags:
- Company
- Point-of-Sale
- Payments
- Retail
- Gastronomy
- Cash Register
- Software-as-a-Service
website: https://www.ready2order.com/
---
