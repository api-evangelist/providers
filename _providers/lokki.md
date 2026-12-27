---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Action Log API from Lokki — 3 operation(s) for action log.
  name: Lokki Action Log API
  phrasing_intents:
  - id: getActionLogs
    intent: List admin action logs
    question: What changes did a user make to a document in the admin?
  - id: getActionLogHistory
    intent: Get the history of changes to a document
    question: How do I see every change made to a single document?
  - id: revertActionLogChange
    intent: Revert a change recorded in the action log
    question: How do I undo a change that was logged in the action log?
  phrasing_ops: 3
  slug: lokki-action-log-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Admin API from Lokki — 70 operation(s) for admin.
  name: Lokki Admin API
  phrasing_intents:
  - id: reindexCompany
    intent: Reindex a company in the search engine
    question: How do I force the search engine to reindex a company?
  - id: deindexCompany
    intent: Remove a company from the search engine
    question: How do I take a company off the search engine?
  - id: getCompanyVisibilityReport
    intent: Get a company's search visibility report
    question: How visible is a company in search results?
  - id: getItemVisibilityReport
    intent: Get an item's search visibility report
    question: How visible is a single item in search?
  - id: getAdminCheckEmailUsed
    intent: Check whether an email is already used
    question: Is an email address already taken by another company?
  - id: getAdminCompanyEmployees
    intent: List a company's employees
    question: Who are the employees of a company?
  - id: getAdminCompanyStats
    intent: Get a company's stats for a date range
    question: What are the stats for a company between two dates?
  - id: getAdminCompanyById
    intent: Get a company by its admin ID
    question: How do I look up a company using its admin ID?
  phrasing_ops: 75
  slug: lokki-admin-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The ahrefs API from Lokki — 1 operation(s) for ahrefs.
  name: Lokki Ahrefs API
  phrasing_intents:
  - id: triggerAhrefsMonitoring
    intent: Run an Ahrefs SEO check on demand
    question: How do I trigger an Ahrefs SEO check for my site right now?
  phrasing_ops: 1
  slug: lokki-ahrefs-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Ancv API from Lokki — 3 operation(s) for ancv.
  name: Lokki Ancv API
  phrasing_intents:
  - id: getAncvPreTransactionQrCode
    intent: Get a prepaid ANCV QR code
    question: How do I get the QR code for a prepaid ANCV transaction?
  - id: authenticateAncvTransaction
    intent: Authenticate an ANCV transaction
    question: How do I authenticate an ANCV transaction with a beneficiary?
  - id: getAncvTransaction
    intent: Get an ANCV transaction
    question: What is the status of an ANCV transaction?
  phrasing_ops: 3
  slug: lokki-ancv-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Api Key API from Lokki — 5 operation(s) for api key.
  name: Lokki Api Key API
  phrasing_intents:
  - id: createG8ApiKey
    intent: Create a G8 API key
    question: How do I generate a G8 API key for my account?
  - id: getG8ApiKey
    intent: Get my G8 API key
    question: What is my current G8 API key?
  - id: createShifterApiKey
    intent: Create a Shifter API key
    question: How do I create a Shifter API key?
  - id: getShifterApiKey
    intent: Get my Shifter API key
    question: What is my current Shifter API key?
  - id: createPartnerApiKey
    intent: Create a partner API key
    question: How do I create a partner API key with a general scope?
  phrasing_ops: 5
  slug: lokki-api-key-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Api Key V2 API from Lokki — 2 operation(s) for api key v2.
  name: Lokki Api Key V2 API
  phrasing_intents:
  - id: postOneApiKeyV2
    intent: Create an API key
    question: How do I create a new API key for a user?
  - id: getManyApiKeyV2
    intent: List API keys
    question: Which API keys have been created recently?
  - id: getOneApiKeyV2
    intent: Get an API key
    question: What scopes does a particular API key have?
  - id: patchOneApiKeyV2
    intent: Update an API key
    question: Can I deactivate an API key without deleting it?
  - id: deleteOneApiKeyV2
    intent: Delete an API key
    question: How do I revoke an API key?
  phrasing_ops: 5
  slug: lokki-api-key-v2-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Auth API from Lokki — 1 operation(s) for auth.
  name: Lokki Auth API
  phrasing_intents:
  - id: getThirdPartyAuthentificationUrl
    intent: Get a third-party sign-in link
    question: How do I get a link to let users sign in with Google or Apple?
  phrasing_ops: 1
  slug: lokki-auth-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Aws S3 API from Lokki — 2 operation(s) for aws s3.
  name: Lokki Aws S3 API
  phrasing_intents:
  - id: awsS3UploadImage
    intent: Upload an image to AWS S3
    question: How do I upload a product image to AWS S3 for the online store?
  - id: awsS3DuplicateImage
    intent: Duplicate an image in AWS S3
    question: How do I copy an existing image to a new key in S3?
  phrasing_ops: 2
  slug: lokki-aws-s3-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Bookings API from Lokki — 10 operation(s) for bookings.
  name: Lokki Bookings API
  phrasing_intents:
  - id: getBookingPaymentRequestState
    intent: Check a booking payment request's state
    question: Has the customer paid the payment request on my booking?
  - id: initBookingPaymentRequestStripe
    intent: Get a Stripe client secret for a booking payment request
    question: How do I get a Stripe PaymentIntent secret for a booking payment request?
  - id: getBookingsByStatus
    intent: List my bookings by status
    question: Which of my bookings are still pending or confirmed?
  - id: getBookingsRemainingActions
    intent: List pending actions on my bookings
    question: What actions are still left on my bookings?
  - id: getBooking
    intent: Get one of my bookings
    question: What are the details of a booking I made?
  - id: getBookingAccessHint
    intent: Get a hint to access a booking I can't see
    question: I can't access a booking, what should I do?
  - id: cancelBooking
    intent: Cancel a booking
    question: How do I cancel a booking I made?
  - id: submitSurveyAnswers
    intent: Submit participant survey answers
    question: How do I answer the participant survey for a booking?
  phrasing_ops: 10
  slug: lokki-bookings-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Business Registry API from Lokki — 1 operation(s) for business registry.
  name: Lokki Business Registry API
  phrasing_intents:
  - id: getBusinessInformation
    intent: Look up a business by registration number
    question: How do I verify a company's registration number in a given country?
  phrasing_ops: 1
  slug: lokki-business-registry-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Cart Suggestion API from Lokki — 4 operation(s) for cart suggestion.
  name: Lokki Cart Suggestion API
  phrasing_intents:
  - id: suggestCarts
    intent: Suggest rental carts for a user
    question: How do I suggest rental carts for a guest based on their dates and location?
  - id: precheckCartSuggestion
    intent: Precheck a cart suggestion
    question: Can I check whether a cart suggestion would be possible before sending it?
  - id: searchCartsForAdmin
    intent: Search cart suggestions for an admin
    question: How does an admin search cart suggestions for a user?
  - id: getCartSuggestion
    intent: Get a cart suggestion
    question: How do I fetch one cart suggestion by its ID?
  phrasing_ops: 4
  slug: lokki-cart-suggestion-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Catalogue API from Lokki — 5 operation(s) for catalogue.
  name: Lokki Catalogue API
  phrasing_intents:
  - id: getCatalogueOverview
    intent: Get the catalogue overview
    question: What does my product catalogue look like overall?
  - id: updateItemOrder
    intent: Reorder catalogue items
    question: How do I change the order my products appear in?
  - id: generateItemTranslations
    intent: Translate a catalogue item
    question: How do I translate a product into another language?
  - id: getCategoryPredictions
    intent: Predict a product's category
    question: Which category should a product name be put in?
  - id: generateProductDescription
    intent: Generate a product description
    question: How do I generate a product description from a product name?
  phrasing_ops: 5
  slug: lokki-catalogue-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Chaos API from Lokki — 6 operation(s) for chaos.
  name: Lokki Chaos API
  phrasing_intents:
  - id: getNotfound
    intent: Trigger a not-found response
    question: Can I get a 404 response from the API for testing?
  - id: getWarning
    intent: Trigger a warning log
    question: Can I generate a warning log for testing?
  - id: getErrorThrown
    intent: Trigger an error thrown
    question: Can I make the API throw an error on demand?
  - id: getErrorLog
    intent: Get the error log
    question: Can I read the error log from the chaos endpoints?
  - id: trigger20Timeout
    intent: Trigger a 22-second timeout
    question: Can I make the API time out after 22 seconds?
  - id: trigger35Timeout
    intent: Trigger a 35-second timeout
    question: Can I make the API time out after 35 seconds?
  phrasing_ops: 6
  slug: lokki-chaos-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Company API from Lokki — 104 operation(s) for company.
  name: Lokki Company API
  slug: lokki-company-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Company Payout API from Lokki — 1 operation(s) for company payout.
  name: Lokki Company Payout API
  phrasing_intents:
  - id: getPayoutRelatedTransactionsCsv
    intent: Download the transactions behind a payout
    question: Can I get the individual transactions that made up a payout?
  phrasing_ops: 1
  slug: lokki-company-payout-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Company Redirect API from Lokki — 1 operation(s) for company redirect.
  name: Lokki Company Redirect API
  phrasing_intents:
  - id: getCompanyRedirect
    intent: Get a company's redirect
    question: How do I get the redirect target for an archived company?
  phrasing_ops: 1
  slug: lokki-company-redirect-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Company Signatures API from Lokki — 1 operation(s) for company signatures.
  name: Lokki Company Signatures API
  phrasing_intents:
  - id: getManyCompanySignatures
    intent: List company signatures
    question: Which company signatures have been created by a given user?
  - id: createOneCompanySignature
    intent: Create a company signature
    question: How do I add a new signature to a company's record?
  phrasing_ops: 2
  slug: lokki-company-signatures-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Customer API from Lokki — 8 operation(s) for customer.
  name: Lokki Customer API
  phrasing_intents:
  - id: getManyCustomers
    intent: Query many customers
    question: Can I fetch a batch of customers matching some criteria?
  - id: createCustomer
    intent: Create a customer
    question: How do I add a new customer to Lokki?
  - id: listCustomers
    intent: List customers
    question: How do I list all customers in the Lokki system?
  - id: updateCustomer
    intent: Update a customer
    question: How do I change an existing customer's email or phone?
  - id: deleteCustomer
    intent: Delete a customer
    question: How do I remove a customer from Lokki?
  - id: getCustomerById
    intent: Get a customer
    question: How do I look up a customer by their ID?
  - id: getCustomerCsv
    intent: Export customers as CSV
    question: How do I download all customers as a CSV file?
  - id: listSelectCustomers
    intent: Get specific customers by ID
    question: How do I fetch several customers at once by their IDs?
  phrasing_ops: 11
  slug: lokki-customer-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Customer Model API from Lokki — 3 operation(s) for customer model.
  name: Lokki Customer Model API
  phrasing_intents:
  - id: bulkCreateCustomerModels
    intent: Bulk create customer models
    question: Can I create many customer models in a single request?
  - id: bulkUpdateCustomerModels
    intent: Bulk update customer models
    question: How do I update several customer models in one request?
  - id: listCompanyCustomerModel
    intent: List all customer models
    question: Which customer models exist across the whole company?
  - id: listCustomerModels
    intent: List a company's customer models
    question: What customer models does one company have?
  phrasing_ops: 4
  slug: lokki-customer-model-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Delivery API from Lokki — 13 operation(s) for delivery.
  name: Lokki Delivery API
  phrasing_intents:
  - id: createDelivery
    intent: Create a delivery
    question: How do I create a new delivery with its stops and date?
  - id: getDeliveryDistance
    intent: Get the distance to a location
    question: How far is a delivery location from a given latitude and longitude?
  - id: getAllDeliveries
    intent: List all deliveries
    question: What deliveries have been created in Lokki?
  - id: getDeliveriesByDate
    intent: List deliveries for a date
    question: Which deliveries are scheduled for a particular day?
  - id: getNotAssignedDeliveriesByDate
    intent: List deliveries not yet assigned
    question: Which deliveries on a given date have no driver assigned?
  - id: getDeliveryById
    intent: Get a delivery by id
    question: How do I look up one delivery by its id?
  - id: getDeliveryStopById
    intent: Get one stop on a delivery
    question: How do I see a single stop on a delivery?
  - id: getDeliveryByOrderId
    intent: Get a delivery by order id
    question: Which delivery is an order assigned to?
  phrasing_ops: 13
  slug: lokki-delivery-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Document API from Lokki — 4 operation(s) for document.
  name: Lokki Document API
  phrasing_intents:
  - id: downloadDocument
    intent: Download a product description document
    question: How do I download a product description document by its key?
  - id: downloadMultipleDocuments
    intent: Download several product description documents
    question: Can I download several product description files at once?
  - id: uploadDocumentForItemDescription
    intent: Upload product description documents
    question: How do I upload product description documents for a product?
  - id: deleteDocument
    intent: Delete a product description document
    question: How do I delete a product description document?
  phrasing_ops: 4
  slug: lokki-document-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Document Model API from Lokki — 3 operation(s) for document model.
  name: Lokki Document Model API
  phrasing_intents:
  - id: getDocumentModelsByCompany
    intent: List a company's document models
    question: Which document models are configured for my company?
  - id: getDocumentModelById
    intent: Get one document model
    question: How do I look up a single document model by its ID?
  - id: updateDocumentModel
    intent: Update a quote or proposal model
    question: How do I change the legal mentions on a proposal model?
  - id: deleteDocumentModelsById
    intent: Delete a document model
    question: How do I delete a document model?
  - id: createDocumentModel
    intent: Create a quote or proposal model
    question: How do I set up a company's quote model?
  phrasing_ops: 5
  slug: lokki-document-model-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Document State API from Lokki — 2 operation(s) for document state.
  name: Lokki Document State API
  phrasing_intents:
  - id: getDocumentStateAttachmentFilesPreview
    intent: Preview attachment files for a document state
    question: Can I preview the files attached to a document state before uploading?
  - id: uploadDocumentStateAttachmentFiles
    intent: Upload attachment files for a document state
    question: How do I attach files to a document state for an order?
  phrasing_ops: 2
  slug: lokki-document-state-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Editorial API from Lokki — 3 operation(s) for editorial.
  name: Lokki Editorial API
  phrasing_intents:
  - id: getOneGlobal
    intent: Get a global editorial value
    question: How do I read a global value like the site's copyright text?
  - id: getManyCollectionDocuments
    intent: List documents in an editorial collection
    question: How do I list all blog posts or pages in a collection?
  - id: getOneCollectionDocument
    intent: Read one editorial document
    question: Can I fetch a single article or product page by its slug?
  phrasing_ops: 3
  slug: lokki-editorial-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Email Template API from Lokki — 4 operation(s) for email template.
  name: Lokki Email Template API
  phrasing_intents:
  - id: getEmailTemplatesByCompany
    intent: List email templates for a company
    question: Which email templates are available for my company?
  - id: getEmailTemplateById
    intent: Get an email template
    question: How do I fetch one email template by its id?
  - id: deleteEmailTemplateById
    intent: Delete an email template
    question: Can I delete an email template I no longer use?
  - id: createEmailTemplate
    intent: Create an email template
    question: How do I add a new email template for a company?
  - id: updateEmailTemplate
    intent: Update an email template
    question: Can I change the content of an existing email template?
  phrasing_ops: 5
  slug: lokki-email-template-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Employee API from Lokki — 7 operation(s) for employee.
  name: Lokki Employee API
  phrasing_intents:
  - id: getMyCompanyEmployees
    intent: List my company's employees
    question: Who are the employees in my company?
  - id: addEmployee
    intent: Add an employee
    question: How do I add a new employee to my company?
  - id: updateEmployeeAccess
    intent: Change an employee's access level
    question: How do I change an employee's access level?
  - id: updateEmployeeInfos
    intent: Update an employee's profile
    question: How do I deactivate an employee's account?
  - id: deleteEmployee
    intent: Remove an employee
    question: How do I remove an employee from my company?
  - id: getEmployeeRegistrationInformation
    intent: Get registration details for an employee
    question: What registration details are needed to add an employee?
  - id: validateEmployee
    intent: Validate an employee's registration
    question: How do I validate an employee's registration with a password?
  phrasing_ops: 7
  slug: lokki-employee-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Export Csv API from Lokki — 2 operation(s) for export csv.
  name: Lokki Export Csv API
  phrasing_intents:
  - id: generateOrdersProductSurveyCsv
    intent: Export orders product survey data as CSV
    question: Can I export the product survey CSV for orders within a date range?
  - id: exportLCDOrdersCSV
    intent: Export LCD orders as CSV
    question: How do I export LCD orders for a language?
  phrasing_ops: 2
  slug: lokki-export-csv-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The External API from Lokki — 7 operation(s) for external.
  name: Lokki External API
  phrasing_intents:
  - id: external__getManyVerticales
    intent: List verticals for the external API
    question: Which verticals are available to the external API?
  - id: external__getManyCategories
    intent: List categories within a vertical
    question: What categories exist under a given vertical?
  - id: external__getManyStores
    intent: Find stores near a location
    question: Which stores are near a given latitude and longitude?
  - id: external__getCountStores
    intent: Count stores near a location
    question: How many stores are within a radius of a point?
  - id: external__getOneStore
    intent: Get a store by slug
    question: How do I look up a store by its slug?
  - id: external__getOneStoreItem
    intent: Get one item from a store
    question: How do I fetch a single item from a store by item ID?
  - id: external__getManyStoreItems
    intent: List a store's items
    question: What items does a store carry?
  phrasing_ops: 7
  slug: lokki-external-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The External Companies API from Lokki — 11 operation(s) for external companies.
  name: Lokki External Companies API
  phrasing_intents:
  - id: getAllExternalCompanies
    intent: List all external companies
    question: Which external companies are in the Lokki database?
  - id: searchExternalCompanies
    intent: Search external companies
    question: How do I find external companies in a vertical?
  - id: searchCsvExternalCompanies
    intent: Export external companies as CSV
    question: Can I export external companies to a CSV file?
  - id: searchExternalCompaniesNearLatLng
    intent: Find external companies near a location
    question: Which external companies are near a given latitude and longitude?
  - id: getExternalCompanyBySlug
    intent: Get an external company by slug
    question: How do I look up an external company by its slug?
  - id: checkExternalCompanySlug
    intent: Check if an external company slug exists
    question: Is a given external company slug already taken?
  - id: getExternalCompanyById
    intent: Get an external company by ID
    question: How do I fetch an external company record by its ID?
  - id: createExternalCompany
    intent: Create an external company
    question: How do I add a new external company to Lokki?
  phrasing_ops: 11
  slug: lokki-external-companies-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Fathom API from Lokki — 8 operation(s) for fathom.
  name: Lokki Fathom API
  phrasing_intents:
  - id: getFathomTotalVisits
    intent: Get total Fathom visits
    question: How many total visits has Fathom recorded?
  - id: queryFathomAggregationBQ
    intent: Query Fathom visit aggregation
    question: Can I get Fathom visit counts grouped by day or week?
  - id: getFathomVisitsByHost
    intent: Get Fathom visits by host
    question: Which hosts get the most visits in Fathom?
  - id: getFathomVisitsByDevice
    intent: Get Fathom visits by device
    question: How many Fathom visits come from mobile versus desktop?
  - id: getFathomVisitsByCountry
    intent: Get Fathom visits by country
    question: Which countries send the most Fathom visits?
  - id: getFathomUTMCampaign
    intent: Get Fathom visits by UTM campaign
    question: Which UTM campaigns drive the most Fathom visits?
  - id: getFathomUTMSource
    intent: Get Fathom visits by UTM source
    question: Which UTM sources bring the most Fathom visits?
  - id: getFathomUTMMedium
    intent: Get Fathom visits by UTM medium
    question: Which UTM mediums drive the most Fathom visits?
  phrasing_ops: 8
  slug: lokki-fathom-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The G8 Api API from Lokki — 2 operation(s) for g8 api.
  name: Lokki G8 API
  phrasing_intents:
  - id: g8OrderToImport
    intent: Get orders to import from G8
    question: Which orders are waiting to be imported from G8?
  - id: updateOrderG8Id
    intent: Map Lokki orders to G8 order IDs
    question: How do I link Lokki orders to their G8 order IDs?
  phrasing_ops: 2
  slug: lokki-g8-api-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Harvestr API from Lokki — 1 operation(s) for harvestr.
  name: Lokki Harvestr API
  phrasing_intents:
  - id: createFeedback
    intent: Submit feedback about Harvestr
    question: How do I send feedback about Harvestr to the Lokki team?
  phrasing_ops: 1
  slug: lokki-harvestr-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Health API from Lokki — 1 operation(s) for health.
  name: Lokki Health API
  phrasing_intents:
  - id: ping
    intent: Check the API is up
    question: Is the Lokki Health API up right now?
  phrasing_ops: 1
  slug: lokki-health-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Invoice API from Lokki — 2 operation(s) for invoice.
  name: Lokki Invoice API
  phrasing_intents:
  - id: getSubscriptionInvoices
    intent: List subscription invoices
    question: How do I get invoices for a subscription?
  - id: getLokkiPaymentInvoices
    intent: List Lokki payment invoices
    question: Where are the invoices for payments made through Lokki?
  phrasing_ops: 2
  slug: lokki-invoice-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Login API from Lokki — 22 operation(s) for login.
  name: Lokki Login API
  phrasing_intents:
  - id: adminLogAs
    intent: Log in as a user as an admin
    question: How does an admin log in as a specific user in a company?
  - id: goBackOnAdmin
    intent: Return to the admin session
    question: How do I go back to my own admin account after logging in as a user?
  - id: checkTokenAdmin
    intent: Check the admin session token
    question: Is my admin session still valid?
  - id: logAsUserFromRpB2B
    intent: Log in as a user from a B2B partner
    question: How does a B2B partner log in as one of their users?
  - id: goBackOnRpB2B
    intent: Return to the B2B partner session
    question: How do I go back to my own B2B partner account?
  - id: checkTokenRpB2B
    intent: Check the B2B partner session token
    question: Is my B2B partner session still valid?
  - id: checkTokenReconditioner
    intent: Check the reconditioner session token
    question: Is my reconditioner session still valid?
  - id: loginReconditioner
    intent: Log in as a reconditioner
    question: How does a reconditioner log in to the dashboard?
  phrasing_ops: 22
  slug: lokki-login-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Lokkit API from Lokki — 3 operation(s) for lokkit.
  name: Lokki Lokkit API
  phrasing_intents:
  - id: sendLokkitSignupForm
    intent: Submit a Lokkit signup form
    question: How do I sign up a new Lokkit user with their details?
  - id: getLokkitUserData
    intent: Get my Lokkit user data
    question: What launch date and verticals are on my Lokkit profile?
  - id: updateLokkitUserData
    intent: Update my Lokkit launch date and verticals
    question: Can I change the launch date on my Lokkit profile?
  - id: updateLokkitUserDataTask
    intent: Mark a Lokkit task as completed
    question: How do I mark a task on my Lokkit profile as done?
  phrasing_ops: 4
  slug: lokki-lokkit-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Magic Schedule API from Lokki — 2 operation(s) for magic schedule.
  name: Lokki Magic Schedule API
  phrasing_intents:
  - id: triggerMagicScheduleOptimization
    intent: Run magic schedule optimization
    question: How do I kick off magic schedule optimization for my company?
  - id: getMagicScheduleOptimizationState
    intent: Check magic schedule optimization state
    question: Is magic schedule optimization turned on for my company?
  - id: getMagicScheduleOccupancy
    intent: Get magic schedule occupancy
    question: What does magic schedule occupancy look like right now?
  phrasing_ops: 3
  slug: lokki-magic-schedule-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Mail API from Lokki — 7 operation(s) for mail.
  name: Lokki Mail API
  phrasing_intents:
  - id: sendMailOrderEventSessionTimeChange
    intent: Notify of a session time change
    question: How do I email a customer when the session time of an order event changes?
  - id: sendWorkshopOrderMail
    intent: Send a workshop order confirmation
    question: How do I email a customer their workshop order confirmation?
  - id: sendMailStateDocument
    intent: Email a state document for an order
    question: How do I email a state document to a customer?
  - id: getOrderMailStats
    intent: Get mail stats for an order
    question: How many emails has a customer received for an order?
  - id: getWorkshopOrderMailStats
    intent: Get mail stats for a workshop order
    question: How many emails has a customer received for a workshop order?
  - id: getOrderEventMailStats
    intent: Get mail stats for an order event
    question: How many emails has a customer received for an order event?
  - id: getOrderLLDMailStats
    intent: Get mail stats for an LLD order
    question: How many emails were sent for an LLD order?
  phrasing_ops: 7
  slug: lokki-mail-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Mail V2 API from Lokki — 1 operation(s) for mail v2.
  name: Lokki Mail V2 API
  phrasing_intents:
  - id: getEmailStatus
    intent: Check the status of an email
    question: Has the email I sent been delivered?
  phrasing_ops: 1
  slug: lokki-mail-v2-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Maps API from Lokki — 2 operation(s) for maps.
  name: Lokki Maps API
  phrasing_intents:
  - id: getAutosuggestions
    intent: Get address autosuggestions
    question: How do I suggest addresses as a user types a search?
  - id: getAddressByLocationId
    intent: Look up an address by location ID
    question: How do I get the full address for a location ID?
  phrasing_ops: 2
  slug: lokki-maps-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Marketing API from Lokki — 3 operation(s) for marketing.
  name: Lokki Marketing API
  phrasing_intents:
  - id: getConcurrent
    intent: Find renters within a radius of an address
    question: How many renters live within a radius of an address?
  - id: getRentalPlaceRentersCount
    intent: Count renters of rental places
    question: How many renters have booked rental places?
  - id: getVisibilityRentersCount
    intent: Count renters with visibility
    question: How many renters have visibility set?
  phrasing_ops: 3
  slug: lokki-marketing-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Multi Order API from Lokki — 3 operation(s) for multi order.
  name: Lokki Multi Order API
  phrasing_intents:
  - id: multiOrderByOrderId
    intent: Get a multi order
    question: How do I look up a multi order by its ID?
  - id: createMultiOrder
    intent: Create a multi order from order IDs
    question: How do I combine several orders into one multi order?
  - id: addOrderToMultiOrder
    intent: Add an order to a multi order
    question: How do I add an order to an existing multi order?
  phrasing_ops: 3
  slug: lokki-multi-order-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Offline API from Lokki — 1 operation(s) for offline.
  name: Lokki Offline API
  phrasing_intents:
  - id: syncOfflineData
    intent: Sync offline orders
    question: How do I push my offline store orders into Lokki?
  phrasing_ops: 1
  slug: lokki-offline-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Online Store API from Lokki — 34 operation(s) for online store.
  name: Lokki Online Store API
  phrasing_intents:
  - id: getOnlineStoreCart
    intent: Get a company's online store cart
    question: What items are in a company's online store cart?
  - id: setOnlineStoreCart
    intent: Set an online store cart for a company
    question: How do I set the items in a company's online store cart?
  - id: getOnlineStoreDeliveryDistance
    intent: Get delivery distance from a point
    question: How far can an order be delivered from a given latitude and longitude?
  - id: listOnlineStoreItems
    intent: List a company's online store items
    question: Which items are available for rent in a company's online store?
  - id: getOnlineStoreRawItems
    intent: Get raw online store items by ID
    question: Can I fetch the raw details of specific online store items?
  - id: listOnlineStoreItemsFeatured
    intent: List featured online store items
    question: Which items are featured on a company's online store?
  - id: listAllRawOnlineStoreItems
    intent: List all raw items for a rental type
    question: Can I get every raw item record for a rental type at a company?
  - id: listOnlineStoreItemsDay
    intent: List online store items for a day
    question: Which items are available for rent on a specific day?
  phrasing_ops: 37
  slug: lokki-online-store-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Online Store Text API from Lokki — 1 operation(s) for online store text.
  name: Lokki Online Store Text API
  phrasing_intents:
  - id: getOnlineStoreTextByCompanyId
    intent: Get online store text for a company
    question: What text appears on a company's online store?
  - id: updateOnlineStoreTextByCompanyId
    intent: Update online store text for a company
    question: How do I change the retrieval option title on a company's online store?
  phrasing_ops: 2
  slug: lokki-online-store-text-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Order API from Lokki — 48 operation(s) for order.
  name: Lokki Order API
  phrasing_intents:
  - id: getOrderRequestsPaginatedWithMessages
    intent: List order requests with their messages
    question: How do I see all the order requests along with their messages?
  - id: getManyOrders
    intent: List orders with filters
    question: How do I list orders created by a particular customer?
  - id: getOrdersOptimized
    intent: List optimized orders
    question: Is there an optimized endpoint for listing orders?
  - id: getUnpaidOrders
    intent: List unpaid orders
    question: Which orders are still unpaid?
  - id: getOrderRequestById
    intent: Get an order request
    question: How do I fetch one order request by its ID?
  - id: ordersInfoByCustomerId
    intent: Get a customer's order info for a year
    question: How many orders has a customer placed in a given year?
  - id: getOrdersBySubProductId
    intent: List orders for a sub-product
    question: Which orders were placed for a particular sub-product?
  - id: listLokkiPaymentOrderTransactions
    intent: List payment order transactions
    question: How do I list payment order transactions for a company?
  phrasing_ops: 48
  slug: lokki-order-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Order Deliveries API from Lokki — 1 operation(s) for order deliveries.
  name: Lokki Order Deliveries API
  phrasing_intents:
  - id: getDeliveryPrice
    intent: Estimate a delivery price
    question: How much would it cost to deliver an order to a given location?
  phrasing_ops: 1
  slug: lokki-order-deliveries-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Order Event API from Lokki — 54 operation(s) for order event.
  name: Lokki Order Event API
  phrasing_intents:
  - id: orderEvents
    intent: List all order events
    question: What order events have happened across my account?
  - id: orderEvent
    intent: Get one order event
    question: How do I look up a single order event by its ID?
  - id: orderEventsByCustomer
    intent: List order events for a customer
    question: Which order events belong to a particular customer?
  - id: orderEventsInfoByCustomerId
    intent: Get order event totals for a customer
    question: How many order events has a customer had, and how much have they spent?
  - id: listOrderEventsByCustomerIdPaginated
    intent: List a customer's order events with pagination
    question: Can I page through a customer's order events?
  - id: upcomingOrderEvents
    intent: List upcoming order events
    question: What order events are scheduled for the future?
  - id: sessionOrderEvents
    intent: List order events for a session
    question: Which order events came from a particular session?
  - id: orderEventsInDateRange
    intent: List order events in a date range
    question: Which order events happened between two dates?
  phrasing_ops: 56
  slug: lokki-order-event-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Order Lld API from Lokki — 36 operation(s) for order lld.
  name: Lokki Order Lld API
  phrasing_intents:
  - id: listLldOrders
    intent: List LLD orders in a date range
    question: How do I list all LLD orders created between two dates?
  - id: getManyOrdersLLD
    intent: List delivery order LLDs
    question: What LLD service order IDs were placed between two dates?
  - id: getUnpaidOrdersLLD
    intent: List unpaid delivery order LLDs
    question: Which delivery order LLDs are still unpaid?
  - id: getLldOrdersBySubProductId
    intent: List LLD orders for a sub-product
    question: How do I see all LLD orders for one sub-product?
  - id: getPaymentInfoLldOrdersByDateRange
    intent: Get payment info for LLD orders in a date range
    question: How do I get payment information for LLD orders in a date range?
  - id: getPaginatedPaidLldPaymentsByDateRange
    intent: List paid LLD payments in a date range
    question: How do I list paid LLD payments for a date range?
  - id: getNotPaidOrderLldPaginated
    intent: List unpaid LLD orders in a date range
    question: How do I list unpaid LLD orders for a date range?
  - id: orderRequestsLLDPaginatedWithMessages
    intent: List order requests with messages
    question: How do I list order requests along with their messages?
  phrasing_ops: 36
  slug: lokki-order-lld-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Order Refusal API from Lokki — 1 operation(s) for order refusal.
  name: Lokki Order Refusal API
  phrasing_intents:
  - id: createOrderRefusal
    intent: Refuse an order
    question: How do I refuse an order in Lokki?
  phrasing_ops: 1
  slug: lokki-order-refusal-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Order Waiting List API from Lokki — 2 operation(s) for order waiting list.
  name: Lokki Order Waiting List API
  phrasing_intents:
  - id: getWaitingListCsv
    intent: Download the waiting list as CSV
    question: Can I export the waiting list for a rental type as a CSV?
  - id: createOrderWaitingList
    intent: Add an order to the waiting list
    question: How do I put a customer's order on the waiting list?
  phrasing_ops: 2
  slug: lokki-order-waiting-list-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Pack API from Lokki — 10 operation(s) for pack.
  name: Lokki Pack API
  phrasing_intents:
  - id: deletePackById
    intent: Delete a pack
    question: How do I remove a pack from my company's store?
  - id: createPack
    intent: Create a rental pack
    question: How do I add a new rental pack to my company's store?
  - id: updatePack
    intent: Update a rental pack
    question: How do I change the price models or options on an existing pack?
  - id: duplicatePackById
    intent: Duplicate a product pack
    question: How do I make a copy of a product pack?
  - id: getCompanyPacks
    intent: List a company's packs
    question: Which rental packs does my company have listed?
  - id: getCompanyLLDPacks
    intent: List a company's LLD packs
    question: What LLD packs are available for my company?
  - id: getPackById
    intent: Get a pack by ID
    question: How do I look up one rental pack by its ID?
  - id: getPacksByName
    intent: Search packs by name
    question: How do I find a pack by its name?
  phrasing_ops: 10
  slug: lokki-pack-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Password Recovery API from Lokki — 2 operation(s) for password recovery.
  name: Lokki Password Recovery API
  phrasing_intents:
  - id: sendEmailPasswordRecovery
    intent: Send a password recovery email
    question: How do I send a customer a password reset link by email?
  - id: resetPassword
    intent: Reset a password with a token
    question: How do I set a new password using a recovery token?
  phrasing_ops: 2
  slug: lokki-password-recovery-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Payment API from Lokki — 9 operation(s) for payment.
  name: Lokki Payment API
  phrasing_intents:
  - id: getAdyenPaymentMethods
    intent: List payment methods available to a company
    question: Which payment methods does Lokki accept for a given company?
  - id: exportAllLokkiPaymentTransactionCSV
    intent: Export Lokki payment transactions as CSV
    question: How do I export every payment transaction across several companies for a date range?
  - id: getLokkiPaymentStripeExpressStatus
    intent: Check Stripe Express onboarding status
    question: Is my company's Stripe Express account connected and ready?
  - id: getLokkiPaymentDashboardInfos
    intent: Get payment dashboard summary
    question: What does the Lokki payment dashboard show at a glance?
  - id: getLokkiPaymentBalance
    intent: Get the Lokki payment balance
    question: How much money is in my Lokki payment account?
  - id: getLokkiPaymentTransactions
    intent: List Lokki payment transactions
    question: Which payments have come in to my Lokki account?
  - id: getLokkiPaymentPayouts
    intent: List Lokki payment payouts
    question: Which payouts have been made from my Lokki account?
  - id: getStripeLoginLink
    intent: Get the Stripe login link for payouts
    question: How do I log in to Stripe to manage payouts from my Lokki account?
  phrasing_ops: 9
  slug: lokki-payment-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Payment V2 API from Lokki — 17 operation(s) for payment v2.
  name: Lokki Payment V2 API
  phrasing_intents:
  - id: getManyPayments
    intent: List payments
    question: How do I list payments made through my Lokki store?
  - id: createPaymentV2
    intent: Create a payment
    question: How do I record a payment from a customer?
  - id: getPaymentV2Optimized
    intent: Get payments captured in a date range
    question: Can I get the payments captured between two dates?
  - id: getPaymentV2
    intent: Get a payment
    question: What are the details of one payment?
  - id: deletePaymentV2
    intent: Delete a payment
    question: Can I delete a payment record?
  - id: createManyPaymentV2
    intent: Create many payments at once
    question: Can I create several payments in one request?
  - id: sendPaymentV2Receipt
    intent: Send a payment receipt
    question: How do I email a receipt for a payment?
  - id: getPaymentReceiptUrl
    intent: Get a payment receipt URL
    question: Where can a customer download the receipt for a payment?
  phrasing_ops: 19
  slug: lokki-payment-v2-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Price Rules API from Lokki — 2 operation(s) for price rules.
  name: Lokki Price Rules API
  phrasing_intents:
  - id: listCompanyPriceRules
    intent: List price rules
    question: Which price rules are set up for my company?
  - id: createPriceRule
    intent: Create a price rule
    question: How do I add a new price rule for my products?
  - id: updatePriceRule
    intent: Update a price rule
    question: Can I change an existing price rule?
  - id: deletePriceRule
    intent: Delete a price rule
    question: How do I remove a price rule?
  phrasing_ops: 4
  slug: lokki-price-rules-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Price Template API from Lokki — 3 operation(s) for price template.
  name: Lokki Price Template API
  phrasing_intents:
  - id: hasPriceTemplateItems
    intent: Check whether a price template has items
    question: Does this price template include any pricing ranges?
  - id: getOnePriceTemplate
    intent: Get a price template
    question: How do I fetch one price template by id?
  - id: deleteOnePriceTemplate
    intent: Delete a price template
    question: How do I delete a price template?
  - id: updateOnePriceTemplate
    intent: Update a price template
    question: Can I change the name or ranges of an existing price template?
  - id: getManyPriceTemplates
    intent: List price templates
    question: Which price templates are set up in Lokki?
  - id: createOnePriceTemplate
    intent: Create a price template
    question: How do I create a new price template with pricing ranges?
  phrasing_ops: 6
  slug: lokki-price-template-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Product Availability API from Lokki — 5 operation(s) for product availability.
  name: Lokki Product Availability API
  phrasing_intents:
  - id: listCompanyAvailableLCDProducts
    intent: List LCD products available for an order
    question: Which LCD products can I order for a given period?
  - id: listCompanyAvailableLLDProducts
    intent: List LLD products available for an order
    question: Which LLD products can I order for a given period?
  - id: isSubProductRentedDuringPeriod
    intent: Check if a sub product is rented in a period
    question: Is a particular sub product rented during a given period?
  - id: listCompanyAvailableLCDProductForAllocateMaterial
    intent: List LCD products available for an order
    question: Which LCD products can I reserve to allocate material for this order?
  - id: listCompanyAvailableLCDProductsForAdmin
    intent: List LCD products for an admin view
    question: As an admin, which LCD products are available for a company?
  phrasing_ops: 5
  slug: lokki-product-availability-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Product History API from Lokki — 5 operation(s) for product history.
  name: Lokki Product History API
  phrasing_intents:
  - id: getLastStateEventsBySubProductsIds
    intent: Get the latest state events for sub-products
    question: What was the most recent state change for each of my sub-products?
  - id: getProductsHistoryEventByIds
    intent: Look up product history events by ID
    question: Can I fetch several product history events by their IDs in one request?
  - id: updateProductHistoryEvent
    intent: Update one product history event
    question: How do I correct a single event in a product's history?
  - id: updateManyProductHistoryEventsForProduct
    intent: Update several history events on a product
    question: Can I bulk-update many history events for one product?
  - id: deleteProductHistoryEvent
    intent: Delete a product history event
    question: Can I remove a single event from a product's history?
  phrasing_ops: 5
  slug: lokki-product-history-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Product State Model API from Lokki — 2 operation(s) for product state model.
  name: Lokki Product State Model API
  phrasing_intents:
  - id: getProductStateModelByCompanyId
    intent: Get a company's product state model
    question: What fields does a company's product state model define?
  - id: createProductStateModel
    intent: Create a product state model
    question: How do I define a new product state model with its fields?
  - id: updateProductStateModel
    intent: Update a product state model
    question: How do I change the fields of an existing product state model?
  - id: deleteProductStateModel
    intent: Delete a product state model
    question: How do I delete a product state model?
  phrasing_ops: 4
  slug: lokki-product-state-model-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Product Surveys API from Lokki — 2 operation(s) for product surveys.
  name: Lokki Product Surveys API
  phrasing_intents:
  - id: getOneProductSurvey
    intent: Get a product survey
    question: How do I see the fields and settings of one product survey?
  - id: updateProductSurvey
    intent: Update a product survey
    question: How do I change the fields of an existing product survey?
  - id: deleteOneProductSurvey
    intent: Delete a product survey
    question: How do I delete a product survey?
  - id: getManyProductSurveys
    intent: List product surveys
    question: Which product surveys exist?
  - id: createProductSurvey
    intent: Create a product survey
    question: How do I create a new product survey?
  phrasing_ops: 5
  slug: lokki-product-surveys-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Product Verticale Category API from Lokki — 8 operation(s) for product verticale category.
  name: Lokki Product Verticale Category API
  phrasing_intents:
  - id: getAllProductVerticaleCategories
    intent: List all product verticale categories
    question: What product verticale categories exist across the company?
  - id: getProductVerticaleCategoryById
    intent: Get a product verticale category
    question: How do I look up one product verticale category by id?
  - id: getProductVerticaleCategoriesByVerticale
    intent: List a verticale's product verticale categories
    question: Which categories belong to a given product verticale?
  - id: createProductVerticaleCategory
    intent: Create a product verticale category
    question: How do I add a new category to a product verticale?
  - id: updateProductVerticaleCategory
    intent: Update a product verticale category
    question: How do I rename an existing product verticale category?
  - id: updateManyProductVerticaleCategory
    intent: Update many product verticale categories at once
    question: Can I update several product verticale categories in one request?
  - id: deleteProductVerticaleCategory
    intent: Delete a product verticale category
    question: How do I remove a category from a product verticale?
  - id: getCompanyProductVerticaleCategories
    intent: List a company's product verticale categories
    question: Which product verticale categories does my company have?
  phrasing_ops: 8
  slug: lokki-product-verticale-category-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Products API from Lokki — 34 operation(s) for products.
  name: Lokki Products API
  phrasing_intents:
  - id: deleteProductById
    intent: Delete a product
    question: How do I permanently remove a product from my company's catalog?
  - id: createProduct
    intent: Add a new product
    question: How do I add a new car hire product with its pricing models?
  - id: unarchiveSubProduct
    intent: Restore an archived sub-product
    question: How do I bring back a sub-product that was archived?
  - id: getProductById
    intent: Get a product by ID
    question: How do I fetch a product's details from its ID?
  - id: getSubProductById
    intent: Get a sub-product by ID
    question: How do I look up one sub-product by its ID?
  - id: getSubProductsByProductName
    intent: Find sub-products by product name
    question: Which sub-products are available for a given product name?
  - id: getSubProductsBySerialNumber
    intent: Find sub-products by serial number
    question: How do I find a sub-product by its serial number?
  - id: getSubProductByExternalQrCode
    intent: Find a sub-product by QR code
    question: How do I find a sub-product using an external QR code?
  phrasing_ops: 35
  slug: lokki-products-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Promo Code API from Lokki — 5 operation(s) for promo code.
  name: Lokki Promo Code API
  phrasing_intents:
  - id: verifyCode
    intent: Check a promo code against a cart
    question: Can I check whether a promo code applies to a customer's cart?
  - id: listAdminPromoCodes
    intent: List admin promo codes
    question: Which promo codes have admin owners?
  - id: createAdminPromoCode
    intent: Create an admin promo code
    question: How do I create a promo code that only admins can create?
  - id: updateAdminPromoCode
    intent: Update an admin promo code
    question: Can I deactivate an admin promo code?
  - id: deleteAdminPromoCode
    intent: Delete an admin promo code
    question: Can I delete a promo code an admin created?
  - id: listCompanyPromoCodes
    intent: List company promo codes
    question: Which promo codes belong to my company?
  - id: createCompanyPromoCode
    intent: Create a company promo code
    question: How do I create a promo code for my own company?
  - id: updateCompanyPromoCode
    intent: Update a company promo code
    question: Can I deactivate a company promo code?
  phrasing_ops: 9
  slug: lokki-promo-code-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Quote Request API from Lokki — 4 operation(s) for quote request.
  name: Lokki Quote Request API
  phrasing_intents:
  - id: getManyQuoteRequestPrivate
    intent: List private quote requests
    question: Which private quote requests have a status of pending?
  - id: getOneQuoteRequestPrivate
    intent: Get a private quote request
    question: What are the details of one private quote request?
  - id: patchOneQuoteRequestPrivate
    intent: Update a private quote request
    question: How do I change the status of a private quote request?
  - id: cancelQuoteRequestPrivate
    intent: Cancel a private quote request
    question: How do I cancel a private quote request?
  - id: postOneQuoteRequestPublic
    intent: Submit a public quote request
    question: How do I request a quote through the public endpoint?
  - id: getManyQuoteRequestPublic
    intent: List public quote requests
    question: Which public quote requests are still open?
  phrasing_ops: 6
  slug: lokki-quote-request-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Reconditioning API from Lokki — 11 operation(s) for reconditioning.
  name: Lokki Reconditioning API
  phrasing_intents:
  - id: createReconditioningSale
    intent: Create a reconditioning sale
    question: How do I list a restored or reconditioned product for sale?
  - id: getAllReconditioningSalesByCompany
    intent: List all reconditioning sales
    question: What reconditioning sales exist across the whole platform?
  - id: getAllReconditioningSales
    intent: List active reconditioning sales
    question: Which reconditioning sales are currently live?
  - id: getAllActiveReconditioningSales
    intent: View my offers on reconditioning sales
    question: What offers have I made on reconditioning sales?
  - id: getMyOffers
    intent: List my reconditioning offers
    question: Which reconditioning sales have I listed?
  - id: getReconditioningSaleById
    intent: Make an offer on a reconditioning sale
    question: How do I make an offer on a reconditioning sale?
  - id: makeOfferOnReconditioningSale
    intent: Make an offer on a reconditioning sale
    question: How do I put in a bid on a reconditioned product someone has listed?
  - id: updateReconditioningSale
    intent: Edit a reconditioning sale
    question: How do I change the price on a reconditioning listing?
  phrasing_ops: 11
  slug: lokki-reconditioning-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Rental Place API from Lokki — 10 operation(s) for rental place.
  name: Lokki Rental Place API
  phrasing_intents:
  - id: getGoogleRatingLokki
    intent: Get the Google rating for the rental place
    question: What is the Google rating of the rental place?
  - id: getRentalPlaceUniverses
    intent: List rental place universes
    question: Which universes are available for rental places?
  - id: getRentalPlaceStores
    intent: Find rental place stores near a location
    question: Which rental place stores are near a given latitude and longitude?
  - id: getPartnerZoneRentalPlaceStores
    intent: Find rental stores in a partner zone
    question: Which rental stores are available in a partner zone for a given date range?
  - id: getRentalPlaceStore
    intent: Get a rental place store by slug
    question: How do I look up a rental place store by its slug?
  - id: getRentalPlaceStoreById
    intent: Get a rental property's store settings
    question: Where are the settings for a rental property's online store?
  - id: getAllRentalPlaceStoresSlugs
    intent: List all rental place store slugs
    question: What slugs are used by rental place stores?
  - id: createRentalPlaceUniverse
    intent: Create a rental place universe
    question: How do I create a new rental place universe?
  phrasing_ops: 10
  slug: lokki-rental-place-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Rental Place B2b API from Lokki — 7 operation(s) for rental place b2b.
  name: Lokki Rental Place B2b API
  phrasing_intents:
  - id: getCurrentManagingPlace
    intent: Get the managing rental place
    question: Which rental place am I managing right now?
  - id: getRentalPlaceB2BBySlug
    intent: Find a rental place by slug
    question: How do I look up a rental place by its slug?
  - id: getManagingPlaceStoresClientsCsv
    intent: Export managing place stores and clients
    question: Can I download a CSV of my rental place's stores and clients?
  - id: updateOneManagingPlace
    intent: Update managing rental place companies
    question: How do I change the companies linked to my managing rental place?
  - id: updateRentalPlaceB2B
    intent: Update a rental place's storefront
    question: Can I change the navigation, search bar and main images on my rental place?
  - id: updateManagingPlaceDataProtectionText
    intent: Update the data protection text
    question: How do I change the data protection text on my rental place?
  - id: updateManagingPlaceCookiePolicyText
    intent: Update the cookie policy text
    question: How do I change the cookie policy text on my rental place?
  phrasing_ops: 7
  slug: lokki-rental-place-b2b-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Rental Place Cart API from Lokki — 5 operation(s) for rental place cart.
  name: Lokki Rental Place Cart API
  phrasing_intents:
  - id: getGlobalCart
    intent: Get the user's global cart
    question: What is in the global cart for the current user?
  - id: createRentalPlaceGlobalCart
    intent: Create a global cart
    question: How do I start a new global cart?
  - id: updateRentalPlaceGlobalCart
    intent: Update the global cart
    question: Can I change the global cart's context or identity?
  - id: deleteRentalPlaceGlobalCart
    intent: Delete the global cart
    question: How do I clear the entire global cart?
  - id: assignRentalPlaceGlobalCartToUser
    intent: Assign the global cart to a user
    question: How do I sign in a guest's global cart?
  - id: getRentalPlaceCart
    intent: Get a rental place cart
    question: What is in one rental place cart?
  - id: updateRentalPlaceCart
    intent: Update a rental place cart
    question: Can I change the rental period on a cart?
  - id: deleteRentalPlaceCart
    intent: Delete a rental place cart
    question: How do I remove one cart from the global cart?
  phrasing_ops: 10
  slug: lokki-rental-place-cart-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Rental Place User API from Lokki — 13 operation(s) for rental place user.
  name: Lokki Rental Place User API
  phrasing_intents:
  - id: getRentalPlaceUsers
    intent: List rental place users
    question: Who are the users of my rental places?
  - id: createRentalPlaceUser
    intent: Create a rental place user
    question: How do I create a new user for my rental places?
  - id: getMeRentalPlace
    intent: Get my rental place
    question: What rental place am I logged in to?
  - id: getBookingsRentalPlace
    intent: List my rental place bookings
    question: What bookings are attached to my rental place?
  - id: updateMeRentalPlace
    intent: Update my rental place profile
    question: How do I change my rental place's address or phone?
  - id: anonymizeMeRentalPlace
    intent: Anonymize my rental place user
    question: How do I anonymize my rental place account?
  - id: updateUserSubscriptionsRentalPlace
    intent: Update my rental place subscriptions
    question: How do I turn on or off the Bouge and Bon Plan newsletters?
  - id: updateUserNewslettersRentalPlace
    intent: Update my rental place newsletters
    question: How do I change which newsletters my rental place receives?
  phrasing_ops: 13
  slug: lokki-rental-place-user-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Search Engine API from Lokki — 4 operation(s) for search engine.
  name: Lokki Search Engine API
  phrasing_intents:
  - id: searchEngineSearchItems
    intent: Search items in the search engine
    question: How do I find rental items matching a location and date range?
  - id: searchEngineSearchCompanies
    intent: Search companies in the search engine
    question: How do I find companies that sell a given product?
  - id: searchEngineSuggest
    intent: Get search suggestions
    question: What does the search bar suggest while I type?
  - id: getSitemapProducts
    intent: Get the product sitemap
    question: Where can I get a list of all products for a sitemap?
  phrasing_ops: 4
  slug: lokki-search-engine-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Self Test API from Lokki — 2 operation(s) for self test.
  name: Lokki Self Test API
  phrasing_intents:
  - id: sendCompleteSelfTestForm
    intent: Submit a self-test form
    question: How do I fill in the self-test form for a demo account?
  - id: selfTestCreateTestAccount
    intent: Create a test account for a self-test
    question: Can I create a test account for a self-test with a password?
  phrasing_ops: 2
  slug: lokki-self-test-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Service API from Lokki — 11 operation(s) for service.
  name: Lokki Service API
  phrasing_intents:
  - id: getManyServices
    intent: List services
    question: Which services are available for my company?
  - id: updateManyServiceByIds
    intent: Update several services at once
    question: Can I update many services in one request?
  - id: createService
    intent: Create a rental service
    question: How do I create a new rental service with its own price models in Lokki?
  - id: updateService
    intent: Update a rental service
    question: How do I change the price models or hide an existing rental service from the store?
  - id: deleteServiceById
    intent: Delete a service
    question: How do I remove a service I no longer offer?
  - id: getCompanyServices
    intent: List my company's services
    question: Which services belong to my company?
  - id: getCompanyLLDServices
    intent: List my company's LLD services
    question: What LLD services does my company have?
  - id: getServiceById
    intent: Get a service by ID
    question: How do I look up one service by its ID?
  phrasing_ops: 12
  slug: lokki-service-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Session Event API from Lokki — 20 operation(s) for session event.
  name: Lokki Session Event API
  phrasing_intents:
  - id: createEvent
    intent: Create a new session event
    question: How do I create a brand new session event with its sessions and pricing?
  - id: duplicateEvent
    intent: Duplicate an event
    question: Can I copy an existing event to create a new one?
  - id: updateEvent
    intent: Update a session event
    question: How do I change the name or description of an existing event?
  - id: getEvent
    intent: Get an event
    question: What are the details of a session event?
  - id: deleteEvent
    intent: Delete an event
    question: How do I delete a session event?
  - id: getOnlineStoreEvent
    intent: Get an event on the online store
    question: What does an event look like on the online store?
  - id: getEvents
    intent: List session events
    question: Which events are set up in the session event system?
  - id: createSession
    intent: Create a session
    question: How do I add a new session to an event?
  phrasing_ops: 21
  slug: lokki-session-event-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Shifter Api API from Lokki — 2 operation(s) for shifter api.
  name: Lokki Shifter API
  phrasing_intents:
  - id: shifterOrderToImport
    intent: Get the Shifter order to import
    question: What order is waiting to be imported into Shifter?
  - id: updateOrderShifterId
    intent: Update an order's Shifter ID
    question: How do I set the Shifter ID on an order?
  phrasing_ops: 2
  slug: lokki-shifter-api-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Shop API from Lokki — 19 operation(s) for shop.
  name: Lokki Shop API
  phrasing_intents:
  - id: getOneBookingStore
    intent: Get a booking store's details
    question: How do I fetch the details of a booking store by its slug?
  - id: getShopItemsVerticales
    intent: List a booking store's vertical categories
    question: What vertical categories does a booking store offer?
  - id: getShopItemsProductModels
    intent: List a booking store's product models
    question: Which product models are available in a booking store?
  - id: getOneShopItem
    intent: Get one item from a booking store
    question: How do I fetch a single item from a booking store?
  - id: getOneShopItemAvailability
    intent: Check one item's availability
    question: Is a specific item available for a given period?
  - id: getManyShopItems
    intent: List items in a booking store
    question: How do I list all items in a booking store?
  - id: shopCheckoutGetConfig
    intent: Get checkout configuration for a cart
    question: What payment options are available for a checkout cart?
  - id: shopCheckoutInitStripePayment
    intent: Initialize a Stripe payment for a cart
    question: How do I start a Stripe payment for a checkout cart?
  phrasing_ops: 19
  slug: lokki-shop-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Skiset API from Lokki — 3 operation(s) for skiset.
  name: Lokki Skiset API
  phrasing_intents:
  - id: checkSkisetOrderCanceled
    intent: Check whether a ski set order was canceled
    question: Has the customer's ski set order been canceled?
  - id: setSkisetId
    intent: Set the ski set ID for a customer
    question: How do I assign a ski set ID to a customer?
  - id: loadPacksFromSkisetAPI
    intent: Load ski set packs from the skiset API
    question: How do I fetch the ski set packs from the skiset API?
  phrasing_ops: 3
  slug: lokki-skiset-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Statistics V3 API from Lokki — 1 operation(s) for statistics v3.
  name: Lokki Statistics V3 API
  phrasing_intents:
  - id: getStatisticAuthToken
    intent: Get a token to read statistics
    question: How do I get an auth token for the statistics API?
  phrasing_ops: 1
  slug: lokki-statistics-v3-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Status Model API from Lokki — 4 operation(s) for status model.
  name: Lokki Status Model API
  phrasing_intents:
  - id: deleteStatusModelById
    intent: Delete a status model by id
    question: How do I delete a status model from my store?
  - id: getStatusModelsByCompany
    intent: List status models for a company
    question: What status models are configured for my company?
  - id: createStatusModel
    intent: Create a status model
    question: How do I add a new status model to a company?
  - id: updateStatusModel
    intent: Update a status model
    question: How do I change the status of an existing status model?
  phrasing_ops: 4
  slug: lokki-status-model-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Strapi API from Lokki — 11 operation(s) for strapi.
  name: Lokki Strapi API
  phrasing_intents:
  - id: getImportStatus
    intent: Check the glossary import status
    question: Has the glossary upload finished importing?
  - id: adminUploadGlossaryWordsCSV
    intent: Upload a glossary words CSV
    question: How do I bulk import a list of glossary words?
  - id: exportStrapiCitiesCsv
    intent: Export cities for a country
    question: How do I export the cities in a country for a locale?
  - id: adminUploadCitiesCSV
    intent: Upload a cities CSV
    question: How do I bulk upload a list of cities?
  - id: exportStrapiDiscoverPagesCsv
    intent: Export discover pages for verticals
    question: How do I export discover pages for certain verticals?
  - id: exportStrapiActivityCityPagesCsv
    intent: Export activity city pages
    question: How do I export the activity city pages?
  - id: adminUploadDiscoverPagesCSV
    intent: Upload discover pages CSV
    question: How do I bulk upload discover pages?
  - id: adminUploadActivityCitiesCSV
    intent: Upload activity city pages CSV
    question: How do I bulk upload activity city pages?
  phrasing_ops: 11
  slug: lokki-strapi-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Stripe Connect API from Lokki — 5 operation(s) for stripe connect.
  name: Lokki Stripe Connect API
  phrasing_intents:
  - id: createAccountExpress
    intent: Create a Stripe Express account
    question: How do I create a Stripe Express account for a new merchant?
  - id: getLoginStripeLink
    intent: Get a link to the Stripe dashboard for an account type
    question: How do I get a link to the Stripe dashboard for a merchant?
  - id: checkStripeAccountStatus
    intent: Check the status of a connected account
    question: Is my connected Stripe account ready to take payments?
  - id: disconnectStripeAccount
    intent: Disconnect a Stripe account
    question: How do I disconnect a merchant's Stripe account?
  - id: updateCompanyOnlineStorePaymentMethods
    intent: Update online store payment methods
    question: Can I turn on Apple Pay and Google Pay for the online store?
  phrasing_ops: 5
  slug: lokki-stripe-connect-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Sub Products API from Lokki — 2 operation(s) for sub products.
  name: Lokki Sub Products API
  phrasing_intents:
  - id: getOneSubProduct
    intent: Get one sub product
    question: How do I look up a single sub product by ID?
  - id: patchOneSubProduct
    intent: Update a sub product
    question: How do I make a sub product unavailable?
  - id: bulkPatchSubProducts
    intent: Update many sub products at once
    question: Can I update several sub products in one request?
  phrasing_ops: 3
  slug: lokki-sub-products-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Theme API from Lokki — 1 operation(s) for theme.
  name: Lokki Theme API
  phrasing_intents:
  - id: getCompanyTheme
    intent: Get the company theme
    question: What colors and styles are set on my company's theme?
  - id: updateCompanyTheme
    intent: Update the company theme
    question: How do I change the colors and button style on my company theme?
  phrasing_ops: 2
  slug: lokki-theme-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Trustpilot API from Lokki — 1 operation(s) for trustpilot.
  name: Lokki Trustpilot API
  phrasing_intents:
  - id: getTrustpilotRatingLokki
    intent: Get Lokki's Trustpilot rating
    question: What is Lokki's Trustpilot rating?
  phrasing_ops: 1
  slug: lokki-trustpilot-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Tulip V2 API from Lokki — 1 operation(s) for tulip v2.
  name: Lokki Tulip V2 API
  phrasing_intents:
  - id: tulipGetCitiesByZipcode
    intent: Look up cities for a postal code
    question: Which cities are in a given postal code?
  phrasing_ops: 1
  slug: lokki-tulip-v2-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Universe API from Lokki — 3 operation(s) for universe.
  name: Lokki Universe API
  phrasing_intents:
  - id: listUniverses
    intent: List universes
    question: Which universes are available to list?
  - id: createUniverse
    intent: Create a universe
    question: How do I create a new universe with a picture and minimum price?
  - id: updateUniverse
    intent: Update a universe
    question: Can I change the minimum price of an existing universe?
  - id: deleteUniverse
    intent: Delete a universe
    question: How do I delete a universe?
  phrasing_ops: 4
  slug: lokki-universe-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The User API from Lokki — 7 operation(s) for user.
  name: Lokki User API
  phrasing_intents:
  - id: getMe
    intent: Get my user profile
    question: What personal details are stored for my user account?
  - id: getMyAccess
    intent: Get my access token
    question: Where do I find the access token for my own account?
  - id: createTokenMeltingSpot
    intent: Create a token melting spot
    question: How do I generate a melting spot for my tokens?
  - id: uploadUserImg
    intent: Upload a user profile image
    question: How do I set my profile picture?
  - id: updateMe
    intent: Update my personal details
    question: How do I change my name, email and phone number?
  - id: updateCompanyUser
    intent: Update a company user's details
    question: How do I change a company user's name and email?
  - id: updateCompanyUserPassword
    intent: Change a company user's password
    question: How do I reset a company user's password?
  phrasing_ops: 7
  slug: lokki-user-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Visibility API from Lokki — 12 operation(s) for visibility.
  name: Lokki Visibility API
  phrasing_intents:
  - id: sendVisibilitySignupForm
    intent: Send a visibility signup form
    question: How do I send a visibility signup form from my website?
  - id: createVisibilityUser
    intent: Create a visibility user
    question: How do I create a visibility user account?
  - id: setupVisibilityUser
    intent: Set up a visibility user
    question: How do I finish setting up a visibility user after they sign up?
  - id: sendVisibilityValidationCode
    intent: Send a visibility validation code
    question: How do I resend the validation code to a visibility user?
  - id: checkVisibilityValidationCode
    intent: Check a visibility validation code
    question: How do I verify the code a visibility user typed in?
  - id: getVisibilityData
    intent: Get my visibility data
    question: What visibility data is stored for my account?
  - id: sendVisibilityUpgradeForm
    intent: Submit a visibility upgrade application
    question: How do I apply for a visibility upgrade?
  - id: sendVisibilityHelpRequest
    intent: Request help for a visibility upgrade
    question: How do I ask for help on a visibility upgrade?
  phrasing_ops: 12
  slug: lokki-visibility-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Webhook API from Lokki — 1 operation(s) for webhook.
  name: Lokki Webhook API
  phrasing_intents:
  - id: handleHyperlineWebhook
    intent: Verify a Hyperline webhook
    question: How do I verify a webhook from Hyperline?
  phrasing_ops: 1
  slug: lokki-webhook-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Workshop API from Lokki — 11 operation(s) for workshop.
  name: Lokki Workshop API
  phrasing_intents:
  - id: listWorkshopProducts
    intent: List workshop products
    question: What products are available for my workshops?
  - id: createWorkshopProduct
    intent: Create a workshop product
    question: How do I add a new product to my workshop catalog?
  - id: deleteWorkshopProduct
    intent: Delete a workshop product
    question: How do I remove a product from my workshop catalog?
  - id: listWorkshopShoppingListItems
    intent: List shopping list items
    question: What items are on my workshop shopping list?
  - id: listWorkshopShoppingListItemsByOrder
    intent: List shopping list items for one order
    question: Which items are on a specific workshop order's shopping list?
  - id: updateShoppingListItem
    intent: Update a shopping list item
    question: How do I mark a shopping list item as received?
  - id: deleteShoppingListItem
    intent: Delete a shopping list item
    question: How do I remove an item from my shopping list?
  - id: createShoppingListItem
    intent: Add an item to the shopping list
    question: How do I add a new item to my workshop shopping list?
  phrasing_ops: 13
  slug: lokki-workshop-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Workshop Intervention API from Lokki — 2 operation(s) for workshop intervention.
  name: Lokki Workshop Intervention API
  phrasing_intents:
  - id: createWorkshopIntervention
    intent: Create a workshop intervention for a company
    question: How do I create a workshop intervention for a company?
  - id: getWorkshopInterventionByCompanyId
    intent: Get a company's workshop intervention
    question: How do I read the workshop intervention record for a company?
  - id: updateWorkshopIntervention
    intent: Update a company's workshop intervention
    question: How do I change the workshop intervention fields for a company?
  - id: getWorkshopInterventionByCompanyIdPublic
    intent: Get a company's workshop intervention (public)
    question: How do I read a company's workshop intervention from the public endpoint?
  phrasing_ops: 4
  slug: lokki-workshop-intervention-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Workshop Order API from Lokki — 5 operation(s) for workshop order.
  name: Lokki Workshop Order API
  phrasing_intents:
  - id: createWorkshopOrderDocument
    intent: Create a workshop order document
    question: How do I create a workshop order document for a customer?
  - id: getNotPaidOrderWorkshopPaginated
    intent: List workshop orders not paid yet
    question: Which workshop orders have not been paid yet?
  - id: listWorkshopOrdersByCustomerIdPaginated
    intent: List a customer's workshop orders
    question: What workshop orders has a customer placed?
  - id: orderWorkshopInfoByCustomerId
    intent: Get a customer's workshop order info
    question: How many workshop orders has a customer placed?
  - id: deleteWorkshopOrder
    intent: Delete a workshop order permanently
    question: How do I permanently delete a workshop order?
  phrasing_ops: 5
  slug: lokki-workshop-order-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Workshop Payment API from Lokki — 8 operation(s) for workshop payment.
  name: Lokki Workshop Payment API
  phrasing_intents:
  - id: getPaymentInfoOrderWorkshopByDateRange
    intent: Get order workshop payment info for a date range
    question: How do I get the order workshop payment info for a date range?
  - id: getPaginatedPaidPaymentsWorkshopByDateRange
    intent: List paid order workshop payments for a date range
    question: Which order workshop payments were paid between two dates?
  - id: getWorkshopPaymentCsv
    intent: Export workshop payments as CSV
    question: How do I export workshop payments as a CSV file?
  - id: getWorkshopPayments
    intent: Get payments for a workshop
    question: What payments have been made for a workshop?
  - id: workshopCreatePayment
    intent: Create a payment on a workshop
    question: How do I add a payment to a workshop?
  - id: workshopOrderRefundPayment
    intent: Refund a payment on a workshop
    question: How do I refund a payment made on a workshop?
  - id: workshopOrderBatchRefundPayment
    intent: Refund several payments on a workshop at once
    question: Can I refund multiple payments on a workshop in one request?
  - id: workshopDeletePayment
    intent: Delete a payment from a workshop
    question: How do I delete a payment from a workshop?
  phrasing_ops: 8
  slug: lokki-workshop-payment-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Workshop Statistics API from Lokki — 1 operation(s) for workshop statistics.
  name: Lokki Workshop Statistics API
  phrasing_intents:
  - id: getWorkshopOrderStatistics
    intent: Get workshop order statistics
    question: How many workshop orders were placed between two dates?
  phrasing_ops: 1
  slug: lokki-workshop-statistics-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Your Order API from Lokki — 9 operation(s) for your order.
  name: Lokki Your Order API
  phrasing_intents:
  - id: isSignedDocumentGenerating
    intent: Check whether an order's document is generating
    question: Is the signed document for my order still being generated?
  - id: getYourOrder
    intent: Get an order
    question: What are the details of my order?
  - id: signDocument
    intent: Sign a document on an order
    question: How do I sign a document on my order?
  - id: signDocumentLLD
    intent: Sign a document on an LLD order
    question: How do I sign a document on an LLD order?
  - id: signDocumentState
    intent: Sign a document on an order by state
    question: Can I sign an order document by its state?
  - id: orderCancelRequest
    intent: Request cancellation of an order
    question: How do I ask to cancel an order?
  - id: cancelOrderAuto
    intent: Automatically cancel an order
    question: Can an order be automatically cancelled?
  - id: yourOrderApplyPromoCode
    intent: Apply a promo code to an order
    question: How do I apply a promo code to an order?
  phrasing_ops: 10
  slug: lokki-your-order-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Your Order Event API from Lokki — 8 operation(s) for your order event.
  name: Lokki Your Order Event API
  phrasing_intents:
  - id: getYourOrderEvent
    intent: Get an order event
    question: What are the details of an order event I created?
  - id: getSignedUrlYourOrderEvent
    intent: Get a signed URL for an order event document
    question: How do I get a download link for a document attached to an order event?
  - id: signDocumentOrderEvent
    intent: Sign a document on an order event
    question: How do I sign a document on an order event in a given language?
  - id: signDocumentStateOrderEvent
    intent: Set the signed state of an order event document
    question: How do I mark a document on an order event as signed without signing it?
  - id: orderEventCancelRequest
    intent: Request cancellation of an order event
    question: How do I ask for an order event to be cancelled?
  - id: orderEventCancelAuto
    intent: Automatically cancel an order event
    question: How do I cancel an order event automatically?
  - id: initiateYourOrderEventStripeCheckout
    intent: Start a Stripe checkout for an order event
    question: How do I send a customer to Stripe to pay for an order event?
  - id: initiateYourOrderEventAdyenCheckout
    intent: Start an Adyen checkout for an order event
    question: How do I send a customer to Adyen to pay for an order event?
  phrasing_ops: 8
  slug: lokki-your-order-event-api
