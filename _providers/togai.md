---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 66
  human_in_the_loop: 0
  name: Togai Agentic Access
  operation_count: 121
  slug: togai-agentic-access
  summary_line: 121 operations · 66 acting
api_count: 1
apis:
- baseURL: https://api.togai.com
  baseurl_source: declared
  description: Account level calls
  name: Togai Accounts API
  phrasing_intents:
  - id: createAccount
    intent: Create an account for a customer
    question: How do I create an account for a customer?
  - id: getAccounts
    intent: List a customer's bank accounts
    question: Which bank accounts does a customer hold in Togai?
  - id: getAccount
    intent: Get an account
    question: What are the details of one account?
  - id: updateAccount
    intent: Update an account
    question: How do I change an account's name or status?
  - id: deleteAccount
    intent: Delete an account
    question: How do I delete an account?
  - id: addAliases
    intent: Add aliases to an account
    question: How do I tag an account with aliases?
  - id: listAccountAliases
    intent: List an account's aliases
    question: What aliases are attached to an account?
  - id: removeAliases
    intent: Remove aliases from an account
    question: How do I untag an account?
  phrasing_ops: 18
  slug: togai-accounts-api
- baseURL: https://api.togai.com
  baseurl_source: declared
  description: Alias level calls
  name: Togai Aliases API
  phrasing_intents:
  - id: listAliases
    intent: List aliases
    question: What aliases are registered in Togai?
  - id: createAlias
    intent: Create an alias
    question: How do I register a new alias?
  - id: getAlias
    intent: Get an alias
    question: What does a particular alias point to?
  - id: deleteAlias
    intent: Delete an alias
    question: How do I remove an alias?
  phrasing_ops: 4
  slug: togai-aliases-api
- baseURL: https://api.togai.com
  baseurl_source: declared
  description: Authentication API
  name: Togai Authentication API
  phrasing_intents:
  - id: authenticate
    intent: Get a short-lived bearer token
    question: How do I get a bearer token to call the Togai API?
  phrasing_ops: 1
  slug: togai-authentication-api
- baseURL: https://api.togai.com
  baseurl_source: declared
  description: Credits API
  name: Togai Credits API
  phrasing_intents:
  - id: listCredits
    intent: List credits
    question: Which credits have been granted to an account?
  - id: createCredit
    intent: Grant credit
    question: How do I grant a new credit to an account?
  - id: getCreditDetails
    intent: Get a credit's details
    question: What are the details of a specific credit?
  - id: voidCredit
    intent: Void a credit
    question: How do I cancel a credit that hasn't been used?
  - id: CreditBalanceForAccount
    intent: Get an account's credit balance
    question: How much credit does an account have left?
  phrasing_ops: 5
  slug: togai-credits-api
- baseURL: https://api.togai.com
  baseurl_source: declared
  description: Portal level calls
  name: Togai Customer Portal API
  phrasing_intents:
  - id: getCustomerPortalDelegateToken
    intent: Get a delegate token for the customer portal
    question: How do I get a delegate token so a customer can open the customer portal?
  phrasing_ops: 1
  slug: togai-customer-portal-api
- baseURL: https://api.togai.com
  baseurl_source: declared
  description: Customer level calls
  name: Togai Customers API
  phrasing_intents:
  - id: createCustomer
    intent: Create a customer and account
    question: How do I add a new customer and create an account for them at the same time?
  - id: getCustomers
    intent: List customers
    question: Which customers are in my Togai account?
  - id: getCustomer
    intent: Get a customer
    question: What is the name and email of a particular customer?
  - id: updateCustomer
    intent: Update a customer's details
    question: Can I change a customer's email or address?
  - id: deleteCustomer
    intent: Delete a customer
    question: How do I remove a customer from my account?
  - id: createCustomerContact
    intent: Add a contact to a customer
    question: How do I add a contact person to a customer?
  phrasing_ops: 6
  slug: togai-customers-api
