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
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 49
  human_in_the_loop: 0
  name: Pax8 Agentic Access
  operation_count: 102
  slug: pax8-agentic-access
  summary_line: 102 operations · 49 acting
api_count: 6
apis:
- baseURL: https://api.pax8.com/v1
  baseurl_source: declared
  description: The Access Token that allows access to the Pax8 API
  name: Pax8 Access Token API
  phrasing_intents:
  - id: createAccessToken
    intent: Get an access token for the Pax8 API
    question: How do I get an access token to call the Pax8 API?
  phrasing_ops: 1
  slug: pax8-access-token-api
- baseURL: https://api.pax8.com/v1
  baseurl_source: declared
  description: Companies represent the customers your organization serves through the Pax8 platform. Fetch a list of your company records, or a specific company by its companyId
  name: Pax8 Companies API
  phrasing_intents:
  - id: createCompany
    intent: Create a new partner company
    question: How do I add a new company to my partner account?
  - id: findCompanies
    intent: List my partner companies
    question: Which of my partner companies are in a certain city?
  - id: getCompaniesByCompanyId
    intent: Get a partner company
    question: What is the address and phone of one company?
  - id: updateCompany
    intent: Update a partner company
    question: How do I change a company's phone number?
  phrasing_ops: 4
  slug: pax8-companies-api
- baseURL: https://api.pax8.com/v1
  baseurl_source: declared
  description: Contacts represent the people who should be provided visibility into events such as provisioning
  name: Pax8 Contacts API
  phrasing_intents:
  - id: postCompaniesByCompanyIdContacts
    intent: Add a contact to a company
    question: How do I add a new person as a contact on a company account?
  - id: getCompaniesByCompanyIdContacts
    intent: List a company's contacts
    question: Who are the contacts set up on a company's account?
  - id: getCompaniesByCompanyIdContactsByContactId
    intent: Get one contact on a company
    question: What details are stored for a single contact on a company?
  - id: putCompaniesByCompanyIdContactsByContactId
    intent: Update a company contact
    question: How do I change an existing contact's email on a company account?
  - id: deleteCompaniesByCompanyIdContactsByContactId
    intent: Delete a company contact
    question: How do I remove a contact from a company account?
  phrasing_ops: 5
  slug: pax8-contacts-api
- baseURL: https://api.pax8.com/v1
  baseurl_source: declared
  description: The Invoices API from Pax8 — 4 operation(s) for invoices.
  name: Pax8 Invoices API
  phrasing_intents:
  - id: findPartnerInvoices
    intent: List partner invoices
    question: Which invoices have I sent to my customers?
  - id: getPartnerInvoice
    intent: Get a partner invoice
    question: What are the details of one partner invoice?
  - id: findPartnerInvoiceItems
    intent: List items on a partner invoice
    question: What line items make up a partner invoice?
  - id: findPartnerDraftInvoiceItems
    intent: List draft invoice items
    question: What charges are scheduled to go on my next invoice?
  phrasing_ops: 4
  slug: pax8-invoices-api
- baseURL: https://api.pax8.com
  baseurl_source: contract
  description: The Library attachments API from Pax8 — 3 operation(s) for library attachments.
  name: Pax8 Library attachments API
  phrasing_intents:
  - id: getLibraryAttachmentsMetadata
    intent: List quote library attachments
    question: What attachments are stored in the quote library?
  - id: uploadAttachmentToLibrary
    intent: Upload attachments to the quote library
    question: How do I add new files to the quote library?
  - id: updateLibraryAttachments
    intent: Update quote library attachments
    question: Can I update the attachments already in the quote library?
  - id: addQuoteAttachmentsToLibrary
    intent: Add existing quote attachments to the library
    question: Can I add attachments from a quote to the library?
  - id: deleteSingleLibraryAttachment
    intent: Delete a quote library attachment
    question: How do I remove a file from the quote library?
  - id: getLibraryAttachmentMetadata
    intent: Download a quote library attachment
    question: How do I download a file from the quote library?
  - id: replaceLibraryAttachment
    intent: Replace a quote library attachment
    question: How do I replace an existing file in the quote library?
  phrasing_ops: 7
  slug: pax8-library-attachments-api
