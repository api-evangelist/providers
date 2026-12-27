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
  - sandbox
  trial: false
  try_now: true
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 25.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The api-token-auth API from Tandoor Recipes — 1 operation(s) for api-token-auth.
  name: Tandoor Recipes API Token Auth API
  phrasing_intents:
  - id: apiTokenAuthCreate
    intent: Create an API token for a user
    question: How do I get an API token for a user with username and password?
  phrasing_ops: 1
  slug: tandoor-api-token-auth-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Access Token API from Tandoor Recipes — 2 operation(s) for access token.
  name: Tandoor Recipes Access Token API
  phrasing_intents:
  - id: apiAccessTokenList
    intent: List API access tokens
    question: Which API access tokens have been issued to my users?
  - id: apiAccessTokenCreate
    intent: Create an API access token
    question: How do I issue a new API key to a user?
  - id: apiAccessTokenRetrieve
    intent: Get an API access token
    question: What scope and expiry does a specific API key have?
  - id: apiAccessTokenUpdate
    intent: Replace an API access token
    question: How do I overwrite an API key with a new token and expiry?
  - id: apiAccessTokenPartialUpdate
    intent: Rotate or extend an API access token
    question: Can I rotate an API key without replacing its scope?
  - id: apiAccessTokenDestroy
    intent: Revoke an API access token
    question: How do I revoke an API key so it stops working?
  phrasing_ops: 6
  slug: tandoor-access-token-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Ai Import API from Tandoor Recipes — 1 operation(s) for ai import.
  name: Tandoor Recipes Ai Import API
  phrasing_intents:
  - id: apiAiImportCreate
    intent: Convert an image or PDF to a recipe with AI
    question: How do I turn a photo of a recipe into a structured recipe?
  phrasing_ops: 1
  slug: tandoor-ai-import-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Ai Log API from Tandoor Recipes — 2 operation(s) for ai log.
  name: Tandoor Recipes Ai Log API
  phrasing_intents:
  - id: apiAiLogList
    intent: List AI request logs
    question: How many AI requests has each user made?
  - id: apiAiLogRetrieve
    intent: Get an AI request log
    question: What did a specific user's AI request look like?
  phrasing_ops: 2
  slug: tandoor-ai-log-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Ai Provider API from Tandoor Recipes — 5 operation(s) for ai provider.
  name: Tandoor Recipes Ai Provider API
  phrasing_intents:
  - id: apiAiProviderList
    intent: List AI providers
    question: Which AI providers are configured in Tandoor?
  - id: apiAiProviderCreate
    intent: Create an AI provider
    question: How do I add a new AI provider with its own API key and model?
  - id: apiAiProviderRetrieve
    intent: Get an AI provider
    question: What model and URL does a particular AI provider use?
  - id: apiAiProviderUpdate
    intent: Replace an AI provider
    question: How do I fully replace an AI provider's model and URL?
  - id: apiAiProviderPartialUpdate
    intent: Update fields of an AI provider
    question: Can I change just the model name of an AI provider?
  - id: apiAiProviderDestroy
    intent: Delete an AI provider
    question: How do I delete an AI provider?
  - id: apiAiProviderCascadingList
    intent: List objects cascaded by deleting an AI provider
    question: Which objects will be deleted when I remove an AI provider?
  - id: apiAiProviderNullingList
    intent: List objects that lose a reference to an AI provider
    question: Which objects will have their AI provider field set to null when I delete one?
  phrasing_ops: 9
  slug: tandoor-ai-provider-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Ai Step Sort API from Tandoor Recipes — 1 operation(s) for ai step sort.
  name: Tandoor Recipes Ai Step Sort API
  phrasing_intents:
  - id: apiAiStepSortCreate
    intent: Convert an image or PDF to a structured recipe
    question: How do I turn a photo of a recipe into a structured ingredient and step list?
  phrasing_ops: 1
  slug: tandoor-ai-step-sort-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Auto Plan API from Tandoor Recipes — 1 operation(s) for auto plan.
  name: Tandoor Recipes Auto Plan API
  phrasing_intents:
  - id: apiAutoPlanCreate
    intent: Create an auto meal plan
    question: How do I generate a meal plan for a date range?
  phrasing_ops: 1
  slug: tandoor-auto-plan-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Automation API from Tandoor Recipes — 2 operation(s) for automation.
  name: Tandoor Recipes Automation API
  phrasing_intents:
  - id: apiAutomationList
    intent: List data processing automations
    question: Which data processing automations are set up in Tandoor?
  - id: apiAutomationCreate
    intent: Create a data processing automation
    question: How do I create a new food alias automation?
  - id: apiAutomationRetrieve
    intent: Get a data processing automation
    question: What type and parameters does one automation have?
  - id: apiAutomationUpdate
    intent: Replace a data processing automation
    question: How do I overwrite an existing automation's type and parameters?
  - id: apiAutomationPartialUpdate
    intent: Disable or reorder an automation
    question: Can I disable an automation without deleting it?
  - id: apiAutomationDestroy
    intent: Delete an API automation
    question: Can I delete an automation that sends API requests?
  phrasing_ops: 6
  slug: tandoor-automation-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Bookmarklet Import API from Tandoor Recipes — 2 operation(s) for bookmarklet import.
  name: Tandoor Recipes Bookmarklet Import API
  phrasing_intents:
  - id: apiBookmarkletImportList
    intent: List bookmarklet import logs
    question: Which bookmarklet imports have been logged?
  - id: apiBookmarkletImportCreate
    intent: Import a bookmarklet
    question: How do I import a bookmarklet from a page?
  - id: apiBookmarkletImportRetrieve
    intent: Get a bookmarklet import
    question: What URL and HTML did a bookmarklet import contain?
  - id: apiBookmarkletImportUpdate
    intent: Replace a bookmarklet import
    question: How do I overwrite a bookmarklet import with new HTML?
  - id: apiBookmarkletImportPartialUpdate
    intent: Edit a bookmarklet import
    question: Can I change just the URL of a bookmarklet import?
  - id: apiBookmarkletImportDestroy
    intent: Delete a bookmarklet import
    question: How do I delete a bookmarklet import?
  phrasing_ops: 6
  slug: tandoor-bookmarklet-import-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Connector Config API from Tandoor Recipes — 5 operation(s) for connector config.
  name: Tandoor Recipes Connector Config API
  phrasing_intents:
  - id: apiConnectorConfigList
    intent: List connector configurations
    question: Which Home Assistant integrations are configured in Tandoor?
  - id: apiConnectorConfigCreate
    intent: Create a connector configuration
    question: How do I connect a Home Assistant instance to Tandoor?
  - id: apiConnectorConfigRetrieve
    intent: Get a connector configuration
    question: What URL and todo entity does a given connector config use?
  - id: apiConnectorConfigUpdate
    intent: Replace a connector configuration
    question: How do I overwrite a connector config's URL and token in one request?
  - id: apiConnectorConfigPartialUpdate
    intent: Update fields of a connector config
    question: Can I disable a connector config without resending its URL and token?
  - id: apiConnectorConfigDestroy
    intent: Delete a connector configuration
    question: How do I remove a connector config I no longer need?
  - id: apiConnectorConfigCascadingList
    intent: List objects cascaded by a connector config
    question: Which objects will be deleted when I remove a connector config?
  - id: apiConnectorConfigNullingList
    intent: List objects that reference a connector config
    question: Which objects lose their connector config when it is deleted?
  phrasing_ops: 9
  slug: tandoor-connector-config-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Cook Log API from Tandoor Recipes — 2 operation(s) for cook log.
  name: Tandoor Recipes Cook Log API
  phrasing_intents:
  - id: apiCookLogList
    intent: List cook logs
    question: How do I see every recipe a user has cooked?
  - id: apiCookLogCreate
    intent: Log a cooked recipe
    question: How do I record that I cooked a recipe?
  - id: apiCookLogRetrieve
    intent: Get a cook log
    question: What did I log for a specific cook log?
  - id: apiCookLogUpdate
    intent: Replace a cook log
    question: How do I overwrite a whole cook log record?
  - id: apiCookLogPartialUpdate
    intent: Edit a cook log
    question: Can I change just the rating on a cook log?
  - id: apiCookLogDestroy
    intent: Delete a cook log
    question: How do I delete a recipe I logged by mistake?
  phrasing_ops: 6
  slug: tandoor-cook-log-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Custom Filter API from Tandoor Recipes — 2 operation(s) for custom filter.
  name: Tandoor Recipes Custom Filter API
  phrasing_intents:
  - id: apiCustomFilterList
    intent: List saved custom filters
    question: Which saved custom filters have I created?
  - id: apiCustomFilterCreate
    intent: Create a custom filter
    question: How do I save a custom filter for later?
  - id: apiCustomFilterRetrieve
    intent: Get a custom filter
    question: What search does a specific custom filter run?
  - id: apiCustomFilterUpdate
    intent: Replace a custom filter
    question: How do I overwrite a custom filter's name and search?
  - id: apiCustomFilterPartialUpdate
    intent: Change a custom filter
    question: Can I make just the name of a custom filter read-only?
  - id: apiCustomFilterDestroy
    intent: Delete a custom filter
    question: How do I delete a custom filter I no longer need?
  phrasing_ops: 6
  slug: tandoor-custom-filter-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Download File API from Tandoor Recipes — 1 operation(s) for download file.
  name: Tandoor Recipes Download File API
  phrasing_intents:
  - id: apiDownloadFileRetrieve
    intent: Download a user file
    question: How do I download a user's file securely?
  phrasing_ops: 1
  slug: tandoor-download-file-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Enterprise Billing Invoice API from Tandoor Recipes — 3 operation(s) for enterprise billing invoice.
  name: Tandoor Recipes Enterprise Billing Invoice API
  phrasing_intents:
  - id: apiEnterpriseBillingInvoiceList
    intent: List enterprise billing invoices
    question: Which invoices has Tandoor Enterprise Billing created for my users?
  - id: apiEnterpriseBillingInvoiceCreate
    intent: Create an enterprise billing invoice
    question: How do I import an invoice from my ERP into Tandoor Enterprise Billing?
  - id: apiEnterpriseBillingInvoiceRetrieve
    intent: Get an enterprise billing invoice
    question: What are the details of a specific enterprise billing invoice?
  - id: apiEnterpriseBillingInvoiceUpdate
    intent: Replace an enterprise billing invoice
    question: How do I overwrite an existing enterprise billing invoice with new values?
  - id: apiEnterpriseBillingInvoicePartialUpdate
    intent: Edit fields on an enterprise billing invoice
    question: Can I mark an enterprise billing invoice as printed without resending it?
  - id: apiEnterpriseBillingInvoiceDestroy
    intent: Delete an enterprise billing invoice
    question: How do I delete an enterprise billing invoice?
  - id: apiEnterpriseBillingInvoiceDownloadRetrieve
    intent: Download an enterprise billing invoice
    question: How do I get the PDF of an enterprise billing invoice?
  phrasing_ops: 7
  slug: tandoor-enterprise-billing-invoice-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Enterprise Billing Plan API from Tandoor Recipes — 2 operation(s) for enterprise billing plan.
  name: Tandoor Recipes Enterprise Billing Plan API
  phrasing_intents:
  - id: apiEnterpriseBillingPlanList
    intent: List enterprise billing plans
    question: Which enterprise billing plans are available?
  - id: apiEnterpriseBillingPlanCreate
    intent: Create an enterprise billing plan
    question: How do I create a new enterprise plan with a monthly price?
  - id: apiEnterpriseBillingPlanRetrieve
    intent: Get an enterprise billing plan
    question: What are the details of one enterprise plan?
  - id: apiEnterpriseBillingPlanUpdate
    intent: Replace an enterprise billing plan
    question: How do I fully replace an enterprise plan's details?
  - id: apiEnterpriseBillingPlanPartialUpdate
    intent: Update fields on an enterprise plan
    question: Can I change just the price or user limit of a plan?
  - id: apiEnterpriseBillingPlanDestroy
    intent: Delete an enterprise billing plan
    question: How do I delete an enterprise plan?
  phrasing_ops: 6
  slug: tandoor-enterprise-billing-plan-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Enterprise Billing Product API from Tandoor Recipes — 2 operation(s) for enterprise billing product.
  name: Tandoor Recipes Enterprise Billing Product API
  phrasing_intents:
  - id: apiEnterpriseBillingProductList
    intent: List enterprise billing products
    question: Which billing products are available for enterprise customers?
  - id: apiEnterpriseBillingProductCreate
    intent: Create an enterprise billing product
    question: How do I add a new billing product for enterprise customers?
  - id: apiEnterpriseBillingProductRetrieve
    intent: Get an enterprise billing product
    question: What price and discount does a specific enterprise billing product have?
  - id: apiEnterpriseBillingProductUpdate
    intent: Replace an enterprise billing product
    question: How do I overwrite an enterprise billing product's name, price and Stripe price?
  - id: apiEnterpriseBillingProductPartialUpdate
    intent: Update fields of an enterprise billing product
    question: Can I change just the price of an enterprise billing product?
  - id: apiEnterpriseBillingProductDestroy
    intent: Delete an enterprise billing product
    question: How do I remove an enterprise billing product?
  phrasing_ops: 6
  slug: tandoor-enterprise-billing-product-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Enterprise Billing Referral Link API from Tandoor Recipes — 3 operation(s) for enterprise billing referral link.
  name: Tandoor Recipes Enterprise Billing Referral Link API
  phrasing_intents:
  - id: apiEnterpriseBillingReferralLinkList
    intent: List billing referral links
    question: Which billing referral links exist for my enterprise?
  - id: apiEnterpriseBillingReferralLinkCreate
    intent: Create a billing referral link
    question: How do I generate a referral link for a billing space?
  - id: apiEnterpriseBillingReferralLinkRetrieve
    intent: Get a billing referral link
    question: How do I look up one billing referral link by ID?
  - id: apiEnterpriseBillingReferralLinkUpdate
    intent: Replace a billing referral link
    question: How do I overwrite a billing referral link's space and date?
  - id: apiEnterpriseBillingReferralLinkPartialUpdate
    intent: Update a billing referral link
    question: How do I change just the token on a billing referral link?
  - id: apiEnterpriseBillingReferralLinkDestroy
    intent: Delete a billing referral link
    question: How do I delete a billing referral link?
  - id: apiEnterpriseBillingReferralLinkGetLinkRetrieve
    intent: Get a billing referral link
    question: How do I get a billing referral link for a space?
  phrasing_ops: 7
  slug: tandoor-enterprise-billing-referral-link-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Enterprise Billing Stripe API from Tandoor Recipes — 2 operation(s) for enterprise billing stripe.
  name: Tandoor Recipes Enterprise Billing Stripe API
  phrasing_intents:
  - id: apiEnterpriseBillingStripeCheckoutSessionCreate
    intent: Create a Stripe checkout session for a plan
    question: How do I send a customer a Stripe checkout link for a plan?
  - id: apiEnterpriseBillingStripePortalRetrieve
    intent: Get the Stripe billing portal URL
    question: Where can I send a customer to manage their subscription?
  phrasing_ops: 2
  slug: tandoor-enterprise-billing-stripe-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Enterprise Social Embed API from Tandoor Recipes — 2 operation(s) for enterprise social embed.
  name: Tandoor Recipes Enterprise Social Embed API
  phrasing_intents:
  - id: apiEnterpriseSocialEmbedList
    intent: List social embeds
    question: What social embeds have I created for sharing?
  - id: apiEnterpriseSocialEmbedCreate
    intent: Create a social embed
    question: How do I create a social embed for a recipe or meal plan?
  - id: apiEnterpriseSocialEmbedRetrieve
    intent: Get a social embed
    question: How do I view one social embed by ID?
  - id: apiEnterpriseSocialEmbedUpdate
    intent: Replace a social embed
    question: How do I overwrite a social embed's keywords?
  - id: apiEnterpriseSocialEmbedPartialUpdate
    intent: Edit a social embed's keywords
    question: Can I change just the keywords on a social embed?
  - id: apiEnterpriseSocialEmbedDestroy
    intent: Delete an enterprise social embed
    question: How do I delete an enterprise social embed for embedded social posts?
  phrasing_ops: 6
  slug: tandoor-enterprise-social-embed-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Enterprise Social Keyword API from Tandoor Recipes — 7 operation(s) for enterprise social keyword.
  name: Tandoor Recipes Enterprise Social Keyword API
  phrasing_intents:
  - id: apiEnterpriseSocialKeywordList
    intent: List social keywords
    question: Which social keywords are in the enterprise taxonomy?
  - id: apiEnterpriseSocialKeywordCreate
    intent: Create a social keyword
    question: How do I add a new social keyword to the taxonomy?
  - id: apiEnterpriseSocialKeywordRetrieve
    intent: Get a social keyword
    question: What parent and label does a social keyword have?
  - id: apiEnterpriseSocialKeywordUpdate
    intent: Replace a social keyword
    question: How do I overwrite a social keyword's name and parent?
  - id: apiEnterpriseSocialKeywordPartialUpdate
    intent: Rename or relabel a social keyword
    question: Can I change just a social keyword's name?
  - id: apiEnterpriseSocialKeywordDestroy
    intent: Delete a social keyword
    question: How do I delete a social keyword?
  - id: apiEnterpriseSocialKeywordCascadingList
    intent: List keywords deleted when a keyword is removed
    question: Which keywords would be deleted if I removed this keyword?
  - id: apiEnterpriseSocialKeywordMergeUpdate
    intent: Merge a keyword into another
    question: How do I merge a keyword into a target keyword?
  phrasing_ops: 11
  slug: tandoor-enterprise-social-keyword-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Enterprise Social Recipe API from Tandoor Recipes — 12 operation(s) for enterprise social recipe.
  name: Tandoor Recipes Enterprise Social Recipe API
  phrasing_intents:
  - id: apiEnterpriseSocialRecipeList
    intent: Search social recipes with filters
    question: Can I find recipes that use a given food and were last cooked within a date range?
  - id: apiEnterpriseSocialRecipeCreate
    intent: Create a social recipe
    question: How do I add a new recipe to the social cookbook?
  - id: apiEnterpriseSocialRecipeRetrieve
    intent: Get a social recipe
    question: How do I view one recipe by its ID?
  - id: apiEnterpriseSocialRecipeUpdate
    intent: Replace a social recipe
    question: How do I overwrite a recipe's steps and image?
  - id: apiEnterpriseSocialRecipePartialUpdate
    intent: Edit fields of a social recipe
    question: Can I change just the description or servings of a recipe?
  - id: apiEnterpriseSocialRecipeDestroy
    intent: Delete a social recipe
    question: How do I permanently delete a recipe?
  - id: apiEnterpriseSocialRecipeAipropertiesCreate
    intent: Create a social recipe from AI properties
    question: How do I generate a new social recipe with AI properties such as steps and ingredients?
  - id: apiEnterpriseSocialRecipeCascadingList
    intent: List recipes that would be deleted with this one
    question: Which recipes depend on this recipe and would be deleted with it?
  phrasing_ops: 16
  slug: tandoor-enterprise-social-recipe-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Enterprise Space API from Tandoor Recipes — 3 operation(s) for enterprise space.
  name: Tandoor Recipes Enterprise Space API
  phrasing_intents:
  - id: apiEnterpriseSpaceList
    intent: List enterprise spaces
    question: Which enterprise spaces exist in my account?
  - id: apiEnterpriseSpaceCreate
    intent: Create an enterprise space
    question: How do I create a new enterprise space with its billing details?
  - id: apiEnterpriseSpaceRetrieve
    intent: Get an enterprise space
    question: What are the details of one enterprise space?
  - id: apiEnterpriseSpaceUpdate
    intent: Replace an enterprise space's details
    question: How do I overwrite all the details of an enterprise space at once?
  - id: apiEnterpriseSpacePartialUpdate
    intent: Change some fields of an enterprise space
    question: Can I change just the billing region of an enterprise space?
  - id: apiEnterpriseSpaceDestroy
    intent: Delete an enterprise space
    question: How do I delete an enterprise space?
  - id: apiEnterpriseSpaceCurrentRetrieve
    intent: Get my current enterprise space
    question: Which enterprise space am I currently using?
  phrasing_ops: 7
  slug: tandoor-enterprise-space-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Export API from Tandoor Recipes — 1 operation(s) for export.
  name: Tandoor Recipes Export API
  phrasing_intents:
  - id: apiExportCreate
    intent: Export recipes
    question: How do I export recipes from Tandoor?
  phrasing_ops: 1
  slug: tandoor-export-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Export Log API from Tandoor Recipes — 2 operation(s) for export log.
  name: Tandoor Recipes Export Log API
  phrasing_intents:
  - id: apiExportLogList
    intent: List export log entries
    question: How do I see the recipe export log entries?
  - id: apiExportLogCreate
    intent: Log a recipe export
    question: How do I record that a user exported recipes?
  - id: apiExportLogRetrieve
    intent: Get one export log entry
    question: How do I look up a single export log entry?
  - id: apiExportLogUpdate
    intent: Replace an export log entry
    question: How do I overwrite an export log entry completely?
  - id: apiExportLogPartialUpdate
    intent: Update fields of an export log entry
    question: How do I mark an export log entry as running?
  - id: apiExportLogDestroy
    intent: Delete an export log entry
    question: How do I delete an export log entry?
  phrasing_ops: 6
  slug: tandoor-export-log-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Fdc Search API from Tandoor Recipes — 1 operation(s) for fdc search.
  name: Tandoor Recipes Fdc Search API
  phrasing_intents:
  - id: apiFdcSearchRetrieve
    intent: Search the food database
    question: How do I look up a food by name in the food database?
  phrasing_ops: 1
  slug: tandoor-fdc-search-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Food API from Tandoor Recipes — 11 operation(s) for food.
  name: Tandoor Recipes Food API
  phrasing_intents:
  - id: apiFoodList
    intent: List food items
    question: What food items are in my grocery list?
  - id: apiFoodCreate
    intent: Add a food item
    question: How do I add a new food item to my grocery list?
  - id: apiFoodRetrieve
    intent: Get a food item
    question: What are the details of one food item?
  - id: apiFoodUpdate
    intent: Replace a food item
    question: How do I overwrite a food item's name and shopping list?
  - id: apiFoodPartialUpdate
    intent: Change fields of a food item
    question: Can I change just the shopping list of a food item?
  - id: apiFoodDestroy
    intent: Delete a food item
    question: How do I delete a food item from my grocery list?
  - id: apiFoodAipropertiesCreate
    intent: Generate AI properties for a food
    question: Can AI generate properties for a food item?
  - id: apiFoodCascadingList
    intent: List items deleted when a food is removed
    question: Which items will be deleted when I remove a food item?
  phrasing_ops: 15
  slug: tandoor-food-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Food Inherit Field API from Tandoor Recipes — 2 operation(s) for food inherit field.
  name: Tandoor Recipes Food Inherit Field API
  phrasing_intents:
  - id: apiFoodInheritFieldList
    intent: List food inherit fields
    question: Which fields are inherited by food items?
  - id: apiFoodInheritFieldRetrieve
    intent: Get a food inherit field
    question: How do I look up one food inherit field by id?
  phrasing_ops: 2
  slug: tandoor-food-inherit-field-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Get External File Link API from Tandoor Recipes — 1 operation(s) for get external file link.
  name: Tandoor Recipes Get External File Link API
  phrasing_intents:
  - id: apiGetExternalFileLinkRetrieve
    intent: Get a link to an external file
    question: How do I get a download link for an external file?
  phrasing_ops: 1
  slug: tandoor-get-external-file-link-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Get Recipe File API from Tandoor Recipes — 1 operation(s) for get recipe file.
  name: Tandoor Recipes Get Recipe File API
  phrasing_intents:
  - id: apiGetRecipeFileRetrieve
    intent: Get a recipe file
    question: How do I download the file for a recipe?
  phrasing_ops: 1
  slug: tandoor-get-recipe-file-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Group API from Tandoor Recipes — 2 operation(s) for group.
  name: Tandoor Recipes Group API
  phrasing_intents:
  - id: apiGroupList
    intent: List API groups
    question: Which API groups are available?
  - id: apiGroupRetrieve
    intent: Get an API group
    question: How do I look up one API group by ID?
  phrasing_ops: 2
  slug: tandoor-group-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Household API from Tandoor Recipes — 2 operation(s) for household.
  name: Tandoor Recipes Household API
  phrasing_intents:
  - id: apiHouseholdList
    intent: List my households
    question: Which households have I set up?
  - id: apiHouseholdCreate
    intent: Create a household
    question: How do I add a new household?
  - id: apiHouseholdRetrieve
    intent: Get a household
    question: What are the details of one household?
  - id: apiHouseholdUpdate
    intent: Replace a household's details
    question: How do I overwrite a household's name and dates?
  - id: apiHouseholdPartialUpdate
    intent: Rename or update a household
    question: Can I rename a household without resending the dates?
  - id: apiHouseholdDestroy
    intent: Delete a household
    question: How do I delete a household?
  phrasing_ops: 6
  slug: tandoor-household-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Import API from Tandoor Recipes — 1 operation(s) for import.
  name: Tandoor Recipes Import API
  phrasing_intents:
  - id: apiImportCreate
    intent: Import a recipe for AI processing
    question: How do I send a recipe to Tandoor for AI processing?
  phrasing_ops: 1
  slug: tandoor-import-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Import Log API from Tandoor Recipes — 2 operation(s) for import log.
  name: Tandoor Recipes Import Log API
  phrasing_intents:
  - id: apiImportLogList
    intent: List import log entries
    question: How do I see the recipe import logs?
  - id: apiImportLogCreate
    intent: Log a recipe import
    question: How do I record that a recipe import finished?
  - id: apiImportLogRetrieve
    intent: Get one import log entry
    question: How do I read a single import log entry?
  - id: apiImportLogUpdate
    intent: Replace an import log entry
    question: How do I overwrite an import log entry completely?
  - id: apiImportLogPartialUpdate
    intent: Update fields of an import log
    question: How do I change just the status of an import log?
  - id: apiImportLogDestroy
    intent: Delete an import log entry
    question: How do I delete an import log entry?
  phrasing_ops: 6
  slug: tandoor-import-log-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Import Open Data API from Tandoor Recipes — 1 operation(s) for import open data.
  name: Tandoor Recipes Import Open Data API
  phrasing_intents:
  - id: apiImportOpenDataRetrieve
    intent: List open data import versions
    question: Which versions of open data are available to import?
  - id: apiImportOpenDataCreate
    intent: Import open data for a version
    question: How do I import open data for a specific version?
  phrasing_ops: 2
  slug: tandoor-import-open-data-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Ingredient API from Tandoor Recipes — 2 operation(s) for ingredient.
  name: Tandoor Recipes Ingredient API
  phrasing_intents:
  - id: apiIngredientList
    intent: List ingredients in a recipe
    question: Which ingredients go into a particular recipe?
  - id: apiIngredientCreate
    intent: Add an ingredient to a recipe
    question: How do I add a new ingredient to a recipe?
  - id: apiIngredientRetrieve
    intent: Get an ingredient
    question: What amount and unit does a specific ingredient have?
  - id: apiIngredientUpdate
    intent: Replace an ingredient
    question: How do I overwrite an ingredient's amount and unit?
  - id: apiIngredientPartialUpdate
    intent: Edit part of an ingredient
    question: Can I change just the note on an ingredient?
  - id: apiIngredientDestroy
    intent: Delete an ingredient
    question: How do I remove an ingredient from a recipe?
  phrasing_ops: 6
  slug: tandoor-ingredient-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Ingredient Parser API from Tandoor Recipes — 1 operation(s) for ingredient parser.
  name: Tandoor Recipes Ingredient Parser API
  phrasing_intents:
  - id: apiIngredientParserPostCreate
    intent: Parse an ingredient list
    question: How do I parse a recipe ingredient list into structured ingredients?
  phrasing_ops: 1
  slug: tandoor-ingredient-parser-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Inventory Entry API from Tandoor Recipes — 5 operation(s) for inventory entry.
  name: Tandoor Recipes Inventory Entry API
  phrasing_intents:
  - id: apiInventoryEntryList
    intent: List inventory entries
    question: Which ingredients are in a given food code's inventory entries?
  - id: apiInventoryEntryCreate
    intent: Add an inventory entry
    question: How do I record a new ingredient stock entry?
  - id: apiInventoryEntryRetrieve
    intent: Get an inventory entry
    question: What amount and expiry does a specific inventory entry have?
  - id: apiInventoryEntryUpdate
    intent: Replace an inventory entry
    question: How do I overwrite an entire inventory entry with new values?
  - id: apiInventoryEntryPartialUpdate
    intent: Change some fields of an entry
    question: Can I change just the amount or expiry on an inventory entry?
  - id: apiInventoryEntryDestroy
    intent: Delete an inventory entry
    question: How do I remove an ingredient stock entry?
  - id: apiInventoryEntryCascadingList
    intent: List entries that would be deleted with this one
    question: Which inventory entries would be deleted if I remove this entry?
  - id: apiInventoryEntryNullingList
    intent: List entries that would lose a reference
    question: Which entries would lose their reference to this entry when it's deleted?
  phrasing_ops: 9
  slug: tandoor-inventory-entry-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Inventory Location API from Tandoor Recipes — 5 operation(s) for inventory location.
  name: Tandoor Recipes Inventory Location API
  phrasing_intents:
  - id: apiInventoryLocationList
    intent: List inventory locations
    question: What inventory locations exist in my household?
  - id: apiInventoryLocationCreate
    intent: Create an inventory location
    question: How do I add a new freezer location to my inventory?
  - id: apiInventoryLocationRetrieve
    intent: Get an inventory location
    question: What are the details of one inventory location?
  - id: apiInventoryLocationUpdate
    intent: Replace an inventory location
    question: How do I rename an existing inventory location?
  - id: apiInventoryLocationPartialUpdate
    intent: Rename or toggle an inventory location
    question: Can I rename an inventory location without resending the whole object?
  - id: apiInventoryLocationDestroy
    intent: Delete an inventory location
    question: How do I remove an inventory location?
  - id: apiInventoryLocationCascadingList
    intent: List what would be deleted when deleting a location
    question: What would be deleted if I removed this inventory location?
  - id: apiInventoryLocationNullingList
    intent: List what would lose a reference when deleting a location
    question: Which inventory items would lose their location reference if I delete this location?
  phrasing_ops: 9
  slug: tandoor-inventory-location-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Inventory Log API from Tandoor Recipes — 2 operation(s) for inventory log.
  name: Tandoor Recipes Inventory Log API
  phrasing_intents:
  - id: apiInventoryLogList
    intent: List inventory log entries
    question: How do I see the inventory log entries for a food item?
  - id: apiInventoryLogRetrieve
    intent: Get an inventory log entry
    question: What does one inventory log entry record?
  phrasing_ops: 2
  slug: tandoor-inventory-log-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Invite Link API from Tandoor Recipes — 2 operation(s) for invite link.
  name: Tandoor Recipes Invite Link API
  phrasing_intents:
  - id: apiInviteLinkList
    intent: List invite links
    question: Which invite links have been created for my team?
  - id: apiInviteLinkCreate
    intent: Create an invite link
    question: How do I create a new invite link for a household?
  - id: apiInviteLinkRetrieve
    intent: Get an invite link
    question: Has a specific invite link been used yet?
  - id: apiInviteLinkUpdate
    intent: Replace an invite link
    question: How do I overwrite an existing invite link with new details?
  - id: apiInviteLinkPartialUpdate
    intent: Edit fields on an invite link
    question: Can I mark an invite link as sent without replacing it?
  - id: apiInviteLinkDestroy
    intent: Delete an invite link
    question: How do I revoke an invite link so it can't be used?
  phrasing_ops: 6
  slug: tandoor-invite-link-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Keyword API from Tandoor Recipes — 7 operation(s) for keyword.
  name: Tandoor Recipes Keyword API
  phrasing_intents:
  - id: apiKeywordList
    intent: List keyword categories
    question: What keyword categories are available in the taxonomy?
  - id: apiKeywordCreate
    intent: Create a keyword category
    question: How do I add a new keyword category under a parent?
  - id: apiKeywordRetrieve
    intent: Get a keyword category
    question: What label and parent does a keyword category have?
  - id: apiKeywordUpdate
    intent: Replace a keyword category
    question: How do I overwrite a keyword category's label and parent?
  - id: apiKeywordPartialUpdate
    intent: Update a keyword category's fields
    question: Can I change just a keyword category's label or description?
  - id: apiKeywordDestroy
    intent: Delete a keyword category
    question: How do I delete a keyword category?
  - id: apiKeywordCascadingList
    intent: List items deleted when a keyword is removed
    question: What will be deleted if I remove a keyword category?
  - id: apiKeywordMergeUpdate
    intent: Merge a keyword into another
    question: How do I merge a keyword into a target keyword?
  phrasing_ops: 11
  slug: tandoor-keyword-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Localization API from Tandoor Recipes — 1 operation(s) for localization.
  name: Tandoor Recipes Localization API
  phrasing_intents:
  - id: apiLocalizationList
    intent: List localization settings
    question: What localization settings are configured for my account?
  phrasing_ops: 1
  slug: tandoor-localization-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Meal Plan API from Tandoor Recipes — 3 operation(s) for meal plan.
  name: Tandoor Recipes Meal Plan API
  phrasing_intents:
  - id: apiMealPlanList
    intent: List meal plans
    question: Which meal plans are scheduled for a given date range?
  - id: apiMealPlanCreate
    intent: Create a meal plan
    question: How do I schedule a new meal plan for a number of servings?
  - id: apiMealPlanRetrieve
    intent: Get a meal plan
    question: What recipes and servings are in a specific meal plan?
  - id: apiMealPlanUpdate
    intent: Replace a meal plan
    question: How do I overwrite an existing meal plan with a new recipe and servings?
  - id: apiMealPlanPartialUpdate
    intent: Edit fields of a meal plan
    question: Can I change just the note on a meal plan without resending everything?
  - id: apiMealPlanDestroy
    intent: Delete a meal plan
    question: How do I delete a meal plan I no longer need?
  - id: apiMealPlanIcalRetrieve
    intent: Export meal plans as iCalendar
    question: Can I export my meal plans as an iCalendar file?
  phrasing_ops: 7
  slug: tandoor-meal-plan-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Meal Type API from Tandoor Recipes — 5 operation(s) for meal type.
  name: Tandoor Recipes Meal Type API
  phrasing_intents:
  - id: apiMealTypeList
    intent: List meal types
    question: What meal types have I created?
  - id: apiMealTypeCreate
    intent: Create a meal type
    question: How do I add a new meal type?
  - id: apiMealTypeRetrieve
    intent: Get a meal type
    question: What time and color does a meal type have?
  - id: apiMealTypeUpdate
    intent: Replace a meal type
    question: How do I overwrite a meal type's name and time?
  - id: apiMealTypePartialUpdate
    intent: Change a meal type's name or time
    question: Can I rename a meal type without resending everything?
  - id: apiMealTypeDestroy
    intent: Delete a meal type
    question: How do I delete a meal type?
  - id: apiMealTypeCascadingList
    intent: List meal types that would be deleted with one
    question: What would be deleted if I removed a meal type?
  - id: apiMealTypeNullingList
    intent: List meal types that would lose a reference
    question: Which meal types would have their reference removed if I delete one?
  phrasing_ops: 9
  slug: tandoor-meal-type-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Open Data Category API from Tandoor Recipes — 2 operation(s) for open data category.
  name: Tandoor Recipes Open Data Category API
  phrasing_intents:
  - id: apiOpenDataCategoryList
    intent: List open data categories
    question: What open data categories are available for my data?
  - id: apiOpenDataCategoryCreate
    intent: Create an open data category
    question: How do I add a new category to the open data catalog?
  - id: apiOpenDataCategoryRetrieve
    intent: Get an open data category
    question: What are the details of one open data category?
  - id: apiOpenDataCategoryUpdate
    intent: Replace an open data category
    question: How do I overwrite an open data category's name and slug?
  - id: apiOpenDataCategoryPartialUpdate
    intent: Rename or relabel an open data category
    question: Can I change just the name of an open data category?
  - id: apiOpenDataCategoryDestroy
    intent: Delete an open data category
    question: How do I remove an open data category from the catalog?
  phrasing_ops: 6
  slug: tandoor-open-data-category-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Open Data Conversion API from Tandoor Recipes — 2 operation(s) for open data conversion.
  name: Tandoor Recipes Open Data Conversion API
  phrasing_intents:
  - id: apiOpenDataConversionList
    intent: List open data conversion records
    question: Which food conversions are stored in the open data conversion table?
  - id: apiOpenDataConversionCreate
    intent: Create an open data conversion record
    question: How do I add a new food conversion record to the open data table?
  - id: apiOpenDataConversionRetrieve
    intent: Get an open data conversion record
    question: What base and converted amounts does a specific open data conversion hold?
  - id: apiOpenDataConversionUpdate
    intent: Replace an open data conversion record
    question: How do I overwrite a food conversion record with new values?
  - id: apiOpenDataConversionPartialUpdate
    intent: Edit fields of an open data conversion
    question: Can I change just the converted amount of a food conversion?
  - id: apiOpenDataConversionDestroy
    intent: Delete an open data conversion record
    question: How do I remove a food conversion record from the open data table?
  phrasing_ops: 6
  slug: tandoor-open-data-conversion-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Open Data FDC API from Tandoor Recipes — 1 operation(s) for open data fdc.
  name: Tandoor Recipes Open Data FDC API
  phrasing_intents:
  - id: apiOpenDataFDCRetrieve
    intent: Get a food data code record
    question: What does a given food data code record contain?
  phrasing_ops: 1
  slug: tandoor-open-data-fdc-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Open Data Food API from Tandoor Recipes — 3 operation(s) for open data food.
  name: Tandoor Recipes Open Data Food API
  phrasing_intents:
  - id: apiOpenDataFoodList
    intent: List food items in the open data food catalog
    question: Which foods are in the open data food catalog?
  - id: apiOpenDataFoodCreate
    intent: Add a food item to the open data catalog
    question: How do I add a new food item to the open data food catalog?
  - id: apiOpenDataFoodRetrieve
    intent: Get a food item from the open data catalog
    question: How do I look up one food item by id?
  - id: apiOpenDataFoodUpdate
    intent: Replace a food item in the open data catalog
    question: How do I overwrite a food item's whole record in the catalog?
  - id: apiOpenDataFoodPartialUpdate
    intent: Edit fields of a food item
    question: Can I change just the unit of a food item without resending everything?
  - id: apiOpenDataFoodDestroy
    intent: Delete a food item from the open data catalog
    question: How do I remove a food item from the open data food catalog?
  - id: apiOpenDataFoodFdcCreate
    intent: Pull full food data from the FDC API
    question: How do I fill a food item's properties with data from the FDC API?
  phrasing_ops: 7
  slug: tandoor-open-data-food-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Open Data Property API from Tandoor Recipes — 2 operation(s) for open data property.
  name: Tandoor Recipes Open Data Property API
  phrasing_intents:
  - id: apiOpenDataPropertyList
    intent: List open data properties
    question: Which food properties are published in the open data feed?
  - id: apiOpenDataPropertyCreate
    intent: Create an open data property
    question: How do I add a new food property to the open data feed?
  - id: apiOpenDataPropertyRetrieve
    intent: Get an open data property
    question: What unit and FDC ID does a particular open data property have?
  - id: apiOpenDataPropertyUpdate
    intent: Replace an open data property
    question: How do I overwrite an existing food property record in the open data feed?
  - id: apiOpenDataPropertyPartialUpdate
    intent: Edit an open data property
    question: Can I change just the unit of a food property without resending everything?
  - id: apiOpenDataPropertyDestroy
    intent: Delete an open data property
    question: How do I remove a food property from the open data feed?
  phrasing_ops: 6
  slug: tandoor-open-data-property-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Open Data Stats API from Tandoor Recipes — 1 operation(s) for open data stats.
  name: Tandoor Recipes Open Data Stats API
  phrasing_intents:
  - id: apiOpenDataStatsRetrieve
    intent: Get open data statistics
    question: What open data statistics are available?
  phrasing_ops: 1
  slug: tandoor-open-data-stats-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Open Data Store API from Tandoor Recipes — 2 operation(s) for open data store.
  name: Tandoor Recipes Open Data Store API
  phrasing_intents:
  - id: apiOpenDataStoreList
    intent: List open data stores
    question: Which open data stores have been created?
  - id: apiOpenDataStoreCreate
    intent: Create an open data store
    question: How do I create a new open data store?
  - id: apiOpenDataStoreRetrieve
    intent: Get an open data store
    question: What category and slug does a given open data store have?
  - id: apiOpenDataStoreUpdate
    intent: Replace an open data store
    question: How do I overwrite an open data store's name and category?
  - id: apiOpenDataStorePartialUpdate
    intent: Edit an open data store
    question: Can I change just the comment on an open data store?
  - id: apiOpenDataStoreDestroy
    intent: Delete an open data store
    question: How do I delete an open data store?
  phrasing_ops: 6
  slug: tandoor-open-data-store-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Open Data Unit API from Tandoor Recipes — 2 operation(s) for open data unit.
  name: Tandoor Recipes Open Data Unit API
  phrasing_intents:
  - id: apiOpenDataUnitList
    intent: List measurement units
    question: What units of measure are defined in the open data unit catalog?
  - id: apiOpenDataUnitCreate
    intent: Create a measurement unit
    question: How do I add a new unit of measure to the catalog?
  - id: apiOpenDataUnitRetrieve
    intent: Get a measurement unit
    question: What base unit and type does a given unit have?
  - id: apiOpenDataUnitUpdate
    intent: Replace a measurement unit
    question: How do I fully replace an existing unit definition?
  - id: apiOpenDataUnitPartialUpdate
    intent: Rename or relabel a measurement unit
    question: Can I change just the plural name of a unit?
  - id: apiOpenDataUnitDestroy
    intent: Delete a measurement unit
    question: How do I remove a unit from the catalog?
  phrasing_ops: 6
  slug: tandoor-open-data-unit-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Open Data Version API from Tandoor Recipes — 2 operation(s) for open data version.
  name: Tandoor Recipes Open Data Version API
  phrasing_intents:
  - id: apiOpenDataVersionList
    intent: List open data versions
    question: What open data versions are available to publish?
  - id: apiOpenDataVersionCreate
    intent: Create an open data version
    question: How do I register a new version of open data?
  - id: apiOpenDataVersionRetrieve
    intent: Get an open data version
    question: What name and code does a particular open data version have?
  - id: apiOpenDataVersionUpdate
    intent: Replace an open data version
    question: How do I overwrite an open data version's name and code?
  - id: apiOpenDataVersionPartialUpdate
    intent: Edit an open data version
    question: Can I change just the comment on an open data version?
  - id: apiOpenDataVersionDestroy
    intent: Delete an open data version
    question: How do I delete an open data version?
  phrasing_ops: 6
  slug: tandoor-open-data-version-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Property API from Tandoor Recipes — 2 operation(s) for property.
  name: Tandoor Recipes Property API
  phrasing_intents:
  - id: apiPropertyList
    intent: List properties
    question: What properties are listed in the property database?
  - id: apiPropertyCreate
    intent: Create a property
    question: How do I add a new property with an amount and type?
  - id: apiPropertyRetrieve
    intent: Get a property
    question: How do I look up one property by id?
  - id: apiPropertyUpdate
    intent: Replace a property's amount and type
    question: How do I overwrite a property's amount and type?
  - id: apiPropertyPartialUpdate
    intent: Change a property's amount or type
    question: Can I change just the amount of a property?
  - id: apiPropertyDestroy
    intent: Delete a property
    question: How do I delete a property?
  phrasing_ops: 6
  slug: tandoor-property-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Property Type API from Tandoor Recipes — 5 operation(s) for property type.
  name: Tandoor Recipes Property Type API
  phrasing_intents:
  - id: apiPropertyTypeList
    intent: List property types
    question: What property types are available for a given category?
  - id: apiPropertyTypeCreate
    intent: Create a property type
    question: How do I add a new property type with its own unit of measure?
  - id: apiPropertyTypeRetrieve
    intent: Get a property type
    question: What unit and description does a specific property type have?
  - id: apiPropertyTypeUpdate
    intent: Replace a property type
    question: How do I overwrite a property type's name and unit in one call?
  - id: apiPropertyTypePartialUpdate
    intent: Rename or reorder a property type
    question: Can I change just the name of a property type without resending the rest?
  - id: apiPropertyTypeDestroy
    intent: Delete a property type
    question: How do I delete a property type?
  - id: apiPropertyTypeCascadingList
    intent: List objects deleted when a property type is removed
    question: Which objects will be deleted if I remove this property type?
  - id: apiPropertyTypeNullingList
    intent: List objects that lose a property type
    question: What happens to objects that reference a property type when it is deleted?
  phrasing_ops: 9
  slug: tandoor-property-type-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Recipe API from Tandoor Recipes — 12 operation(s) for recipe.
  name: Tandoor Recipes Recipe API
  phrasing_intents:
  - id: apiRecipeList
    intent: Find recipes by keyword, food or rating
    question: Which recipes use a particular ingredient?
  - id: apiRecipeCreate
    intent: Create a new recipe
    question: How do I add a new recipe with its ingredients and steps?
  - id: apiRecipeRetrieve
    intent: Get one recipe
    question: How do I view a single recipe's details?
  - id: apiRecipeUpdate
    intent: Replace a recipe's full details
    question: How do I overwrite every field of an existing recipe?
  - id: apiRecipePartialUpdate
    intent: Change selected fields of a recipe
    question: How do I change just the description of a recipe?
  - id: apiRecipeDestroy
    intent: Delete a recipe
    question: How do I permanently delete a recipe?
  - id: apiRecipeAipropertiesCreate
    intent: Save AI-assisted properties for a recipe
    question: How do I save a recipe's AI-generated properties?
  - id: apiRecipeCascadingList
    intent: List objects deleted when a recipe is removed
    question: What will be deleted if I remove this recipe?
  phrasing_ops: 16
  slug: tandoor-recipe-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Recipe Book API from Tandoor Recipes — 5 operation(s) for recipe book.
  name: Tandoor Recipes Recipe Book API
  phrasing_intents:
  - id: apiRecipeBookList
    intent: List recipe books
    question: What recipe books have been shared with me?
  - id: apiRecipeBookCreate
    intent: Create a recipe book
    question: How do I create a recipe book that is shared with others?
  - id: apiRecipeBookRetrieve
    intent: Get a recipe book
    question: What filter and sort order does a particular recipe book use?
  - id: apiRecipeBookUpdate
    intent: Replace a recipe book
    question: How do I overwrite a recipe book's name and filter?
  - id: apiRecipeBookPartialUpdate
    intent: Change a recipe book's name or filter
    question: Can I rename a recipe book without resending everything?
  - id: apiRecipeBookDestroy
    intent: Delete a recipe book
    question: How do I delete a recipe book?
  - id: apiRecipeBookCascadingList
    intent: List objects deleted when a recipe book is deleted
    question: Which objects will be deleted when I remove this recipe book?
  - id: apiRecipeBookNullingList
    intent: List objects that lose a reference to a recipe book
    question: What happens to objects that point to a recipe book I delete?
  phrasing_ops: 9
  slug: tandoor-recipe-book-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Recipe Book Entry API from Tandoor Recipes — 2 operation(s) for recipe book entry.
  name: Tandoor Recipes Recipe Book Entry API
  phrasing_intents:
  - id: apiRecipeBookEntryList
    intent: List recipe book entries
    question: Which recipes are in a particular recipe book?
  - id: apiRecipeBookEntryCreate
    intent: Add a recipe to a book
    question: How do I add a recipe to a recipe book?
  - id: apiRecipeBookEntryRetrieve
    intent: Get a recipe book entry
    question: What notes are saved in a recipe book entry?
  - id: apiRecipeBookEntryUpdate
    intent: Replace a recipe book entry
    question: How do I overwrite a recipe book entry entirely?
  - id: apiRecipeBookEntryPartialUpdate
    intent: Edit notes in a recipe book entry
    question: Can I change just the notes on a recipe book entry?
  - id: apiRecipeBookEntryDestroy
    intent: Delete a recipe book entry
    question: How do I remove a recipe from a book?
  phrasing_ops: 6
  slug: tandoor-recipe-book-entry-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Recipe From Source API from Tandoor Recipes — 1 operation(s) for recipe from source.
  name: Tandoor Recipes Recipe From Source API
  phrasing_intents:
  - id: apiRecipeFromSourceCreate
    intent: Import a recipe from a URL or source
    question: How do I import a recipe from a website URL?
  phrasing_ops: 1
  slug: tandoor-recipe-from-source-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Recipe Import API from Tandoor Recipes — 4 operation(s) for recipe import.
  name: Tandoor Recipes Recipe Import API
  phrasing_intents:
  - id: apiRecipeImportList
    intent: List recipe import jobs
    question: Which recipe import jobs have I created?
  - id: apiRecipeImportCreate
    intent: Create a recipe import job
    question: How do I start importing recipes into a storage?
  - id: apiRecipeImportRetrieve
    intent: Get a recipe import job
    question: What storage and file path does a recipe import job use?
  - id: apiRecipeImportUpdate
    intent: Replace a recipe import job
    question: Can I overwrite a recipe import job's name and storage?
  - id: apiRecipeImportPartialUpdate
    intent: Update fields of a recipe import job
    question: Can I change just the name of a recipe import job?
  - id: apiRecipeImportDestroy
    intent: Delete a recipe import job
    question: How do I delete a recipe import job?
  - id: apiRecipeImportImportRecipeCreate
    intent: Import a recipe into a recipe import job
    question: How do I import a single recipe into an existing recipe import job?
  - id: apiRecipeImportImportAllCreate
    intent: Import all recipes into a recipe import job
    question: Can I import every recipe into a recipe import job at once?
  phrasing_ops: 8
  slug: tandoor-recipe-import-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Reset Food Inheritance API from Tandoor Recipes — 1 operation(s) for reset food inheritance.
  name: Tandoor Recipes Reset Food Inheritance API
  phrasing_intents:
  - id: apiResetFoodInheritanceCreate
    intent: Reset food inheritance from the API
    question: How do I reset food inheritance through the API?
  phrasing_ops: 1
  slug: tandoor-reset-food-inheritance-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Search Fields API from Tandoor Recipes — 2 operation(s) for search fields.
  name: Tandoor Recipes Search Fields API
  phrasing_intents:
  - id: apiSearchFieldsList
    intent: List search fields
    question: Which search fields are available for queries?
  - id: apiSearchFieldsRetrieve
    intent: Get one search field
    question: What does a single search field contain?
  phrasing_ops: 2
  slug: tandoor-search-fields-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Search Preference API from Tandoor Recipes — 2 operation(s) for search preference.
  name: Tandoor Recipes Search Preference API
  phrasing_intents:
  - id: apiSearchPreferenceList
    intent: List search preferences
    question: Which search preferences are stored for my users?
  - id: apiSearchPreferenceRetrieve
    intent: Get a user's search preference
    question: What search preference does a particular user have?
  - id: apiSearchPreferencePartialUpdate
    intent: Update a user's search preference
    question: How do I change a user's search preference?
  phrasing_ops: 3
  slug: tandoor-search-preference-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Server Settings API from Tandoor Recipes — 1 operation(s) for server settings.
  name: Tandoor Recipes Server Settings API
  phrasing_intents:
  - id: apiServerSettingsCurrentRetrieve
    intent: Get the current server settings
    question: What server settings are currently in effect?
  phrasing_ops: 1
  slug: tandoor-server-settings-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Share Link API from Tandoor Recipes — 1 operation(s) for share link.
  name: Tandoor Recipes Share Link API
  phrasing_intents:
  - id: apiShareLinkRetrieve
    intent: Get a share link
    question: How do I look up a share link by id?
  phrasing_ops: 1
  slug: tandoor-share-link-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Shopping List API from Tandoor Recipes — 5 operation(s) for shopping list.
  name: Tandoor Recipes Shopping List API
  phrasing_intents:
  - id: apiShoppingListList
    intent: List shopping lists
    question: What shopping lists do I have?
  - id: apiShoppingListCreate
    intent: Create a shopping list
    question: How do I create a new shopping list?
  - id: apiShoppingListRetrieve
    intent: Get a shopping list
    question: What are the details of one shopping list?
  - id: apiShoppingListUpdate
    intent: Replace a shopping list
    question: How do I overwrite a shopping list's name and color?
  - id: apiShoppingListPartialUpdate
    intent: Rename or recolor a shopping list
    question: Can I change just a shopping list's name?
  - id: apiShoppingListDestroy
    intent: Delete a shopping list
    question: How do I delete a shopping list?
  - id: apiShoppingListCascadingList
    intent: List items deleted when a shopping list is deleted
    question: What will be deleted if I delete a shopping list?
  - id: apiShoppingListNullingList
    intent: List objects removed when a shopping list is deleted
    question: Which objects get removed when a shopping list is deleted?
  phrasing_ops: 9
  slug: tandoor-shopping-list-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Shopping List Entry API from Tandoor Recipes — 3 operation(s) for shopping list entry.
  name: Tandoor Recipes Shopping List Entry API
  phrasing_intents:
  - id: apiShoppingListEntryList
    intent: List shopping list entries
    question: What's on my shopping list right now?
  - id: apiShoppingListEntryCreate
    intent: Add an item to the shopping list
    question: How do I add an ingredient to the shopping list?
  - id: apiShoppingListEntryRetrieve
    intent: Get a shopping list entry
    question: What are the details of one shopping list item?
  - id: apiShoppingListEntryUpdate
    intent: Replace a shopping list entry
    question: How do I overwrite a shopping list entry with new values?
  - id: apiShoppingListEntryPartialUpdate
    intent: Check off or edit a shopping list item
    question: How do I mark an item on the shopping list as checked?
  - id: apiShoppingListEntryDestroy
    intent: Remove a shopping list entry
    question: How do I remove an item from the shopping list?
  - id: apiShoppingListEntryBulkCreate
    intent: Add several items to the shopping list
    question: How do I add a batch of ingredients to the shopping list at once?
  phrasing_ops: 7
  slug: tandoor-shopping-list-entry-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Shopping List Recipe API from Tandoor Recipes — 3 operation(s) for shopping list recipe.
  name: Tandoor Recipes Shopping List Recipe API
  phrasing_intents:
  - id: apiShoppingListRecipeList
    intent: List shopping list recipes
    question: Which shopping list recipes are on a given meal plan?
  - id: apiShoppingListRecipeCreate
    intent: Create a shopping list recipe
    question: How do I generate a shopping list recipe from a recipe and meal plan?
  - id: apiShoppingListRecipeRetrieve
    intent: Get a shopping list recipe
    question: What ingredients and servings does a shopping list recipe contain?
  - id: apiShoppingListRecipeUpdate
    intent: Replace a shopping list recipe
    question: How do I overwrite a shopping list recipe with new ingredients?
  - id: apiShoppingListRecipePartialUpdate
    intent: Edit a shopping list recipe
    question: Can I change just the servings on a shopping list recipe?
  - id: apiShoppingListRecipeDestroy
    intent: Delete a shopping list recipe
    question: Can I delete a shopping list recipe?
  - id: apiShoppingListRecipeBulkCreateEntriesCreate
    intent: Add entries to a shopping list recipe
    question: How do I add several ingredients to a shopping list recipe at once?
  phrasing_ops: 7
  slug: tandoor-shopping-list-recipe-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Space API from Tandoor Recipes — 3 operation(s) for space.
  name: Tandoor Recipes Space API
  phrasing_intents:
  - id: apiSpaceList
    intent: List recipe spaces
    question: Which recipe spaces exist in my account?
  - id: apiSpaceCreate
    intent: Create a recipe space
    question: How do I create a new recipe space with a logo and theme?
  - id: apiSpaceRetrieve
    intent: Get a recipe space
    question: What are the settings of one recipe space?
  - id: apiSpaceUpdate
    intent: Replace a recipe space's settings
    question: How do I overwrite all settings of a recipe space at once?
  - id: apiSpacePartialUpdate
    intent: Update some settings of a recipe space
    question: Can I change just the theme or logo of a recipe space?
  - id: apiSpaceCurrentRetrieve
    intent: Get my current recipe space
    question: Which recipe space am I currently using?
  phrasing_ops: 6
  slug: tandoor-space-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Step API from Tandoor Recipes — 2 operation(s) for step.
  name: Tandoor Recipes Step API
  phrasing_intents:
  - id: apiStepList
    intent: List recipe steps
    question: What steps are in a recipe?
  - id: apiStepCreate
    intent: Add a step to a recipe
    question: How do I add a step to a recipe?
  - id: apiStepRetrieve
    intent: Get a recipe step
    question: What ingredients and instructions are in a step?
  - id: apiStepUpdate
    intent: Replace a recipe step
    question: How do I overwrite a step's ingredients and instructions?
  - id: apiStepPartialUpdate
    intent: Edit a recipe step
    question: Can I change just the time or order of a step?
  - id: apiStepDestroy
    intent: Delete a recipe step
    question: How do I remove a step from a recipe?
  phrasing_ops: 6
  slug: tandoor-step-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Storage API from Tandoor Recipes — 5 operation(s) for storage.
  name: Tandoor Recipes Storage API
  phrasing_intents:
  - id: apiStorageList
    intent: List storage accounts
    question: Which cloud storage accounts have I saved?
  - id: apiStorageCreate
    intent: Save a cloud storage account
    question: How do I add a Dropbox or Nextcloud account for file storage?
  - id: apiStorageRetrieve
    intent: Get a storage account
    question: What credentials are saved for one storage account?
  - id: apiStorageUpdate
    intent: Replace a storage account's credentials
    question: How do I overwrite the password on a saved storage account?
  - id: apiStoragePartialUpdate
    intent: Change a storage account's password
    question: How do I rotate the password on a saved storage account?
  - id: apiStorageDestroy
    intent: Delete a storage account
    question: How do I remove a saved storage account?
  - id: apiStorageCascadingList
    intent: List objects deleted when a storage account is deleted
    question: What will be deleted if I remove this storage account?
  - id: apiStorageNullingList
    intent: List objects that lose a storage reference
    question: Which objects lose their storage reference when a storage account is deleted?
  phrasing_ops: 9
  slug: tandoor-storage-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Supermarket API from Tandoor Recipes — 5 operation(s) for supermarket.
  name: Tandoor Recipes Supermarket API
  phrasing_intents:
  - id: apiSupermarketList
    intent: List supermarkets
    question: Which supermarkets are in the Tandoor open data catalog?
  - id: apiSupermarketCreate
    intent: Create a supermarket
    question: How do I add a new supermarket to the catalog?
  - id: apiSupermarketRetrieve
    intent: Get a supermarket
    question: What category and description does a particular supermarket have?
  - id: apiSupermarketUpdate
    intent: Replace a supermarket
    question: How do I overwrite a supermarket's name and category in one request?
  - id: apiSupermarketPartialUpdate
    intent: Edit a supermarket's fields
    question: Can I change just a supermarket's description without resending the rest?
  - id: apiSupermarketDestroy
    intent: Delete a supermarket
    question: How do I permanently remove a supermarket from the catalog?
  - id: apiSupermarketCascadingList
    intent: List objects deleted when a supermarket is removed
    question: Which objects will be deleted if I remove a supermarket?
  - id: apiSupermarketNullingList
    intent: List objects that lose a supermarket reference
    question: Which objects will lose their reference to a supermarket when it is deleted?
  phrasing_ops: 9
  slug: tandoor-supermarket-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Supermarket Category API from Tandoor Recipes — 6 operation(s) for supermarket category.
  name: Tandoor Recipes Supermarket Category API
  phrasing_intents:
  - id: apiSupermarketCategoryList
    intent: List supermarket categories
    question: Which categories are available for organizing supermarket products?
  - id: apiSupermarketCategoryCreate
    intent: Create a supermarket category
    question: How do I add a new category to organize products?
  - id: apiSupermarketCategoryRetrieve
    intent: Get a supermarket category
    question: What are the details of one supermarket category?
  - id: apiSupermarketCategoryUpdate
    intent: Replace a supermarket category
    question: How do I overwrite a category's name and description?
  - id: apiSupermarketCategoryPartialUpdate
    intent: Rename or relabel a supermarket category
    question: Can I rename a category without touching its other fields?
  - id: apiSupermarketCategoryDestroy
    intent: Delete a supermarket category
    question: How do I delete a category?
  - id: apiSupermarketCategoryCascadingList
    intent: List categories that would be deleted with this one
    question: Which categories would be deleted if I remove this category?
  - id: apiSupermarketCategoryMergeUpdate
    intent: Merge a category into another
    question: How do I merge one category into a target category?
  phrasing_ops: 10
  slug: tandoor-supermarket-category-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Supermarket Category Relation API from Tandoor Recipes — 2 operation(s) for supermarket category relation.
  name: Tandoor Recipes Supermarket Category Relation API
  phrasing_intents:
  - id: apiSupermarketCategoryRelationList
    intent: List supermarket-category relations
    question: Which supermarkets carry a given product category?
  - id: apiSupermarketCategoryRelationCreate
    intent: Link a category to a supermarket
    question: How do I add a new product category to a supermarket?
  - id: apiSupermarketCategoryRelationRetrieve
    intent: Get a supermarket-category relation
    question: What category and supermarket does a specific relation connect?
  - id: apiSupermarketCategoryRelationUpdate
    intent: Replace a supermarket-category relation
    question: How do I fully replace a category-to-supermarket link?
  - id: apiSupermarketCategoryRelationPartialUpdate
    intent: Reorder a supermarket-category relation
    question: Can I change just the order of a category relation without resending everything?
  - id: apiSupermarketCategoryRelationDestroy
    intent: Remove a supermarket-category relation
    question: How do I unlink a category from a supermarket?
  phrasing_ops: 6
  slug: tandoor-supermarket-category-relation-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Switch Active Space API from Tandoor Recipes — 1 operation(s) for switch active space.
  name: Tandoor Recipes Switch Active Space API
  phrasing_intents:
  - id: apiSwitchActiveSpaceRetrieve
    intent: Switch the active space
    question: How do I switch my active space to another one?
  phrasing_ops: 1
  slug: tandoor-switch-active-space-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Sync API from Tandoor Recipes — 6 operation(s) for sync.
  name: Tandoor Recipes Sync API
  phrasing_intents:
  - id: apiSyncList
    intent: List sync objects
    question: Which sync objects have been created?
  - id: apiSyncCreate
    intent: Create a sync object
    question: How do I create a new sync object?
  - id: apiSyncRetrieve
    intent: Get a sync object
    question: How do I look up one sync object?
  - id: apiSyncUpdate
    intent: Replace a sync object
    question: How do I overwrite an existing sync object?
  - id: apiSyncPartialUpdate
    intent: Activate or deactivate a sync
    question: How do I turn a sync on or off?
  - id: apiSyncDestroy
    intent: Delete a sync object
    question: How do I delete a sync object?
  - id: apiSyncCascadingList
    intent: List objects deleted when a sync is deleted
    question: Which objects would be deleted if I removed this sync?
  - id: apiSyncNullingList
    intent: List objects that lose a sync reference
    question: Which objects would lose their sync reference if I deleted this sync?
  phrasing_ops: 10
  slug: tandoor-sync-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Sync Log API from Tandoor Recipes — 2 operation(s) for sync log.
  name: Tandoor Recipes Sync Log API
  phrasing_intents:
  - id: apiSyncLogList
    intent: List API sync logs
    question: How many API requests has each user made to the sync endpoint?
  - id: apiSyncLogRetrieve
    intent: Get an API sync log entry
    question: What does one API sync log entry contain?
  phrasing_ops: 2
  slug: tandoor-sync-log-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Unit API from Tandoor Recipes — 6 operation(s) for unit.
  name: Tandoor Recipes Unit API
  phrasing_intents:
  - id: apiUnitList
    intent: List measurement units
    question: What units of measurement are defined in Tandoor?
  - id: apiUnitCreate
    intent: Create a measurement unit
    question: How do I add a new unit of measurement?
  - id: apiUnitRetrieve
    intent: Get a measurement unit
    question: What is the base unit and plural form of one unit?
  - id: apiUnitUpdate
    intent: Replace a measurement unit
    question: How do I overwrite a unit's name and base unit?
  - id: apiUnitPartialUpdate
    intent: Rename or re-describe a unit
    question: Can I change just a unit's name or description?
  - id: apiUnitDestroy
    intent: Delete a measurement unit
    question: How do I delete a unit of measurement?
  - id: apiUnitCascadingList
    intent: List objects that would be deleted with a unit
    question: What will be deleted if I remove this unit?
  - id: apiUnitMergeUpdate
    intent: Merge a unit into another
    question: How do I merge one unit into another?
  phrasing_ops: 10
  slug: tandoor-unit-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The Unit Conversion API from Tandoor Recipes — 2 operation(s) for unit conversion.
  name: Tandoor Recipes Unit Conversion API
  phrasing_intents:
  - id: apiUnitConversionList
    intent: List food unit conversions
    question: How do I convert grams of a spice into teaspoons for a recipe?
  - id: apiUnitConversionCreate
    intent: Add a food unit conversion
    question: How do I add a new grams-to-teaspoons conversion for a spice?
  - id: apiUnitConversionRetrieve
    intent: Get a food unit conversion
    question: What base and converted units does a specific conversion use?
  - id: apiUnitConversionUpdate
    intent: Replace a food unit conversion
    question: How do I overwrite a unit conversion with new base and converted amounts?
  - id: apiUnitConversionPartialUpdate
    intent: Change part of a food unit conversion
    question: Can I change only the converted amount of a unit conversion?
  - id: apiUnitConversionDestroy
    intent: Delete a food unit conversion
    question: How do I remove a unit conversion I no longer use?
  phrasing_ops: 6
  slug: tandoor-unit-conversion-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The User API from Tandoor Recipes — 2 operation(s) for user.
  name: Tandoor Recipes User API
  phrasing_intents:
  - id: apiUserList
    intent: List API users
    question: Which API users have made requests?
  - id: apiUserRetrieve
    intent: Get an API user
    question: How do I look up one API user by ID?
  - id: apiUserPartialUpdate
    intent: Update an API user
    question: Can I rename an API user without touching anything else?
  phrasing_ops: 3
  slug: tandoor-user-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The User File API from Tandoor Recipes — 5 operation(s) for user file.
  name: Tandoor Recipes User File API
  phrasing_intents:
  - id: apiUserFileList
    intent: List a user's files
    question: Which files has a user uploaded to Tandoor?
  - id: apiUserFileCreate
    intent: Upload a user file
    question: How do I upload a file for a user?
  - id: apiUserFileRetrieve
    intent: Get a user file
    question: How do I fetch one user file by ID?
  - id: apiUserFileUpdate
    intent: Replace a user file
    question: How do I overwrite a user file's details completely?
  - id: apiUserFilePartialUpdate
    intent: Rename or re-upload a user file
    question: How do I rename a user file without resending everything?
  - id: apiUserFileDestroy
    intent: Delete a user file
    question: How do I delete a user file?
  - id: apiUserFileCascadingList
    intent: List files deleted when a user file is removed
    question: Which files would be deleted if I delete this user file?
  - id: apiUserFileNullingList
    intent: List files that lose a user file reference
    question: Which files would lose their reference to this user file when it's deleted?
  phrasing_ops: 9
  slug: tandoor-user-file-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The User Preference API from Tandoor Recipes — 2 operation(s) for user preference.
  name: Tandoor Recipes User Preference API
  phrasing_intents:
  - id: apiUserPreferenceList
    intent: List user preferences
    question: What preferences are stored for a user?
  - id: apiUserPreferenceRetrieve
    intent: Get a user's preferences
    question: How do I read one user's preference settings?
  - id: apiUserPreferencePartialUpdate
    intent: Update a user's preferences
    question: How do I change a user's theme or default page?
  phrasing_ops: 3
  slug: tandoor-user-preference-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The User Space API from Tandoor Recipes — 4 operation(s) for user space.
  name: Tandoor Recipes User Space API
  phrasing_intents:
  - id: apiUserSpaceList
    intent: List user spaces
    question: Which user spaces exist in my account?
  - id: apiUserSpaceRetrieve
    intent: Get a user space
    question: What groups and household belong to a user space?
  - id: apiUserSpaceUpdate
    intent: Replace a user space
    question: How do I fully replace a user space's groups and household?
  - id: apiUserSpacePartialUpdate
    intent: Change some fields of a user space
    question: Can I deactivate a user space without replacing it?
  - id: apiUserSpaceDestroy
    intent: Delete a user space
    question: How do I delete a user space?
  - id: apiUserSpaceAllPersonalList
    intent: List my user spaces
    question: Which user spaces belong to me?
  - id: apiUserSpaceBatchUpdateUpdate
    intent: Update several user spaces at once
    question: Can I move a batch of user spaces into a household?
  phrasing_ops: 7
  slug: tandoor-user-space-api