- baseURL: https://prod.api.eu-west-3.lokki.rent
  baseurl_source: declared
  description: The Onboarding API from Lokki — 4 operation(s) for onboarding.
  name: Lokki Onboarding API
  phrasing_intents:
  - id: getUserOnBoardingByUserId
    intent: Get a user's onboarding status
    question: What step has a user reached in their onboarding?
  - id: createUserOnboarding
    intent: Start onboarding for a user
    question: How do I kick off onboarding for a new user?
  - id: updateUserOnboarding
    intent: Advance an onboarding record by ID
    question: Can I move an existing onboarding record to a new step?
  - id: updateUserOnboardingByUserId
    intent: Advance a user's onboarding by user ID
    question: Can I progress a user's onboarding without knowing its record ID?
  - id: upsertUserOnboardingByUserId
    intent: Create or update a user's onboarding
    question: Can I create onboarding for a user if they don't have one yet?
  phrasing_ops: 5
  slug: lokki-onboarding-api
artifact_total: 109
common:
- group: other
  href: https://artifacts.apis.io/lokki/capabilities/lokki-capability-edges.yml
  title: Lokki Business Capability Map
  type: CapabilityMap
  url: capabilities/lokki-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/lokki/overlays/lokki-external-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lokki-external-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/lokki/overlays/lokki-dashboard-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lokki-dashboard-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.lokki.rent/
