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
  - scopes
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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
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
  score: 44.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 335
  human_in_the_loop: 0
  name: Keap Agentic Access
  operation_count: 586
  slug: keap-agentic-access
  summary_line: 586 operations · 335 acting
api_count: 8
apis:
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Keap Affiliate API — 48 operations across 28 paths on the Keap REST v2 contract, read from Keap's own published OpenAPI 3.1 document.
  name: Keap Affiliate API
  phrasing_intents:
  - id: listAffiliates
    intent: List v1 affiliates
    question: Which v1 affiliates exist in my affiliate program?
  - id: createAffiliate
    intent: Create a v1 affiliate
    question: How do I create a new affiliate in the v1 affiliate program?
  - id: getAffiliate
    intent: Retrieve a v1 affiliate
    question: How do I look up one v1 affiliate by ID?
  - id: listPayments
    intent: List v1 affiliate payments
    question: What payments have been made to a v1 affiliate?
  - id: listAffiliateClawbacks
    intent: List v1 affiliate clawbacks
    question: Which v1 affiliate clawbacks have been issued?
  - id: listSummaries
    intent: Get v1 affiliate summaries
    question: How do I get summary totals for several v1 affiliates?
  - id: listAffiliateRedirectLinks
    intent: List v1 affiliate redirect links
    question: Which v1 affiliate redirect links exist?
  - id: listPrograms
    intent: List v1 commission programs
    question: What commission programs are available in the v1 affiliate program?
  phrasing_ops: 58
  slug: keap-affiliate-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Keap Automation API — 10 operations across 9 paths on the Keap REST v2 contract, read from Keap's own published OpenAPI 3.1 document.
  name: Keap Automation API
  phrasing_intents:
  - id: unpublishAutomation
    intent: Unpublish one automation
    question: How do I unpublish a single automation so it stops sending?
  - id: addContactsToAutomationSequence
    intent: Add contacts to an automation sequence
    question: How do I add a list of contacts to a sequence in an automation?
  - id: achieveGoal
    intent: Achieve a goal in an automation for a contact
    question: How do I mark a goal as achieved for a contact in an automation?
  - id: bulkAssignmentAutomationsCategories
    intent: Set categories on automations
    question: How do I assign a category to several automations at once?
  - id: bulkUnpublishAutomations
    intent: Unpublish several automations at once
    question: How do I unpublish a batch of automations in one request?
  - id: renameAutomationV2
    intent: Rename an Easy Automation
    question: How do I rename an Easy Automation?
  - id: listAutomations
    intent: List automations
    question: Which automations do I have set up?
  - id: deleteAutomation
    intent: Delete an automation
    question: How do I permanently delete an automation?
  phrasing_ops: 10
  slug: keap-automation-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Keap Campaign API — 6 operations across 6 paths on the Keap REST v2 contract, read from Keap's own published OpenAPI 3.1 document.
  name: Keap Campaigns API
  phrasing_intents:
  - id: addContactToCampaignSequence
    intent: Add one contact to a campaign sequence
    question: How do I add a single contact to a sequence in a campaign?
  - id: removeContactFromCampaignSequence
    intent: Remove one contact from a campaign sequence
    question: How do I take a single contact out of a campaign sequence?
  - id: addContactsToCampaignSequence
    intent: Add several contacts to a campaign sequence
    question: How do I add a batch of contacts to a campaign sequence at once?
  - id: removeContactsFromCampaignSequence
    intent: Remove several contacts from a campaign sequence
    question: How do I take a batch of contacts out of a campaign sequence?
  - id: createAchieveApiGoalEvent
    intent: Record an API goal achievement for a contact
    question: How do I mark that a contact achieved a goal defined by an integration call?
  - id: getCampaign
    intent: Get a campaign (v1)
    question: How do I look up a campaign by its ID using the v1 API?
  - id: listCampaigns
    intent: List campaigns (v1)
    question: How do I list all my campaigns with the v1 API?
  - id: postRestV2CampaignsByCampaignIdSequences{sequenceId}:removeContacts
    intent: Remove contacts from a campaign sequence (v2)
    question: How do I remove a list of contacts from a sequence using the v2 API?
  phrasing_ops: 13
  slug: keap-campaigns-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Keap Category Discounts API — 7 operations across 4 paths on the Keap REST v2 contract, read from Keap's own published OpenAPI 3.1 document.
  name: Keap Category Discounts API
  phrasing_intents:
  - id: listCategoryDiscounts
    intent: List product category discounts
    question: Which product categories carry a discount?
  - id: createCategoryDiscount
    intent: Create a product category discount
    question: How do I give a percentage discount on a whole product category?
  - id: createCategoryDiscountCriteria
    intent: Add a date or promo code to a category discount
    question: Can I make a category discount apply only during a promo period?
  - id: getCategoryDiscount
    intent: Retrieve a product category discount
    question: What percentage and criteria does a category discount have?
  - id: deleteCategoryDiscount
    intent: Delete a product category discount
    question: How do I remove a category discount?
  - id: updateCategoryDiscount
    intent: Update a product category discount
    question: Can I change the percentage of an existing category discount?
  - id: deleteCategoryDiscountCriteria
    intent: Remove a date or promo code from a category discount
    question: How do I stop a category discount from being limited to a promo code?
  phrasing_ops: 7
  slug: keap-category-discounts-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Keap Company API — 22 operations across 11 paths on the Keap REST v2 contract, read from Keap's own published OpenAPI 3.1 document.
  name: Keap Companies API
  phrasing_intents:
  - id: listCompanies
    intent: List companies (v1)
    question: How do I get every company in my CRM?
  - id: createCompany
    intent: Create a company (v1)
    question: How do I add a new company to my CRM?
  - id: getCompany
    intent: Retrieve a company (v1)
    question: How do I look up one company by ID in the v1 API?
  - id: updateCompany
    intent: Update a company (v1)
    question: How do I change a company's name in the v1 API?
  - id: updateCompany_1
    intent: Update a company (legacy v1 path)
    question: Is there an older v1 path for updating a company?
  - id: retrieveCompanyModel
    intent: Get the company object model
    question: What custom fields and optional properties does a company have?
  - id: getRestV2Companies
    intent: List companies (v2)
    question: How do I list all companies with the v2 API?
  - id: postRestV2Companies
    intent: Create a company (v2)
    question: How do I create a company with a contact person through the v2 API?
  phrasing_ops: 28
  slug: keap-companies-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Keap Contact API — 27 operations across 16 paths on the Keap REST v2 contract, read from Keap's own published OpenAPI 3.1 document.
  name: Keap Contacts API
  phrasing_intents:
  - id: listContacts
    intent: List all contacts
    question: How do I get every contact in my CRM?
  - id: createOrUpdateContact
    intent: Create or update a contact
    question: How do I create a new contact or update an existing one in one call?
  - id: createContact
    intent: Create a contact
    question: How do I add a new contact to my CRM?
  - id: insertUTMs
    intent: Record UTM parameters for a contact
    question: How do I track where a contact came from with UTM parameters?
  - id: listAppliedTags
    intent: List tags on a contact
    question: Which tags are applied to a particular contact?
  - id: applyTagsToContactId
    intent: Apply tags to a contact
    question: How do I tag a contact with several tags at once?
  - id: removeTagsFromContact
    intent: Remove tags from a contact
    question: How do I remove several tags from a contact in one request?
  - id: listEmailsForContact
    intent: List emails sent to a contact
    question: What emails have been sent to a specific contact?
  phrasing_ops: 44
  slug: keap-contacts-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Keap Email API — 10 operations across 8 paths on the Keap REST v2 contract, read from Keap's own published OpenAPI 3.1 document.
  name: Keap Email API
  phrasing_intents:
  - id: deleteEmails
    intent: Un-sync email records from v1
    question: How do I remove a batch of email records from the v1 email sync?
  - id: createEmails
    intent: Sync a batch of email records to v1
    question: How do I import a batch of sent emails into v1?
  - id: sendEmail
    intent: Send an email to contacts (v1)
    question: How do I send an email to a list of contacts through the v1 endpoint?
  - id: listEmails
    intent: List sent emails (v1)
    question: How do I list emails sent through the v1 endpoint?
  - id: createEmail
    intent: Record a sent email (v1)
    question: How do I record an email a contact actually received in v1?
  - id: getEmail
    intent: Get a sent email (v1)
    question: How do I look up one email record sent through v1?
  - id: deleteEmail
    intent: Delete a sent email record (v1)
    question: How do I delete an email record I sent through v1?
  - id: getRestV2Emails
    intent: List sent emails (v2)
    question: How do I list emails sent through the v2 endpoint?
  phrasing_ops: 17
  slug: keap-email-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Keap Files API — 6 operations across 3 paths on the Keap REST v2 contract, read from Keap's own published OpenAPI 3.1 document.
  name: Keap Files API
  phrasing_intents:
  - id: listFiles
    intent: List files
    question: Which files have I uploaded to Files?
  - id: createFile
    intent: Upload a file
    question: How do I upload a document to Files?
  - id: getFile
    intent: Get a file
    question: What are the details of a file?
  - id: updateFile
    intent: Update a file
    question: How do I change a file's name or privacy?
  - id: deleteFile
    intent: Delete a file
    question: How do I delete a file?
  - id: getFileData_1
    intent: Download a file's data
    question: How do I download the actual bytes of a file?
  phrasing_ops: 6
  slug: keap-files-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Keap Free Trial Discounts API — 7 operations across 4 paths on the Keap REST v2 contract, read from Keap's own published OpenAPI 3.1 document.
  name: Keap Free Trial Discounts API
  phrasing_intents:
  - id: listFreeTrialDiscounts
    intent: List free trial discounts
    question: Which subscription plans offer a free trial discount?
  - id: createFreeTrialDiscount
    intent: Create a free trial discount
    question: How do I give new customers a free trial on a subscription plan?
  - id: createFreeTrialDiscountCriteria
    intent: Add a condition to a free trial discount
    question: How do I make a free trial discount apply only to orders over a certain amount?
  - id: getFreeTrialDiscount
    intent: Get a subscription free trial discount
    question: How do I look up the settings of a free trial discount?
  - id: deleteFreeTrialDiscount
    intent: Delete a free trial discount
    question: How do I remove a free trial discount?
  - id: updateFreeTrialDiscount
    intent: Update a free trial discount
    question: Can I change the number of free trial days on an existing discount?
  - id: deleteFreeTrialDiscountCriteria
    intent: Delete a free trial discount criteria
    question: How do I remove a requirement from a free trial discount?
  phrasing_ops: 7
  slug: keap-free-trial-discounts-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Keap Lead Source Categories API — 5 operations across 2 paths on the Keap REST v2 contract, read from Keap's own published OpenAPI 3.1 document.
  name: Keap Lead Source Categories API
  phrasing_intents:
  - id: listLeadSourceCategories
    intent: List lead source categories
    question: What lead source categories exist for tracking where leads come from?
  - id: createLeadSourceCategory
    intent: Create a lead source category
    question: How do I add a new category for where leads come from?
  - id: getLeadSourceCategory
    intent: Retrieve a lead source category
    question: What name and description does a particular lead source category have?
  - id: deleteLeadSourceCategory
    intent: Delete a lead source category
    question: How do I remove a lead source category I no longer use?
  - id: updateLeadSourceCategory
    intent: Update a lead source category
    question: Can I rename an existing lead source category?
  phrasing_ops: 5
  slug: keap-lead-source-categories-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Keap Lead Source Expenses API — 5 operations across 2 paths on the Keap REST v2 contract, read from Keap's own published OpenAPI 3.1 document.
  name: Keap Lead Source Expenses API
  phrasing_intents:
  - id: listLeadSourceExpenses
    intent: List expenses for a lead source
    question: What expenses have been charged to a particular lead source?
  - id: createLeadSourceExpense
    intent: Record an expense for a lead source
    question: How do I record the cost of a lead a sales rep generated?
  - id: getLeadSourceExpense
    intent: Get one lead source expense
    question: How do I look up a single expense charged to a lead source?
  - id: deleteLeadSourceExpense
    intent: Delete a lead source expense
    question: How do I remove an expense from a lead source?
  - id: updateLeadSourceExpense
    intent: Update a lead source expense
    question: Can I change the amount of an expense already on a lead source?
  phrasing_ops: 5
  slug: keap-lead-source-expenses-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Keap Lead Source Recurring Expenses API — 6 operations across 3 paths on the Keap REST v2 contract, read from Keap's own published OpenAPI 3.1 document.
  name: Keap Lead Source Recurring Expenses API
  phrasing_intents:
  - id: listLeadSourceRecurringExpenses
    intent: List a lead source's recurring expenses
    question: What recurring expenses are set up for a lead source?
  - id: createLeadSourceRecurringExpense
    intent: Add a recurring expense to a lead source
    question: How do I record a monthly recurring expense for a lead source?
  - id: getLeadSourceRecurringExpense
    intent: Get one recurring expense on a lead source
    question: What amount and dates does a specific recurring expense on a lead source have?
  - id: deleteLeadSourceRecurringExpense
    intent: Delete a recurring expense from a lead source
    question: How do I remove a recurring expense from a lead source?
  - id: updateLeadSourceRecurringExpense
    intent: Update a recurring expense on a lead source
    question: Can I change the amount of a recurring expense on a lead source?
  - id: listExpensesIncurredFromLeadSourceRecurringExpense
    intent: List expenses from a recurring expense
    question: Which actual expenses were incurred from a recurring expense?
  phrasing_ops: 6
  slug: keap-lead-source-recurring-expenses-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Keap Lead Sources API — 5 operations across 2 paths on the Keap REST v2 contract, read from Keap's own published OpenAPI 3.1 document.
  name: Keap Lead Sources API
  phrasing_intents:
  - id: listLeadSources
    intent: List lead sources
    question: Which lead sources are set up in my account?
  - id: createLeadSource
    intent: Create a lead source
    question: How do I add a new source of leads, like a vendor or medium?
  - id: getLeadSource
    intent: Retrieve a lead source
    question: What vendor and medium are on a specific lead source?
  - id: deleteLeadSource
    intent: Delete a lead source
    question: How do I remove a lead source I no longer use?
  - id: updateLeadSource
    intent: Update a lead source
    question: Can I change the status or vendor of an existing lead source?
  phrasing_ops: 5
  slug: keap-lead-sources-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Keap Note API — 21 operations across 11 paths on the Keap REST v2 contract, read from Keap's own published OpenAPI 3.1 document.
  name: Keap Note API
  phrasing_intents:
  - id: getNote
    intent: Get a note
    question: How do I read one note by its ID?
  - id: updateNote
    intent: Replace a note's full content
    question: How do I overwrite every field of a note at once?
  - id: deleteNote
    intent: Delete a note
    question: How do I delete a note?
  - id: updatePropertiesOnNote
    intent: Update selected fields of a note
    question: How do I change just a note's title without touching its body?
  - id: createNoteCustomField
    intent: Add a custom field to notes (v1)
    question: How do I add a custom field to the note object in the v1 API?
  - id: listNotes
    intent: List all notes
    question: How do I get every note in my account?
  - id: createNote
    intent: Create a note
    question: How do I create a note for a contact?
  - id: retrieveNoteModel
    intent: Get the note object model
    question: What custom fields does the note object have?
  phrasing_ops: 29
  slug: keap-note-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Keap Opportunity API — 26 operations across 13 paths on the Keap REST v2 contract, read from Keap's own published OpenAPI 3.1 document.
  name: Keap Opportunities API
  phrasing_intents:
  - id: listOpportunities
    intent: List opportunities (v1)
    question: How do I list all sales opportunities with the v1 endpoint?
  - id: updateOpportunity
    intent: Replace an opportunity (v1)
    question: How do I overwrite every field of an opportunity with the v1 endpoint?
  - id: createOpportunity
    intent: Create an opportunity (v1)
    question: How do I create a new opportunity with the v1 endpoint?
  - id: getOpportunity
    intent: Retrieve an opportunity (v1)
    question: How do I fetch one opportunity by ID with the v1 endpoint?
  - id: updatePropertiesOnOpportunity
    intent: Update fields on a v1 opportunity
    question: How do I change just a few fields on an existing v1 opportunity?
  - id: listOpportunityStagePipelines
    intent: List opportunity stage pipelines
    question: What pipeline details come with each opportunity stage?
  - id: retrieveOpportunityModel
    intent: Get the opportunity object model
    question: What custom fields does the opportunity object have?
  - id: getRestV2Opportunities
    intent: List opportunities (v2)
    question: How do I list opportunities with the v2 endpoint?
  phrasing_ops: 33
  slug: keap-opportunities-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Keap Order Total Discounts API — 7 operations across 4 paths on the Keap REST v2 contract, read from Keap's own published OpenAPI 3.1 document.
  name: Keap Order Total Discounts API
  phrasing_intents:
  - id: listOrderTotalDiscounts
    intent: List order total discounts
    question: Which order total discounts are set up in Keap?
  - id: createOrderTotalDiscount
    intent: Create an order total discount
    question: How do I give a percentage discount on the total of an order?
  - id: createOrderTotalDiscountCriteria
    intent: Add criteria to an order total discount
    question: How do I make an order total discount apply only to orders over a certain amount?
  - id: getOrderTotalDiscount
    intent: Retrieve an order total discount
    question: What are the settings of a particular order total discount?
  - id: deleteOrderTotalDiscount
    intent: Delete an order total discount
    question: How do I remove an order total discount?
  - id: updateOrderTotalDiscount
    intent: Update an order total discount
    question: Can I change the value of an existing order total discount?
  - id: deleteOrderTotalDiscountCriteria
    intent: Remove a criterion from an order total discount
    question: How do I remove a specific order total discount criterion?
  phrasing_ops: 7
  slug: keap-order-total-discounts-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Keap Orders API — 29 operations across 16 paths on the Keap REST v2 contract, read from Keap's own published OpenAPI 3.1 document.
  name: Keap Orders API
  phrasing_intents:
  - id: listOrders
    intent: List orders
    question: Which orders have been placed in Keap?
  - id: createOrder
    intent: Create a one-time order
    question: How do I create a one-time order for a customer?
  - id: detachFileFromOrder
    intent: Detach a file from an order invoice
    question: How do I remove an uploaded file from an order's invoice?
  - id: attachFileToOrder
    intent: Attach a file to an order invoice
    question: How do I attach an uploaded file to an order's invoice?
  - id: applyTax
    intent: Calculate taxes on an order
    question: How do I calculate sales tax for an order?
  - id: listOrderPayments
    intent: List payments made against an order
    question: Which payments have been made against an order?
  - id: createPaymentForAnOrder
    intent: Record a payment against an order
    question: How do I record a cash or credit card payment against an order?
  - id: createOrderItem
    intent: Add an item to an order
    question: How do I add a product or subscription to an order?
  phrasing_ops: 29
  slug: keap-orders-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Keap Product Categories API — 9 operations across 5 paths on the Keap REST v2 contract, read from Keap's own published OpenAPI 3.1 document.
  name: Keap Product Categories API
  phrasing_intents:
  - id: listProductCategories
    intent: List product categories
    question: What product categories exist in my account?
  - id: createProductCategory
    intent: Create a product category
    question: How do I add a new category to organize my products?
  - id: assignProductsToCategory
    intent: Assign products to a category
    question: How do I move products into a category?
  - id: createImageFile
    intent: Upload an image to a product category
    question: How do I add a picture to a product category?
  - id: deleteImageFile
    intent: Remove a product category's image
    question: How do I remove the picture from a product category?
  - id: getProductCategory
    intent: Get a product category
    question: What are the details of one product category?
  - id: deleteProductCategory
    intent: Delete a product category
    question: How do I delete a product category?
  - id: updateProductCategory
    intent: Update a product category
    question: How do I rename a product category?
  phrasing_ops: 9
  slug: keap-product-categories-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Keap Product Discounts API — 7 operations across 4 paths on the Keap REST v2 contract, read from Keap's own published OpenAPI 3.1 document.
  name: Keap Product Discounts API
  phrasing_intents:
  - id: listProductDiscounts
    intent: List product discounts
    question: Which discounts are set up on my products?
  - id: createProductDiscount
    intent: Create a product discount
    question: How do I give a percentage discount on a product?
  - id: createProductDiscountCriteria
    intent: Add a condition to a product discount
    question: How do I make a product discount apply only to a subscription plan?
  - id: getProductDiscount
    intent: Get a product discount
    question: What are the details of one product discount?
  - id: deleteProductDiscount
    intent: Delete a product discount
    question: How do I remove a product discount?
  - id: updateProductDiscount
    intent: Update a product discount
    question: How do I change the value of an existing product discount?
  - id: deleteProductDiscountCriteria
    intent: Delete a product discount rule
    question: How do I remove a rule from a product discount?
  phrasing_ops: 7
  slug: keap-product-discounts-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Keap Product Interest Bundles API — 8 operations across 4 paths on the Keap REST v2 contract, read from Keap's own published OpenAPI 3.1 document.
  name: Keap Product Interest Bundles API
  phrasing_intents:
  - id: listProductInterestBundles
    intent: List product interest bundles
    question: Which product interest bundles are set up for my customers?
  - id: createProductInterestBundle
    intent: Create a product interest bundle
    question: How do I group products into a bundle customers can choose from?
  - id: addProductInterest
    intent: Add a product or subscription to a bundle
    question: How do I add a product to an existing interest bundle?
  - id: getProductInterestBundle
    intent: Get a product interest bundle
    question: What products and prices are in a particular interest bundle?
  - id: deleteProductInterestBundle
    intent: Delete a product interest bundle
    question: How do I remove a product interest bundle?
  - id: updateProductInterestBundle
    intent: Update a product interest bundle
    question: Can I rename or redescribe an existing interest bundle?
  - id: removeProductInterest
    intent: Remove a product from a bundle
    question: How do I take a product out of an interest bundle?
  - id: updateProductInterest
    intent: Update a product in a bundle
    question: Can I change the price of a product already in a bundle?
  phrasing_ops: 8
  slug: keap-product-interest-bundles-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Keap Products API — 17 operations across 9 paths on the Keap REST v2 contract, read from Keap's own published OpenAPI 3.1 document.
  name: Keap Products API
  phrasing_intents:
  - id: listProducts
    intent: List products
    question: What products do I have in my store?
  - id: createProduct
    intent: Create a product
    question: How do I add a new product with a price and SKU?
  - id: adjustInventory
    intent: Adjust a product's inventory
    question: How do I increase the stock of a product?
  - id: listProductOptions
    intent: List a product's options
    question: What options are set up for a product?
  - id: createProductOption
    intent: Add an option to a product
    question: How do I add a size or color option to a product?
  - id: addProductOptionListOptionValue
    intent: Add an option value to a product option
    question: How do I add a new value to a dropdown option on a product?
  - id: createProductImage
    intent: Upload an image to a product
    question: How do I add a photo to a product listing?
  - id: deleteProductImage
    intent: Remove a product's image
    question: How do I remove the image from a product?
  phrasing_ops: 17
  slug: keap-products-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Keap Shipping Discounts API — 7 operations across 4 paths on the Keap REST v2 contract, read from Keap's own published OpenAPI 3.1 document.
  name: Keap Shipping Discounts API
  phrasing_intents:
  - id: listShippingDiscounts
    intent: List shipping discounts
    question: What shipping discounts are set up for my store?
  - id: createShippingDiscount
    intent: Create a shipping discount
    question: How do I give free shipping on orders over a certain amount?
  - id: createShippingDiscountCriteria
    intent: Add a condition to a shipping discount
    question: How do I make a shipping discount apply only to a promo code?
  - id: getShippingDiscount
    intent: Get a shipping discount
    question: What are the details of one shipping discount?
  - id: deleteShippingDiscount
    intent: Delete a shipping discount
    question: How do I remove a shipping discount I no longer offer?
  - id: updateShippingDiscount
    intent: Update a shipping discount
    question: Can I change the amount of an existing shipping discount?
  - id: deleteShippingDiscountCriteria
    intent: Delete a shipping discount criteria
    question: Can I remove a single condition from a shipping discount?
  phrasing_ops: 7
  slug: keap-shipping-discounts-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Keap Subscription Plans API — 5 operations across 2 paths on the Keap REST v2 contract, read from Keap's own published OpenAPI 3.1 document.
  name: Keap Subscription Plans API
  phrasing_intents:
  - id: listSubscriptionPlans
    intent: List a product's subscription plans
    question: What subscription plans are available for a product?
  - id: createSubscriptionPlans
    intent: Create a subscription plan
    question: How do I add a monthly subscription plan to a product?
  - id: fetchSubscriptionPlan
    intent: Get a subscription plan
    question: What price and cycle type does a specific subscription plan have?
  - id: deleteSubscriptionPlan
    intent: Delete a subscription plan
    question: How do I remove a subscription plan from a product?
  - id: updateSubscriptionPlan
    intent: Update a subscription plan
    question: How do I change the price of an existing subscription plan?
  phrasing_ops: 5
  slug: keap-subscription-plans-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Keap Subscriptions API — 20 operations across 11 paths on the Keap REST v2 contract, read from Keap's own published OpenAPI 3.1 document.
  name: Keap Subscriptions API
  phrasing_intents:
  - id: listSubscriptions
    intent: List subscriptions
    question: Which subscriptions are active for a given contact?
  - id: createSubscription
    intent: Create a subscription
    question: How do I bill a customer for a product subscription plan?
  - id: invoiceSubscription
    intent: Invoice a subscription's due cycles
    question: How do I generate invoices for all cycles of a subscription that are past due?
  - id: cancelSubscription
    intent: Cancel a subscription
    question: How do I cancel a subscription and record the reason?
  - id: createSubscriptionCustomField
    intent: Create a custom field on subscriptions
    question: How do I add a custom field to the subscription record type?
  - id: listSubscriptionCustomFieldTabs
    intent: List subscription custom field tabs
    question: What custom field tabs exist for the subscription record type?
  - id: createSubscriptionCustomFieldTab
    intent: Create a subscription custom field tab
    question: How do I create a new tab to group subscription custom fields?
  - id: listSubscriptionCustomFieldGroups
    intent: List subscription custom field groups
    question: Which custom field groups belong to a particular subscription tab?
  phrasing_ops: 20
  slug: keap-subscriptions-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Keap Tags API — 14 operations across 8 paths on the Keap REST v2 contract, read from Keap's own published OpenAPI 3.1 document.
  name: Keap Tags API
  phrasing_intents:
  - id: listContactsForTagId
    intent: List contacts tagged with a tag
    question: Which contacts have a particular tag applied?
  - id: applyTagToContactIds
    intent: Apply a tag to several contacts
    question: How do I tag a batch of contacts at once?
  - id: removeTagFromContactIds
    intent: Remove a tag from several contacts
    question: How do I untag a batch of contacts?
  - id: createTagCategory
    intent: Create a tag category
    question: How do I create a new category for tags?
  - id: listTags
    intent: List tags (v1)
    question: What tags exist in the application?
  - id: createTag
    intent: Create a tag
    question: How do I create a new tag?
  - id: listCompaniesForTagId
    intent: List companies tagged with a tag
    question: Which companies have a particular tag applied?
  - id: getTag
    intent: Retrieve a tag (v1)
    question: What are the details of a single tag?
  phrasing_ops: 23
  slug: keap-tags-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Keap Task API — 19 operations across 9 paths on the Keap REST v2 contract, read from Keap's own published OpenAPI 3.1 document.
  name: Keap Tasks API
  phrasing_intents:
  - id: getTask
    intent: Get a v1 task
    question: Can I fetch one task by its ID with the v1 API?
  - id: updateTask
    intent: Replace a v1 task
    question: How do I overwrite a task's title and due date with the v1 API?
  - id: deleteTask
    intent: Delete a v1 task
    question: Can I permanently delete a task with the v1 API?
  - id: updatePropertiesOnTask
    intent: Update a v1 task
    question: Can I change just a task's priority without touching the rest with the v1 API?
  - id: createTaskCustomField
    intent: Create a v1 task custom field
    question: How do I add a custom field to tasks in the v1 API?
  - id: listTasks
    intent: List v1 tasks
    question: Which v1 tasks are due today for a contact?
  - id: createTask
    intent: Create a v1 task
    question: How do I create a new task as the authenticated user with the v1 API?
  - id: listTasksForCurrentUser
    intent: Search v1 tasks
    question: Can I search my own v1 tasks by contact?
  phrasing_ops: 28
  slug: keap-tasks-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Keap Users API — 5 operations across 4 paths on the Keap REST v2 contract, read from Keap's own published OpenAPI 3.1 document.
  name: Keap Users API
  phrasing_intents:
  - id: listUsers
    intent: List users via the v1 endpoint
    question: How do I list all users with the v1 users endpoint?
  - id: createUser
    intent: Create a user
    question: How do I create a new user with an email and first name?
  - id: getUserSignature
    intent: Get a user's email signature (v1)
    question: How do I get a user's email signature using the v1 endpoint?
  - id: getUserById
    intent: Get a user (v2)
    question: How do I look up one user by ID with the v2 endpoint?
  - id: updateUser
    intent: Update a user (v2)
    question: How do I change a user's job title or phone numbers?
  - id: listPaginatedUsers
    intent: List users with v2 pagination
    question: How do I list users with the v2 endpoint using a filter?
  - id: getRestV2UsersByUserIdSignature
    intent: Get a user's email signature (v2)
    question: How do I get a user's email signature with the v2 endpoint?
  - id: getUserInfo
    intent: Get the current user's OpenID Connect info
    question: What OpenID Connect user info does the current user have?
  phrasing_ops: 8
  slug: keap-users-api
