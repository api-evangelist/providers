---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 75.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 153
  human_in_the_loop: 2
  name: beel-es Agentic Access
  operation_count: 244
  slug: beel-es-agentic-access
  summary_line: 244 operations · 153 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: Listing and creating the NIFs of an account, under `/v1/accounts/{account_id}/companies`. Operating on one NIF is the `Company` resource.
  name: beel-es Account Companies API
  phrasing_intents:
  - id: createCompany
    intent: Create a company on an account
    question: How do I register a new NIF under my account?
  - id: listCompanies
    intent: List the companies on an account
    question: Which NIFs and trade names belong to my account?
  - id: listCompanyStats
    intent: Get invoice stats per company
    question: How many invoices has each company on my account issued?
  phrasing_ops: 3
  slug: beel-es-accountcompanies-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: The domains an account sends its emails from, addressed by `/v1/accounts/{account_id}/email-domains`. The account in the path is the only source of context, instead of being derived from the credentia
  name: beel-es Account Email Domains API
  phrasing_intents:
  - id: listAccountEmailDomains
    intent: List an account's email domains
    question: Which email domains does my account send from?
  - id: createAccountEmailDomain
    intent: Register an email domain for sending
    question: How do I start using a custom domain for my account's emails?
  - id: getAccountEmailDomain
    intent: Get an email domain's DNS records and status
    question: What DNS records do I need to publish for one of my email domains?
  - id: deleteAccountEmailDomain
    intent: Remove an email domain
    question: How do I stop sending emails from a domain?
  - id: verifyAccountEmailDomain
    intent: Check that an email domain's DNS records are published
    question: How do I confirm my DNS records are published for an email domain?
  - id: setAccountEmailDomainDefault
    intent: Make an email domain the default
    question: How do I choose which domain my account emails are sent from by default?
  phrasing_ops: 6
  slug: beel-es-accountemaildomains-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: The sent-email history of an account, addressed by `/v1/accounts/{account_id}/emails` and `/v1/accounts/{account_id}/email-indicators`. The account in the path is the only source of context, instead o
  name: beel-es Account Emails API
  phrasing_intents:
  - id: listAccountEmailDeliveries
    intent: List an account's email history
    question: Which invoices has my account had delivered by email?
  - id: getAccountEmailDeliveryIndicators
    intent: Check email delivery status for entities
    question: Has the latest invoice email gone out for each of these invoices?
  - id: getAccountEmailDelivery
    intent: Get one email from the history
    question: Can I read the body of an email that was sent on behalf of my account?
  phrasing_ops: 3
  slug: beel-es-accountemails-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: 'Onboarding managed accounts in bulk from a file, addressed by `/v1/accounts/imports`. The file is declarative and the import is re-runnable: each pass applies only what is missing, and previewing is a'
  name: beel-es Account Imports API
  phrasing_intents:
  - id: createAccountImport
    intent: Import managed accounts from a file
    question: How do I provision a batch of managed accounts from a CSV file?
  - id: previewAccountImport
    intent: Preview an account import without creating anything
    question: Can I check how many accounts an import would create without actually provisioning them?
  phrasing_ops: 2
  slug: beel-es-accountimports-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: 'Canonical form of the request logs, addressed by `/v1/accounts/{account_id}/request-logs`. The account in the path authorizes the call; the logs returned are always the requests made by you, with any '
  name: beel-es Account Request Logs API
  phrasing_intents:
  - id: listAccountRequestLogs
    intent: List my API request logs
    question: Which API requests did I make with any of my keys in this environment?
  - id: getAccountRequestLog
    intent: Get a request log's full detail
    question: Can I see the full request and response bodies for one of my API calls?
  phrasing_ops: 2
  slug: beel-es-accountrequestlogs-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: 'Account provisioning for partners managing multiple accounts and NIFs. The whole onboarding flow — provisioning, claim tokens and usage — works with either API key: the account is born inert (no NIF s'
  name: beel-es Accounts API
  phrasing_intents:
  - id: provisionAccount
    intent: Provision an account with a holder
    question: How do I create a new BeeL account for a self-employed professional?
  - id: changeManagedAccountAccessLevel
    intent: Change my access over a managed account
    question: How do I raise my access level over an account I provisioned?
  - id: endAccountManagement
    intent: End management of an account
    question: How do I hand an account over to its holder?
  - id: createAccountClaimToken
    intent: Issue a claim token for an account holder
    question: How does the owner of an unclaimed account get a link to claim it with a password?
  - id: getAccountUsage
    intent: Get provisioning usage for my account
    question: How many accounts have I provisioned, and how many are billable?
  phrasing_ops: 5
  slug: beel-es-accounts-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: Outbound webhook subscriptions as a sub-resource of the account itself, addressed by `/v1/accounts/{account_id}/webhooks`. The account in the path is the only source of context — the credential does n
  name: beel-es Account Webhooks API
  phrasing_intents:
  - id: createAccountWebhookSubscription
    intent: Subscribe an HTTPS endpoint to events
    question: How do I start receiving invoice or payment events at my own HTTPS endpoint?
  - id: listAccountWebhookSubscriptions
    intent: List an account's webhook subscriptions
    question: Which HTTPS endpoints am I receiving events at?
  - id: getAccountWebhookSubscription
    intent: Get a webhook subscription
    question: What URL and events does a particular webhook subscription carry?
  - id: patchAccountWebhookSubscription
    intent: Update a webhook subscription
    question: Can I change the URL or events of an existing webhook subscription?
  - id: deleteAccountWebhookSubscription
    intent: Permanently delete a webhook subscription
    question: How do I stop events being delivered to an endpoint for good?
  - id: listAccountWebhookDeliveries
    intent: List delivery attempts of a webhook
    question: Did my webhook endpoint receive every event I subscribed to?
  - id: retryAccountWebhookDelivery
    intent: Retry a failed webhook delivery
    question: How do I resend a failed webhook delivery immediately?
  - id: testAccountWebhookSubscription
    intent: Send a test event to a webhook
    question: How can I check my endpoint handles signed webhook deliveries before real events arrive?
  phrasing_ops: 9
  slug: beel-es-accountwebhooks-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: 'The company as a resource of its own, addressed by `/v1/companies/{company_id}`. The NIF in the path is the only source of context: the account that owns it is derived from it.'
  name: beel-es Company API
  phrasing_intents:
  - id: getCompanyById
    intent: Get a company's fiscal identity and activation
    question: Is my company activated in test and live, and what is its VeriFactu registration state?
  - id: patchCompanyById
    intent: Update a company's details
    question: How do I change a company's bank account or payment term?
  - id: deleteCompanyById
    intent: Delete a company from my account
    question: Can I remove a company I no longer invoice?
  - id: getCompanyIssuingReadiness
    intent: Check if a company can issue invoices
    question: Can this company issue a STANDARD invoice right now?
  phrasing_ops: 4
  slug: beel-es-company-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: 'Switching a company on or off in Test or Live, as a sub-resource of the company itself, addressed by `/v1/companies/{company_id}/activations`. The NIF in the path is the only source of context: the ac'
  name: beel-es Company Activations API
  phrasing_intents:
  - id: activateCompanyById
    intent: Switch a company on
    question: How do I turn on a company's invoicing in Test mode?
  - id: deactivateCompanyById
    intent: Switch a company off
    question: How do I stop a company from invoicing in Test mode?
  phrasing_ops: 2
  slug: beel-es-companyactivations-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: The invoice branding of a company as a sub-resource of the company itself, addressed by `/v1/companies/{company_id}/logo` and `/v1/companies/{company_id}/invoice-customization`. The NIF in the path is
  name: beel-es Company Branding API
  phrasing_intents:
  - id: uploadCompanyLogoById
    intent: Upload a company's invoice logo
    question: How do I put my company's logo on its invoices?
  - id: deleteCompanyLogoById
    intent: Remove a company's invoice logo
    question: How do I stop my invoices from showing a logo?
  - id: getCompanyInvoiceCustomization
    intent: Get a company's invoice customization
    question: What PDF template and accent colour are used for a company's invoices?
  - id: updateCompanyInvoiceCustomization
    intent: Customize a company's invoices
    question: How do I change the accent colour of a company's invoices?
  phrasing_ops: 4
  slug: beel-es-companybranding-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: Importing customers into a company, addressed by `/v1/companies/{company_id}/customers/imports`. The origin of the file travels in the body as `source`, so adding an origin never adds a route, and pre
  name: beel-es Company Customer Imports API
  phrasing_intents:
  - id: createCompanyCustomerImport
    intent: Import customers into a company
    question: How do I bulk import customers into a company from a CSV or Holded file?
  - id: previewCompanyCustomerImport
    intent: Preview a customer import
    question: Can I check a customer file for errors before actually importing it?
  phrasing_ops: 2
  slug: beel-es-companycustomerimports-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: 'The customers of a company as a sub-resource of the company itself, addressed by `/v1/companies/{company_id}/customers`. The NIF in the path is the only source of context: the account that owns it is '
  name: beel-es Company Customers API
  phrasing_intents:
  - id: listCompanyCustomers
    intent: List a company's customers
    question: Which customers does my company have?
  - id: createCompanyCustomer
    intent: Create a customer for a company
    question: How do I add a new customer to my company?
  - id: createCompanyCustomersBulk
    intent: Create many customers in one call
    question: Can I import a batch of customers in a single request?
  - id: deleteCompanyCustomersBulk
    intent: Delete several customers at once
    question: How do I remove a list of customers from my company in one call?
  - id: getCompanyCustomer
    intent: Get a company customer
    question: What are the full details of one customer?
  - id: patchCompanyCustomer
    intent: Update a company customer
    question: How do I change a customer's email or phone?
  - id: deleteCompanyCustomer
    intent: Delete a customer with no invoices
    question: How do I delete a customer that has no invoices?
  phrasing_ops: 7
  slug: beel-es-companycustomers-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: 'The invoice custom fields of a company, addressed by `/v1/companies/{company_id}/custom-fields`: labels a company adds to its invoices, such as a store, a project or a cost centre, so that people can '
  name: beel-es Company Custom Fields API
  phrasing_intents:
  - id: listCompanyCustomFields
    intent: List a company's invoice custom fields
    question: Which custom fields are set up on my company's invoices?
  - id: getCompanyCustomField
    intent: Get one custom field of a company
    question: What label and options does a specific custom field have?
  - id: upsertCompanyCustomField
    intent: Create or update a company custom field
    question: How do I add a new custom field to my company's invoices?
  - id: listCompanyCustomFieldOptions
    intent: List the options of a custom field
    question: What values are available for a custom field on invoices?
  - id: createCompanyCustomFieldOption
    intent: Add an option to a custom field
    question: How do I add a new value to a company custom field?
  - id: getCompanyCustomFieldOption
    intent: Get one option of a custom field
    question: What text does a specific custom field option have?
  - id: patchCompanyCustomFieldOption
    intent: Rename or archive a custom field option
    question: How do I rename a value on a company custom field?
  phrasing_ops: 7
  slug: beel-es-companycustomfields-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: 'The email configuration of a company as a sub-resource of the company itself, addressed by `/v1/companies/{company_id}/email-configuration`. It sets the address the invoice emails of that company are '
  name: beel-es Company Email Configuration API
  phrasing_intents:
  - id: getCompanyEmailConfiguration
    intent: Get a company's invoice email settings
    question: Which email address do the company's invoices get sent from?
  - id: updateCompanyEmailConfiguration
    intent: Change a company's invoice email settings
    question: How do I change the email address invoices are sent from for a company?
  phrasing_ops: 2
  slug: beel-es-companyemailconfiguration-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: 'The fiscal summary of a company as a sub-resource of the company itself, addressed by `/v1/companies/{company_id}/fiscal-summary`. The NIF in the path is the only source of context: the account that o'
  name: beel-es Company Fiscal Summary API
  phrasing_intents:
  - id: getCompanyFiscalSummary
    intent: Get a company's VAT and IRPF summary
    question: How much VAT and IRPF has a company issued this month?
  phrasing_ops: 1
  slug: beel-es-companyfiscalsummary-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: Delivery, bulk operations and exports of a NIF's invoices (send, deliveries, batches, exports, PDF archive), under `/v1/companies/{company_id}/invoices/...`. Canonical form of `InvoiceDelivery`.
  name: beel-es Company Invoice Delivery API
  phrasing_intents:
  - id: createCompanyInvoiceBatch
    intent: Apply an operation to a batch of invoices
    question: How do I issue several draft invoices in one request?
  - id: createCompanyInvoicePdfArchive
    intent: Download several invoices as a ZIP
    question: Can I download the PDFs of many invoices as one ZIP?
  - id: createCompanyInvoiceDelivery
    intent: Email several invoices in one message
    question: How do I send a batch of invoices to a customer by email?
  - id: createCompanyInvoiceExport
    intent: Export invoices to a spreadsheet
    question: Can I export a selection of invoices as a spreadsheet?
  - id: getCompanyInvoicePdf
    intent: Get a link to an invoice's PDF
    question: Where do I get the PDF of an issued invoice?
  - id: getCompanyInvoicePreview
    intent: Get a preview image of an invoice
    question: Can I show a thumbnail of an invoice in my app?
  - id: previewCompanyInvoicePdf
    intent: Preview a draft invoice as PDF
    question: Can I render a draft invoice as PDF without saving it?
  - id: sendCompanyInvoice
    intent: Email an invoice to a customer
    question: How do I email an invoice to a customer?
  phrasing_ops: 8
  slug: beel-es-companyinvoicedelivery-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: State transitions and scheduling of a NIF's invoices (issue, void, corrective, status, schedule), under `/v1/companies/{company_id}/invoices/{invoice_id}/...`. Canonical form of `InvoiceLifecycle`.
  name: beel-es Company Invoice Lifecycle API
  phrasing_intents:
  - id: issueCompanyInvoice
    intent: Issue a draft invoice
    question: How do I finalize a draft invoice so it gets its definitive number?
  - id: voidCompanyInvoice
    intent: Void an issued invoice
    question: Can I cancel an invoice I issued by mistake?
  - id: createCompanySimplifiedExchange
    intent: Exchange simplified invoices for a full one
    question: How do I turn a customer's simplified invoice into a full invoice with their details?
  - id: createCompanyCorrectiveInvoice
    intent: Issue a corrective invoice
    question: How do I correct an invoice that was issued with the wrong amount?
  - id: setCompanyInvoiceStatus
    intent: Set an invoice's commercial status
    question: How do I mark an invoice as paid?
  - id: getCompanyInvoiceSchedule
    intent: Get an invoice's scheduling
    question: When is a scheduled invoice set to be processed?
  - id: setCompanyInvoiceSchedule
    intent: Schedule a draft invoice
    question: How do I schedule a draft invoice to be issued automatically?
  - id: patchCompanyInvoiceSchedule
    intent: Change a scheduled invoice's date or mode
    question: Can I move the date of an invoice already scheduled?
  phrasing_ops: 9
  slug: beel-es-companyinvoicelifecycle-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: 'The invoices of a company as a sub-resource of the company itself, addressed by `/v1/companies/{company_id}/invoices`. The NIF in the path is the only source of context: the account that owns it is de'
  name: beel-es Company Invoices API
  phrasing_intents:
  - id: listCompanyInvoices
    intent: List a company's invoices
    question: How do I list all invoices issued by a company?
  - id: createCompanyInvoice
    intent: Create an invoice for a company
    question: How do I create a draft invoice for a company?
  - id: createCompanyInvoiceDerivation
    intent: Derive a draft from an existing invoice
    question: How do I make a copy of an existing invoice as a new draft?
  - id: getCompanyInvoice
    intent: Get a company invoice
    question: How do I view the full details of one invoice?
  - id: patchCompanyInvoice
    intent: Update an invoice
    question: Can I change the due date on an invoice?
  - id: deleteCompanyInvoice
    intent: Delete a draft invoice
    question: How do I delete a draft invoice?
  - id: listCompanyInvoiceVerifactuRecords
    intent: List VeriFactu records of an invoice
    question: Has an invoice been submitted to VeriFactu, and what was its status?
  phrasing_ops: 7
  slug: beel-es-companyinvoices-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: 'The payment provider connections of a company as a sub-resource of the company itself, addressed by `/v1/companies/{company_id}/payment-connections`. The NIF in the path is the only source of context:'
  name: beel-es Company Payment Connections API
  phrasing_intents:
  - id: listCompanyPaymentConnections
    intent: List a company's payment provider connections
    question: Which payment providers is a company connected to?
  - id: initiatePaymentConnection
    intent: Start a payment provider connection authorization
    question: How do I get a company to connect its Stripe account?
  - id: updateCompanyPaymentConnection
    intent: Update a company's payment connection settings
    question: How do I turn off auto-invoicing for a payment connection?
  - id: disconnectCompanyPaymentConnection
    intent: Disconnect a company's payment provider connection
    question: How do I stop auto-invoicing by disconnecting a payment connection?
  phrasing_ops: 4
  slug: beel-es-companypaymentconnections-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: 'The payment events of a company connection, addressed by `/v1/companies/{company_id}/payment-connections/{connection_id}/events`. The NIF in the path is the only source of context: the account that ow'
  name: beel-es Company Payment Events API
  phrasing_intents:
  - id: listCompanyPaymentEvents
    intent: List payment events of a company connection
    question: Which charges did my company's payment connection receive?
  - id: getCompanyPaymentEvent
    intent: Get one payment event of a company connection
    question: What happened to a specific charge on my company connection?
  - id: retryCompanyPaymentEvent
    intent: Retry a failed payment event
    question: Can I reprocess a charge that failed to invoice?
  - id: generateCompanyPaymentEventDraft
    intent: Create a draft invoice from a failed charge
    question: Can I build a draft invoice from a charge that failed to invoice automatically?
  - id: resolveCompanyPaymentEvent
    intent: Mark a payment event as manually resolved
    question: How do I mark a charge as resolved outside BeeL?
  - id: discardCompanyPaymentEvent
    intent: Discard a payment event
    question: Can I remove a charge from the default list without deleting it?
  - id: restoreCompanyPaymentEvent
    intent: Restore a discarded payment event
    question: Can I bring a discarded charge back into the default list?
  phrasing_ops: 7
  slug: beel-es-companypaymentevents-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: 'The product/service catalog of a company as a sub-resource of the company itself, addressed by `/v1/companies/{company_id}/products`. The NIF in the path is the only source of context: the account tha'
  name: beel-es Company Products API
  phrasing_intents:
  - id: listCompanyProducts
    intent: List a company's products
    question: What products does my company offer?
  - id: createCompanyProduct
    intent: Add a product to a company
    question: How do I add a new product to my company's catalog?
  - id: createCompanyProductsBulk
    intent: Add several products to a company
    question: Can I import many products into my company at once?
  - id: deleteCompanyProductsBulk
    intent: Remove several products from a company
    question: Can I delete several products from my company's catalog in one request?
  - id: getCompanyProduct
    intent: Get one product of a company
    question: What are the details of a specific product in my company?
  - id: patchCompanyProduct
    intent: Update a product of a company
    question: Can I change a product's price or description without resending everything?
  - id: deleteCompanyProduct
    intent: Delete one product from a company
    question: How do I remove a single product from my company's catalog?
  phrasing_ops: 7
  slug: beel-es-companyproducts-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: Converting a NIF's proforma into a fiscal invoice (`POST /v1/companies/{company_id}/invoices/{invoice_id}/convert-to-invoice`). The rest of the proforma workflow happens through the regular `CompanyIn
  name: beel-es Company Proforma API
  phrasing_intents:
  - id: convertCompanyProformaToInvoice
    intent: Convert a proforma into an invoice
    question: How do I turn a proforma into a real invoice for a company?
  phrasing_ops: 1
  slug: beel-es-companyproforma-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: 'The recurring invoice templates of a company as a sub-resource of the company itself, addressed by `/v1/companies/{company_id}/recurring-invoices`. The NIF in the path is the only source of context: t'
  name: beel-es Company Recurring Invoices API
  phrasing_intents:
  - id: listCompanyRecurringInvoices
    intent: List a company's recurring invoice templates
    question: Which recurring invoice templates does my company have?
  - id: createCompanyRecurringInvoice
    intent: Create a recurring invoice template
    question: How do I set up a recurring invoice that issues every month?
  - id: getCompanyRecurringInvoiceStats
    intent: Get a company's recurring invoice totals
    question: How much is my company's recurring invoicing worth per month?
  - id: getCompanyRecurringInvoice
    intent: Get a recurring invoice template
    question: What are the schedule and next generation date of a recurring invoice?
  - id: patchCompanyRecurringInvoice
    intent: Update a recurring invoice template
    question: Can I change the cadence of an existing recurring invoice?
  - id: deleteCompanyRecurringInvoice
    intent: Delete a recurring invoice template
    question: How do I permanently delete a recurring invoice template?
  - id: setCompanyRecurringInvoiceStatus
    intent: Pause, resume or end a recurring invoice
    question: How do I pause a recurring invoice so it stops generating?
  - id: skipCompanyRecurringInvoice
    intent: Skip the next generation of a recurring invoice
    question: How do I skip the next scheduled invoice from a recurring invoice?
  phrasing_ops: 12
  slug: beel-es-companyrecurringinvoices-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: 'The AEAT fiscal representation of a company as a sub-resource of the company itself, addressed by `/v1/companies/{company_id}/representation`. The NIF in the path is the only source of context: the ac'
  name: beel-es Company Representation API
  phrasing_intents:
  - id: getCompanyRepresentation
    intent: Check a company's fiscal representation status
    question: Has my company's AEAT fiscal representation been accepted yet?
  - id: generateCompanyRepresentation
    intent: Generate the AEAT fiscal representation PDF
    question: How do I generate the unsigned AEAT representation document for a company?
  - id: cancelCompanyRepresentation
    intent: Cancel a company's fiscal representation
    question: How do I cancel an active AEAT representation so I can start a new one?
  - id: downloadCompanyRepresentationDocument
    intent: Download the representation PDF
    question: Where do I download the AEAT representation PDF for a company?
  - id: submitCompanyRepresentation
    intent: Submit the signed representation document
    question: How do I upload the signed AEAT representation PDF after signing it?
  phrasing_ops: 5
  slug: beel-es-companyrepresentation-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: The invoice series of a company as a sub-resource of the company itself, addressed by `/v1/companies/{company_id}/series`. The NIF in the path is the only source of context. It is the canonical form o
  name: beel-es Company Series API
  phrasing_intents:
  - id: listCompanySeries
    intent: List a company's invoice series
    question: Which invoice series does my company have?
  - id: createCompanySeries
    intent: Create an invoice series
    question: How do I create a new invoice series for my company?
  - id: getCompanyDefaultSeries
    intent: Get a company's default invoice series
    question: Which invoice series does my company use by default for each document type?
  - id: ensureCompanyDefaultSeries
    intent: Ensure default series exist for all document types
    question: How do I make sure every document type has a default invoice series?
  - id: getCompanySeries
    intent: Get one invoice series
    question: What format and counter state does a specific invoice series have?
  - id: patchCompanySeries
    intent: Update an invoice series
    question: Can I change the starting number of an invoice series?
  - id: deleteCompanySeries
    intent: Delete an invoice series
    question: How do I delete an invoice series I no longer use?
  - id: setCompanyDefaultSeries
    intent: Make a series the default for its type
    question: How do I make a specific series the default for its document type?
  phrasing_ops: 8
  slug: beel-es-companyseries-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: The tax configuration of a company as a sub-resource of the company itself, addressed by `/v1/companies/{company_id}/tax-configuration`. The NIF in the path is the only source of context. It is the ca
  name: beel-es Company Tax Configuration API
  phrasing_intents:
  - id: getCompanyTaxConfiguration
    intent: Get a company's tax configuration
    question: What default main tax and percentage does my company use?
  - id: updateCompanyTaxConfiguration
    intent: Update a company's tax configuration
    question: How do I change the default main tax on a company?
  phrasing_ops: 2
  slug: beel-es-companytaxconfiguration-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: 'The VeriFactu configuration of a company as a sub-resource of the company itself, addressed by `/v1/companies/{company_id}/verifactu-configuration`. The NIF in the path is the only source of context. '
  name: beel-es Company Veri Factu Configuration API
  phrasing_intents:
  - id: getCompanyVeriFactuConfiguration
    intent: Get a company's VeriFactu configuration
    question: Is this company registered for VeriFactu in the sandbox?
  - id: updateCompanyVeriFactuConfiguration
    intent: Turn VeriFactu on or off for a company
    question: How do I register a company's NIF for VeriFactu submission?
  phrasing_ops: 2
  slug: beel-es-companyverifactuconfiguration-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: User language preferences
  name: beel-es Configuration Preferences API
  phrasing_intents:
  - id: getInvoiceCustomizationOptions
    intent: Get the invoice template catalogue
    question: Which PDF templates can I render an invoice with?
  - id: updateLanguage
    intent: Change my preferred language
    question: How do I change the language of the emails and labels BeeL sends me?
  phrasing_ops: 2
  slug: beel-es-configurationpreferences-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: Tax configuration and tax type catalogs
  name: beel-es Configuration Tax API
  phrasing_intents:
  - id: getTaxTypes
    intent: Get the deprecated tax types catalog
    question: Is there a deprecated endpoint that still returns the Spanish tax regimes and percentages?
  - id: getTaxConfiguration
    intent: Get the deprecated tax configuration
    question: Can I still read my company's tax settings through the deprecated endpoint?
  - id: updateTaxConfiguration
    intent: Update the deprecated tax configuration
    question: Can I still change my company's tax settings with the deprecated endpoint?
  phrasing_ops: 3
  slug: beel-es-configurationtax-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: VeriFactu compliance configuration
  name: beel-es Configuration Veri Factu API
  phrasing_intents:
  - id: getVeriFactuConfiguration
    intent: Get the deprecated VeriFactu configuration
    question: Is the deprecated VeriFactu configuration still supported?
  - id: updateVeriFactuConfiguration
    intent: Turn VeriFactu on or off (deprecated)
    question: Can I still turn VeriFactu on or off with the deprecated endpoint?
  phrasing_ops: 2
  slug: beel-es-configurationverifactu-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: Bulk creation, CSV import, and Holded import operations
  name: beel-es Customer Import API
  phrasing_intents:
  - id: createCustomersBulk
    intent: Create many customers at once
    question: How do I import up to 500 customers in one call?
  - id: deactivateCustomersBulk
    intent: Delete several customers
    question: How do I remove a batch of customers?
  - id: importCustomersCsvPreview
    intent: Preview a CSV of customers to import
    question: Can I see which CSV rows would be rejected before importing?
  - id: importHoldedContacts
    intent: Import customers from a Holded export
    question: How do I bring contacts from Holded into my customer list?
  phrasing_ops: 4
  slug: beel-es-customer-import-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: Templates and sample files for customer imports
  name: beel-es Customer Templates API
  phrasing_intents:
  - id: downloadCustomerTemplateCsv
    intent: Download the customer import CSV template
    question: Where do I get the CSV template for importing customers?
  phrasing_ops: 1
  slug: beel-es-customer-templates-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: Customer management
  name: beel-es Customers API
  phrasing_intents:
  - id: listCustomers
    intent: List customers (deprecated v1)
    question: How do I list customers with the older v1 endpoint?
  - id: createCustomer
    intent: Create a customer (deprecated v1)
    question: How do I create a customer with the older v1 endpoint?
  - id: getCustomer
    intent: Get a customer (deprecated v1)
    question: How do I fetch one customer with the older v1 endpoint?
  - id: updateCustomer
    intent: Replace a customer (deprecated v1)
    question: How do I fully replace a customer's details with the older v1 endpoint?
  - id: patchCustomer
    intent: Partially update a customer (deprecated v1)
    question: How do I change only a customer's email with the older v1 endpoint?
  - id: deleteCustomer
    intent: Delete a customer (deprecated v1)
    question: How do I delete a customer with the older v1 endpoint?
  phrasing_ops: 6
  slug: beel-es-customers-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: History of emails the system has sent on your behalf (invoices, verification, onboarding, etc.). Read-only.
  name: beel-es Emails API
  phrasing_intents:
  - id: listEmailDeliveries
    intent: List email deliveries for my account
    question: Which invoices have been emailed to my customers?
  - id: getEmailDeliveryIndicators
    intent: Check the email status of several entities
    question: Has the latest invoice email been sent for each of these invoices?
  - id: getEmailDelivery
    intent: Get one email delivery with its body
    question: Can I read the body of an email that was recorded in my history?
  phrasing_ops: 3
  slug: beel-es-emails-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: The variables the email templates accept, addressed by `/v1/email-template-variables`. The catalogue is the same for every credential and takes no identifier.
  name: beel-es Email Template Variables API
  phrasing_intents:
  - id: listEmailTemplateVariables
    intent: List email template variables
    question: Which placeholders can I use in the subject and message of email templates?
  phrasing_ops: 1
  slug: beel-es-emailtemplatevariables-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: 'Who am I (`GET /v1/me`): the authenticated principal — credential type, environment it operates on and the permissions it holds — so a client can adapt what it offers instead of discovering the limits'
  name: beel-es Identity API
  phrasing_intents:
  - id: getMyIdentity
    intent: Check my API credential and identity
    question: Does my API key actually work?
  phrasing_ops: 1
  slug: beel-es-identity-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: 'Member invitations — invite people to the account and revoke pending invites (multi-NIF). Like members, invitations are **shared between Test and Live**: accepting one grants real access, so creating '
  name: beel-es Invitations API
  phrasing_intents:
  - id: listAccountInvitations
    intent: List invitations sent to an account
    question: Who has been invited to join my account?
  - id: createAccountInvitation
    intent: Invite someone to an account
    question: How do I invite a colleague to join my account?
  - id: getAccountInvitation
    intent: Get one invitation to an account
    question: What is the status of a specific invitation?
  - id: deleteAccountInvitation
    intent: Revoke a pending invitation
    question: How do I cancel an invitation that hasn't been accepted yet?
  phrasing_ops: 4
  slug: beel-es-invitations-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: The PDF templates a NIF can be rendered with, each one with a readable, translated name. The same for every account.
  name: beel-es Invoice Customization API
  phrasing_intents:
  - id: listInvoiceCustomizationOptions
    intent: List invoice PDF templates
    question: Which PDF templates can I render invoices with?
  phrasing_ops: 1
  slug: beel-es-invoicecustomization-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: Invoice delivery, bulk operations and exports
  name: beel-es Invoice Delivery API
  phrasing_intents:
  - id: downloadInvoicesPdfBulk
    intent: Download several invoices as a ZIP
    question: How do I download the PDFs of many invoices at once?
  - id: sendInvoicesBulkEmail
    intent: Email several invoices to recipients
    question: How do I email a batch of invoices to a customer's billing emails?
  - id: changeInvoicesStatusBulk
    intent: Change several invoices' status
    question: How do I mark a batch of invoices as paid?
  - id: issueInvoicesBulk
    intent: Issue several draft invoices
    question: How do I issue a batch of draft invoices so they get definitive numbers?
  - id: generateInvoicePdf
    intent: Get a download link for an invoice PDF
    question: How do I get a temporary link to download an issued invoice's PDF?
  - id: previewDraftInvoicePdf
    intent: Preview a draft invoice's PDF
    question: Can I see what a draft invoice will look like before issuing it?
  - id: sendInvoiceEmail
    intent: Send an invoice by email (deprecated)
    question: Can I still send an invoice by email with the older v1 endpoint?
  - id: exportInvoicesExcel
    intent: Export invoices to a spreadsheet
    question: How do I export invoices to an XLSX file?
  phrasing_ops: 8
  slug: beel-es-invoicedelivery-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: Invoice state transitions and scheduling
  name: beel-es Invoice Lifecycle API
  phrasing_intents:
  - id: markInvoicePaid
    intent: Mark an invoice as paid (deprecated)
    question: How do I mark an invoice as paid with the older deprecated endpoint?
  - id: voidInvoice
    intent: Void an invoice (deprecated)
    question: How do I void an issued invoice with the older deprecated endpoint?
  - id: createCorrectiveInvoice
    intent: Issue a corrective invoice (deprecated)
    question: How do I issue a corrective invoice with the older deprecated endpoint?
  - id: issueInvoice
    intent: Issue a draft invoice (deprecated)
    question: How do I finalize a draft invoice into an issued one with the older deprecated endpoint?
  - id: markInvoiceSent
    intent: Mark an invoice as sent (deprecated)
    question: How do I mark an issued invoice as sent through an external channel with the older deprecated endpoint?
  - id: revertInvoiceToIssued
    intent: Revert a sent invoice back to issued (deprecated)
    question: How do I undo a sent status on an invoice with the older deprecated endpoint?
  - id: scheduleInvoice
    intent: Schedule a draft invoice (deprecated)
    question: How do I schedule a draft invoice to be processed later with the older deprecated endpoint?
  - id: unscheduleInvoice
    intent: Cancel the scheduling of an invoice (deprecated)
    question: How do I unschedule an invoice so it goes back to draft with the older deprecated endpoint?
  phrasing_ops: 9
  slug: beel-es-invoicelifecycle-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: Invoice CRUD operations
  name: beel-es Invoices API
  phrasing_intents:
  - id: listInvoices
    intent: List invoices (legacy v1)
    question: How do I list all invoices through the legacy v1 endpoint?
  - id: createInvoice
    intent: Create an invoice (legacy v1)
    question: How do I create an invoice through the legacy v1 endpoint?
  - id: getInvoice
    intent: Get an invoice (legacy v1)
    question: How do I fetch an invoice through the legacy v1 endpoint?
  - id: updateInvoice
    intent: Update an invoice (legacy v1)
    question: How do I update an invoice through the legacy v1 endpoint?
  - id: deleteInvoice
    intent: Delete an invoice (legacy v1)
    question: How do I delete a draft invoice through the legacy v1 endpoint?
  - id: duplicateInvoice
    intent: Duplicate an invoice as a draft (legacy v1)
    question: How do I duplicate an invoice as a draft through the legacy v1 endpoint?
  phrasing_ops: 6
  slug: beel-es-invoices-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: Invoice series management
  name: beel-es Invoice Series API
  phrasing_intents:
  - id: listSeries
    intent: List invoice series (deprecated)
    question: Which invoice series are set up for my company?
  - id: createSeries
    intent: Create an invoice series (deprecated)
    question: How do I create a new invoice series for my company?
  - id: createDefaultSeries
    intent: Ensure default series exist (deprecated)
    question: How do I make sure every document type has a default series?
  - id: getDefaultSeriesStatus
    intent: Check default series status (deprecated)
    question: Is there a default series for each document type?
  - id: updateSeries
    intent: Update an invoice series (deprecated)
    question: How do I rename an existing invoice series?
  - id: patchSeries
    intent: Partially update an invoice series (deprecated)
    question: Can I change just the description of a series?
  - id: deleteSeries
    intent: Delete an invoice series (deprecated)
    question: How do I delete an invoice series?
  - id: setDefaultSeries
    intent: Mark a series as default (deprecated)
    question: How do I make a series the default for its document type?
  phrasing_ops: 8
  slug: beel-es-invoiceseries-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: Preferences of the authenticated principal (`PATCH /v1/me`), such as the language BeeL uses to talk to the account.
  name: beel-es Me API
  phrasing_intents:
  - id: updateMe
    intent: Change my language preferences
    question: How do I change the language of my interface and emails?
  phrasing_ops: 1
  slug: beel-es-me-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: 'Account member management (multi-NIF). Members and their company grants are **shared between Test and Live**: a collaborator is the same person, with the same role and the same grants, in both environ'
  name: beel-es Members API
  phrasing_intents:
  - id: listAccountMembers
    intent: List the people with access to an account
    question: Who has access to my account and what role do they hold?
  - id: getAccountMember
    intent: Get one member of an account
    question: What role does a specific member hold in my account?
  - id: patchAccountMember
    intent: Promote or demote an account member
    question: Can I change a member's account role from admin to member?
  - id: deleteAccountMember
    intent: Remove a member from an account
    question: How do I revoke someone's access to my account?
  - id: listAccountMemberGrants
    intent: List the companies a member can access
    question: Which companies has a member been granted access to?
  - id: putAccountMemberGrant
    intent: Grant a member access to a company
    question: How do I give a member access to one company?
  - id: deleteAccountMemberGrant
    intent: Revoke a member's access to a company
    question: How do I stop a member from accessing one company?
  - id: putAccountOwner
    intent: Hand over account ownership
    question: How do I transfer ownership of an account to its holder?
  phrasing_ops: 8
  slug: beel-es-members-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: Tax ID validation against AEAT tax registry
  name: beel-es NIF API
  phrasing_intents:
  - id: validateNif
    intent: Check a NIF or CIF against the AEAT register
    question: Is this NIF valid according to the Spanish tax authority?
  phrasing_ops: 1
  slug: beel-es-nif-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: Product and service catalog management
  name: beel-es Products API
  phrasing_intents:
  - id: listProducts
    intent: List products from the deprecated endpoint
    question: Can I still list products from the older /v1/products endpoint?
  - id: createProduct
    intent: Create a product from the deprecated endpoint
    question: Can I still create a product through the older /v1/products endpoint?
  - id: getProduct
    intent: Get a product from the deprecated endpoint
    question: Can I still fetch a product by ID from the older /v1/products endpoint?
  - id: updateProduct
    intent: Replace a product from the deprecated endpoint
    question: Can I still fully replace a product through the older /v1/products endpoint?
  - id: patchProduct
    intent: Partially update a product from the deprecated endpoint
    question: Can I still partially update a product through the older /v1/products endpoint?
  - id: deleteProduct
    intent: Delete a product from the deprecated endpoint
    question: Can I still delete a product through the older /v1/products endpoint?
  - id: searchProducts
    intent: Autocomplete search products from the deprecated endpoint
    question: Can I still autocomplete product names and codes from the older /v1/products/search endpoint?
  - id: createProductsBulk
    intent: Create several products from the deprecated endpoint
    question: Can I still create up to 100 products at once through the older /v1/products/bulk endpoint?
  phrasing_ops: 9
  slug: beel-es-products-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: A proforma is a non-fiscal commercial document, a formal quote you send a customer before invoicing. It lives on the same `/invoices` resource as any other document, so you work with it through the in
  name: beel-es Proforma API
  phrasing_intents:
  - id: convertProformaToInvoice
    intent: Convert a proforma into an invoice
    question: How do I turn an accepted proforma into a real invoice?
  phrasing_ops: 1
  slug: beel-es-proforma-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: 'Lifecycle view for accounts you provisioned: track their activation state and manage the access level you hold over them.'
  name: beel-es Provisioning API
  phrasing_intents:
  - id: listAccounts
    intent: List provisioned accounts
    question: Which provisioned accounts have I created?
  - id: getAccount
    intent: Retrieve a provisioned account
    question: What is the status of one provisioned account?
  phrasing_ops: 2
  slug: beel-es-provisioning-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: '**Deprecated.** VeriFactu representation flow for digital signature and AEAT registration, in its account-nested form. Use `CompanyRepresentation` (`/v1/companies/{company_id}/representation`), which '
  name: beel-es Public Company Representations API
  phrasing_intents:
  - id: generateRepresentation
    intent: Generate a fiscal representation document (deprecated)
    question: Is there an older endpoint that generates a fiscal representation document for a company?
  - id: downloadRepresentation
    intent: Download a fiscal representation document (deprecated)
    question: Can I still download a fiscal representation document with the older endpoint?
  - id: submitRepresentation
    intent: Submit a signed fiscal representation document (deprecated)
    question: Can I still submit a signed fiscal representation document with the older endpoint?
  - id: getRepresentationStatus
    intent: Get a fiscal representation (deprecated)
    question: Can I still check a fiscal representation's status with the older endpoint?
  - id: cancelRepresentation
    intent: Cancel a fiscal representation (deprecated)
    question: Can I still cancel a fiscal representation with the older endpoint?
  phrasing_ops: 5
  slug: beel-es-publiccompanyrepresentations-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: Recurring invoice template management and automated invoice generation. Create templates that automatically generate invoices on a schedule. Supports monthly, quarterly and yearly recurrence, pause/re
  name: beel-es Recurring Invoices API
  phrasing_intents:
  - id: createRecurringInvoice
    intent: Create a recurring invoice template (legacy)
    question: How do I set up a recurring invoice template with the older v1 route?
  - id: listRecurringInvoices
    intent: List recurring invoice templates (legacy)
    question: How do I list my recurring invoice templates with the older v1 route?
  - id: getRecurringInvoice
    intent: Get a recurring invoice template (legacy)
    question: How do I view the full details of a recurring invoice template with the older v1 route?
  - id: updateRecurringInvoice
    intent: Replace a recurring invoice template (legacy)
    question: How do I overwrite a recurring invoice template with the older v1 route?
  - id: patchRecurringInvoice
    intent: Update a recurring invoice template
    question: How do I change the frequency or start date of an existing recurring invoice?
  - id: deleteRecurringInvoice
    intent: Delete a recurring invoice template
    question: How do I permanently delete a recurring invoice template?
  - id: pauseRecurringInvoice
    intent: Pause a recurring invoice
    question: How do I pause automatic generation of recurring invoices?
  - id: resumeRecurringInvoice
    intent: Resume a paused recurring invoice template (legacy)
    question: How do I resume a paused recurring invoice template with the older v1 route?
  phrasing_ops: 13
  slug: beel-es-recurringinvoices-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: Read-only access to the API request logs generated by your own API keys (live + test). Inspect method, path, status, timing, and full request/response detail of past calls. Cursor-paginated; sourced f
  name: beel-es Request Logs API
  phrasing_intents:
  - id: listDeveloperRequestLogs
    intent: List my own API request logs
    question: How do I see the API requests my own keys made in this environment?
  - id: getDeveloperRequestLog
    intent: Get the detail of one API request log
    question: How do I see the full request and response bodies for a single API call?
  phrasing_ops: 2
  slug: beel-es-requestlogs-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: The tax regimes, percentages, withholdings and exemption reasons BeeL accepts. The same for every credential, and readable before the first NIF exists.
  name: beel-es Tax Types API
  phrasing_intents:
  - id: listTaxTypes
    intent: List Spanish tax types and rates
    question: What VAT and IGIC rates does BeeL accept on invoices?
  phrasing_ops: 1
  slug: beel-es-taxtypes-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: Downloadable file templates. They are fixed files, the same for every credential, and belong to no account and no NIF.
  name: beel-es Templates API
  phrasing_intents:
  - id: downloadCustomerImportTemplate
    intent: Download the customer import CSV template
    question: Where do I get the CSV template for importing customers?
  - id: downloadAccountImportTemplate
    intent: Download the managed-account import CSV template
    question: Where do I get the CSV template for importing managed accounts?
  phrasing_ops: 2
  slug: beel-es-templates-api