- baseURL: https://app.tandoor.dev/api/
  baseurl_source: declared
  description: The View Log API from Tandoor Recipes — 2 operation(s) for view log.
  name: Tandoor Recipes View Log API
  phrasing_intents:
  - id: apiViewLogList
    intent: List view logs
    question: How many times has each recipe been viewed?
  - id: apiViewLogCreate
    intent: Log a recipe view
    question: How do I record that a user viewed a recipe?
  - id: apiViewLogRetrieve
    intent: Get a view log
    question: Can I look up one view log by its id?
  - id: apiViewLogUpdate
    intent: Replace a view log
    question: Can I overwrite a view log record entirely?
  - id: apiViewLogPartialUpdate
    intent: Edit a view log
    question: Can I change just the viewer on a view log?
  - id: apiViewLogDestroy
    intent: Delete a view log
    question: Can I delete a view log?
  phrasing_ops: 6
  slug: tandoor-view-log-api
artifact_total: 95
common:
- group: other
  href: https://artifacts.apis.io/tandoor/capabilities/tandoor-capability-edges.yml
  title: Tandoor Recipes Business Capability Map
  type: CapabilityMap
  url: capabilities/tandoor-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/tandoor/overlays/tandoor-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/tandoor-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/tandoor/security/tandoor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tandoor-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tandoor.dev
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.tandoor.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tandoor.dev/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tandoor.dev/install/docker/
- group: operate
  title: ''
  type: Support
  url: https://tandoor.dev/support/