- baseURL: https://api.infusionsoft.com/crm/rest/v1
  baseurl_source: declared
  description: The Appointment API from Keap — 4 operation(s) for appointment.
  name: Keap Appointment API
  phrasing_intents:
  - id: getAppointment
    intent: Get an appointment
    question: Can I look up one appointment by its ID?
  - id: updateAppointment
    intent: Replace an appointment's values
    question: How do I overwrite every field of an appointment at once?
  - id: deleteAppointment
    intent: Delete an appointment
    question: Can I delete an appointment I no longer need?
  - id: updatePropertiesOnAppointment
    intent: Update selected fields of an appointment
    question: Can I change just the title or location of an appointment?
  - id: createAppointmentCustomField
    intent: Add a custom field to appointments
    question: How do I add a custom field to appointments?
  - id: listAppointments
    intent: List appointments
    question: What appointments does the authenticated user have?
  - id: createAppointment
    intent: Create an appointment
    question: How do I schedule a new appointment?
  - id: retrieveAppointmentModel
    intent: Get the appointment object model
    question: What custom fields exist on appointments?
  phrasing_ops: 8
  slug: keap-appointment-api
- baseURL: https://api.infusionsoft.com/crm/rest/v1
  baseurl_source: declared
  description: The File API from Keap — 2 operation(s) for file.
  name: Keap File API
  phrasing_intents:
  - id: getFile
    intent: Get a file's metadata
    question: Can I fetch the metadata of a file by its ID?
  - id: updateFile
    intent: Replace a file with new data
    question: How do I upload a new version of an existing file?
  - id: deleteFile
    intent: Delete a file
    question: Can I delete a file from the account?
  - id: listFiles
    intent: List all files
    question: Which files are stored in the account?
  - id: createFile
    intent: Upload a file
    question: How do I upload a new file to the account?
  phrasing_ops: 5
  slug: keap-file-api
