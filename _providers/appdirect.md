---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 42.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The AI Embed API from AppDirect — 2 operation(s) for ai embed.
  name: AppDirect AI Embed API
  phrasing_intents:
  - id: getEmbeddedClient
    intent: Get an AI's embedded client config
    question: What colors and styles are configured for an AI's embedded client?
  - id: updateEmbeddedClient
    intent: Update an AI's embedded client config
    question: How do I change the button color or border radius on an AI's embedded client?
  - id: generateEmbeddedClientKey
    intent: Generate a new key for an AI's embed
    question: How do I rotate the client key for an AI's embedded client?
  phrasing_ops: 3
  slug: appdirect-ai-embed-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: Create, retrieve, and manage AI assistants
  name: AppDirect AI Management API
  phrasing_intents:
  - id: updateAI
    intent: Update an AI assistant
    question: Can I change an AI's name, introduction or instructions?
  - id: deleteAI
    intent: Delete an AI assistant
    question: How do I permanently remove an AI assistant I no longer need?
  - id: createAI
    intent: Create an AI assistant
    question: How do I create a new AI assistant from a template?
  - id: importAgent
    intent: Import an agent from a bundle
    question: Can I import an agent from a portable AgentBundle file?
  - id: getAIDetails
    intent: Get an AI assistant's details
    question: What are the introduction, instructions and model of a given AI?
  - id: exportAgent
    intent: Export an agent as a bundle
    question: Can I export an agent so I can move it to another instance?
  - id: approveAI
    intent: Approve an AI for the organization
    question: How do I approve an AI so it can be used by the whole organization?
  - id: revokeAIApproval
    intent: Revoke an AI's organization approval
    question: Can I undo an organization approval on an AI?
  phrasing_ops: 11
  slug: appdirect-ai-management-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The AI Models API from AppDirect — 1 operation(s) for ai models.
  name: AppDirect AI Models API
  phrasing_intents:
  - id: listAIModels
    intent: List available AI models
    question: Which AI models are available to call?
  phrasing_ops: 1
  slug: appdirect-ai-models-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The AI User Inputs API from AppDirect — 3 operation(s) for ai user inputs.
  name: AppDirect AI User Inputs API
  phrasing_intents:
  - id: listAIUserInputs
    intent: List an AI's user input fields
    question: What user input fields are configured on my AI?
  - id: createAIUserInput
    intent: Add a user input field to an AI
    question: How do I add a new input field to my AI?
  - id: updateAIUserInput
    intent: Update an AI's user input field
    question: Can I change the label or type of an existing AI input?
  - id: deleteAIUserInput
    intent: Delete a user input from an AI
    question: How do I remove a user input configured on an AI?
  - id: updateAIUserInputsOrder
    intent: Reorder an AI's user inputs
    question: Can I change the order in which an AI asks its user inputs?
  phrasing_ops: 5
  slug: appdirect-ai-user-inputs-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Answer API from AppDirect — 2 operation(s) for answer.
  name: AppDirect Answer API
  phrasing_intents:
  - id: resource_Answer_readProductQuestionAnswers_GET
    intent: List answers to a product question
    question: What answers have been given to a question on my marketplace listing?
  - id: resource_Answer_createProductQuestionAnswer_POST
    intent: Answer a question on a product listing
    question: How do I answer a customer's question on my marketplace listing?
  - id: resource_Answer_readProductQuestionAnswer_GET
    intent: Get one answer to a product question
    question: What does a specific answer to a product question say?
  - id: resource_Answer_updateProductQuestionAnswer_PUT
    intent: Edit an answer on a product listing
    question: Can I correct a mistake in an answer I already posted on my listing?
  - id: resource_Answer_deleteProductQuestionAnswer_DELETE
    intent: Delete an answer from a product listing
    question: How do I remove an answer from my marketplace listing?
  phrasing_ops: 5
  slug: appdirect-answer-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: Create and manage API keys
  name: AppDirect API Keys API
  phrasing_intents:
  - id: createApiKey
    intent: Create an API key
    question: How do I generate a new API key for my account?
  phrasing_ops: 1
  slug: appdirect-api-keys-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The AppResellerAccount API from AppDirect — 4 operation(s) for appreselleraccount.
  name: AppDirect AppResellerAccount API
  phrasing_intents:
  - id: resource_AppResellerAccountV1CompanyApi_post_POST
    intent: Create a reseller company
    question: How do I add a new company to my reseller account?
  - id: resource_AppResellerAccountV1CompanyApi_get_GET
    intent: List reseller companies
    question: Which companies are linked to my reseller account?
  - id: resource_AppResellerAccountV1CompanyApi_detail_GET
    intent: Get a reseller company's details
    question: What are the details of one reseller company?
  - id: resource_AppResellerAccountV1UserApi_post_POST
    intent: Create a user in a reseller company
    question: How do I add a new user to a company under my reseller account?
  - id: resource_AppResellerAccountV1UserApi_get_GET
    intent: List users in reseller companies
    question: Who are the users in the companies linked to my reseller?
  - id: resource_AppResellerAccountV1UserDetailApi_get_GET
    intent: Get a user's details
    question: What are the details of a specific user in a company?
  phrasing_ops: 6
  slug: appdirect-appreselleraccount-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The AppResellerAssignment API from AppDirect — 2 operation(s) for appresellerassignment.
  name: AppDirect AppResellerAssignment API
  phrasing_intents:
  - id: resource_AppResellerV1SubscriptionAssignmentApi_POST
    intent: Assign a seat on a subscription to a user
    question: How do I give a user a seat on a product subscription?
  - id: resource_AppResellerV1SubscriptionAssignmentApi_GET
    intent: List seat assignments for a subscription
    question: Which users have seats assigned to a particular subscription?
  - id: resource_AppResellerBillingV1AssignmentApi_DELETE
    intent: Unassign a seat from a user
    question: How do I take a seat away from a user?
  phrasing_ops: 3
  slug: appdirect-appresellerassignment-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The AppResellerCatalog API from AppDirect — 2 operation(s) for appresellercatalog.
  name: AppDirect AppResellerCatalog API
  phrasing_intents:
  - id: sellableProducts_AppResellerCatalogV1Api_get_GET
    intent: List products a reseller can sell
    question: Which products can I resell to my customers?
  - id: sellableProductEditions_AppResellerCatalogV1Api_get_GET
    intent: Get a product's editions and markups
    question: What editions and markups are available for a product?
  phrasing_ops: 2
  slug: appdirect-appresellercatalog-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The AppResellerCompanyAssociation API from AppDirect — 2 operation(s) for appresellercompanyassociation.
  name: AppDirect AppResellerCompanyAssociation API
  phrasing_intents:
  - id: resource_AppResellerAccountV1CustomerCompanyAssociationApi_post_POST
    intent: Link a customer company to a reseller
    question: How do I associate a customer company with a reseller?
  - id: resource_AppResellerAccountV1CustomerCompanyAssociationApi_get_GET
    intent: List customer company associations
    question: Which customer companies are linked to a reseller?
  - id: resource_AppResellerAccountV1CustomerCompanyAssociationApi_delete_DELETE
    intent: Remove a company association
    question: How do I unlink a customer company from a reseller?
  phrasing_ops: 3
  slug: appdirect-appresellercompanyassociation-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The AppResellerLeads API from AppDirect — 8 operation(s) for appresellerleads.
  name: AppDirect AppResellerLeads API
  phrasing_intents:
  - id: resource_AppResellerLeadsApi_getAll_GET
    intent: List leads
    question: Which leads have I created in the marketplace?
  - id: resource_AppResellerLeadsApi_create_POST
    intent: Create a lead
    question: How do I create a lead for a partner company?
  - id: resource_AppResellerLeadsApi_get_GET
    intent: Get a lead's details
    question: What contact details are on a specific lead?
  - id: resource_AppResellerLeadsApi_delete_DELETE
    intent: Discard a lead
    question: How do I disqualify a lead I no longer want?
  - id: resource_AppResellerLeadsApi_update_PATCH
    intent: Update a lead's contact info or notes
    question: Can I change the contact email on a lead?
  - id: resource_AppResellerLeadsApi_assign_POST
    intent: Assign a lead to a Reseller
    question: How do I hand a lead over to another Reseller company?
  - id: resource_AppResellerLeadsApi_associate_POST
    intent: Associate a lead with a user
    question: How do I link an existing marketplace user to a lead?
  - id: resource_AppResellerLeadsApi_activities_GET
    intent: List a lead's activities
    question: What actions have been taken on a lead?
  phrasing_ops: 11
  slug: appdirect-appresellerleads-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The AppResellerOpportunities API from AppDirect — 17 operation(s) for appreselleropportunities.
  name: AppDirect AppResellerOpportunities API
  phrasing_intents:
  - id: createOpportunity
    intent: Create an assisted sales opportunity
    question: How do I create a new opportunity for a customer?
  - id: readOpportunities
    intent: List assisted sales opportunities
    question: Which opportunities are visible to me as a reseller manager?
  - id: deleteOpportunities
    intent: Delete assisted sales opportunities
    question: How do I remove several opportunities at once?
  - id: readOpportunity
    intent: Get an assisted sales opportunity
    question: What are the details of one opportunity?
  - id: updateOpportunity
    intent: Update an assisted sales opportunity
    question: How do I change the name or effective date of an opportunity?
  - id: addItems
    intent: Add items to an opportunity
    question: How do I add products to an opportunity?
  - id: readItems
    intent: List items in an opportunity
    question: What items are in an opportunity?
  - id: deleteOpportunityItem
    intent: Remove an item from an opportunity
    question: How do I remove a product from an opportunity?
  phrasing_ops: 23
  slug: appdirect-appreselleropportunities-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The AppResellerOrder API from AppDirect — 1 operation(s) for appresellerorder.
  name: AppDirect AppResellerOrder API
  phrasing_intents:
  - id: resource_AppResellerBillingV1OrderUIApi_GET
    intent: List a reseller's user orders
    question: Which user orders has a reseller placed?
  phrasing_ops: 1
  slug: appdirect-appresellerorder-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The AppResellerPaymentMethod API from AppDirect — 2 operation(s) for appresellerpaymentmethod.
  name: AppDirect AppResellerPaymentMethod API
  phrasing_intents:
  - id: resource_AppResellerV1PaymentMethodApi_POST
    intent: Add a payment method for a reseller
    question: How do I add a credit card to a reseller's account?
  - id: resource_AppResellerV1PaymentMethodsApi_GET
    intent: List a reseller's payment methods
    question: Which credit cards or bank accounts does a reseller have on file?
  - id: resource_AppResellerV1PaymentMethodApi_GET
    intent: Remove a reseller's payment method
    question: How do I remove a credit card from a reseller's account?
  phrasing_ops: 3
  slug: appdirect-appresellerpaymentmethod-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The AppResellerQuoteVersion API from AppDirect — 3 operation(s) for appresellerquoteversion.
  name: AppDirect AppResellerQuoteVersion API
  phrasing_intents:
  - id: createQuote
    intent: Create a quote version
    question: How do I create a new quote version from a quote source?
  - id: readQuotes
    intent: List quote versions
    question: Which quote versions exist for a given source?
  - id: executeAction
    intent: Take an action on a quote version
    question: Can I approve or reject a quote version by calling an action on it?
  - id: getQuoteById
    intent: Get a quote version
    question: How do I look up one quote version by its ID?
  phrasing_ops: 4
  slug: appdirect-appresellerquoteversion-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The AppResellerReconciliation API from AppDirect — 3 operation(s) for appresellerreconciliation.
  name: AppDirect AppResellerReconciliation API
  phrasing_intents:
  - id: readTransfers
    intent: List reseller reconciliation transfers
    question: Which transfers has my reseller account reconciled?
  - id: readTransfer
    intent: Get a reseller reconciliation transfer summary
    question: What is the status and net amounts of one reseller reconciliation transfer?
  - id: readTransferDetails
    intent: List ledger lines of a reseller transfer
    question: Which ledger lines make up a reseller reconciliation transfer?
  phrasing_ops: 3
  slug: appdirect-appresellerreconciliation-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The AppResellerSubscription API from AppDirect — 2 operation(s) for appresellersubscription.
  name: AppDirect AppResellerSubscription API
  phrasing_intents:
  - id: resource_AppResellerBillingV1SubscriptionApi_POST
    intent: Create a subscription for a reseller user
    question: How do I create a new subscription for a user under my reseller account?
  - id: resource_AppResellerBillingV1SubscriptionApi_GET
    intent: List a reseller's user subscriptions
    question: Which subscriptions does a reseller manage for its users?
  - id: resource_AppResellerBillingV1SubscriptionApi_GET_ONE
    intent: Get a subscription
    question: What are the details of a specific subscription?
  - id: resource_AppResellerBillingV1SubscriptionApi_PUT
    intent: Upgrade or downgrade a subscription
    question: How do I upgrade a user's subscription to a different plan?
  - id: resource_AppResellerBillingV1SubscriptionApi_DELETE
    intent: Cancel a subscription
    question: How do I cancel a subscription on behalf of a reseller user?
  phrasing_ops: 5
  slug: appdirect-appresellersubscription-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Bundle API from AppDirect — 3 operation(s) for bundle.
  name: AppDirect Bundle API
  phrasing_intents:
  - id: resource_Bundle_readBundles_GET
    intent: List marketplace bundles
    question: What bundles are available on the marketplace?
  - id: resource_Bundle_readBundle_GET
    intent: Get a bundle's details
    question: What does a particular bundle include?
  - id: resource_Bundle_readBundleStatus_GET
    intent: Check a bundle's status
    question: Is a bundle active or inactive?
  phrasing_ops: 3
  slug: appdirect-bundle-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Categories API from AppDirect — 1 operation(s) for categories.
  name: AppDirect Categories API
  phrasing_intents:
  - id: listTenantCategories
    intent: List categories for AI assignment
    question: Which categories can I assign AI products to?
  phrasing_ops: 1
  slug: appdirect-categories-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: OpenAI-compatible chat completion API
  name: AppDirect Chat Completions API
  phrasing_intents:
  - id: createChatCompletionV2
    intent: Get a chat completion (v1)
    question: How do I send a chat message and get an AI reply with the v1 chat completions endpoint?
  - id: createChatCompletion
    intent: Get a chat completion (deprecated)
    question: Is the older /chats/completions endpoint still supported?
  phrasing_ops: 2
  slug: appdirect-chat-completions-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: Manage chat sessions and send messages to AI assistants
  name: AppDirect Chat Sessions API
  phrasing_intents:
  - id: getAIChats
    intent: List a specific AI's chat sessions
    question: What chat sessions has a particular AI had?
  - id: createAIChat
    intent: Start a new chat with an AI
    question: How do I open a fresh conversation with an AI assistant?
  - id: getChat
    intent: Get one chat session
    question: What is in a specific chat session?
  - id: postChatSession
    intent: Message an AI chat session
    question: How do I send a message to an AI in an existing chat?
  - id: deleteChat
    intent: Delete a chat session
    question: Can I delete a chat session I no longer need?
  - id: duplicateChat
    intent: Duplicate a chat session
    question: Can I copy an existing chat session to start a new one?
  - id: resetChat
    intent: Reset a chat session
    question: Can I clear a chat session's content and start over?
  - id: submitToolOutput
    intent: Respond to a chat request for user input
    question: The AI asked me to fill in a form; how do I send my answers back?
  phrasing_ops: 9
  slug: appdirect-chat-sessions-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: Retrieves product details such as branding, pricing, and so on.
  name: AppDirect Checkout Item Details API
  phrasing_intents:
  - id: getCheckoutItemDetails
    intent: Get pricing details for products in a checkout
    question: How much will a buyer pay for a product in a checkout?
  phrasing_ops: 1
  slug: appdirect-checkoutitemdetails-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Comment API from AppDirect — 2 operation(s) for comment.
  name: AppDirect Comment API
  phrasing_intents:
  - id: resource_Comment_createProductReviewComment_POST
    intent: Comment on a product review
    question: How do I reply to a product review on the marketplace?
  - id: resource_Comment_readProductReviewComments_GET
    intent: List comments on a product review
    question: What comments have been posted on a product review?
  - id: resource_Comment_readProductReviewComment_GET
    intent: Get one product review comment
    question: Who wrote a specific comment on a product review?
  - id: resource_Comment_updateProductReviewComment_PUT
    intent: Edit a product review comment
    question: How do I correct a typo in a review comment?
  - id: resource_Comment_deleteProductReviewComment_DELETE
    intent: Delete a product review comment
    question: How do I remove a comment from a product review?
  phrasing_ops: 5
  slug: appdirect-comment-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Companies API from AppDirect — 4 operation(s) for companies.
  name: AppDirect Companies API
  phrasing_intents:
  - id: resource_Company_readCompanyActivities_GET
    intent: List a company's activities
    question: What has a particular user done in my marketplace?
  - id: resource_Company_readAllCompanies_GET
    intent: List marketplace companies
    question: Which companies are in my marketplace?
  - id: resource_Company_createCompany_POST
    intent: Create a marketplace company
    question: How do I create a new company in the marketplace?
  - id: resource_Company_readCompany_GET
    intent: Get a company
    question: What are the details of one company?
  - id: resource_Company_updateCompany_PUT
    intent: Replace a company's details
    question: How do I overwrite a company's industry or website?
  - id: resource_Company_patchCompany_PATCH
    intent: Partially update a company
    question: Can I change just a company's phone number without resending everything?
  - id: resource_Company_updateCompanyPicture_PUT
    intent: Upload a company's logo
    question: How do I upload a company's logo?
  phrasing_ops: 7
  slug: appdirect-companies-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The CompanyMemberships API from AppDirect — 11 operation(s) for companymemberships.
  name: AppDirect CompanyMemberships API
  phrasing_intents:
  - id: resource_Company_readCompanyMembership_GET
    intent: Get one user's membership in a company
    question: What roles does a specific user hold in a company?
  - id: resource_Company_updateCompanyMembership_PUT
    intent: Update a user's roles in a company
    question: How do I change the roles a user holds in a company?
  - id: resource_Company_deleteCompanyMembership_DELETE
    intent: Remove a user from a company
    question: How do I remove a user from a company?
  - id: resource_Company_partialUpdateCompanyMembership_PATCH
    intent: Enable or disable a company membership
    question: Can I disable a user's membership without deleting it?
  - id: resource_Company_createActiveUser_POST
    intent: Add a new user to a company with login
    question: How do I add a new user to a company and give them login access?
  - id: resource_Company_readCompanyMemberships_GET
    intent: List a company's user memberships
    question: Who are the members of a marketplace company?
  - id: resource_Company_createCompanyMembership_POST
    intent: Add a user to a company
    question: How do I add an existing user to a company?
  - id: resource_Company_createCompanyMembership_PATCH
    intent: Bulk update roles for company memberships
    question: Can I change the roles of several company members at once?
  phrasing_ops: 15
  slug: appdirect-companymemberships-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The CurrencyExchangeRate API from AppDirect — 2 operation(s) for currencyexchangerate.
  name: AppDirect CurrencyExchangeRate API
  phrasing_intents:
  - id: resource_Other_currencyExchangeRates_GET
    intent: List currency exchange rates
    question: What exchange rates are set on my marketplace?
  - id: resource_Other_currencyExchangeRates_POST
    intent: Add a custom exchange rate
    question: How do I invoice customers in my marketplace currency when metered usage is in another currency?
  - id: resource_Other_readCurrencyExchangeRate_GET
    intent: Get one exchange rate
    question: What rate is set for a specific currency pair?
  - id: resource_Other_currencyExchangeRate_PATCH
    intent: Deactivate an exchange rate
    question: How do I stop a currency exchange rate from being used?
  phrasing_ops: 4
  slug: appdirect-currencyexchangerate-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: API endpoint to manage notification templates (email and sms) that are used to communicate with users on the marketplace when a event occurs on the marketplace that requires a notification to users.
  name: AppDirect CustomerNotification API
  phrasing_intents:
  - id: resource_NotificationTemplateApi_getNotificationSmsTemplate_GET
    intent: Get an SMS notification template
    question: What does an SMS template for a given type contain?
  - id: resource_NotificationTemplateApi_getTemplateDefinitions_GET
    intent: List notification templates
    question: Which notification templates are available for my channel?
  - id: resource_NotificationTemplateApi_createOrUpdateCommonEmailTemplate_POST
    intent: Create or update a common email template element
    question: How do I add a common email element like an unsubscribe link?
  - id: resource_NotificationTemplateApi_getNotificationTemplateParameters_GET
    intent: List parameters for a notification type
    question: What parameters does a notification template type expect?
  - id: resource_NotificationTemplateApi_getNotificationEmailTemplate_GET
    intent: Get an email notification template
    question: What does an email template for a given type contain?
  - id: resource_NotificationTemplateApi_createOrUpdateSmsTemplate_POST
    intent: Create or update an SMS template
    question: How do I create an SMS template for a locale?
  - id: resource_NotificationTemplateApi_createOrUpdateEmailTemplate_POST
    intent: Create or update an email template
    question: How do I create an email template with a subject and content?
  - id: resource_NotificationTemplateApi_getCommonEmailTemplate_GET
    intent: Get a common email element
    question: What does a common email element contain?
  phrasing_ops: 9
  slug: appdirect-customernotification-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: Manage knowledge bases and data sources for AI assistants
  name: AppDirect Data Sources API
  phrasing_intents:
  - id: listAIDataSources
    intent: List an AI's data sources
    question: Which data sources are attached to my AI assistant?
  - id: addDataSourceToAI
    intent: Attach an existing data source to an AI
    question: How do I add an existing knowledge source to an AI?
  - id: deleteAllAIDataSources
    intent: Remove all data sources from an AI
    question: Can I wipe every data source from an AI at once?
  - id: createApiDataSource
    intent: Add an API data source to an AI
    question: How do I add a JSON payload as a data source for my AI?
  - id: postApiV1AiByAiIdDataSourcesFile
    intent: Add a file upload data source to an AI
    question: How do I upload a file so my AI can read it?
  - id: createFileBlobDataSource
    intent: Initialize a file-blob upload for an AI
    question: How do I upload a large file to an AI through Vercel Blob?
  - id: createWebUrlDataSource
    intent: Add a web URL data source to an AI
    question: How do I make my AI index a website?
  - id: createGoogleDriveDataSources
    intent: Add Google Drive files as data sources
    question: How do I index files from a Google Drive folder for my AI?
  phrasing_ops: 21
  slug: appdirect-data-sources-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The DataUploader API from AppDirect — 3 operation(s) for datauploader.
  name: AppDirect DataUploader API
  phrasing_intents:
  - id: resource_DataUploader_updateCatalog_POST
    intent: Update an existing product catalog
    question: How do I change existing product catalog entries with a CSV file?
  - id: resource_DataUploader_createCatalog_POST
    intent: Create a new product catalog
    question: How do I create a fresh product catalog from a CSV?
  - id: resource_DataUploader_publishCatalog_POST
    intent: Publish a product catalog
    question: How do I make a product catalog live in the marketplace?
  phrasing_ops: 3
  slug: appdirect-datauploader-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: 'API endpoint to manage default notification templates (email and sms) When a partner have not customized a notification template, the default template will be used to send notification to users if it '
  name: AppDirect DefaultNotificationTemplateApi API
  phrasing_intents:
  - id: resource_DefaultNotificationTemplateApi_getDefaultTemplateDefinitions_GET
    intent: List default notification templates
    question: Which default notification templates are available for my channel?
  - id: resource_DefaultNotificationTemplateApi_createOrUpdateDefaultCommonEmailTemplate_POST
    intent: Create or update a common email template
    question: How do I set the default email template for a common notification type?
  - id: resource_DefaultNotificationTemplateApi_getDefaultCommonEmailTemplate_GET
    intent: Read a common email template
    question: What does the common email template for a notification type contain?
  - id: resource_DefaultNotificationTemplateApi_createOrUpdateDefaultEmailTemplate_POST
    intent: Create or update a default email template
    question: How do I create a default email template for a product type?
  - id: resource_DefaultNotificationTemplateApi_getDefaultNotificationEmailTemplate_GET
    intent: Read the default email template for a type
    question: What text does the default email template for a given type use?
  phrasing_ops: 5
  slug: appdirect-defaultnotificationtemplateapi-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Discount API from AppDirect — 2 operation(s) for discount.
  name: AppDirect Discount API
  phrasing_intents:
  - id: resource_Other_readDiscounts_GET
    intent: List marketplace discounts
    question: What discounts are available to apply to my customers?
  - id: resource_Other_createDiscount_POST
    intent: Create a discount
    question: How do I create a percentage discount for a new product edition?
  - id: resource_Other_updateDiscount_PUT
    intent: Update a discount
    question: How do I change the expiration date of an existing discount?
  - id: resource_Other_readDiscount_GET
    intent: Get a discount
    question: What are the details of a specific discount?
  - id: resource_Other_deleteDiscount_DELETE
    intent: Delete a discount
    question: How do I remove a discount from my channel?
  phrasing_ops: 5
  slug: appdirect-discount-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Domains API from AppDirect — 3 operation(s) for domains.
  name: AppDirect Domains API
  phrasing_intents:
  - id: resource_Company_readDomains_GET
    intent: List a company's domains
    question: Which domains are registered to a marketplace company?
  - id: resource_Company_readDomain_GET
    intent: Get a company domain
    question: How do I look up one domain a company owns?
  - id: resource_Company_getVerifiedDomains_GET
    intent: List a company's verified domains
    question: Which domains has a company verified?
  phrasing_ops: 3
  slug: appdirect-domains-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Edition API from AppDirect — 1 operation(s) for edition.
  name: AppDirect Edition API
  phrasing_intents:
  - id: resource_Edition_readEdition_GET
    intent: Get a product edition
    question: What details come back for a product edition?
  phrasing_ops: 1
  slug: appdirect-edition-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Event API from AppDirect — 2 operation(s) for event.
  name: AppDirect Event API
  phrasing_intents:
  - id: resource_Other_readEvents_GET
    intent: List events on the marketplace
    question: What events have happened on my marketplace recently?
  - id: resource_Other_readEventById_GET
    intent: Get one marketplace event
    question: What exactly happened in a particular marketplace event?
  phrasing_ops: 2
  slug: appdirect-event-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: Upload and manage files for chat sessions
  name: AppDirect Files API
  phrasing_intents:
  - id: uploadChatFile
    intent: Upload a file to a chat session
    question: How do I attach a file so it can be referenced in chat messages?
  - id: listChatFiles
    intent: List files in a chat session
    question: Which files have been uploaded to a chat session?
  - id: createOrUploadFile
    intent: Create a file record or upload a file
    question: Can I create a file record and upload the file in one call?
  phrasing_ops: 3
  slug: appdirect-files-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Group API from AppDirect — 4 operation(s) for group.
  name: AppDirect Group API
  phrasing_intents:
  - id: resource_Group_readAll_GET
    intent: List a company's user groups
    question: Which user groups exist in my marketplace company?
  - id: resource_Group_create_POST
    intent: Create a user group
    question: How do I create a new user group in a company?
  - id: resource_Group_update_PUT
    intent: Update a user group
    question: Can I rename or redescribe an existing user group?
  - id: resource_Group_read_GET
    intent: Get a user group
    question: What are the details of one user group in a company?
  - id: resource_Group_delete_DELETE
    intent: Delete a user group
    question: How do I remove a user group from a company?
  - id: resource_Group_readGroupMemberships_GET
    intent: List members of a user group
    question: Who belongs to a particular user group?
  - id: resource_Group_batchCreateOrUpdateGroupMemberships_POST
    intent: Add or remove many users from a group at once
    question: Can I add or remove several users from a group in one request?
  - id: resource_Group_saveGroupMembership_PUT
    intent: Add a user to a group
    question: How do I add a user to a user group?
  phrasing_ops: 10
  slug: appdirect-group-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: Manage user groups for AI access control
  name: AppDirect Groups API
  phrasing_intents:
  - id: createGroup
    intent: Create a group of users
    question: How do I create a group of users with specific emails?
  - id: updateGroup
    intent: Update a group's details and members
    question: How do I rename a group or change its availability?
  - id: deleteGroup
    intent: Delete a group
    question: How do I delete a group?
  - id: leaveGroup
    intent: Leave a group
    question: How do I leave a group I'm a member of?
  - id: getUserGroups
    intent: List groups I belong to
    question: Which groups am I a member of?
  phrasing_ops: 5
  slug: appdirect-groups-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The InboundEvents API from AppDirect — 1 operation(s) for inboundevents.
  name: AppDirect InboundEvents API
  phrasing_intents:
  - id: events
    intent: Publish content events
    question: How do I send a content event with changes to a resource?
  phrasing_ops: 1
  slug: appdirect-inboundevents-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Integration API from AppDirect — 4 operation(s) for integration.
  name: AppDirect Integration API
  phrasing_intents:
  - id: resource_Other_billUsage_POST
    intent: Submit metered usage for billing
    question: How do I send metered usage data for a customer so it gets billed?
  - id: resource_Other_domainVerificationStatus_POST
    intent: Mark a domain verification status
    question: How do I mark a customer's domain as verified?
  - id: resource_Other_billUsageV2_POST
    intent: Submit metered usage for volume pricing
    question: How do I submit metered usage for volume pricing?
  - id: resource_Other_billUsageV2_GET
    intent: Check metered usage processing status
    question: Has my metered usage been processed yet?
  phrasing_ops: 4
  slug: appdirect-integration-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Integrations API from AppDirect — 14 operation(s) for integrations.
  name: AppDirect Integrations API
  phrasing_intents:
  - id: listGoogleDriveAccounts
    intent: List my Google Drive accounts
    question: Which Google Drive accounts are connected to my account?
  - id: listOneDriveAccounts
    intent: List my OneDrive accounts
    question: Which OneDrive accounts are linked to my user?
  - id: deleteOneDriveAccount
    intent: Disconnect a OneDrive account
    question: How do I unlink a OneDrive account?
  - id: searchOneDrive
    intent: Search files in a OneDrive account
    question: How do I search files in a connected OneDrive account?
  - id: listOneDriveChildren
    intent: List files in a OneDrive folder
    question: How do I list the files inside a OneDrive folder?
  - id: listSharePointChildren
    intent: List files in a SharePoint site
    question: How do I list files in a SharePoint site?
  - id: listConfluenceAccounts
    intent: List my Confluence accounts
    question: Which Confluence accounts are connected to my user?
  - id: searchConfluence
    intent: Search content in a Confluence account
    question: How do I search pages in a connected Confluence account?
  phrasing_ops: 14
  slug: appdirect-integrations-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Invitation API from AppDirect — 4 operation(s) for invitation.
  name: AppDirect Invitation API
  phrasing_intents:
  - id: resource_Company_revokeInvitation_DELETE
    intent: Revoke a user's invitation to a company
    question: How do I withdraw an invitation sent to a user in my company?
  - id: resource_Company_getInvitedUsers_GET
    intent: List a company's user invitations
    question: Who has been invited to join my company?
  - id: resource_Company_inviteUsers_POST
    intent: Invite users to a company
    question: How do I invite several people to a company in my marketplace?
  - id: resource_Company_inviteCSVUsers_POST
    intent: Invite users to a company from a CSV
    question: Can I invite many users to a company by uploading a CSV file?
  - id: resource_Invitation_updateInvitationWithRegistration_POST
    intent: Accept a user invitation to a company
    question: How does a user accept an invitation to a company?
  phrasing_ops: 5
  slug: appdirect-invitation-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Invoice API from AppDirect — 5 operation(s) for invoice.
  name: AppDirect Invoice API
  phrasing_intents:
  - id: resource_Other_readUserInvoices_GET
    intent: List a user's invoices
    question: What invoices does a specific user owe?
  - id: resource_Other_readCompanyInvoices_GET
    intent: List a company's invoices
    question: Which invoices have been issued to my company?
  - id: resource_Other_readInvoicePayments_GET
    intent: List payments on an invoice
    question: Has a particular invoice been paid, and by which method?
  - id: resource_Other_payInvoice_POST
    intent: Pay an invoice
    question: How do I pay an unpaid invoice?
  - id: resource_Other_readInvoices_GET
    intent: List all invoices
    question: Which invoices have been issued across the platform?
  - id: resource_Other_readInvoice_GET
    intent: Retrieve an invoice
    question: What are the details of one invoice?
  - id: resource_Other_patchInvoice_PATCH
    intent: Void an invoice
    question: How do I void an invoice?
  phrasing_ops: 7
  slug: appdirect-invoice-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Marketplace Product Settings API from AppDirect — 4 operation(s) for marketplace product settings.
  name: AppDirect Marketplace Product Settings API
  phrasing_intents:
  - id: resource_Product_Active_Setting_readSettings_GET
    intent: Get the settings UI for a product
    question: Which sections and tabs should end users see in a product's settings UI?
  - id: resource_Product_Setting_readSettings_GET
    intent: Get a product's settings by ID
    question: What product information, billing and general settings does a product have?
  - id: resource_Product_Setting_updateSettings_PUT
    intent: Update a product's settings
    question: How do I change a product's billing or general settings?
  - id: resource_Product_Setting_readSettingsByRefId_GET
    intent: Get a product's marketplace settings by reference ID
    question: How do I fetch the marketplace product settings using the product reference ID?
  - id: resource_Product_Setting_updateSettingsByRefId_PUT
    intent: Update a product's settings by reference ID
    question: How do I update a product's settings when I only have its reference ID?
  phrasing_ops: 5
  slug: appdirect-marketplace-product-settings-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The MyApps API from AppDirect — 3 operation(s) for myapps.
  name: AppDirect MyApps API
  phrasing_intents:
  - id: resource_MyApps_readApps
    intent: List a user's assigned apps
    question: Which apps are assigned to a marketplace user?
  - id: resource_MyApps_updateAppsOrder
    intent: Reorder a user's MyApps
    question: How do I change the order apps appear on a user's MyApps page?
  - id: resource_MyApps_readAppByUserEntitlement
    intent: Get an assigned app by entitlement
    question: How do I look up a marketplace user's app when its assignment is complete?
  - id: resource_MyApps_readAppByPendingId
    intent: Get a pending app assignment
    question: How do I check on an app assignment that hasn't been completed yet?
  phrasing_ops: 4
  slug: appdirect-myapps-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Navigation API from AppDirect — 1 operation(s) for navigation.
  name: AppDirect Navigation API
  phrasing_intents:
  - id: resource_Navigation_readNavigator_GET
    intent: List product tags
    question: What product groups, categories and customer tags are used on my marketplace?
  phrasing_ops: 1
  slug: appdirect-navigation-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Payment API from AppDirect — 5 operation(s) for payment.
  name: AppDirect Payment API
  phrasing_intents:
  - id: resource_Other_readCompanyPayments_GET
    intent: List a company's payments
    question: What payments has a company made?
  - id: resource_Other_readUserPayments_GET
    intent: List one user's payments
    question: What has a single user paid for?
  - id: resource_Other_readPayments_GET
    intent: List all payments
    question: Which payments have been made across the marketplace?
  - id: resource_Other_readPayment_GET
    intent: Retrieve a payment
    question: How do I look up a payment by its payment number?
  - id: resource_Other_readPaymentInvoices_GET
    intent: List invoices attached to a payment
    question: Which invoices were issued for a given payment?
  phrasing_ops: 5
  slug: appdirect-payment-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  conformant_ops: 1
  description: The Payment Methods API from AppDirect — 5 operation(s) for payment methods.
  name: AppDirect Payment Methods API
  phrasing_intents:
  - id: createPaymentMethodToken
    intent: Tokenize a card or bank account
    question: How do I get a token for a card before saving it to a user?
  - id: getPaymentMethods
    intent: List a user's saved payment methods
    question: Which cards and bank accounts are saved for a user?
  - id: createPaymentMethod
    intent: Save a payment method to a user
    question: How do I save a card to a user's account?
  - id: deletePaymentMethod
    intent: Delete a saved payment method
    question: How do I remove a card from a user's account?
  - id: getDefaultPaymentMethods
    intent: Get a user's default payment method
    question: Which payment method is the default for a user?
  - id: setDefaultPaymentMethod
    intent: Set a user's default payment method
    question: How do I make a card the default payment method?
  - id: getPaymentMethodTypes
    intent: List supported payment method types
    question: Which card types and bank account types can I create?
  phrasing_ops: 7
  slug: appdirect-payment-methods-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The PaymentPlan API from AppDirect — 3 operation(s) for paymentplan.
  name: AppDirect PaymentPlan API
  phrasing_intents:
  - id: resource_Payment_Plan_readPaymentPlans_GET
    intent: List payment plans for an edition
    question: Which payment plans are available for a product edition?
  - id: resource_Payment_Plan_readPaymentPlanId_GET
    intent: Get one payment plan for an edition
    question: How do I look up a single payment plan for a product edition?
  - id: resource_Payment_Plan_readPaymentPlan_GET
    intent: Get a payment plan by id
    question: Can I fetch a payment plan without knowing which edition it belongs to?
  phrasing_ops: 3
  slug: appdirect-paymentplan-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Payments v2 API from AppDirect — 4 operation(s) for payments v2.
  name: AppDirect Payments v2 API
  phrasing_intents:
  - id: getTransferPlatformConfigurations
    intent: List transfer platform configurations
    question: Which transfer platforms are configured for my marketplace?
  - id: createTransferPlatformConfiguration
    intent: Create a transfer platform configuration
    question: How do I add a new payout platform to my marketplace?
  - id: getTransferPlatformConfiguration
    intent: Get a transfer platform configuration
    question: What type and parameters does one transfer platform configuration have?
  - id: updateTransferPlatformConfiguration
    intent: Update a transfer platform configuration
    question: How do I change the parameters of an existing payout platform?
  - id: deleteTransferPlatformConfiguration
    intent: Delete a transfer platform configuration
    question: How do I remove a payout platform configuration I no longer use?
  - id: createTransferMethod
    intent: Add a transfer method
    question: How do I add a new payout method for a user?
  - id: getTransferMethods
    intent: List my transfer methods
    question: What payout methods are set up for my user?
  - id: getTransferMethod
    intent: Get a transfer method
    question: What are the details of one transfer method?
  phrasing_ops: 9
  slug: appdirect-payments-v2-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  conformant_ops: 0
  description: The Product API from AppDirect — 8 operation(s) for product.
  name: AppDirect Product API
  phrasing_intents:
  - id: resource_Product_readProducts_GET
    intent: List products in the production catalog
    question: Which products are in the production catalog, including hidden ones?
  - id: resource_Product_readProduct_GET
    intent: Get a product's details
    question: What are the details of a specific product on my marketplace?
  - id: resource_Product_readVendorProducts_GET
    intent: List a vendor's products
    question: Which products does a particular vendor offer?
  - id: resource_Product_readStatus_GET
    intent: Check a product's marketplace status
    question: Is a product live on my marketplace?
  - id: resource_Product_readProductRecommendations_GET
    intent: Get products other customers bought with this one
    question: Which products do other customers often buy alongside this product?
  - id: resource_Product_readAppListing_GET
    intent: List products by category, type or date
    question: Which products are in a particular category?
  - id: resource_Product_readAddonListing_GET
    intent: List add-on products
    question: Which add-on products are visible on the marketplace?
  - id: resource_Product_readStagingCatalog_GET
    intent: List products in the staging catalog
    question: Which products are in the staging catalog?
  phrasing_ops: 8
  slug: appdirect-product-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Product Management API API from AppDirect — 4 operation(s) for product management api.
  name: AppDirect Product Management API
  phrasing_intents:
  - id: deleteImage
    intent: Delete an image from a product
    question: How do I remove a logo image from a product?
  - id: uploadAndLinkImage
    intent: Upload and link an image to a product
    question: How do I upload a product screenshot and link it to a product?
  - id: uploadAndLinkPdfFile
    intent: Upload and link a PDF to a product
    question: How do I upload a user manual as a PDF to a product?
  - id: deleteFile
    intent: Delete a PDF file from a product
    question: How do I remove a PDF document from a product?
  phrasing_ops: 4
  slug: appdirect-product-management-api-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The ProductContext API from AppDirect — 2 operation(s) for productcontext.
  name: AppDirect ProductContext API
  phrasing_intents:
  - id: resource_Other_readUserProductContext_GET
    intent: Get the current user's product context
    question: What product context does the current user have in an application?
  - id: resource_Other_readUserCompanyProductContext_GET
    intent: Get a user's product context within a company
    question: What product context does a specific user have in a company?
  phrasing_ops: 2
  slug: appdirect-productcontext-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Question API from AppDirect — 2 operation(s) for question.
  name: AppDirect Question API
  phrasing_intents:
  - id: resource_Question_readProductQuestion_GET
    intent: Get one product question
    question: What does a single question on my product listing say?
  - id: resource_Question_updateProductQuestion_PUT
    intent: Update a product question
    question: Can I change the title of a question customers see on my product listing?
  - id: resource_Question_deleteProductQuestion_DELETE
    intent: Delete a product question
    question: Can I remove a customer question from my product listing?
  - id: resource_Question_readProductQuestions_GET
    intent: List a product's questions
    question: Which questions have customers asked about my product listing?
  phrasing_ops: 4
  slug: appdirect-question-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Reconciliation API from AppDirect — 1 operation(s) for reconciliation.
  name: AppDirect Reconciliation API
  phrasing_intents:
  - id: getLedgerLineDetails
    intent: Get ledger lines for a reseller manager
    question: How do I see the ledger lines a reseller manager has against all resellers?
  phrasing_ops: 1
  slug: appdirect-reconciliation-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Reporting API from AppDirect — 2 operation(s) for reporting.
  name: AppDirect Reporting API
  phrasing_intents:
  - id: resource_Other_readReports_v1_GET
    intent: List generated reports
    question: Which reports has my marketplace generated automatically?
  - id: resource_Other_readReport_GET
    intent: Get a generated report
    question: What details does a specific generated report contain?
  - id: resource_Other_deleteReport_DELETE
    intent: Delete a generated report
    question: Can I delete a generated report?
  phrasing_ops: 3
  slug: appdirect-reporting-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Reporting V2 API from AppDirect — 2 operation(s) for reporting v2.
  name: AppDirect Reporting V2 API
  phrasing_intents:
  - id: resource_Report_readReports_v2_GET
    intent: List marketplace reports
    question: Which reports have been generated from my marketplace?
  - id: resource_Report_downloadReports_v2GET
    intent: Download a marketplace report
    question: How do I download a report file from my marketplace?
  phrasing_ops: 2
  slug: appdirect-reporting-v2-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: OpenAI Responses-compatible API (v2). Supports streaming (SSE) and non-streaming runs, threaded and stateless execution, and lifecycle control (cancel / pause / resume). The shape mirrors the [officia
  name: AppDirect Responses API v2 API
  phrasing_intents:
  - id: createResponse
    intent: Submit a prompt and get a model response
    question: How do I send a prompt to a model and get a streaming response back?
  - id: getResponse
    intent: Get a model response by ID
    question: How do I fetch the output of a model response I already submitted?
  - id: streamResponse
    intent: Reconnect to a running response stream
    question: How do I reconnect to a streaming response after a network drop?
  - id: cancelResponse
    intent: Cancel an active model response
    question: How do I stop a long-running model response that's still in progress?
  - id: pauseResponse
    intent: Pause a running model response
    question: How do I pause a model response so it completes its current turn but stops scheduling new ones?
  - id: resumeResponse
    intent: Resume a paused model response
    question: How do I resume a paused model response after human review?
  - id: resumeDeepResearch
    intent: Approve or deny a paused deep research run
    question: How do I approve or deny a deep research run that is waiting for human input?
  phrasing_ops: 7
  slug: appdirect-responses-api-v2-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Review API from AppDirect — 2 operation(s) for review.
  name: AppDirect Review API
  phrasing_intents:
  - id: resource_Review_createProductReview_POST
    intent: Post a review for a product
    question: How do I add a customer review to a product listing?
  - id: resource_Review_readProductReviews_GET
    intent: List reviews for a product
    question: What reviews have been posted for a SaaS product on my marketplace?
  - id: resource_Review_readProductReview_GET
    intent: Get one product review
    question: What rating and comment are in a specific review?
  - id: resource_Review_updateProductReview_PUT
    intent: Update a product review
    question: Can I change the rating on a review I already posted?
  - id: resource_Review_deleteProductReview_DELETE
    intent: Delete a product review
    question: How do I remove a review from a product listing?
  phrasing_ops: 5
  slug: appdirect-review-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Search API from AppDirect — 1 operation(s) for search.
  name: AppDirect Search API
  phrasing_intents:
  - id: users_index_search
    intent: Search content across connected accounts
    question: How do I search a user's connected accounts for a term?
  phrasing_ops: 1
  slug: appdirect-search-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Secrets API from AppDirect — 2 operation(s) for secrets.
  name: AppDirect Secrets API
  phrasing_intents:
  - id: listSecrets
    intent: List secrets
    question: Which secrets are stored for my organization?
  - id: createSecret
    intent: Create a secret
    question: How do I store a new secret for an AI?
  - id: updateSecret
    intent: Update a secret
    question: Can I change the data stored in an existing secret?
  - id: deleteSecret
    intent: Delete a secret
    question: How do I remove a secret?
  phrasing_ops: 4
  slug: appdirect-secrets-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The SegmentFolders API from AppDirect — 11 operation(s) for segmentfolders.
  name: AppDirect SegmentFolders API
  phrasing_intents:
  - id: createCompanyGroup
    intent: Create a segment folder
    question: How do I group segments into a folder?
  - id: getCompanyGroups
    intent: List segment folders
    question: Which segment folders exist in my marketplace?
  - id: updateCompanyGroup
    intent: Rename a segment folder
    question: Can I rename an existing segment folder?
  - id: deleteCompanyGroup
    intent: Delete a segment folder and its contents
    question: Does deleting a segment folder also remove its segments and product associations?
  - id: removeSegment
    intent: Remove a segment from a folder
    question: How do I take a segment out of a segment folder?
  - id: getCompanyGroupSegments
    intent: List segments in a segment folder
    question: What segments are in a particular segment folder?
  - id: createSegment
    intent: Create a manual segment
    question: How do I create a manual segment where I pick companies myself?
  - id: updateSegment
    intent: Rename or recode a manual segment
    question: Can I rename a manual segment?
  phrasing_ops: 15
  slug: appdirect-segmentfolders-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Settings API from AppDirect — 1 operation(s) for settings.
  name: AppDirect Settings API
  phrasing_intents:
  - id: resource_ChannelSettingsApi_get_GET
    intent: List a channel's settings
    question: What settings are configured for a channel?
  - id: resource_ChannelSettingsApi_update_PATCH
    intent: Update a channel's settings
    question: How do I change the settings of a channel?
  phrasing_ops: 2
  slug: appdirect-settings-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Subscriptions API from AppDirect — 19 operation(s) for subscriptions.
  name: AppDirect Subscriptions API
  phrasing_intents:
  - id: resource_Subscription_requestSubscriptionReactivation_POST
    intent: Reactivate a suspended subscription
    question: How do I reactivate a subscription that was suspended?
  - id: resource_Subscription_readSamlCertificate_GET
    intent: Get a subscription's SAML verification certificate
    question: Where do I get the public SAML certificate for a subscription?
  - id: resource_Subscription_readSamlInfo_GET
    intent: Get a subscription's SAML metadata
    question: What SAML metadata does a subscription publish?
  - id: resource_Other_readCompanySubscriptions_GET
    intent: List a company's subscriptions
    question: Which subscriptions belong to a given company?
  - id: resource_Other_changeSubscription_PUT
    intent: Change a user's subscription details
    question: How do I change the edition or end date of a user's subscription?
  - id: resource_Other_readUserSubscriptions_GET
    intent: List a user's subscriptions
    question: What subscriptions does a particular user have?
  - id: resource_Other_createSubscription_POST
    intent: Create a subscription for a user
    question: How do I create a subscription for a user in a company?
  - id: resource_Other_previewChangeSubscription_PUT
    intent: Preview changes to a user's subscription
    question: What would a change to a user's subscription look like before I apply it?
  phrasing_ops: 24
  slug: appdirect-subscriptions-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Sync API from AppDirect — 5 operation(s) for sync.
  name: AppDirect Sync API
  phrasing_intents:
  - id: resource_developerAccount_createDeveloperAccount_POST
    intent: Create a developer account
    question: How do I create a new developer account in AppDirect?
  - id: resource_developerAccount_expireDeveloperAccount_POST
    intent: Expire a developer account
    question: How do I deactivate or expire a developer account?
  - id: resource_user_assignUser_POST
    intent: Assign a user to a developer account
    question: How do I give a user access to a developer account?
  - id: resource_user_unassignUser_POST
    intent: Unassign a user from a developer account
    question: How do I revoke a user's access to a developer account?
  - id: userAssignment_GET
    intent: Get a user assignment
    question: Which developer account does a given user belong to?
  phrasing_ops: 5
  slug: appdirect-sync-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: Tenant-owner M2M APIs for marketplace partners (org create, subscription lifecycle, balance top-up, member seats). Requires a tenant-scoped API key from the tenant-owner org.
  name: AppDirect Tenant Marketplace Provisioning API
  phrasing_intents:
  - id: createTenantOrganization
    intent: Create a child organization under the tenant
    question: How do I create a new organization under my tenant?
  - id: getTenantOrgSubscription
    intent: Get the active subscription of an organization
    question: What plan and seat count does my organization have?
  - id: createTenantOrgSubscription
    intent: Start a subscription for an organization
    question: How do I start a paid subscription for an organization?
  - id: patchTenantOrgSubscription
    intent: Change an organization's subscription plan or seats
    question: Can I move an organization to a different plan?
  - id: cancelTenantOrgSubscription
    intent: Cancel an organization's subscription
    question: How do I cancel an organization's subscription?
  - id: getTenantOrgBalances
    intent: Get an organization's included and extra balances
    question: How much included and extra credit does my organization have?
  - id: topUpTenantOrgBalance
    intent: Top up an organization's balance
    question: How do I credit extra balance to an organization?
  - id: getTenantOrgBalanceLedger
    intent: List an organization's balance ledger
    question: What balance ledger entries have been recorded for an organization?
  phrasing_ops: 15
  slug: appdirect-tenant-marketplace-provisioning-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: Tenant owner APIs to configure default rate limits and per-organization overrides
  name: AppDirect Tenant Rate Limits API
  phrasing_intents:
  - id: blockOrgRateLimit
    intent: Block rate limits for a child organization
    question: How do I cap rate limits on one child organization?
  - id: getOrgRateLimitOverride
    intent: Check an organization's rate limit override
    question: Is a particular organization blocked from rate limits?
  - id: clearOrgRateLimitOverride
    intent: Clear an organization's rate limit override
    question: How do I make one organization fall back to the tenant default?
  - id: unblockOrgRateLimit
    intent: Unblock rate limits for a child organization
    question: How do I remove rate limits from one child organization?
  - id: getTenantDefaultRateLimit
    intent: Get the tenant's default rate limit mode
    question: What default rate limit mode does the tenant use?
  - id: setTenantDefaultRateLimit
    intent: Set the tenant's default rate limit mode
    question: How do I change the default rate limit mode for all child organizations?
  - id: listTenantRateLimitOverrides
    intent: List organizations with rate limit overrides
    question: Which child organizations have an explicit rate limit override?
  phrasing_ops: 7
  slug: appdirect-tenant-rate-limits-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Tool Templates API from AppDirect — 2 operation(s) for tool templates.
  name: AppDirect Tool Templates API
  phrasing_intents:
  - id: listOrgToolTemplates
    intent: List organization tool templates
    question: Which tool templates are available to my organization?
  - id: getOrgToolTemplate
    intent: Get an organization tool template
    question: What details are stored for one organization tool template?
  phrasing_ops: 2
  slug: appdirect-tool-templates-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Tools API from AppDirect — 24 operation(s) for tools.
  name: AppDirect Tools API
  phrasing_intents:
  - id: listAITools
    intent: List tools attached to an AI
    question: Which tools are attached to my AI?
  - id: createAITool
    intent: Add a new tool to an AI
    question: How do I add a new tool to an AI?
  - id: getAITool
    intent: Get a tool on an AI
    question: What type and settings does a specific tool on my AI have?
  - id: updateAITool
    intent: Update a tool on an AI
    question: Can I change the supported types of a tool on an AI?
  - id: deleteAITool
    intent: Delete a tool from an AI
    question: How do I remove a tool from an AI?
  - id: listApiFunctionTools
    intent: List API function tools on an AI
    question: Which API function tools are configured on my AI?
  - id: createApiFunctionTool
    intent: Create an API function tool on an AI
    question: How do I let an AI call an external API through a function tool?
  - id: updateApiFunctionTool
    intent: Update an API function tool on an AI
    question: Can I point an existing API function tool at a different API URL?
  phrasing_ops: 34
  slug: appdirect-tools-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: Monitor organization and AI usage metrics
  name: AppDirect Usage & Analytics API
  phrasing_intents:
  - id: getOrgUsageByAI
    intent: Get usage metrics per AI
    question: How much has each AI in my organization been used?
  - id: getOrgUsage
    intent: Get organization usage metrics
    question: How much has my organization used AI overall?
  phrasing_ops: 2
  slug: appdirect-usage-analytics-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The User API from AppDirect — 9 operation(s) for user.
  name: AppDirect User API
  phrasing_intents:
  - id: resource_User_readAllUsers_GET
    intent: List all marketplace users
    question: Who are all the users in my marketplace?
  - id: resource_User_updateInactiveUser_PATCH
    intent: Activate a user with an activation token
    question: How do I activate a new user who never logged in?
  - id: resource_User_readUser_GET
    intent: Get a marketplace user
    question: What are the details of one marketplace user?
  - id: resource_User_updateUser_PUT
    intent: Replace a user's details
    question: How do I fully update a user's profile fields?
  - id: resource_User_updateUser_PATCH
    intent: Patch selected fields on a user
    question: How do I change just a user's first or last name without touching the rest of the profile?
  - id: resource_User_readResellerUser_GET
    intent: List a reseller's company associations
    question: Which companies is a reseller associated with?
  - id: resource_User_readUserMemberships_GET
    intent: List a user's company memberships
    question: Which companies does a user belong to?
  - id: resource_User_updateCurrentCompany_PUT
    intent: Set a user's last used company
    question: How do I make a user's last used company the one they're currently in?
  phrasing_ops: 13
  slug: appdirect-user-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Payment Instrument API from AppDirect — 4 operation(s) for payment instrument.
  name: AppDirect Payment Instrument API
  phrasing_intents:
  - id: resource_Other_readUserPaymentInstruments_GET
    intent: List a user's payment instruments
    question: What payment instruments does a user have on file?
  - id: resource_Other_createPaymentInstrument_POST
    intent: Add a payment instrument to a user
    question: How do I add a card to a company user's account?
  - id: resource_Other_updatePaymentInstrument_PUT
    intent: Update a user's payment instrument
    question: Can I change the billing address on a user's card?
  - id: resource_Other_readDefaultPaymentInstrument_GET
    intent: Get a user's default payment instrument
    question: Which card is set as the default for a user?
  - id: resource_Other_readPaymentInstrument_GET
    intent: Get a payment instrument
    question: What card details are stored for a payment instrument?
  - id: resource_Other_deletePaymentInstrument_DELETE
    intent: Remove a payment instrument
    question: How do I remove a card from a user's account?
  phrasing_ops: 6
  slug: appdirect-payment-instrument-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Purchase Order API from AppDirect — 7 operation(s) for purchase order.
  name: AppDirect Purchase Order API
  phrasing_intents:
  - id: resource_Other_readCompanyPurchaseOrders_GET
    intent: List a company's purchase orders
    question: What purchase orders have been issued to a company?
  - id: resource_Other_readUserPurchaseOrders_GET
    intent: List one user's purchase orders
    question: What orders has a particular user placed?
  - id: resource_Other_readOrderPayments_GET
    intent: List payments made on a purchase order
    question: Which payments have been made on a purchase order?
  - id: resource_Other_readPurchaseOrders_GET
    intent: List all purchase orders
    question: What purchase orders exist across the marketplace?
  - id: resource_Other_readPurchaseOrder_GET
    intent: Retrieve a purchase order
    question: How do I look up one purchase order by its ID?
  - id: resource_Other_updateOrderConfiguration_PUT
    intent: Update a purchase order's configuration
    question: Can I change the configuration details of a purchase order?
  - id: resource_Other_readOrderInvoices_GET
    intent: List invoices for a purchase order
    question: What invoices have been issued for a purchase order?
  phrasing_ops: 7
  slug: appdirect-purchase-order-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: Operations related to shopping carts
  name: AppDirect Shopping Cart API
  phrasing_intents:
  - id: listShoppingCarts
    intent: List shopping carts
    question: Which shopping carts are still active or finished?
  - id: createShoppingCart
    intent: Create a shopping cart
    question: How do I start a new shopping cart for a buyer?
  - id: getShoppingCart
    intent: Retrieve a shopping cart
    question: What is the status of a shopping cart?
  - id: deleteShoppingCart
    intent: Delete a shopping cart
    question: How do I remove a shopping cart?
  - id: updateShoppingCart
    intent: Update a shopping cart
    question: Can I change the currency on an existing cart?
  - id: finalizeShoppingCart
    intent: Finalize a shopping cart
    question: How do I finalize a shopping cart to prepare it for checkout?
  - id: createAndFinalizeShoppingCart
    intent: Create and finalize a cart in one request
    question: Is there a way to create a cart and finalize it in a single call?
  - id: getShoppingCartAssociations
    intent: List cart associations
    question: Which associations are attached to a shopping cart?
  phrasing_ops: 28
  slug: appdirect-shopping-cart-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The Subscription Assignments API from AppDirect — 2 operation(s) for subscription assignments.
  name: AppDirect Subscription Assignments API
  phrasing_intents:
  - id: resource_Subscription_readSubscriptionAssignment_GET
    intent: Get one user's app assignment
    question: Which application is a specific user assigned to on a subscription?
  - id: resource_Subscription_createSubscriptionAssignment_POST
    intent: Assign an application to a user
    question: How do I give a marketplace user an application license?
  - id: resource_Subscription_deleteSubscriptionAssignment_DELETE
    intent: Remove an application assignment
    question: How do I revoke a user's application license?
  - id: resource_Subscription_readSubscriptionAssignments_GET
    intent: List app assignments for a subscription
    question: Who are all the users assigned an application on a subscription?
  - id: resource_Subscription_readSubscriptionAssignmentCount_HEAD
    intent: Count app assignments on a subscription
    question: How many users are assigned an application on a subscription?
  phrasing_ops: 5
  slug: appdirect-subscription-assignments-api
- baseURL: https://marketplace.appdirect.com/api
  baseurl_source: declared
  description: The User Accounts API from AppDirect — 1 operation(s) for user accounts.
  name: AppDirect User Accounts API
  phrasing_intents:
  - id: provisioning
    intent: Connect a user to an app
    question: How do I connect a user to an app so it shows up in Search?
  - id: disconnecting
    intent: Disconnect a user from an app
    question: How do I disconnect a user's app account from Search?
  phrasing_ops: 2
  slug: appdirect-user-accounts-api
artifact_total: 160
asyncapis:
- description: ''
  name: Appdirect Webhooks
  slug: appdirect-webhooks
collections:
- collection_type: open
  name: Companies AI Embed API
  slug: open-appdirect-ai-embed-api
- collection_type: open
  name: Companies AI Embed AI Management API
  slug: open-appdirect-ai-management-api
- collection_type: open
  name: Companies AI Embed AI Models API
  slug: open-appdirect-ai-models-api
- collection_type: open
  name: Companies AI Embed AI User Inputs API
  slug: open-appdirect-ai-user-inputs-api
- collection_type: open
  name: Companies AI Embed Answer API
  slug: open-appdirect-answer-api
- collection_type: open
  name: Companies AI Embed API Keys API
  slug: open-appdirect-api-keys-api
- collection_type: open
  name: Companies AI Embed AppResellerAccount API
  slug: open-appdirect-appreselleraccount-api
- collection_type: open
  name: Companies AI Embed AppResellerAssignment API
  slug: open-appdirect-appresellerassignment-api
- collection_type: open
  name: Companies AI Embed AppResellerCatalog API
  slug: open-appdirect-appresellercatalog-api
- collection_type: open
  name: Companies AI Embed AppResellerCompanyAssociation API
  slug: open-appdirect-appresellercompanyassociation-api
- collection_type: open
  name: Companies AI Embed AppResellerLeads API
  slug: open-appdirect-appresellerleads-api
- collection_type: open
  name: Companies AI Embed AppResellerOpportunities API
  slug: open-appdirect-appreselleropportunities-api
- collection_type: open
  name: Companies AI Embed AppResellerOrder API
  slug: open-appdirect-appresellerorder-api
- collection_type: open
  name: Companies AI Embed AppResellerPaymentMethod API
  slug: open-appdirect-appresellerpaymentmethod-api
- collection_type: open
  name: Companies AI Embed AppResellerQuoteVersion API
  slug: open-appdirect-appresellerquoteversion-api
- collection_type: open
  name: Companies AI Embed AppResellerReconciliation API
  slug: open-appdirect-appresellerreconciliation-api
- collection_type: open
  name: Companies AI Embed AppResellerSubscription API
  slug: open-appdirect-appresellersubscription-api
- collection_type: open
  name: Companies AI Embed Bundle API
  slug: open-appdirect-bundle-api
- collection_type: open
  name: Companies AI Embed Categories API
  slug: open-appdirect-categories-api
- collection_type: open
  name: Companies AI Embed Chat Completions API
  slug: open-appdirect-chat-completions-api
- collection_type: open
  name: Companies AI Embed Chat Sessions API
  slug: open-appdirect-chat-sessions-api
- collection_type: open
  name: Companies AI Embed checkoutItemDetails API
  slug: open-appdirect-checkoutitemdetails-api
- collection_type: open
  name: Companies AI Embed Comment API
  slug: open-appdirect-comment-api
- collection_type: open
  name: AI Embed Companies API
  slug: open-appdirect-companies-api
- collection_type: open
  name: Companies AI Embed CompanyMemberships API
  slug: open-appdirect-companymemberships-api
- collection_type: open
  name: Companies AI Embed CurrencyExchangeRate API
  slug: open-appdirect-currencyexchangerate-api
- collection_type: open
  name: Companies AI Embed CustomerNotification API
  slug: open-appdirect-customernotification-api
- collection_type: open
  name: Companies AI Embed Data Sources API
  slug: open-appdirect-data-sources-api
- collection_type: open
  name: Companies AI Embed DataUploader API
  slug: open-appdirect-datauploader-api
- collection_type: open
  name: Companies AI Embed DefaultNotificationTemplateApi API
  slug: open-appdirect-defaultnotificationtemplateapi-api
- collection_type: open
  name: Companies AI Embed Discount API
  slug: open-appdirect-discount-api
- collection_type: open
  name: Companies AI Embed Domains API
  slug: open-appdirect-domains-api
- collection_type: open
  name: Companies AI Embed Edition API
  slug: open-appdirect-edition-api
- collection_type: open
  name: Companies AI Embed Event API
  slug: open-appdirect-event-api
- collection_type: open
  name: Companies AI Embed Files API
  slug: open-appdirect-files-api
- collection_type: open
  name: Companies AI Embed Group API
  slug: open-appdirect-group-api
- collection_type: open
  name: Companies AI Embed Groups API
  slug: open-appdirect-groups-api
- collection_type: open
  name: Companies AI Embed InboundEvents API
  slug: open-appdirect-inboundevents-api
- collection_type: open
  name: Companies AI Embed Integration API
  slug: open-appdirect-integration-api
- collection_type: open
  name: Companies AI Embed Integrations API
  slug: open-appdirect-integrations-api
- collection_type: open
  name: Companies AI Embed Invitation API
  slug: open-appdirect-invitation-api
- collection_type: open
  name: Companies AI Embed Invoice API
  slug: open-appdirect-invoice-api
- collection_type: open
  name: Companies AI Embed Marketplace Product Settings API
  slug: open-appdirect-marketplace-product-settings-api
- collection_type: open
  name: Companies AI Embed MyApps API
  slug: open-appdirect-myapps-api
- collection_type: open
  name: Companies AI Embed Navigation API
  slug: open-appdirect-navigation-api
- collection_type: open
  name: Companies AI Embed Payment API
  slug: open-appdirect-payment-api
- collection_type: open
  name: Companies AI Embed Payment Methods API
  slug: open-appdirect-payment-methods-api
- collection_type: open
  name: Companies AI Embed PaymentInstrument API
  slug: open-appdirect-paymentinstrument-api
- collection_type: open
  name: Companies AI Embed PaymentPlan API
  slug: open-appdirect-paymentplan-api
- collection_type: open
  name: Companies AI Embed Payments v2 API
  slug: open-appdirect-payments-v2-api
- collection_type: open
  name: Companies AI Embed Product API
  slug: open-appdirect-product-api
- collection_type: open
  name: Companies AI Embed Product Management API API
  slug: open-appdirect-product-management-api-api
- collection_type: open
  name: Companies AI Embed ProductContext API
  slug: open-appdirect-productcontext-api
- collection_type: open
  name: Companies AI Embed PurchaseOrder API
  slug: open-appdirect-purchaseorder-api
- collection_type: open
  name: Companies AI Embed Question API
  slug: open-appdirect-question-api
- collection_type: open
  name: Companies AI Embed Reconciliation API
  slug: open-appdirect-reconciliation-api
- collection_type: open
  name: Companies AI Embed Reporting API
  slug: open-appdirect-reporting-api
- collection_type: open
  name: Companies AI Embed Reporting V2 API
  slug: open-appdirect-reporting-v2-api
- collection_type: open
  name: Companies AI Embed Responses API v2 API
  slug: open-appdirect-responses-api-v2-api
- collection_type: open
  name: Companies AI Embed Search API
  slug: open-appdirect-search-api
- collection_type: open
  name: Companies AI Embed Secrets API
  slug: open-appdirect-secrets-api
- collection_type: open
  name: Companies AI Embed SegmentFolders API
  slug: open-appdirect-segmentfolders-api
- collection_type: open
  name: Companies AI Embed Settings API
  slug: open-appdirect-settings-api
- collection_type: open
  name: Companies AI Embed ShoppingCart API
  slug: open-appdirect-shoppingcart-api
- collection_type: open
  name: Companies AI Embed SubscriptionAssignments API
  slug: open-appdirect-subscriptionassignments-api
- collection_type: open
  name: Companies AI Embed Subscriptions API
  slug: open-appdirect-subscriptions-api
- collection_type: open
  name: Companies AI Embed Sync API
  slug: open-appdirect-sync-api
- collection_type: open
  name: Companies AI Embed Tenant Marketplace Provisioning API
  slug: open-appdirect-tenant-marketplace-provisioning-api
- collection_type: open
  name: Companies AI Embed Tenant Rate Limits API
  slug: open-appdirect-tenant-rate-limits-api
- collection_type: open
  name: Companies AI Embed Tool Templates API
  slug: open-appdirect-tool-templates-api
- collection_type: open
  name: Companies AI Embed Tools API
  slug: open-appdirect-tools-api
- collection_type: open
  name: Companies AI Embed Usage & Analytics API
  slug: open-appdirect-usage-analytics-api
- collection_type: open
  name: Companies AI Embed User API
  slug: open-appdirect-user-api
- collection_type: open
  name: Companies AI Embed UserAccounts API
  slug: open-appdirect-useraccounts-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.appdirect.com/blog/feed/
- group: commercial
  href: https://artifacts.apis.io/appdirect/plans/appdirect-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/appdirect-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/appdirect/capabilities/appdirect-capability-edges.yml
  title: AppDirect Business Capability Map
  type: CapabilityMap
  url: capabilities/appdirect-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/appdirect/overlays/appdirect-companies-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/appdirect-companies-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.appdirect.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.appdirect.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.appdirect.com/user-guides
- group: docs
  title: ''
  type: APIReference
  url: https://developer.appdirect.com/references-api
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.appdirect.com/user-guides/api-usage/api-auth
- group: auth
  href: https://artifacts.apis.io/appdirect/authentication/appdirect-authentication.yml
  title: ''
  type: Authentication
  url: authentication/appdirect-authentication.yml
- group: auth
  href: https://artifacts.apis.io/appdirect/scopes/appdirect-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/appdirect-scopes.yml
- group: company
  title: ''
  type: Blog
  url: https://www.appdirect.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AppDirect
- group: operate
  title: ''
  type: Support
  url: https://help.appdirect.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.appdirect.com/legal
- group: start
  title: ''
  type: SignUp
  url: https://www.appdirect.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.appdirect.com/legal/website-terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.appdirect.com/privacy-notice
- group: agent
  href: https://artifacts.apis.io/appdirect/llms/appdirect-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/appdirect-llms.txt
- group: build
  href: https://artifacts.apis.io/appdirect/packages/appdirect-packages.yml
  title: ''
  type: Packages
  url: packages/appdirect-packages.yml
- group: build
  href: https://artifacts.apis.io/appdirect/packages/appdirect-packages.yml
  title: ''
  type: SDKs
  url: packages/appdirect-packages.yml
- group: build
  href: https://artifacts.apis.io/appdirect/cli/appdirect-cli.yml
  title: ''
  type: CLI
  url: cli/appdirect-cli.yml
- group: design
  href: https://artifacts.apis.io/appdirect/components/appdirect-components.yml
  title: ''
  type: Components
  url: components/appdirect-components.yml
- group: agent
  href: https://artifacts.apis.io/appdirect/mcp/appdirect-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/appdirect-mcp.yml
- group: agent
  href: https://artifacts.apis.io/appdirect/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/appdirect/well-known/appdirect-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/appdirect-well-known.yml
- group: auth
  href: https://artifacts.apis.io/appdirect/well-known/appdirect-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/appdirect-security.txt
- group: design
  href: https://artifacts.apis.io/appdirect/conventions/appdirect-conventions.yml
  title: ''
  type: Conventions
  url: conventions/appdirect-conventions.yml
- group: design
  href: https://artifacts.apis.io/appdirect/conventions/appdirect-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/appdirect-conventions.yml
- group: design
  href: https://artifacts.apis.io/appdirect/errors/appdirect-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/appdirect-problem-types.yml
- group: design
  href: https://artifacts.apis.io/appdirect/data-model/appdirect-data-model.yml
  title: ''
  type: DataModel
  url: data-model/appdirect-data-model.yml
- group: design
  href: https://artifacts.apis.io/appdirect/conformance/appdirect-conformance.yml
  title: ''
  type: Conformance
  url: conformance/appdirect-conformance.yml
- group: design
  href: https://artifacts.apis.io/appdirect/lifecycle/appdirect-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/appdirect-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://us.status.appdirect.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://help.appdirect.com/platform/Release%20Notes/
- group: operate
  href: https://artifacts.apis.io/appdirect/changelog/appdirect-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/appdirect-changelog.yml
- group: design
  href: https://artifacts.apis.io/appdirect/asyncapi/appdirect-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/appdirect-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/appdirect/security/appdirect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appdirect-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/appdirect/security/appdirect-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/appdirect-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.appdirect.com/.well-known/security.txt
- group: commercial
  href: https://artifacts.apis.io/appdirect/terms/appdirect-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/appdirect-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/appdirect/privacy/appdirect-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/appdirect-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/appdirect/data-license/appdirect-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/appdirect-data-license.yml
created: '2026-07-17'
description: AppDirect is a subscription commerce platform that powers B2B digital marketplaces, billing, provisioning, and reseller/distribution channels for millions of cloud subscriptions worldwide. Its developer platform exposes OAuth 2.0-authenticated REST and GraphQL APIs to manage companies, users and memberships, products and editions, subscriptions and assignments, invoices and metered usage billing, and to receive real-time webhooks. AppDirect also ships Devs.ai, an API for building LLM/agent experiences, plus a Storefront Toolkit CLI and embeddable UI components. Enriched from the public developer portal, OpenAPI specs, and live probes by the API Evangelist pipeline.
finops:
- has_sources: true
  method: derived
  name: AppDirect Finops
  primary_unit: ''
  service_category: ''
  slug: appdirect-finops
  template: true
image: https://www.appdirect.com/favicon.ico
layout: provider
modified: '2026-10-06'
name: AppDirect
nav: Providers
network: true
overview: 'AppDirect publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 75 APIs, including AI Embed API, AI Management API, AI Models API, and 72 more. Tagged areas include Company, Commerce, Subscription Commerce, Marketplace, and Billing.


  The AppDirect catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  AppDirect''s developer surface includes documentation, API reference, getting-started guide, authentication, engineering blog, support, pricing, and 36 more developer resources.'
plans:
- name: AppDirect Plans Pricing
  plan_count: 0
  slug: appdirect-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: AppDirect API Rules
  rule_count: 56
  severity_counts:
    error: 34
    hint: 0
    info: 5
    warn: 17
  slug: appdirect-rules
scopes:
- name: AppDirect Scopes
  scope_count: 15
  slug: appdirect-scopes
  summary_line: 15 scopes · authorizationCode/clientCredentials
score:
  band: strong
  composite: 57.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.1
      facet: regulatory
      mean: 15.1
      score: 42.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 52.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.69
  coverage:
    artifact_dirs: 38
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 54.0
    developer_ergonomics: 73.8
    discoverability: 73.2
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 57.7
  provenance:
    conformance: derived
    contracts:
      callable: 74.7
      derived: 0
      marker_coverage: 0.0
      total: 75
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/appdirect/appdirect-2026-07-25T200730.png
security:
- kind: authentication
  name: AppDirect Authentication
  slug: appdirect-authentication
  summary_line: oauth2/apiKey · 2 schemes
- kind: domain-security
  name: AppDirect Domain Security
  slug: appdirect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AppDirect Vulnerability Disclosure
  slug: appdirect-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: Report usage and settle invoices
  slug: appdirect-billing-and-invoices
  url: https://artifacts.apis.io/appdirect/skills/appdirect-billing-and-invoices.md
- name: Manage subscription assignments
  slug: appdirect-manage-subscription-assignments
  url: https://artifacts.apis.io/appdirect/skills/appdirect-manage-subscription-assignments.md
- name: Onboard a company and invite its users
  slug: appdirect-onboard-company
  url: https://artifacts.apis.io/appdirect/skills/appdirect-onboard-company.md
slug: appdirect
tags:
- Company
- Commerce
- Subscription Commerce
- Marketplace
- Billing
- Reseller
- Cloud Distribution
- Webhook
- OAuth
- Authentication
website: https://www.appdirect.com
---