- baseURL: https://api.pax8.com/v1
  baseurl_source: declared
  description: Orders describe your purchases of Pax8 products. Endpoints let you create new product orders and query past purchases
  name: Pax8 Orders API
  phrasing_intents:
  - id: findOrders
    intent: List orders
    question: What orders have I placed?
  - id: createOrder
    intent: Place an order
    question: How do I place an order for products?
  - id: findOrdersByOrderId
    intent: Get an order
    question: What are the details of one order?
  phrasing_ops: 3
  slug: pax8-orders-api
- baseURL: https://api.pax8.com
  baseurl_source: contract
  description: The Preference attachments API from Pax8 — 2 operation(s) for preference attachments.
  name: Pax8 Preference attachments API
  phrasing_intents:
  - id: uploadPreferencesAttachments
    intent: Upload attachments for quote preferences
    question: How do I attach documents to a quote preference?
  - id: deletePreferenceAttachment
    intent: Delete a quote preference attachment
    question: How do I remove an attachment from a quote preference?
  phrasing_ops: 2
  slug: pax8-preference-attachments-api
- baseURL: https://api.pax8.com/v1
  baseurl_source: declared
  description: The Products resource lets you fetch all the information required to complete an Order -- product descriptions, pricing, provisioning details, and the dependencies associated with each product
  name: Pax8 Products API
  phrasing_intents:
  - id: findAllProducts
    intent: List products available to sell
    question: Which products can I sell to my customers?
  - id: findProductByProductId
    intent: Get a product's description and details
    question: What does a particular product include?
  - id: findProvisionDetailsByProductId
    intent: Get provisioning details for a product
    question: What provisioning data does a product need?
  - id: findProductDependenciesByProductId
    intent: List dependencies of a product
    question: What else does a product depend on?
  - id: findPricingByProductId
    intent: Get pricing and partner cost for a product
    question: What does a product cost me as a partner?
  phrasing_ops: 5
  slug: pax8-products-api
- baseURL: https://api.pax8.com/v2
  baseurl_source: contract
  description: The Provision Attempts API from Pax8 — 3 operation(s) for provision attempts.
  name: Pax8 Provision Attempts API
  phrasing_intents:
  - id: getAllProvisionAttempts
    intent: List attempts on a provisioning request
    question: What attempts have been made on a provisioning request?
  - id: createAttemptForRequest
    intent: Record a provisioning attempt
    question: How do I log a provisioning attempt for a request?
  - id: getOneProvisionAttempt
    intent: Get one provisioning attempt
    question: What happened in a specific provisioning attempt?
  - id: getLatestProvisionAttempt
    intent: Get the latest provisioning attempt
    question: What was the most recent attempt on a provisioning request?
  phrasing_ops: 4
  slug: pax8-provision-attempts-api
- baseURL: https://api.pax8.com/v2
  baseurl_source: contract
  description: The Provision Details API from Pax8 — 3 operation(s) for provision details.
  name: Pax8 Provision Details API
  phrasing_intents:
  - id: getAllProvisionDetails
    intent: List all provisioning details for a request
    question: What provisioning steps were recorded for a provisioning request?
  - id: getOneProvisionDetail
    intent: Get one provisioning detail
    question: How do I read a single provisioning step for a request?
  - id: getLatestProvisionDetail
    intent: Get the latest provisioning detail
    question: What is the most recent provisioning step for a request?
  phrasing_ops: 3
  slug: pax8-provision-details-api