- baseURL: https://api.infusionsoft.com/crm/rest/v1
  baseurl_source: declared
  description: The Product API from Keap — 6 operation(s) for product.
  name: Keap Product API
  phrasing_intents:
  - id: createProductSubscription
    intent: Subscribe a product to a plan
    question: How do I set up a recurring subscription for a product?
  - id: createProductImage
    intent: Upload a product image
    question: How do I upload a logo or photo for a product?
  - id: deleteProductImage
    intent: Remove a product image
    question: How do I clear the image off a product?
  - id: listProducts
    intent: List all products
    question: What products do we have in our catalog?
  - id: createProduct
    intent: Create a product
    question: How do I add a new product to the catalog?
  - id: retrieveProduct
    intent: Get a product
    question: What are the details of one product?
  - id: deleteProduct
    intent: Delete a product and its subscriptions
    question: How do I remove a product from the catalog?
  - id: updateProduct
    intent: Update a product
    question: How do I change a product's name or price?
  phrasing_ops: 11
  slug: keap-product-api
- baseURL: https://api.infusionsoft.com/crm/rest/v1
  baseurl_source: declared
  description: The REST Hooks API from Keap — 5 operation(s) for rest hooks.
  name: Keap REST Hooks API
  phrasing_intents:
  - id: retrieve_a_hook_subscription
    intent: Get a webhook subscription
    question: Is my webhook subscription still active?
  - id: update_a_hook_subscription
    intent: Change a webhook subscription
    question: Can I point an existing webhook at a new URL?
  - id: delete_a_hook_subscription
    intent: Delete a webhook subscription
    question: How do I stop receiving webhook events?
  - id: verify_a_hook_subscription
    intent: Verify a webhook subscription (immediate)
    question: How do I reactivate a webhook that stopped?
  - id: verify_a_hook_subscription_delayed
    intent: Verify a webhook subscription (delayed)
    question: Can I confirm a webhook subscription by sending the secret myself?
  - id: list_stored_hook_subscriptions
    intent: List webhook subscriptions
    question: Which webhooks have I subscribed to?
  - id: create_a_hook_subscription
    intent: Subscribe to webhook events
    question: How do I start receiving webhook events?
  - id: list_hook_event_types
    intent: List webhook event types
    question: What kinds of events can I subscribe to with webhooks?
  phrasing_ops: 8
  slug: keap-rest-hooks-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Account Info-Endpoint
  name: Keap Account Info API
  phrasing_intents:
  - id: getAccountProfile
    intent: Get my account profile
    question: What company name, email and website are on my account?
  - id: updateAccountInfo
    intent: Update my account profile
    question: How do I change my company's website or logo?
  phrasing_ops: 2
  slug: keap-account-info-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: The AutomationCategory API from Keap — 2 operation(s) for automationcategory.
  name: Keap Automation Category API
  phrasing_intents:
  - id: listCategories
    intent: List automation categories
    question: What automation categories exist for my workflows?
  - id: createCategory
    intent: Create an automation category
    question: How do I create a new category for my automation workflows?
  - id: deleteCategories
    intent: Delete automation categories
    question: How do I delete automation categories?
  - id: patchCategory
    intent: Rename an automation category
    question: Can I rename an existing automation category?
  phrasing_ops: 4
  slug: keap-automationcategory-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: The Business Profile API from Keap — 1 operation(s) for business profile.
  name: Keap Business Profile API
  phrasing_intents:
  - id: getBusinessProfile
    intent: Get my business profile
    question: What is my company's name, email and website in Keap?
  - id: updateBusinessProfile
    intent: Update my business profile
    question: How do I change my company's name or website?
  phrasing_ops: 2
  slug: keap-business-profile-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Email-Addresses-Endpoint
  name: Keap Email Address API
  phrasing_intents:
  - id: replaceEmailAddress
    intent: Replace an email address record
    question: How do I overwrite all values of an existing email address?
  - id: getEmailAddressStatus
    intent: Check an email address's opt-in status
    question: Has a particular email address been opted in?
  - id: updateEmailAddressOptStatus
    intent: Opt in or out an email address
    question: How do I mark an existing email address as opted in?
  - id: listEmailAddressStatuses
    intent: List email address opt-in statuses
    question: Which of my email addresses are opted in?
  phrasing_ops: 4
  slug: keap-email-address-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: The Integrations API from Keap — 3 operation(s) for integrations.
  name: Keap Integrations API
  phrasing_intents:
  - id: listIntegrationsWordPressOptInOptions
    intent: List WordPress opt-in options
    question: Which opt-in options are available for WordPress integration?
  - id: addIntegrationsWordPressOptIn
    intent: Add a WordPress opt-in option
    question: How do I add a new opt-in option for WordPress?
  - id: achieveIntegrationsWordPressOptInGoal
    intent: Achieve a WordPress opt-in goal
    question: How do I mark a WordPress contact as having opted in?
  - id: deleteIntegrationsWordPressOptIn
    intent: Delete a WordPress opt-in option
    question: How do I remove an opt-in option from WordPress?
  phrasing_ops: 4
  slug: keap-integrations-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: The LeadScore API from Keap — 1 operation(s) for leadscore.
  name: Keap Lead Score API
  phrasing_intents:
  - id: getLeadScoreDetails
    intent: Get a contact's lead score
    question: How likely is a contact to become a customer?
  phrasing_ops: 1
  slug: keap-leadscore-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Locale-Endpoint
  name: Keap Locale API
  phrasing_intents:
  - id: defaultOptions
    intent: List default dropdown options for locales
    question: What default options are available for dropdowns in a given locale?
  - id: listCountries
    intent: List provinces for a country (v1)
    question: What provinces are in a country using the v1 locales endpoint?
  - id: listCountries_1
    intent: List countries (v1)
    question: Which countries are available in the v1 locales endpoint?
  - id: getRestV2LocalesCountries
    intent: List countries (v2)
    question: Which countries does the v2 locales endpoint return?
  - id: getCountryByCode
    intent: Get a country by code (v2)
    question: How do I look up a country's details from its code in the v2 API?
  - id: listProvincesForCountry
    intent: List a country's provinces (v2)
    question: What provinces belong to a country in the v2 API?
  - id: getProvinceByCode
    intent: Get a province by code or name
    question: How do I look up a province in a country by its code?
  phrasing_ops: 7
  slug: keap-locale-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Merchant-Endpoint
  name: Keap Merchant API
  phrasing_intents:
  - id: getMerchantAccounts
    intent: List merchant accounts
    question: Which merchant accounts exist in Keap?
  phrasing_ops: 1
  slug: keap-merchant-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: The Merchants API from Keap — 1 operation(s) for merchants.
  name: Keap Merchants API
  phrasing_intents:
  - id: listMerchants
    intent: List merchant accounts
    question: Which merchant accounts are set up in Keap?
  phrasing_ops: 1
  slug: keap-merchants-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: The Payment Method Configs API from Keap — 1 operation(s) for payment method configs.
  name: Keap Payment Method Configs API
  phrasing_intents:
  - id: createPaymentMethodConfig
    intent: Configure a payment method for a contact
    question: How do I set up a payment method component for a contact?
  phrasing_ops: 1
  slug: keap-payment-method-configs-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: The Payment Methods API from Keap — 4 operation(s) for payment methods.
  name: Keap Payment Methods API
  phrasing_intents:
  - id: deactivatePaymentMethod
    intent: Deactivate a saved card
    question: How do I stop a saved card from being charged?
  - id: listPaymentMethods
    intent: List payment methods across all contacts
    question: Which payment methods are saved across my account?
  - id: listPaymentMethods_1
    intent: List a contact's saved cards
    question: What cards are saved on a particular contact?
  - id: deletePaymentMethod
    intent: Delete a contact's saved card
    question: How do I permanently remove a saved card from a contact?
  phrasing_ops: 4
  slug: keap-payment-methods-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: The Referral API from Keap — 1 operation(s) for referral.
  name: Keap Referral API
  phrasing_intents:
  - id: listReferrals
    intent: List referral partner referrals
    question: Which referrals have been made to a particular contact?
  - id: createReferral
    intent: Record a referral partner referral
    question: How do I record a referral made by a partner on a contact?
  phrasing_ops: 2
  slug: keap-referral-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: The Reporting API from Keap — 4 operation(s) for reporting.
  name: Keap Reporting API
  phrasing_intents:
  - id: runReport
    intent: Run a saved report
    question: How do I run a saved report and get its results back?
  - id: listReports
    intent: List saved reports
    question: Which saved reports (saved searches) do I have?
  - id: retrieveReport
    intent: Get a saved report
    question: What are the details of a saved report?
  - id: retrieveReportModel
    intent: List fields a saved report can return
    question: Which fields can a saved report include?
  phrasing_ops: 4
  slug: keap-reporting-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: The Sales API from Keap — 3 operation(s) for sales.
  name: Keap Sales API
  phrasing_intents:
  - id: setMerchantGatewayAsDefault
    intent: Set a merchant account as the default
    question: How do I make a particular merchant account my default payment gateway?
  - id: listTransactions
    intent: List sales transactions
    question: What sales transactions have been recorded?
  - id: listPayments
    intent: List payments
    question: Which payments have been received?
  phrasing_ops: 3
  slug: keap-sales-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: Setting-Endpoint
  name: Keap Setting API
  phrasing_intents:
  - id: getContactOptionTypes
    intent: List contact types
    question: What contact types are configured in my account?
  - id: getApplicationEnabled
    intent: Check whether the application is enabled
    question: Is my application currently enabled?
  - id: getConfiguration
    intent: Get the application's configuration
    question: What properties are set on my application configuration?
  phrasing_ops: 3
  slug: keap-setting-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: The Settings API from Keap — 3 operation(s) for settings.
  name: Keap Settings API
  phrasing_intents:
  - id: getContactOptionTypes
    intent: List contact option types
    question: What contact option types are available for contacts?
  - id: isApplicationEnabled
    intent: Check if the application is enabled
    question: Is the application enabled?
  - id: getApplicationConfigurations
    intent: Get the application configuration
    question: What configuration values does the application instance have?
  phrasing_ops: 3
  slug: keap-settings-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: The Shipping API from Keap — 1 operation(s) for shipping.
  name: Keap Shipping API
  phrasing_intents:
  - id: listShippingMethods
    intent: List shipping methods
    question: What shipping methods are available for my account?
  phrasing_ops: 1
  slug: keap-shipping-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: The User Groups API from Keap — 2 operation(s) for user groups.
  name: Keap User Groups API
  phrasing_intents:
  - id: listUserGroups
    intent: List user groups
    question: Which user groups exist in my account?
  - id: getUserGroup
    intent: Get a user group
    question: How do I look up one user group by ID?
  phrasing_ops: 2
  slug: keap-user-groups-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: The Webforms API from Keap — 2 operation(s) for webforms.
  name: Keap Webforms API
  phrasing_intents:
  - id: listWebforms
    intent: List webforms
    question: Which webforms have I built?
  - id: getHtml
    intent: Get a webform's HTML
    question: How do I get the HTML code for a webform?
  phrasing_ops: 2
  slug: keap-webforms-api