- baseURL: https://app.beel.es/api
  baseurl_source: declared
  description: Outbound webhook subscriptions for real-time event notifications. Register HTTPS endpoints to receive event payloads when key actions occur (e.g. VeriFactu submission accepted/rejected by AEAT). All d
  name: beel-es Webhooks API
  phrasing_intents:
  - id: createWebhookSubscription
    intent: Subscribe to events with the old v1 endpoint
    question: How do I register a webhook URL for events with the deprecated v1 endpoint?
  - id: listWebhookSubscriptions
    intent: List webhook subscriptions (deprecated)
    question: How do I see all my webhook subscriptions with the old v1 endpoint?
  - id: getWebhookSubscription
    intent: Get a webhook subscription (deprecated)
    question: How do I fetch one webhook subscription with the deprecated v1 endpoint?
  - id: updateWebhookSubscription
    intent: Update a webhook subscription (deprecated)
    question: How do I change the URL or events of a webhook with the deprecated v1 endpoint?
  - id: deleteWebhookSubscription
    intent: Delete a webhook subscription (deprecated)
    question: How do I permanently remove a webhook subscription with the deprecated v1 endpoint?
  - id: listWebhookDeliveries
    intent: List failed webhook deliveries (deprecated)
    question: How do I see why a webhook delivery failed with the deprecated v1 endpoint?
  - id: retryWebhookDelivery
    intent: Retry a failed webhook delivery (deprecated)
    question: How do I resend a failed webhook delivery with the deprecated v1 endpoint?
  - id: testWebhookSubscription
    intent: Send a test event to a webhook (deprecated)
    question: How do I check my webhook endpoint is reachable before real events arrive?
  phrasing_ops: 9
  slug: beel-es-webhooks-api