- group: operate
  title: ''
  type: HelpCenter
  url: https://community.tandoor.dev/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TandoorRecipes
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/TandoorRecipes/recipes
- group: commercial
  title: ''
  type: Pricing
  url: https://tandoor.dev/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.tandoor.dev/accounts/signup/
- group: start
  title: ''
  type: Login
  url: https://app.tandoor.dev/accounts/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tandoor.dev/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tandoor.dev/privacy/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.tandoor.dev/status/tandoor
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/TandoorRecipes/recipes/releases
- group: operate
  href: https://artifacts.apis.io/tandoor/changelog/tandoor-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tandoor-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/TandoorRecipes/recipes/security/policy
- group: commercial
  href: https://artifacts.apis.io/tandoor/plans/tandoor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tandoor-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/tandoor/rate-limits/tandoor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tandoor-rate-limits.yml
- group: build
  href: https://artifacts.apis.io/tandoor/packages/tandoor-packages.yml
  title: ''
  type: Packages
  url: packages/tandoor-packages.yml
- group: design
  href: https://artifacts.apis.io/tandoor/lifecycle/tandoor-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/tandoor-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/tandoor/conformance/tandoor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tandoor-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tandoor/llms/tandoor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tandoor-llms.txt
- group: auth
  href: https://artifacts.apis.io/tandoor/authentication/tandoor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tandoor-authentication.yml