- group: start
  title: ''
  type: Portal
  url: https://solutions.lokki.rent/en
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.getlokki.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getlokki.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getlokki.com/api-reference/getting-started
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getlokki.com/api-reference/getting-started
- group: auth
  href: https://artifacts.apis.io/lokki/authentication/lokki-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lokki-authentication.yml
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.getlokki.com/fr/
- group: company
  title: ''
  type: Blog
  url: https://solutions.lokki.rent/en/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LokkiApp
- group: commercial
  title: ''
  type: Pricing
  url: https://solutions.lokki.rent/en/tarifs
- group: commercial
  href: https://artifacts.apis.io/lokki/plans/lokki-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lokki-plans-pricing.yml
- group: start
  title: ''
  type: SignUp
  url: https://app.getlokki.com/welcome
- group: start
  title: ''
  type: Login
  url: https://app.getlokki.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://solutions.lokki.rent/legals/conditions-generales-dutilisation
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://solutions.lokki.rent/legals/politique-de-confidentialite
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getlokki.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.getlokki.com/api-reference/stores/deprecations
- group: design
  href: https://artifacts.apis.io/lokki/lifecycle/lokki-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lokki-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lokki/conventions/lokki-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lokki-conventions.yml
- group: operate
  href: https://artifacts.apis.io/lokki/rate-limits/lokki-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lokki-rate-limits.yml