artifact_total: 134
asyncapis:
- description: ''
  name: Beel Es Webhooks
  slug: beel-es-webhooks
common:
- group: other
  href: https://artifacts.apis.io/beel-es/capabilities/beel-es-capability-edges.yml
  title: beel-es Business Capability Map
  type: CapabilityMap
  url: capabilities/beel-es-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/beel-es/agentic-access/beel-es-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/beel-es-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/beel-es/plans/beel-es-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/beel-es-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/beel-es/rules/beel-es-rules.yml
  title: ''
  type: Spectral
  url: rules/beel-es-rules.yml
- group: design
  href: https://artifacts.apis.io/beel-es/json-ld/beel-es-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/beel-es-context.jsonld
- group: design
  href: https://artifacts.apis.io/beel-es/vocabulary/beel-es-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/beel-es-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/beel-es/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/beel-es/asyncapi/beel-es-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/beel-es-webhooks.yml
- group: design
  href: https://artifacts.apis.io/beel-es/data-model/beel-es-data-model.yml
  title: ''
  type: DataModel
  url: data-model/beel-es-data-model.yml
- group: build
  href: https://artifacts.apis.io/beel-es/cli/beel-es-cli.yml
  title: ''
  type: CLI
  url: cli/beel-es-cli.yml
- group: design
  href: https://artifacts.apis.io/beel-es/conventions/beel-es-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/beel-es-conventions.yml