- group: design
  href: https://artifacts.apis.io/tandoor/conventions/tandoor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tandoor-conventions.yml
- group: design
  href: https://artifacts.apis.io/tandoor/data-model/tandoor-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tandoor-data-model.yml
- group: agent
  href: https://artifacts.apis.io/tandoor/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/tandoor/security/tandoor-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tandoor-vulnerability-disclosure.yml
- group: commercial
  href: https://artifacts.apis.io/tandoor/terms/tandoor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tandoor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tandoor/privacy/tandoor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tandoor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tandoor/eligibility/tandoor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tandoor-eligibility.yml
created: '2026-08-27'
description: Tandoor Recipes is an open-source, self-hostable recipe management, meal planning and shopping-list application built on Django and django-rest-framework, developed in Falkensee, Germany and offered both as freely self-hosted software (Docker, Kubernetes, Unraid, Synology, TrueNAS) and as a paid hosted service at app.tandoor.dev. Every feature of the product is driven by one REST API — recipes, steps, ingredients, foods, units, unit conversions, properties and nutrition, keywords, meal plans, meal types, shopping lists and shopping-list entries, supermarkets and supermarket category ordering, pantry inventory, recipe books, cook/view logs, spaces and households, user preferences, invite and share links, storage backends and external recipe sync, import/export of a dozen recipe formats, URL/image/PDF recipe scraping, an AI import and property-extraction pipeline routed through LiteLLM, and the Open Data food/unit/store reference database. The API is described by a live drf-spectacular
  OpenAPI 3.0.3 document served without authentication at /openapi/ on every instance, covering 244 paths and 462 operations across 244 component schemas, and it is the same contract the official Vue 3 frontend is generated against.