- group: start
  href: https://artifacts.apis.io/lokki/sandbox/lokki-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/lokki-sandbox.yml
- group: design
  href: https://artifacts.apis.io/lokki/conformance/lokki-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lokki-conformance.yml
- group: auth
  href: https://artifacts.apis.io/lokki/security/lokki-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lokki-domain-security.yml
- group: build
  href: https://artifacts.apis.io/lokki/packages/lokki-packages.yml
  title: ''
  type: Packages
  url: packages/lokki-packages.yml
- group: agent
  href: https://artifacts.apis.io/lokki/llms/lokki-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lokki-llms.txt
- group: agent
  href: https://artifacts.apis.io/lokki/well-known/lokki-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lokki-well-known.yml
- group: agent
  href: https://artifacts.apis.io/lokki/mcp/lokki-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lokki-mcp.yml
- group: build
  href: https://artifacts.apis.io/lokki/mcp/lokki-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/lokki-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/lokki/a2a/lokki-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lokki-a2a.yml
- group: agent
  href: https://artifacts.apis.io/lokki/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/lokki/privacy/lokki-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lokki-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/lokki/deprecation/lokki-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/lokki-deprecation-policy.yml
created: '2026-08-17'
description: Lokki is a Grenoble, France rental-management SaaS (getlokki.com) used by 2,500+ equipment rental businesses across bikes, e-bikes, scooters, cars, ski, climbing, surf, paddle, canoe/kayak, boats, event gear, groundskeeping equipment and tooling, paired with the lokki.rent consumer rental marketplace. Lokki publishes a partner-facing read-only REST API — the Lokki External API, seven operations on https://prod.api.eu-west-3.lokki.rent covering stores (rental providers), store items with date-range pricing and stock, and the verticale/category taxonomy — documented on a Mintlify docs host at docs.getlokki.com with an OpenAPI 3.1 specification, llms.txt, an A2A agent card, a provider-authored Agent Skill and an anonymous documentation MCP server. Authentication is an environment-scoped API key in the x-api-key header (lokki_sk_test_ for staging, lokki_sk_live_ for production) issued by a Lokki representative under a partnership agreement, with scopes at domain, action and route
  level. The same production host also serves an unauthenticated NestJS Swagger document for the 896-operation internal Dashboard / Online Store API. Lokki has raised roughly €6.3M, led by blisce with Racine2 (Serena + makesense), 50 Partners Impact, FJ Labs and Silence VC.