- group: design
  href: https://artifacts.apis.io/beel-es/conventions/beel-es-conventions.yml
  title: ''
  type: Conventions
  url: conventions/beel-es-conventions.yml
- group: auth
  href: https://artifacts.apis.io/beel-es/security/beel-es-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/beel-es-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/beel-es/authentication/beel-es-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beel-es-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.beel.es/guides/deprecation-policy.md
- group: design
  href: https://artifacts.apis.io/beel-es/lifecycle/beel-es-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/beel-es-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/beel-es/errors/beel-es-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/beel-es-problem-types.yml
- group: design
  href: https://artifacts.apis.io/beel-es/conformance/beel-es-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beel-es-conformance.yml
- group: agent
  href: https://artifacts.apis.io/beel-es/llms/beel-es-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beel-es-llms.txt
- group: other
  href: https://artifacts.apis.io/beel-es/a2a/beel-es-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/beel-es-a2a.yml
- group: auth
  href: https://artifacts.apis.io/beel-es/well-known/beel-es-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/beel-es-security.txt
- group: auth
  href: https://artifacts.apis.io/beel-es/well-known/beel-es-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/beel-es-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/beel-es/well-known/beel-es-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/beel-es-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/beel-es/well-known/beel-es-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/beel-es-app-security.txt