finops:
- has_sources: true
  method: derived
  name: Tandoor Recipes Finops
  primary_unit: subscription
  service_category: ''
  slug: tandoor-finops
  template: false
image: https://raw.githubusercontent.com/TandoorRecipes/recipes/develop/docs/logo_color.svg
layout: provider
modified: '2026-08-27'
name: Tandoor Recipes
nav: Providers
network: true
overview: 'Tandoor Recipes publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 84 APIs, including API Token Auth API, Access Token API, Ai Import API, and 81 more. Tagged areas include Recipes, Meal Planning, Food, Nutrition, and Shopping Lists.


  The Tandoor Recipes catalog on APIs.io includes 1 Spectral governance ruleset.


  Tandoor Recipes'' developer surface includes documentation, getting-started guide, support, pricing, signup flow, changelog, authentication, and 27 more developer resources.'
plans:
- name: Tandoor Recipes Plans Pricing
  plan_count: 5
  slug: tandoor-plans-pricing
- name: Tandoor Recipes Price Estimates
  plan_count: 0
  slug: tandoor-price-estimates
random_paper: 39
rate_limits:
- limit_count: 3
  name: Tandoor Recipes Rate Limits
  slug: tandoor-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Tandoor Recipes API Rules
  rule_count: 51
  severity_counts:
    error: 35
    hint: 0
    info: 4
    warn: 12
  slug: tandoor-rules