- baseURL: https://api.togai.com
  baseurl_source: declared
  description: APIs related to entitlements
  name: Togai Entitlements API
  phrasing_intents:
  - id: ingestEntitledEvent
    intent: Record that a user is entitled to a feature
    question: How do I tell Togai a user is entitled to a feature?
  - id: listFeatureCreditEntries
    intent: List a feature's credit entries for an account
    question: Which feature credits have been granted to an account for a feature?
  - id: UpdateFeatureCreditEntry
    intent: Change a feature credit entry's granted units or expiry
    question: Can I extend the expiry date of a feature credit entry?
  - id: VoidFeatureCreditEntry
    intent: Void a feature credit entry
    question: How do I cancel a feature credit entry I granted by mistake?
  - id: getFeatureCredits
    intent: Get an account's feature credit balance
    question: How many feature credits does an account have left?
  - id: getEntitlementValue
    intent: Get an account's entitlement value for a feature
    question: What is the entitlement value for a feature on an account?
  - id: validateEntitlementValue
    intent: Check an entitlement value against a feature
    question: Can I verify that an entitlement value is correct for a feature?
  - id: getEntitlements
    intent: List an account's entitlements
    question: Which features is an account entitled to?
  phrasing_ops: 8
  slug: togai-entitlements-api
- baseURL: https://api.togai.com
  baseurl_source: declared
  description: The Event Ingestion API from Togai — 2 operation(s) for event ingestion.
  name: Togai Event Ingestion API
  phrasing_intents:
  - id: ingest
    intent: Ingest a single usage event
    question: How do I send a usage event so it gets metered and billed?
  - id: ingestBatch
    intent: Ingest usage events in a batch
    question: Can I send up to 500 usage events in one request?
  phrasing_ops: 2
  slug: togai-event-ingestion-api
- baseURL: https://api.togai.com
  baseurl_source: declared
  description: APIs for getting events ingested in Togai
  name: Togai Event Management API
  phrasing_intents:
  - id: getEvents
    intent: List usage events
    question: How do I list usage events for one account?
  - id: getSingleEvent
    intent: Get an event
    question: How do I fetch one event by its ID?
  - id: eventCorrection
    intent: Correct an ingested event
    question: How do I undo the usage, revenue and entitlements from a bad event?
  phrasing_ops: 3
  slug: togai-event-management-api
- baseURL: https://api.togai.com
  baseurl_source: declared
  description: Event Schema level calls
  name: Togai Event Schemas API
  phrasing_intents:
  - id: createEventSchema
    intent: Create an event schema
    question: How do I define the attributes and dimensions of a new event?
  - id: listEventSchemas
    intent: List event schemas
    question: Which event schemas are defined for my organization?
  - id: patchEventSchemaByEventSchemaName
    intent: Update an event schema
    question: Can I add new attributes to an event schema after it is activated?
  - id: getEventSchema
    intent: Get an event schema
    question: What attributes and dimensions does a given event schema have?
  - id: deleteEventSchema
    intent: Delete an event schema
    question: How do I delete an event schema?
  - id: listEventSchemaVersions
    intent: List an event schema's versions
    question: What versions exist for a given event schema?
  - id: activateEventSchema
    intent: Activate an event schema
    question: How do I activate an event schema so it can start processing events?
  - id: deactivateEventSchema
    intent: Deactivate an event schema
    question: How do I deactivate an event schema?
  phrasing_ops: 8
  slug: togai-event-schemas-api
- baseURL: https://api.togai.com
  baseurl_source: declared
  description: The Feature API from Togai — 2 operation(s) for feature.
  name: Togai Feature API
  phrasing_intents:
  - id: createFeature
    intent: Create a feature with event schema associations
    question: How do I create a new feature and attach it to event schemas?
  - id: getFeatures
    intent: List features and their associations
    question: Which features are available in Togai and which event schemas are they associated with?
  - id: updateFeature
    intent: Update a feature and its schema associations
    question: How do I rename a feature or change its event schema associations?
  - id: getFeature
    intent: Get a feature's details
    question: What are the details of a specific feature?
  phrasing_ops: 4
  slug: togai-feature-api
- baseURL: https://api.togai.com
  baseurl_source: declared
  description: The File Storage API from Togai — 2 operation(s) for file storage.
  name: Togai File Storage API
  phrasing_intents:
  - id: getFile
    intent: Get a stored file
    question: How do I fetch a file I uploaded to Togai?
  - id: getDownloadUrl
    intent: Get a download link for a file
    question: How do I get a download link for a stored file?
  phrasing_ops: 2
  slug: togai-file-storage-api
- baseURL: https://api.togai.com
  baseurl_source: declared
  description: Invoice Group level calls
  name: Togai InvoiceGroups API
  phrasing_intents:
  - id: createInvoiceGroup
    intent: Create an invoice group
    question: How do I group several accounts into one invoice?
  - id: listInvoiceGroups
    intent: List invoice groups
    question: Which invoice groups have I set up?
  - id: getInvoiceGroup
    intent: Get an invoice group
    question: What are the details of one invoice group?
  - id: AddInvoiceGroupAccounts
    intent: Add accounts to an invoice group
    question: How do I add more accounts to an existing invoice group?
  - id: RemoveInvoiceGroupAccounts
    intent: Remove accounts from an invoice group
    question: What happens to the invoice group if I remove its last account?
  phrasing_ops: 5
  slug: togai-invoicegroups-api