- group: agent
  href: https://artifacts.apis.io/beel-es/well-known/beel-es-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/beel-es-well-known.yml
- group: other
  href: https://artifacts.apis.io/beel-es/hosts/beel-es-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beel-es-hosts.yml
- group: other
  href: https://artifacts.apis.io/beel-es/vendors/beel-es-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beel-es-vendors.yml
- group: build
  href: https://artifacts.apis.io/beel-es/packages/beel-es-packages.yml
  title: ''
  type: Packages
  url: packages/beel-es-packages.yml
- group: start
  title: ''
  type: Sandbox
  url: https://beel.es/sandbox
- group: build
  title: ''
  type: SDKs
  url: https://beel.es/api-verifactu/sdks
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.beel.es/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.beel.es/invoices/createCompanyInvoice
- group: auth
  href: https://artifacts.apis.io/beel-es/scopes/beel-es-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/beel-es-scopes.yml
- group: auth
  href: https://artifacts.apis.io/beel-es/security/beel-es-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/beel-es-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/beel-es/security/beel-es-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beel-es-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beel.es/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.beel.es/
- group: commercial
  title: ''
  type: Pricing
  url: https://beel.es/precios
- group: company
  title: ''
  type: Blog
  url: https://beel.es/blog
- group: operate
  title: ''
  type: Support
  url: https://beel.es/contacto