- description: The legacy Infusionsoft XML-RPC API, explicitly labelled Deprecated in the Keap developer guide. It remains documented, with a published table schema reference, but Keap publishes no sunset date for i
  name: Keap XML-RPC API (legacy Infusionsoft)
  slug: keap-xml-rpc-api
- baseURL: https://api.infusionsoft.com/crm/xmlrpc/v1
  baseurl_source: declared
  description: UserInfo-Endpoint
  name: Keap User Info API
  phrasing_intents:
  - id: getUserInfoUsingGET
    intent: Get the authenticated user's profile
    question: Which user is my OAuth token authenticated as?
  phrasing_ops: 1
  slug: keap-user-info-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: The Custom Fields API from Keap — 2 operation(s) for custom fields.
  name: Keap Custom Fields API
  phrasing_intents:
  - id: getPipelineCustomFields
    intent: List custom fields
    question: Which custom fields are defined in my tenant?
  - id: createPipelineCustomField
    intent: Create a custom field
    question: How do I add a new custom field to a pipeline?
  - id: deletePipelineCustomField
    intent: Delete a custom field
    question: Can I remove a custom field I no longer use?
  - id: updatePipelineCustomFields
    intent: Update a custom field
    question: How do I rename or change a custom field's label?
  phrasing_ops: 4
  slug: keap-custom-fields-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: The DateExpression API from Keap — 1 operation(s) for dateexpression.
  name: Keap Date Expression API
  phrasing_intents:
  - id: queryDateExpressions
    intent: Find date expressions
    question: What date expressions are available for service level agreements?
  phrasing_ops: 1
  slug: keap-dateexpression-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: The Deals API from Keap — 12 operation(s) for deals.
  name: Keap Deals API
  phrasing_intents:
  - id: listDeal
    intent: List deals with a filter
    question: How do I list all deals matching a filter?
  - id: createDeal
    intent: Create a deal
    question: How do I create a new deal for a contact?
  - id: listDealsByIds
    intent: Get several deals by ID
    question: Can I fetch multiple deals at once by their IDs?
  - id: deleteDealsInBulk
    intent: Delete several deals by ID
    question: Can I delete multiple deals at once by their IDs?
  - id: listDealsForContact
    intent: List a contact's deals
    question: Which deals are associated with a particular contact?
  - id: createBulkNotesForDeals
    intent: Add notes to many deals at once
    question: Can I attach notes to several deals in one request?
  - id: getDealNote
    intent: Get a deal note
    question: How do I read one note on a deal?
  - id: deleteDealNote
    intent: Delete a deal note
    question: How do I remove a note from a deal?
  phrasing_ops: 19
  slug: keap-deals-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: The Display Forms API from Keap — 1 operation(s) for display forms.
  name: Keap Display Forms API
  phrasing_intents:
  - id: getPipelineDisplayForm
    intent: Get a pipeline's display form
    question: What fields does a pipeline's display form show?
  - id: updatePipelineDisplayForm
    intent: Update a pipeline's display form
    question: How do I change which fields appear on a pipeline's form?
  phrasing_ops: 2
  slug: keap-display-forms-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: The Pipelines API from Keap — 8 operation(s) for pipelines.
  name: Keap Pipelines API
  phrasing_intents:
  - id: listPipeline
    intent: List pipelines
    question: Which pipelines exist in my account?
  - id: createPipeline
    intent: Create a pipeline
    question: How do I create a new pipeline with its stages?
  - id: listPipelineSummaries
    intent: List pipeline summaries
    question: Can I get a quick summary of each pipeline?
  - id: getPipeline
    intent: Get a pipeline
    question: How do I view the stages of one pipeline?
  - id: deletePipeline
    intent: Delete a pipeline
    question: How do I delete a pipeline?
  - id: updatePipeline
    intent: Rename a pipeline
    question: Can I rename an existing pipeline?
  - id: updatePipelinesInBulk
    intent: Bulk update deals in a pipeline
    question: Can I move many deals in a pipeline at once?
  - id: getPipelineDeals
    intent: List deals in a pipeline
    question: Which deals are in a given pipeline?
  phrasing_ops: 12
  slug: keap-pipelines-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: The Stages API from Keap — 4 operation(s) for stages.
  name: Keap Stages API
  phrasing_intents:
  - id: listStages
    intent: List pipeline stages
    question: What stages exist in a pipeline?
  - id: createStages
    intent: Create a pipeline stage
    question: How do I add a new stage to a pipeline?
  - id: getStages
    intent: Get a pipeline stage
    question: What are the details of one stage?
  - id: deleteStage
    intent: Delete a pipeline stage
    question: How do I remove a stage from a pipeline?
  - id: updateStages
    intent: Update a pipeline stage
    question: How do I rename a stage or change its order?
  - id: countDealsInStage
    intent: Count deals in a stage
    question: How many deals are in a given stage?
  - id: listStageDeals
    intent: List deals in a stage
    question: Which deals are in a particular stage?
  phrasing_ops: 7
  slug: keap-stages-api