- baseURL: https://api.togai.com
  baseurl_source: declared
  description: Invoices API
  name: Togai Invoices API
  phrasing_intents:
  - id: listInvoices
    intent: List invoices
    question: Which invoices have been created for a customer?
  - id: createCustomInvoice
    intent: Create a custom invoice
    question: How do I create a custom invoice for an account?
  - id: getInvoice
    intent: Get an invoice
    question: What are the details of a specific invoice?
  - id: updateInvoice
    intent: Update a custom invoice
    question: Can I change the line items on a custom invoice that's still a draft?
  - id: deleteCustomInvoice
    intent: Delete a draft custom invoice
    question: Can I delete a custom invoice that hasn't been sent yet?
  - id: createInvoiceBillRun
    intent: Create a bill run job
    question: How do I start a bill run to generate invoices?
  - id: listInvoicesForBillRun
    intent: List invoices eligible for a bill run
    question: Which invoices are eligible to be included in a bill run?
  - id: manageMiscellaneousChargesInInvoice
    intent: Add or update miscellaneous charges on an invoice
    question: How do I add a one-time charge to an existing invoice?
  phrasing_ops: 10
  slug: togai-invoices-api
- baseURL: https://api.togai.com
  baseurl_source: declared
  description: The Jobs API from Togai — 5 operation(s) for jobs.
  name: Togai Jobs API
  phrasing_intents:
  - id: getJobStatus
    intent: Check a job's status
    question: Has my job finished processing yet?
  - id: getJobs
    intent: List jobs
    question: Which jobs have I submitted?
  - id: confirmJob
    intent: Confirm a job
    question: How do I confirm a job I received?
  - id: rejectJob
    intent: Reject a job
    question: Can I turn down a job offer?
  - id: getJobEntries
    intent: List a job's entries
    question: What entries has a job processed so far?
  phrasing_ops: 5
  slug: togai-jobs-api
- baseURL: https://api.togai.com
  baseurl_source: declared
  description: APIs for getting or updating license records in Togai
  name: Togai Licenses API
  phrasing_intents:
  - id: getLicenseUpdates
    intent: List license updates
    question: How do I see all the license updates across my accounts?
  - id: addLicenseUpdateEntry
    intent: Add a license update
    question: How do I add a quantity change to an existing license?
  - id: updateLicenseEntryDetails
    intent: Update a license entry's metadata
    question: How do I change the metadata on a license entry?
  - id: getNamedLicenseUpdates
    intent: List named license updates
    question: How do I see updates for named licenses?
  phrasing_ops: 4
  slug: togai-licenses-api
- baseURL: https://api.togai.com
  baseurl_source: declared
  description: APIs for getting Togai metrics
  name: Togai Metrics API
  phrasing_intents:
  - id: getMetrics
    intent: Query usage and price plan metrics
    question: How do I pull usage meter and price plan metrics over a time range?
  phrasing_ops: 1
  slug: togai-metrics-api
- baseURL: https://api.togai.com
  baseurl_source: declared
  description: Payments API
  name: Togai Payments API
  phrasing_intents:
  - id: listPayments
    intent: List all payments
    question: Which payments have been processed in my account?
  - id: createPayments
    intent: Create a payment
    question: How do I record a payment for an account?
  - id: getPayment
    intent: Get a payment
    question: What are the details of a specific payment?
  phrasing_ops: 3
  slug: togai-payments-api
- baseURL: https://api.togai.com
  baseurl_source: declared
  description: Price Experimentation apis
  name: Togai Price Experimentation API
  phrasing_intents:
  - id: calculateRevenue
    intent: Calculate revenue for a price plan
    question: How much revenue will a new price plan generate?
  phrasing_ops: 1
  slug: togai-price-experimentation-api