- group: operate
  href: https://artifacts.apis.io/beel-es/deprecation/beel-es-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/beel-es-deprecation-policy.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://beel.es/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.beel.es/.well-known/skills/index.json
created: '2026-10-30'
description: BeeL (beel.es) provides a cloud‑based invoicing platform for Spanish businesses, offering the VeriFactu API that automates invoice creation, submission to the AEAT, and integration with Stripe. The service includes SDKs, CLI tools, sandbox testing, and AI‑assisted agents, supporting multi‑NIF, recurring invoices, and compliance features. Documentation, pricing, and support are publicly available.
finops:
- has_sources: true
  method: derived
  name: beel-es Finops
  primary_unit: subscription
  service_category: ''
  slug: beel-es-finops
  template: false
image: https://beel.es/opengraph-image
json_schemas:
- name: AccountImportResult
  property_count: 5
  slug: beel-es-account-import-result
- name: AccountImportUpload
  property_count: 3
  slug: beel-es-account-import-upload
- name: ActivateCompanyRequest
  property_count: 4
  slug: beel-es-activate-company-request
- name: ClaimTokenResult
  property_count: 4
  slug: beel-es-claim-token-result
- name: CompanyActivationResponse
  property_count: 3
  slug: beel-es-company-activation-response
- name: CompanyDeactivation
  property_count: 4
  slug: beel-es-company-deactivation