- baseURL: https://api.infusionsoft.com/crm/rest/v2
  baseurl_source: declared
  description: E-Commerce-Endpoint
  name: Keap Ecommerce API
  phrasing_intents:
  - id: replacePaymentPlan
    intent: Replace an order's payment plan
    question: How do I change the payment plan on an existing order?
  - id: listSubscriptions
    intent: List subscriptions
    question: Which subscriptions are set up in Keap?
  - id: createSubscription
    intent: Create a subscription
    question: How do I set up a recurring subscription for a contact?
  - id: listOrderPayments
    intent: List payments on an order
    question: What payments have been made against an order?
  - id: createPaymentOnOrder
    intent: Record a payment on an order
    question: How do I record a credit card payment on an order?
  - id: createOrderItemsOnOrder
    intent: Add an item to an order
    question: How do I add a product to an existing order?
  - id: listOrders
    intent: List orders
    question: Which orders are in my store?
  - id: createOrder
    intent: Create a one-time order
    question: How do I create a one-time order for a customer?
  phrasing_ops: 16
  slug: keap-ecommerce-api
artifact_total: 83
asyncapis:
- description: AsyncAPI 2.6 description of the Keap (formerly Infusionsoft) REST Hooks webhook surface. Keap REST Hooks are subscriptions that are created and managed via the v1 REST API (`POST /rest/v1/hooks`). Onc
  name: Keap REST Hooks
  slug: keap-resthooks-asyncapi