- baseURL: https://api.pax8.com/v2
  baseurl_source: contract
  description: The Provision Requests API from Pax8 — 3 operation(s) for provision requests.
  name: Pax8 Provision Requests API
  phrasing_intents:
  - id: getAllProvisionRequests
    intent: List all provisioning requests
    question: What provisioning requests have been submitted?
  - id: getOneProvisionRequest
    intent: Get one provisioning request
    question: How do I look up a single provisioning request by ID?
  - id: getAllUnfulfilledProvisionRequests
    intent: List provisioning requests still unfulfilled
    question: Which provisioning requests are still waiting to be fulfilled?
  phrasing_ops: 3
  slug: pax8-provision-requests-api
- baseURL: https://api.pax8.com/v2
  baseurl_source: contract
  description: The Provision Results API from Pax8 — 3 operation(s) for provision results.
  name: Pax8 Provision Results API
  phrasing_intents:
  - id: getAllProvisionResults
    intent: List provisioning results for an order
    question: What provisioning results have been recorded for an order?
  - id: createProvisionResult
    intent: Record a provisioning result
    question: How do I record that a provisioning attempt succeeded or failed?
  - id: getOneProvisionResult
    intent: Get one provisioning result
    question: What happened in a specific provisioning attempt?
  - id: getLatestProvisionResult
    intent: Get the latest provisioning result
    question: What was the outcome of the most recent provisioning attempt?
  phrasing_ops: 4
  slug: pax8-provision-results-api
- baseURL: https://api.pax8.com/v2
  baseurl_source: contract
  description: The Provisioners API from Pax8 — 5 operation(s) for provisioners.
  name: Pax8 Provisioners API
  phrasing_intents:
  - id: getAllWebhooksForProvisioner
    intent: List a provisioner's webhook configurations
    question: Which webhooks are configured for my provisioner?
  - id: createWebhookForProvisioner
    intent: Add a webhook to a provisioner
    question: How do I get provisioner events pushed to my own endpoint?
  - id: getAllProvisioners
    intent: List all provisioners
    question: Which provisioners are configured in my account?
  - id: getOneProvisioner
    intent: Get a provisioner
    question: What details are stored for one provisioner?
  - id: getOneWebhookForProvisioner
    intent: Get one webhook of a provisioner
    question: Can I fetch a single webhook configuration for a provisioner?
  - id: getLatestWebhookForProvisioner
    intent: Get the newest webhook of a provisioner
    question: Which webhook did a provisioner configure most recently?
  phrasing_ops: 6
  slug: pax8-provisioners-api
- baseURL: https://api.pax8.com/v2
  baseurl_source: contract
  description: The Provisioning Simulations API from Pax8 — 1 operation(s) for provisioning simulations.
  name: Pax8 Provisioning Simulations API
  phrasing_intents:
  - id: createOrderEvent
    intent: Simulate an order provisioning event
    question: Can I simulate a provisioning event for an order?
  phrasing_ops: 1
  slug: pax8-provisioning-simulations-api
- baseURL: https://api.pax8.com
  baseurl_source: contract
  description: The Quote access list API from Pax8 — 2 operation(s) for quote access list.
  name: Pax8 Quote access list API
  phrasing_intents:
  - id: getQuoteAccessList
    intent: List who a quote is shared with
    question: Who has been given access to a quote?
  - id: addQuoteAccessListEntry
    intent: Share a quote with recipients
    question: How do I share a quote with someone?
  - id: deleteQuoteShareEntry
    intent: Remove a recipient from a quote
    question: How do I stop sharing a quote with someone?
  phrasing_ops: 3
  slug: pax8-quote-access-list-api
- baseURL: https://api.pax8.com
  baseurl_source: contract
  description: The Quote attachments API from Pax8 — 3 operation(s) for quote attachments.
  name: Pax8 Quote attachments API
  phrasing_intents:
  - id: downloadAllAttachmentsAsZip
    intent: Download all attachments of a quote as a zip
    question: How do I download every attachment on a quote as one zip file?
  - id: uploadAttachmentToQuote
    intent: Upload attachments to a quote
    question: How do I attach files to a quote?
  - id: updateAttachmentsMetadata
    intent: Update the metadata of quote attachments
    question: Can I change the metadata of attachments already on a quote?
  - id: copyAttachmentsToQuoteFromLibrary
    intent: Copy a library document as an attachment to a quote
    question: Can I add a document from the library as an attachment on a quote?
  - id: deleteAttachment
    intent: Delete an attachment from a quote
    question: How do I remove an attachment from a quote?
  - id: getAttachmentMetadata
    intent: Download a single attachment from a quote
    question: How do I download one attachment from a quote?
  phrasing_ops: 6
  slug: pax8-quote-attachments-api