- name: CompanyEmailConfiguration
  property_count: 2
  slug: beel-es-company-email-configuration
- name: CompanyLogo
  property_count: 1
  slug: beel-es-company-logo
- name: CompanyPaymentConnectionResponse
  property_count: 3
  slug: beel-es-company-payment-connection-response
- name: CompanyResponse
  property_count: 3
  slug: beel-es-company-response
- name: CompanyResponse201
  property_count: 3
  slug: beel-es-company-response201
- name: CreateClaimTokenRequest
  property_count: 2
  slug: beel-es-create-claim-token-request
- name: CreateCompanyRequest
  property_count: 12
  slug: beel-es-create-company-request
- name: CreateCorrectiveInvoiceRequest
  property_count: 12
  slug: beel-es-create-corrective-invoice-request
- name: CreateCustomFieldOptionRequest
  property_count: 2
  slug: beel-es-create-custom-field-option-request
- name: CreateCustomerRequest
  property_count: 13
  slug: beel-es-create-customer-request
- name: CreateEmailDomainRequest
  property_count: 1
  slug: beel-es-create-email-domain-request
- name: CreateInvoiceBatchRequest
  property_count: 4
  slug: beel-es-create-invoice-batch-request
- name: CreateInvoiceDeliveryRequest
  property_count: 6
  slug: beel-es-create-invoice-delivery-request