collections:
- collection_type: open
  name: Keap REST Campaigns API
  slug: open-keap-campaigns-api
- collection_type: open
  name: Keap REST Campaigns Companies API
  slug: open-keap-companies-api
- collection_type: open
  name: Keap REST Campaigns Contacts API
  slug: open-keap-contacts-api
- collection_type: open
  name: Keap REST Campaigns Opportunities API
  slug: open-keap-opportunities-api
- collection_type: open
  name: Keap REST Campaigns Orders API
  slug: open-keap-orders-api
- collection_type: open
  name: Keap REST Campaigns Products API
  slug: open-keap-products-api
- collection_type: open
  name: Keap REST Campaigns Tags API
  slug: open-keap-tags-api
- collection_type: open
  name: Keap REST Campaigns Tasks API
  slug: open-keap-tasks-api
- collection_type: open
  name: Keap REST API
  slug: open-keap
common:
- group: commercial
  title: MIT
  type: License
  url: https://github.com/infusionsoft/keap-sdk/blob/main/LICENSE
- group: other
  href: https://artifacts.apis.io/keap/capabilities/keap-capability-edges.yml
  title: Keap Business Capability Map
  type: CapabilityMap
  url: capabilities/keap-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/keap/overlays/keap-appointment-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/keap-appointment-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/keap/overlays/keap-e-commerce-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/keap-e-commerce-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/keap/overlays/keap-file-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/keap-file-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/keap/overlays/keap-product-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/keap-product-v1-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/keap/agentic-access/keap-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/keap-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/keap/security/keap-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keap-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/keap/authentication/keap-authentication.yml
  title: ''
  type: Authentication
  url: authentication/keap-authentication.yml