- baseURL: https://api.togai.com
  baseurl_source: declared
  description: Price Plan level calls
  name: Togai Price Plans API
  phrasing_intents:
  - id: createPricePlan
    intent: Create a price plan
    question: How do I create a new price plan with its pricing rules?
  - id: getPricePlans
    intent: List price plans
    question: What price plans are available for my accounts?
  - id: updatePricePlan
    intent: Update a price plan
    question: Can I change the pricing rules of an existing price plan?
  - id: getPricePlan
    intent: Get a price plan
    question: What are the details of a specific price plan?
  - id: archivePricePlan
    intent: Archive a price plan
    question: How do I archive a price plan I no longer use?
  - id: activatePricePlan
    intent: Activate a price plan
    question: How do I activate a price plan for certain currencies?
  - id: addCurrencyToPricePlan
    intent: Add a currency to a price plan
    question: How do I add a new currency to a price plan?
  - id: removeCurrencyFromPricePlan
    intent: Remove a currency from a price plan
    question: How do I remove a currency from a draft price plan?
  phrasing_ops: 9
  slug: togai-price-plans-api
- baseURL: https://api.togai.com
  baseurl_source: declared
  description: Pricing Rules level calls
  name: Togai Pricing Rules API
  phrasing_intents:
  - id: listPricingRulesByScheduleId
    intent: List pricing rules for a schedule
    question: Which pricing rules apply to a given pricing schedule?
  phrasing_ops: 1
  slug: togai-pricing-rules-api
- baseURL: https://api.togai.com
  baseurl_source: declared
  description: Settings
  name: Togai Settings API
  phrasing_intents:
  - id: insertSetting
    intent: Create a setting
    question: How do I add a new setting for an entity?
  - id: listSetting
    intent: List settings
    question: Which settings are configured for an entity?
  - id: getSetting
    intent: Get a setting
    question: What value does a particular setting have?
  - id: updateSetting
    intent: Update a setting
    question: How do I change a setting's value?
  phrasing_ops: 4
  slug: togai-settings-api
- baseURL: https://api.togai.com
  baseurl_source: declared
  description: Usage Meter level calls
  name: Togai Usage Meters API
  phrasing_intents:
  - id: createUsageMeter
    intent: Create a usage meter
    question: How do I create a usage meter to count events?
  - id: getUsageMetersForEventSchema
    intent: List usage meters for an event schema
    question: Which usage meters track how often a schema's events fire?
  - id: getUsageMeter
    intent: Get a usage meter
    question: What filters and aggregation does a usage meter use?
  - id: updateUsageMeter
    intent: Update a usage meter
    question: Can I change the filters on an existing usage meter?
  - id: deleteUsageMeter
    intent: Delete a usage meter
    question: How do I delete a usage meter?
  - id: activateUsageMeter
    intent: Activate a usage meter
    question: How do I turn on a usage meter so it starts counting?
  - id: deactivateUsageMeter
    intent: Deactivate a usage meter
    question: How do I stop a usage meter from counting?
  phrasing_ops: 7
  slug: togai-usage-meters-api
- baseURL: https://api.togai.com
  baseurl_source: declared
  description: Wallet API
  name: Togai Wallet API
  phrasing_intents:
  - id: topUpWalletForAccount
    intent: Top up an account's wallet
    question: How do I add money to an account's wallet?
  - id: WalletBalanceForAccount
    intent: Get an account's wallet balance
    question: What is the current balance in an account's wallet?
  - id: updateWalletForAccount
    intent: Update an account's wallet details
    question: Can I change the status or effective date of an account's wallet?
  - id: WalletEntriesForAccount
    intent: List an account's wallet entries
    question: What transactions have happened in an account's wallet?
  phrasing_ops: 4
  slug: togai-wallet-api
- baseURL: https://api.togai.com
  baseurl_source: declared
  description: The Add Ons API from Togai — 2 operation(s) for add ons.
  name: Togai Add Ons API
  phrasing_intents:
  - id: createAddOn
    intent: Create an add-on
    question: How do I add a new add-on to my account?
  - id: getAddOns
    intent: List add-ons
    question: Which add-ons are available for my account?
  - id: updateAddOn
    intent: Update an add-on
    question: Can I rename an existing add-on?
  - id: getAddOn
    intent: Get an add-on
    question: What are the details of a specific add-on?
  - id: deleteAddOn
    intent: Archive an add-on
    question: How do I remove an add-on from my account?
  phrasing_ops: 5
  slug: togai-add-ons-api
artifact_total: 90
collections:
- collection_type: postman
  name: Togai Apis Accounts API
  slug: postman-togai-accounts-api
- collection_type: postman
  name: Togai Apis Accounts AddOns API
  slug: postman-togai-addons-api
- collection_type: postman
  name: Togai Apis Accounts Aliases API
  slug: postman-togai-aliases-api
- collection_type: postman
  name: Togai Apis Accounts Authentication API
  slug: postman-togai-authentication-api