- baseURL: https://api.pax8.com
  baseurl_source: contract
  description: The Quote line items API from Pax8 — 3 operation(s) for quote line items.
  name: Pax8 Quote line items API
  phrasing_intents:
  - id: addLineItems
    intent: Add line items to a quote
    question: How do I add a new product line to a quote?
  - id: updateLineItems
    intent: Update line items on a quote
    question: How do I change the quantity or price on a line item in a quote?
  - id: bulkDeleteLineItems
    intent: Delete several line items from a quote
    question: Can I remove multiple line items from a quote in one request?
  - id: deleteLineItemById
    intent: Delete one line item from a quote
    question: How do I remove a single line item from a quote?
  phrasing_ops: 4
  slug: pax8-quote-line-items-api
- baseURL: https://api.pax8.com
  baseurl_source: contract
  description: The Quote preferences API from Pax8 — 1 operation(s) for quote preferences.
  name: Pax8 Quote preferences API
  phrasing_intents:
  - id: getQuotePreferences
    intent: Get my quote preferences
    question: What expiration days and intro message are set for my quotes?
  - id: persistQuotePreferences
    intent: Update my quote preferences
    question: How do I change how long quotes stay valid?
  phrasing_ops: 2
  slug: pax8-quote-preferences-api
- baseURL: https://api.pax8.com
  baseurl_source: contract
  description: The Quote sections API from Pax8 — 1 operation(s) for quote sections.
  name: Pax8 Quote sections API
  phrasing_intents:
  - id: getSections
    intent: List sections of a quote
    question: What sections are on a quote?
  - id: createSection
    intent: Add a section to a quote
    question: How do I add a section to organize line items on a quote?
  - id: updateSections
    intent: Replace all sections of a quote
    question: How do I replace every section on a quote at once?
  phrasing_ops: 3
  slug: pax8-quote-sections-api
- baseURL: https://api.pax8.com
  baseurl_source: contract
  description: The Quotes API from Pax8 — 3 operation(s) for quotes.
  name: Pax8 Quotes API
  phrasing_intents:
  - id: getQuotesList
    intent: List quotes
    question: Which quotes are still open for a client?
  - id: createQuote
    intent: Create a quote
    question: How do I create a new quote for a client?
  - id: deleteQuoteById
    intent: Delete a quote
    question: How do I delete a quote?
  - id: getQuoteById
    intent: Get a quote
    question: What are the details of one quote?
  - id: updateQuote
    intent: Update a quote
    question: How do I change the expiry date on a quote?
  - id: takeQuoteOwnership
    intent: Take ownership of a quote
    question: How do I claim a quote that belongs to someone else?
  phrasing_ops: 6
  slug: pax8-quotes-api
- baseURL: https://api.pax8.com/v1
  baseurl_source: declared
  description: Subscriptions describe terms of service, including price and the billing start/end dates for a specified product/company combination. Resources let you update, cancel, and fetch details of existing su
  name: Pax8 Subscriptions API
  phrasing_intents:
  - id: findSubscriptions
    intent: List subscriptions
    question: Which subscriptions are active for a given company?
  - id: findSubscriptionBySubscriptionId
    intent: Get a subscription
    question: What are the terms and status of one subscription?
  - id: updateSubscription
    intent: Update a subscription
    question: Can I change the quantity or price of an existing subscription?
  - id: deleteSubscriptionsBySubscriptionId
    intent: Cancel a subscription
    question: How do I cancel a subscription early?
  - id: findSubscriptionHistoryBySubscriptionId
    intent: Get a subscription's change history
    question: What changes have been made to a subscription over time?
  phrasing_ops: 5
  slug: pax8-subscriptions-api