- group: auth
  href: https://artifacts.apis.io/keap/scopes/keap-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/keap-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/keap-growing
- group: company
  title: ''
  type: Website
  url: https://keap.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.infusionsoft.com/
- group: start
  title: ''
  type: Signup
  url: https://keap.com/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://keap.com/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.infusionsoft.com/
- group: auth
  title: ''
  type: OAuth
  url: https://developer.infusionsoft.com/getting-started-oauth-keys/
- group: company
  title: ''
  type: Blog
  url: https://keap.com/small-business-automation-blog
- group: agent
  href: https://artifacts.apis.io/keap/well-known/keap-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/keap-well-known.yml
- group: agent
  href: https://artifacts.apis.io/keap/mcp/keap-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/keap-mcp.yml
- group: build
  href: https://artifacts.apis.io/keap/mcp/keap-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/keap-tool-crosswalk.yml
- group: build
  href: https://artifacts.apis.io/keap/packages/keap-packages.yml
  title: ''
  type: Packages
  url: packages/keap-packages.yml
- group: build
  href: https://artifacts.apis.io/keap/packages/keap-packages.yml
  title: ''
  type: SDKs
  url: packages/keap-packages.yml
- group: agent
  href: https://artifacts.apis.io/keap/llms/keap-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keap-llms.txt