score:
  band: strong
  composite: 58.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.48
      facet: regulatory
      mean: 13.3
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 52.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.16
  coverage:
    artifact_dirs: 33
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 48.0
    developer_ergonomics: 48.3
    discoverability: 66.1
    operational_transparency: 71.4
  previous_composite: 58.2
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 84
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/tandoor/tandoor-2026-09-02T162516.png
security:
- kind: authentication
  name: Tandoor Recipes Authentication
  slug: tandoor-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Tandoor Recipes Domain Security
  slug: tandoor-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Tandoor Recipes Vulnerability Disclosure
  slug: tandoor-vulnerability-disclosure
  summary_line: disclosure policy published
skill_count: 3
skills:
- name: tandoor-import-recipe-from-url
  slug: tandoor-import-recipe-from-url
  url: https://artifacts.apis.io/tandoor/skills/tandoor-import-recipe-from-url.md
- name: tandoor-plan-meals-and-build-shopping-list
  slug: tandoor-plan-meals-and-build-shopping-list
  url: https://artifacts.apis.io/tandoor/skills/tandoor-plan-meals-and-build-shopping-list.md
- name: tandoor-safe-cleanup-foods-and-keywords
  slug: tandoor-safe-cleanup-foods-and-keywords
  url: https://artifacts.apis.io/tandoor/skills/tandoor-safe-cleanup-foods-and-keywords.md
slug: tandoor
tags:
- Recipes
- Meal Planning
- Food
- Nutrition
- Shopping Lists
- Open Source
- Self-Hosted
- Home Automation
- Django
- Open Data
website: https://tandoor.dev
---