- baseURL: https://api.pax8.com/api/v2
  baseurl_source: contract
  description: The Topic Definitions API from Pax8 — 1 operation(s) for topic definitions.
  name: Pax8 Topic Definitions API
  phrasing_intents:
  - id: getTopicDefinitions
    intent: List webhook topic definitions
    question: What webhook topics can I subscribe to and which conditions can I filter on?
  phrasing_ops: 1
  slug: pax8-topic-definitions-api
- baseURL: https://api.pax8.com/v2/usage
  baseurl_source: contract
  description: The Usage Lines API from Pax8 — 2 operation(s) for usage lines.
  name: Pax8 Usage Lines API
  phrasing_intents:
  - id: getUsageLines
    intent: Get usage lines for a billing period
    question: How do I pull usage lines for a subscription in a given billing period?
  - id: saveUsageLines
    intent: Save usage lines for a subscription
    question: How do I submit metered usage lines for a subscription's billing period?
  - id: saveUsageLinesWithAggregate
    intent: Save aggregated usage lines for a subscription
    question: Can I load partner quantity usage lines together with usage lines?
  phrasing_ops: 3
  slug: pax8-usage-lines-api
- baseURL: https://api.pax8.com/v1
  baseurl_source: declared
  description: The Usage Summaries API from Pax8 — 3 operation(s) for usage summaries.
  name: Pax8 Usage Summaries API
  phrasing_intents:
  - id: findSubscriptionUsageSummaries
    intent: List usage summaries for a subscription
    question: How do I see usage summaries for a subscription?
  - id: findSubscriptionUsageSummary
    intent: Get one usage summary
    question: How do I look up a single usage summary by ID?
  - id: findUsageLines
    intent: List usage lines for a date
    question: How do I see the usage lines recorded on a specific day?
  phrasing_ops: 3
  slug: pax8-usage-summaries-api
- baseURL: https://api.pax8.com/api/v2
  baseurl_source: contract
  description: The Webhook Logs API from Pax8 — 3 operation(s) for webhook logs.
  name: Pax8 Webhook Logs API
  phrasing_intents:
  - id: WebhookLogs_query
    intent: List a webhook's delivery logs
    question: How do I see which events a webhook sent and whether they succeeded?
  - id: WebhookLogs_get
    intent: Get one webhook delivery log
    question: What did a single webhook delivery attempt contain?
  - id: retryWebhookDelivery
    intent: Retry a failed webhook delivery
    question: How do I resend a webhook that failed to deliver?
  phrasing_ops: 3
  slug: pax8-webhook-logs-api
- baseURL: https://api.pax8.com/api/v2
  baseurl_source: contract
  description: The Webhooks API from Pax8 — 8 operation(s) for webhooks.
  name: Pax8 Webhooks API
  phrasing_intents:
  - id: Webhooks_query
    intent: List webhooks
    question: Which webhooks are configured for my account?
  - id: Webhooks_create
    intent: Create a webhook
    question: How do I send events to my own URL with a webhook?
  - id: Webhooks_get
    intent: Get a webhook
    question: What URL and topics does a particular webhook subscribe to?
  - id: Webhooks_delete
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events permanently?
  - id: updateConfiguration
    intent: Update a webhook's URL and contact email
    question: Can I change the URL a webhook posts to?
  - id: updateStatus
    intent: Activate or deactivate a webhook
    question: How do I pause a webhook without deleting it?
  - id: addWebhookTopic
    intent: Subscribe a webhook to one topic
    question: How do I subscribe an existing webhook to one more topic?
  - id: replaceWebhookTopics
    intent: Replace all topics on a webhook
    question: How do I replace every topic a webhook subscribes to?
  phrasing_ops: 11
  slug: pax8-webhooks-api
artifact_total: 63
asyncapis:
- description: ''
  name: Pax8 Webhooks
  slug: pax8-webhooks