- collection_type: postman
  name: Togai Apis Accounts Credits API
  slug: postman-togai-credits-api
- collection_type: postman
  name: Togai Apis Accounts Customer Portal API
  slug: postman-togai-customer-portal-api
- collection_type: postman
  name: Togai Apis Accounts Customers API
  slug: postman-togai-customers-api
- collection_type: postman
  name: Togai Apis Accounts Entitlements API
  slug: postman-togai-entitlements-api
- collection_type: postman
  name: Togai Apis Accounts Event Ingestion API
  slug: postman-togai-event-ingestion-api
- collection_type: postman
  name: Togai Apis Accounts Event Management API
  slug: postman-togai-event-management-api
- collection_type: postman
  name: Togai Apis Accounts Event Schemas API
  slug: postman-togai-event-schemas-api
- collection_type: postman
  name: Togai Apis Accounts Feature API
  slug: postman-togai-feature-api
- collection_type: postman
  name: Togai Apis Accounts File Storage API
  slug: postman-togai-file-storage-api
- collection_type: postman
  name: Togai Apis Accounts InvoiceGroups API
  slug: postman-togai-invoicegroups-api
- collection_type: postman
  name: Togai Apis Accounts Invoices API
  slug: postman-togai-invoices-api
- collection_type: postman
  name: Togai Apis Accounts Jobs API
  slug: postman-togai-jobs-api
- collection_type: postman
  name: Togai Apis Accounts Licenses API
  slug: postman-togai-licenses-api
- collection_type: postman
  name: Togai Apis Accounts Metrics API
  slug: postman-togai-metrics-api
- collection_type: postman
  name: Togai Apis Accounts Payments API
  slug: postman-togai-payments-api
- collection_type: postman
  name: Togai Apis Accounts Price Experimentation API
  slug: postman-togai-price-experimentation-api
- collection_type: postman
  name: Togai Apis Accounts Price Plans API
  slug: postman-togai-price-plans-api
- collection_type: postman
  name: Togai Apis Accounts Pricing Rules API
  slug: postman-togai-pricing-rules-api
- collection_type: postman
  name: Togai Apis Accounts Settings API
  slug: postman-togai-settings-api
- collection_type: postman
  name: Togai Apis Accounts Usage Meters API
  slug: postman-togai-usage-meters-api
- collection_type: postman
  name: Togai Apis Accounts Wallet API
  slug: postman-togai-wallet-api
- collection_type: open
  name: Togai Apis Accounts API
  slug: open-togai-accounts-api
- collection_type: open
  name: Togai Apis Accounts AddOns API
  slug: open-togai-addons-api
- collection_type: open
  name: Togai Apis Accounts Aliases API
  slug: open-togai-aliases-api
- collection_type: open
  name: Togai Apis Accounts Authentication API
  slug: open-togai-authentication-api
- collection_type: open
  name: Togai Apis Accounts Credits API
  slug: open-togai-credits-api
- collection_type: open
  name: Togai Apis Accounts Customer Portal API
  slug: open-togai-customer-portal-api
- collection_type: open
  name: Togai Apis Accounts Customers API
  slug: open-togai-customers-api
- collection_type: open
  name: Togai Apis Accounts Entitlements API
  slug: open-togai-entitlements-api
- collection_type: open
  name: Togai Apis Accounts Event Ingestion API
  slug: open-togai-event-ingestion-api
- collection_type: open
  name: Togai Apis Accounts Event Management API
  slug: open-togai-event-management-api
- collection_type: open
  name: Togai Apis Accounts Event Schemas API
  slug: open-togai-event-schemas-api
- collection_type: open
  name: Togai Apis Accounts Feature API
  slug: open-togai-feature-api
- collection_type: open
  name: Togai Apis Accounts File Storage API
  slug: open-togai-file-storage-api
- collection_type: open
  name: Togai Apis Accounts InvoiceGroups API
  slug: open-togai-invoicegroups-api
- collection_type: open
  name: Togai Apis Accounts Invoices API
  slug: open-togai-invoices-api
- collection_type: open
  name: Togai Apis Accounts Jobs API
  slug: open-togai-jobs-api
- collection_type: open
  name: Togai Apis Accounts Licenses API
  slug: open-togai-licenses-api
- collection_type: open
  name: Togai Apis Accounts Metrics API
  slug: open-togai-metrics-api
- collection_type: open
  name: Togai Apis Accounts Payments API
  slug: open-togai-payments-api