finops:
- has_sources: true
  method: derived
  name: Lokki Finops
  primary_unit: ''
  service_category: ''
  slug: lokki-finops
  template: true
image: https://cdn.prod.website-files.com/5e287889fb7cee1c505303f4/66d86a1b9b17225aee5db549_logo.png
layout: provider
mcp_servers:
- description: 'Lokki operates ONE remote MCP server, at https://docs.getlokki.com/mcp. It is the documentation MCP server that ships with the Mintlify docs platform, it answers tools/list anonymously, and its three '
  name: Lokki MCP Server
  slug: lokki-mcp-yml
modified: '2026-08-17'
name: Lokki
nav: Providers
network: true
overview: 'Lokki publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 97 APIs, including Action Log API, Admin API, Ahrefs API, and 94 more. Tagged areas include Company, Climate Tech, Circular Economy, Rentals, and Equipment Rental.


  The Lokki catalog on APIs.io includes 1 Spectral governance ruleset.


  Lokki''s developer surface includes developer portal, documentation, API reference, getting-started guide, authentication, engineering blog, pricing, and 29 more developer resources.'
plans:
- name: Lokki Plans Pricing
  plan_count: 0
  slug: lokki-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: Lokki Rate Limits
  slug: lokki-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Lokki API Rules
  rule_count: 55
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 10
  slug: lokki-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 47.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.65
  coverage:
    artifact_dirs: 35
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 42.8
    developer_ergonomics: 69.8
    discoverability: 75.0
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 49.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 97
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/lokki/lokki-2026-09-02T150326.png
security:
- kind: authentication
  name: Lokki Authentication
  slug: lokki-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Lokki Domain Security
  slug: lokki-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: Browse the rental taxonomy and filter by sector
  slug: lokki-browse-the-rental-taxonomy
  url: https://artifacts.apis.io/lokki/skills/lokki-browse-the-rental-taxonomy.md
- name: Find rental providers near a location
  slug: lokki-find-rental-providers
  url: https://artifacts.apis.io/lokki/skills/lokki-find-rental-providers.md
- name: Migrate off the deprecated flat store fields
  slug: lokki-migrate-off-deprecated-store-fields
  url: https://artifacts.apis.io/lokki/skills/lokki-migrate-off-deprecated-store-fields.md
- name: Price a rental and check availability for a date range
  slug: lokki-price-and-check-availability
  url: https://artifacts.apis.io/lokki/skills/lokki-price-and-check-availability.md
- name: Lokki
  slug: lokki-provider-skill
  url: https://artifacts.apis.io/lokki/skills/lokki-provider-skill.md
slug: lokki
tags:
- Company
- Climate Tech
- Circular Economy
- Rentals
- Equipment Rental
- Bike Rental
- Marketplace
- Booking
- Reservations
- Inventory
- Catalog
- Pricing
- Availability
- Mobility
- Outdoor Recreation
- Point-of-Sale
- Software-as-a-Service
- France
- MCP
- Agents
- Agent Skills
- A2A
website: https://www.lokki.rent/
---