collections:
- collection_type: open
  name: Authentication Access Token API
  slug: open-pax8-access-token-api
- collection_type: open
  name: Authentication Access Token Companies API
  slug: open-pax8-companies-api
- collection_type: open
  name: Authentication Access Token Contacts API
  slug: open-pax8-contacts-api
- collection_type: open
  name: Authentication Access Token Invoices API
  slug: open-pax8-invoices-api
- collection_type: open
  name: Authentication Access Token Library attachments API
  slug: open-pax8-library-attachments-api
- collection_type: open
  name: Authentication Access Token Orders API
  slug: open-pax8-orders-api
- collection_type: open
  name: Authentication Access Token Preference attachments API
  slug: open-pax8-preference-attachments-api
- collection_type: open
  name: Authentication Access Token Products API
  slug: open-pax8-products-api
- collection_type: open
  name: Authentication Access Token Provision Attempts API
  slug: open-pax8-provision-attempts-api
- collection_type: open
  name: Authentication Access Token Provision Details API
  slug: open-pax8-provision-details-api
- collection_type: open
  name: Authentication Access Token Provision Requests API
  slug: open-pax8-provision-requests-api
- collection_type: open
  name: Authentication Access Token Provision Results API
  slug: open-pax8-provision-results-api
- collection_type: open
  name: Authentication Access Token Provisioners API
  slug: open-pax8-provisioners-api
- collection_type: open
  name: Authentication Access Token Provisioning Simulations API
  slug: open-pax8-provisioning-simulations-api
- collection_type: open
  name: Authentication Access Token Quote access list API
  slug: open-pax8-quote-access-list-api
- collection_type: open
  name: Authentication Access Token Quote attachments API
  slug: open-pax8-quote-attachments-api
- collection_type: open
  name: Authentication Access Token Quote line items API
  slug: open-pax8-quote-line-items-api
- collection_type: open
  name: Authentication Access Token Quote preferences API
  slug: open-pax8-quote-preferences-api
- collection_type: open
  name: Authentication Access Token Quote sections API
  slug: open-pax8-quote-sections-api
- collection_type: open
  name: Authentication Access Token Quotes API
  slug: open-pax8-quotes-api
- collection_type: open
  name: Authentication Access Token Subscriptions API
  slug: open-pax8-subscriptions-api
- collection_type: open
  name: Authentication Access Token Topic Definitions API
  slug: open-pax8-topic-definitions-api
- collection_type: open
  name: Authentication Access Token Usage Lines API
  slug: open-pax8-usage-lines-api
- collection_type: open
  name: Authentication Access Token Usage Summaries API
  slug: open-pax8-usage-summaries-api
- collection_type: open
  name: Authentication Access Token Webhook Logs API
  slug: open-pax8-webhook-logs-api
- collection_type: open
  name: Authentication Access Token Webhooks API
  slug: open-pax8-webhooks-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.pax8.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.pax8.com/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://www.pax8.com/
- group: other
  href: https://artifacts.apis.io/pax8/capabilities/pax8-capability-edges.yml
  title: Pax8 Business Capability Map
  type: CapabilityMap
  url: capabilities/pax8-capability-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://devx.pax8.com/
- group: docs
  title: ''
  type: Documentation
  url: https://devx.pax8.com/docs/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://devx.pax8.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://devx.pax8.com/docs/public-api-details
- group: auth
  href: https://artifacts.apis.io/pax8/authentication/pax8-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pax8-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pax8/scopes/pax8-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/pax8-scopes.yml
- group: auth
  href: https://artifacts.apis.io/pax8/security/pax8-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pax8-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pax8/security/pax8-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pax8-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.pax8.com/
- group: operate
  href: https://artifacts.apis.io/pax8/changelog/pax8-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pax8-changelog.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.pax8.com/
- group: design
  href: https://artifacts.apis.io/pax8/lifecycle/pax8-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pax8-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/pax8/llms/pax8-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pax8-llms.txt