- group: design
  href: https://artifacts.apis.io/keap/conformance/keap-conformance.yml
  title: ''
  type: Conformance
  url: conformance/keap-conformance.yml
- group: auth
  href: https://artifacts.apis.io/keap/conformance/keap-conformance.yml
  title: ''
  type: Compliance
  url: conformance/keap-conformance.yml
- group: design
  href: https://artifacts.apis.io/keap/errors/keap-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/keap-problem-types.yml
- group: design
  href: https://artifacts.apis.io/keap/lifecycle/keap-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/keap-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.thryv.com/
- group: operate
  href: https://artifacts.apis.io/keap/lifecycle/keap-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/keap-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/keap/conventions/keap-conventions.yml
  title: ''
  type: Conventions
  url: conventions/keap-conventions.yml
- group: start
  href: https://artifacts.apis.io/keap/sandbox/keap-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/keap-sandbox.yml
- group: design
  href: https://artifacts.apis.io/keap/components/keap-components.yml
  title: ''
  type: Components
  url: components/keap-components.yml
- group: design
  href: https://artifacts.apis.io/keap/data-model/keap-data-model.yml
  title: ''
  type: DataModel
  url: data-model/keap-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/keap/plans/keap-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/keap-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/keap/rate-limits/keap-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/keap-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/keap/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/keap/asyncapi/keap-resthooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/keap-resthooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/keap/asyncapi/keap-resthooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/keap-resthooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/keap/rules/keap-asyncapi-spectral-rules.yml
  title: ''
  type: Rules
  url: rules/keap-asyncapi-spectral-rules.yml
- group: docs
  title: ''
  type: APIReference
  url: https://developer.infusionsoft.com/docs/restv2/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.infusionsoft.com/getting-started-oauth-keys/
- group: operate
  title: ''
  type: Support
  url: https://developer.infusionsoft.com/get-support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://developer.infusionsoft.com/faqs/
- group: operate
  title: ''
  type: Community
  url: https://community.keap.com/c/api/5
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/infusionsoft
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/2915979/UVByKWEZ
- group: start
  title: ''
  type: SignUp
  url: https://keys.developer.keap.com/accounts/create
- group: start
  title: ''
  type: Login
  url: https://keys.developer.keap.com/my-apps
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.thryv.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.thryv.com/privacy/
- group: other
  title: ''
  type: Marketplace
  url: https://marketplace.keap.com/apps
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/infusionsoft/keap-sdk
- group: operate
  title: ''
  type: KnownIssues
  url: https://developer.infusionsoft.com/support/known-issues/
- group: docs
  title: ''
  type: DeveloperGuide
  url: https://developer.infusionsoft.com/developer-guide/
- group: other
  title: ''
  type: X
  url: https://twitter.com/keapgrowing
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/Keap
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.keap.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.keap.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.keap.com/docs/restv2/
- group: commercial
  href: https://artifacts.apis.io/keap/terms/keap-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/keap-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/keap/data-license/keap-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/keap-data-license.yml
created: '2026-05-11'
description: Keap (formerly Infusionsoft, now part of Thryv) is a CRM, sales and marketing automation platform for small businesses that combines contact management, email and text marketing, e-commerce, affiliate management and pipeline automation. Keap publishes two live OpenAPI 3.1 contracts covering 540 operations — REST v2 (399 operations, the Default version) and REST v1 (141 operations, still the only home of REST Hooks webhooks and Appointments) — plus a deprecated XML-RPC surface. Authentication is OAuth 2.0 authorization code with rotating refresh tokens, or Personal Access Tokens and Service Account Keys, all with a single `full` scope. Keap also operates an undocumented but live remote MCP server at https://api.keap.com/mcp secured with OAuth 2.1, PKCE and dynamic client registration, and ships first-party SDKs for six languages generated in lock-step from its own spec.
finops:
- has_sources: true
  method: derived
  name: Keap Finops
  primary_unit: tier
  service_category: ''
  slug: keap-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/keap.png
layout: provider
mcp_servers:
- description: 'Keap operates a real, first-party REMOTE MCP server. It is undocumented — the string "MCP" does not appear anywhere on developer.keap.com / developer.infusionsoft.com — but it is unambiguously theirs '
  name: Keap MCP Server
  slug: keap-mcp-server
modified: '2026-08-13'
name: Keap
nav: Providers
network: true
overview: 'Keap publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 59 APIs, including Affiliate API, Automation API, Campaigns API, and 56 more. Tagged areas include CRM, Sales, Marketing Automation, Small Business, and E-Commerce.


  The Keap catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Keap''s developer surface includes authentication, documentation, signup flow, pricing, engineering blog, sandbox, API reference, and 55 more developer resources.'
plans:
- name: Keap Plans Pricing
  plan_count: 11
  slug: keap-plans-pricing
- name: Keap Price Estimates
  plan_count: 0
  slug: keap-price-estimates
random_paper: 17
rate_limits:
- limit_count: 0
  name: Keap Rate Limits
  slug: keap-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Keap — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: keap-asyncapi-spectral-rules
scopes:
- name: Keap Scopes
  scope_count: 1
  slug: keap-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: strong
  composite: 55.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 19.5
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 50.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.24
  coverage:
    artifact_dirs: 38
    catalog_earned: 58.8
    catalog_earned_first_party: 12.0
    catalog_gap: 56.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 15.9
    contract_quality: 62.2
    developer_ergonomics: 27.3
    discoverability: 73.3
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 55.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 58
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/keap/keap-2026-06-20T183931.png
security:
- kind: authentication
  name: Keap Authentication
  slug: keap-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Keap Domain Security
  slug: keap-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 4
skills:
- name: keap-lead-capture-and-tagging
  slug: keap-lead-capture-and-tagging
  url: https://artifacts.apis.io/keap/skills/keap-lead-capture-and-tagging.md
- name: keap-order-and-subscription-billing
  slug: keap-order-and-subscription-billing
  url: https://artifacts.apis.io/keap/skills/keap-order-and-subscription-billing.md
- name: keap-rest-hooks-subscription
  slug: keap-rest-hooks-subscription
  url: https://artifacts.apis.io/keap/skills/keap-rest-hooks-subscription.md
- name: keap-sales-pipeline-management
  slug: keap-sales-pipeline-management
  url: https://artifacts.apis.io/keap/skills/keap-sales-pipeline-management.md
slug: keap
tags:
- CRM
- Sales
- Marketing Automation
- Small Business
- E-Commerce
- Contacts
- Email Marketing
- Subscription
- Affiliate Management
- Webhook
- MCP
- Payments
- Sales Automation
website: https://keap.com
---