- collection_type: open
  name: Togai Apis Accounts Price Experimentation API
  slug: open-togai-price-experimentation-api
- collection_type: open
  name: Togai Apis Accounts Price Plans API
  slug: open-togai-price-plans-api
- collection_type: open
  name: Togai Apis Accounts Pricing Rules API
  slug: open-togai-pricing-rules-api
- collection_type: open
  name: Togai Apis Accounts Settings API
  slug: open-togai-settings-api
- collection_type: open
  name: Togai Apis Accounts Usage Meters API
  slug: open-togai-usage-meters-api
- collection_type: open
  name: Togai Apis Accounts Wallet API
  slug: open-togai-wallet-api
- collection_type: open
  name: Togai Apis
  slug: open-togai
common:
- group: commercial
  href: https://artifacts.apis.io/togai/plans/togai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/togai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/togai/rate-limits/togai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/togai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/togai/finops/togai-finops.yml
  title: ''
  type: FinOps
  url: finops/togai-finops.yml
- group: other
  href: https://artifacts.apis.io/togai/capabilities/togai-capability-edges.yml
  title: Togai Business Capability Map
  type: CapabilityMap
  url: capabilities/togai-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/togai/overview
- group: agent
  href: https://artifacts.apis.io/togai/agentic-access/togai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/togai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/togai/security/togai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/togai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/togai/authentication/togai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/togai-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/togai
- group: company
  title: ''
  type: Website
  url: https://www.togai.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.togai.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.togai.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://docs.togai.com/api-reference/getting-started
- group: start
  title: ''
  type: Signup
  url: https://app.togai.com/auth/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://www.togai.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://www.togai.com/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.togai.com/changelog/change-log
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TogaiHQ
- group: start
  title: ''
  type: Sandbox
  url: https://sandbox-api.togai.com/
- group: build
  title: ''
  type: PostmanCollection
  url: https://docs.togai.com/api-reference/getting-started
- group: build
  title: ''
  type: Integrations
  url: https://www.togai.com/product/integrations/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.togai.com/llms.txt
created: '2025-02-10'
description: Togai is a metering and billing platform for software and SaaS products, purpose-built for consumption-based and usage-based pricing models. The Togai API provides programmatic access to customers, accounts, event ingestion, usage meters, price plans, invoices, credits, entitlements, and financial reporting. Supports real-time billing orchestration across cloud infrastructure, generative AI services, and SaaS applications.
examples:
- key_count: 2
  name: Togai Create Customer Example
  slug: togai-create-customer-example
- key_count: 2
  name: Togai Ingest Events Example
  slug: togai-ingest-events-example
finops:
- has_sources: false
  method: generated
  name: Togai Finops
  primary_unit: request
  service_category: API
  slug: togai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/togai.png
json_schemas:
- name: Togai Customer
  property_count: 6
  slug: togai-customer
- name: Togai Usage Event
  property_count: 6
  slug: togai-event
json_structures:
- name: Togai Customer Structure
  property_count: 0
  slug: togai-customer-structure
jsonld:
- class_count: 21
  name: Togai Context
  property_count: 6
  slug: togai-context
layout: provider
modified: '2026-05-19'
name: Togai
nav: Providers
network: true
overview: 'Togai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 25 APIs, including Accounts API, Aliases API, Authentication API, and 22 more. Tagged areas include Billing, Metering, Usage-Based Pricing, Revenue Management, and Software-as-a-Service.


  The Togai catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Togai''s developer surface includes authentication, documentation, API reference, signup flow, pricing, engineering blog, changelog, and 15 more developer resources.'
plans:
- name: Togai Plans Pricing
  plan_count: 3
  slug: togai-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 5
  name: Togai Rate Limits
  slug: togai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Togai — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: togai-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Togai API Rules
  rule_count: 9
  severity_counts:
    error: 2
    hint: 0
    info: 1
    warn: 6
  slug: togai-rules
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 45.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.73
  coverage:
    artifact_dirs: 26
    catalog_earned: 65.4
    catalog_earned_first_party: 0.0
    catalog_gap: 49.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 27.3
    contract_quality: 69.4
    developer_ergonomics: 53.5
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 46.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 25
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/togai/togai-2026-06-20T195431.png
security:
- kind: authentication
  name: Togai Authentication
  slug: togai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Togai Domain Security
  slug: togai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: togai
tags:
- Billing
- Metering
- Usage-Based Pricing
- Revenue Management
- Software-as-a-Service
- Fintech
website: https://www.togai.com/
---