- group: agent
  href: https://artifacts.apis.io/pax8/mcp/pax8-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pax8-mcp.yml
- group: design
  href: https://artifacts.apis.io/pax8/errors/pax8-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pax8-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pax8/conventions/pax8-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pax8-conventions.yml
- group: design
  href: https://artifacts.apis.io/pax8/conformance/pax8-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pax8-conformance.yml
- group: design
  href: https://artifacts.apis.io/pax8/data-model/pax8-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pax8-data-model.yml
- group: start
  href: https://artifacts.apis.io/pax8/sandbox/pax8-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/pax8-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/pax8/agentic-access/pax8-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pax8-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/pax8/asyncapi/pax8-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pax8-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/pax8/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/pax8/overlays/pax8-partner-endpoints-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/pax8-partner-endpoints-overlay.yaml
- group: company
  title: ''
  type: Blog
  url: https://www.pax8.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.pax8.com/en-us/support/
- group: start
  title: ''
  type: SignUp
  url: https://pages.pax8.com/signup
- group: start
  title: ''
  type: Login
  url: https://app.pax8.com/
created: '2026-07-17'
description: 'Pax8 is a cloud commerce marketplace that lets managed service providers (MSPs), managed IT providers, and software vendors discover, buy, sell, provision, and manage cloud software and subscriptions for small and midsize businesses. The Pax8 Public API automates the full commerce lifecycle: creating and managing partner companies and contacts, browsing the product catalog, placing and updating orders, managing subscription lifecycle changes, billing and invoice reconciliation, quoting (CPQ), vendor provisioning and usage reporting, and event-driven webhooks. APIs authenticate with OAuth2 client-credentials over api.pax8.com, and an official hosted MCP server exposes the marketplace to AI agents. Pax8 connects 47,000+ partners with hundreds of vendors serving 800,000+ SMBs. Backed by SoftBank Vision Fund.'
image: https://www.pax8.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at app.pax8.com over HTTP.
  name: Pax8 MCP Server
  slug: pax8
modified: '2026-10-06'
name: Pax8
nav: Providers
network: true
overview: 'Pax8 publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Access Token API, Companies API, Contacts API, and 23 more. Tagged areas include Company, Enterprise, Cloud Marketplace, MSP, and Distribution.


  The Pax8 catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Pax8''s developer surface includes engineering blog, documentation, API reference, getting-started guide, authentication, changelog, sandbox, and 24 more developer resources.'
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Pax8 API Rules
  rule_count: 54
  severity_counts:
    error: 36
    hint: 0
    info: 3
    warn: 15
  slug: pax8-rules
scopes:
- name: Pax8 Scopes
  scope_count: 4
  slug: pax8-scopes
  summary_line: 4 scopes · clientCredentials
score:
  band: developing
  composite: 45.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.37
  coverage:
    artifact_dirs: 30
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 63.4
    developer_ergonomics: 45.9
    discoverability: 78.6
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 69.2
      total: 26
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/pax8/pax8-2026-08-07T191618.png
security:
- kind: authentication
  name: Pax8 Authentication
  slug: pax8-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Pax8 Domain Security
  slug: pax8-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Pax8 Trust Center
  slug: pax8-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001, PCI DSS, Cyber Essentials, HIPAA, GDPR
skill_count: 3
skills:
- name: Manage a subscription
  slug: pax8-manage-subscription
  url: https://artifacts.apis.io/pax8/skills/pax8-manage-subscription.md
- name: Order a product for a company
  slug: pax8-order-a-product
  url: https://artifacts.apis.io/pax8/skills/pax8-order-a-product.md
- name: Subscribe to Pax8 events
  slug: pax8-subscribe-to-events
  url: https://artifacts.apis.io/pax8/skills/pax8-subscribe-to-events.md
slug: pax8
tags:
- Company
- Enterprise
- Cloud Marketplace
- MSP
- Distribution
- Provisioning
- Billing
- Quoting
- Subscription
- Webhook
website: https://www.pax8.com/
---