- name: CreateInvoiceExportRequest
  property_count: 4
  slug: beel-es-create-invoice-export-request
- name: CreateInvoiceRequest
  property_count: 13
  slug: beel-es-create-invoice-request
- name: CreateWebhookSubscriptionRequest
  property_count: 3
  slug: beel-es-create-webhook-subscription-request
- name: CustomFieldListResponse
  property_count: 3
  slug: beel-es-custom-field-list-response
- name: CustomFieldOptionListResponse
  property_count: 3
  slug: beel-es-custom-field-option-list-response
- name: CustomFieldOptionResponse
  property_count: 3
  slug: beel-es-custom-field-option-response
- name: CustomerBulkDeleteResult
  property_count: 9
  slug: beel-es-customer-bulk-delete-result
- name: CustomerImportSource
  property_count: 0
  slug: beel-es-customer-import-source
- name: Customer
  property_count: 17
  slug: beel-es-customer
- name: CustomerValidationUnifiedResult
  property_count: 3
  slug: beel-es-customer-validation-unified-result
- name: EmailDeliveryDetailResponse
  property_count: 3
  slug: beel-es-email-delivery-detail-response
- name: EmailDeliveryIndicatorListResponse
  property_count: 3
  slug: beel-es-email-delivery-indicator-list-response
- name: EmailDeliveryListResponse
  property_count: 3
  slug: beel-es-email-delivery-list-response
- name: EmailDomainListResponse
  property_count: 3
  slug: beel-es-email-domain-list-response
- name: EmailDomainResponse
  property_count: 3
  slug: beel-es-email-domain-response
- name: FiscalSummaryResponse
  property_count: 15
  slug: beel-es-fiscal-summary-response
- name: InitiatePaymentConnectionRequest
  property_count: 2
  slug: beel-es-initiate-payment-connection-request
- name: InitiatePaymentConnectionResponse
  property_count: 3
  slug: beel-es-initiate-payment-connection-response
- name: InvoiceCustomization
  property_count: 6
  slug: beel-es-invoice-customization
- name: InvoicePdfResponse
  property_count: 3
  slug: beel-es-invoice-pdf-response
- name: IssuingReadinessResponse
  property_count: 3
  slug: beel-es-issuing-readiness-response
- name: ListCompanies200Response
  property_count: 3
  slug: beel-es-list-companies200-response
- name: ListCompanyStats200Response
  property_count: 3
  slug: beel-es-list-company-stats200-response
- name: ListManagedPaymentConnectionsResponse
  property_count: 3
  slug: beel-es-list-managed-payment-connections-response
- name: ListManagedPaymentEventsResponse
  property_count: 3
  slug: beel-es-list-managed-payment-events-response
- name: Pagination
  property_count: 6
  slug: beel-es-pagination
- name: PatchCustomFieldOptionRequest
  property_count: 2
  slug: beel-es-patch-custom-field-option-request
- name: PatchCustomerRequest
  property_count: 14
  slug: beel-es-patch-customer-request
- name: PatchRecurringInvoiceRequest
  property_count: 20
  slug: beel-es-patch-recurring-invoice-request
- name: ProvisionAccountRequest
  property_count: 7
  slug: beel-es-provision-account-request
- name: ProvisionAccountResult
  property_count: 7
  slug: beel-es-provision-account-result
- name: ProvisioningUsage
  property_count: 2
  slug: beel-es-provisioning-usage
- name: RecurringInvoiceResponse
  property_count: 36
  slug: beel-es-recurring-invoice-response
- name: RequestLogListResponse
  property_count: 3
  slug: beel-es-request-log-list-response
- name: RequestLogSingleResponse
  property_count: 3
  slug: beel-es-request-log-single-response
- name: SendEmailRequest
  property_count: 7
  slug: beel-es-send-email-request
- name: SuccessResponse
  property_count: 3
  slug: beel-es-success-response
- name: UpdateCompanyEmailConfigurationRequest
  property_count: 2
  slug: beel-es-update-company-email-configuration-request
- name: UpdateCompanyPaymentConnectionRequest
  property_count: 8
  slug: beel-es-update-company-payment-connection-request
- name: UpdateCompanyRequest
  property_count: 22
  slug: beel-es-update-company-request
- name: UpdateInvoiceCustomizationRequest
  property_count: 4
  slug: beel-es-update-invoice-customization-request
- name: UpdateInvoiceRequest
  property_count: 11
  slug: beel-es-update-invoice-request
- name: UpdateRecurringInvoiceRequest
  property_count: 19
  slug: beel-es-update-recurring-invoice-request
- name: UpsertCustomFieldRequest
  property_count: 4
  slug: beel-es-upsert-custom-field-request
- name: WebhookDeliveryLog
  property_count: 15
  slug: beel-es-webhook-delivery-log
- name: WebhookSubscription
  property_count: 12
  slug: beel-es-webhook-subscription
- name: WebhookSubscriptionWithSecret
  property_count: 14
  slug: beel-es-webhook-subscription-with-secret
jsonld:
- class_count: 120
  name: Beel Es Context
  property_count: 315
  slug: beel-es-context
layout: provider
modified: '2026-10-30'
name: beel-es
nav: Providers
network: true
overview: 'beel-es publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 54 APIs, including Account Companies API, Account Email Domains API, Account Emails API, and 51 more. Tagged areas include Invoicing, Spain, Fintech, and Software-as-a-Service.


  The beel-es catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  beel-es'' developer surface includes CLI, authentication, sandbox, changelog, API reference, documentation, pricing, and 36 more developer resources.'
plans:
- name: beel-es Plans Pricing
  plan_count: 7
  slug: beel-es-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: beel-es API Rules
  rule_count: 16
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 1
  slug: beel-es-rules
scopes:
- name: beel-es Scopes
  scope_count: 29
  slug: beel-es-scopes
  summary_line: 29 scopes · authorizationCode
score:
  band: strong
  composite: 60.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.99
      facet: regulatory
      mean: 15.1
      score: 35.0
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 55.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.91
  coverage:
    artifact_dirs: 38
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 78.1
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 54
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/beel-es/beel-es-2026-11-03T121639.png
security:
- kind: authentication
  name: beel-es Authentication
  slug: beel-es-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: beel-es Domain Security
  slug: beel-es-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: beel-es Vulnerability Disclosure
  slug: beel-es-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: beel-es-create-and-retrieve-customer
  slug: beel-es-create-and-retrieve-customer
  url: https://artifacts.apis.io/beel-es/skills/beel-es-create-and-retrieve-customer.md
- name: beel-es-create-and-retrieve-invoice
  slug: beel-es-create-and-retrieve-invoice
  url: https://artifacts.apis.io/beel-es/skills/beel-es-create-and-retrieve-invoice.md
- name: beel-es-handle-company-payment-event
  slug: beel-es-handle-company-payment-event
  url: https://artifacts.apis.io/beel-es/skills/beel-es-handle-company-payment-event.md
- name: beel-es-manage-webhook-subscription
  slug: beel-es-manage-webhook-subscription
  url: https://artifacts.apis.io/beel-es/skills/beel-es-manage-webhook-subscription.md
slug: beel-es
tags:
- Invoicing
- Spain
- Fintech
- Software-as-a-Service
website: https://beel.es/
---
