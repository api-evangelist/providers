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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: documented
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: quarter
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: false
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
  score: 42.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 108
  human_in_the_loop: 2
  name: Payabli Agentic Access
  operation_count: 255
  slug: payabli-agentic-access
  summary_line: 255 operations · 108 acting · 2 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The Bill API from Payabli — 7 operation(s) for bill.
  name: Payabli Bill API
  phrasing_intents:
  - id: AddBill
    intent: Add a bill to an entrypoint
    question: How do I create a bill for a vendor in a Payabli entrypoint?
  - id: GetBill
    intent: Get a bill by ID
    question: What vendor and amount are on a specific bill?
  - id: EditBill
    intent: Update a bill
    question: Can I change the due date or discount on a bill?
  - id: DeleteBill
    intent: Delete a bill
    question: How do I delete a bill?
  - id: ListBills
    intent: List bills for an entrypoint
    question: Which bills are in an entrypoint?
  - id: ListBillsOrg
    intent: List bills for an organization
    question: What bills belong to my organization?
  - id: deleteAttachedFromBill
    intent: Remove an attachment from a bill
    question: How do I remove a file attached to a bill?
  - id: getAttachedFromBill
    intent: Download an attachment from a bill
    question: How do I download a file attached to a bill?
  phrasing_ops: 11
  slug: payabli-bill-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The Boarding API from Payabli — 12 operation(s) for boarding.
  name: Payabli Boarding API
  phrasing_intents:
  - id: AddApplication
    intent: Create a boarding application
    question: How do I create a new boarding application for a merchant?
  - id: AddServiceToPaypointFromApp
    intent: Add a service to an existing paypoint
    question: How do I add a new service to a paypoint without creating a duplicate?
  - id: GetApplication
    intent: Get a boarding application
    question: What are the details of a boarding application?
  - id: GetApplicationsByPaypointId
    intent: List boarding applications for a paypoint
    question: Which boarding applications are linked to a paypoint?
  - id: ListApplications
    intent: List boarding applications for an organization
    question: Which boarding applications exist in my organization?
  - id: UpdateApplication
    intent: Update a boarding application
    question: How do I change the annual revenue on a boarding application?
  - id: DeleteApplication
    intent: Delete a boarding application
    question: How do I delete a boarding application?
  - id: GetApplicationByAuth
    intent: Get a boarding application by authentication
    question: How do I look up a boarding application using the email on its link?
  phrasing_ops: 13
  slug: payabli-boarding-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The chargeBacks API from Payabli — 3 operation(s) for chargebacks.
  name: Payabli Charge Backs API
  phrasing_intents:
  - id: GetChargeback
    intent: Get a chargeback or ACH return
    question: What details are on a chargeback?
  - id: AddResponse
    intent: Respond to a chargeback or ACH return
    question: How do I dispute a chargeback?
  - id: getChargebackAttachment
    intent: Download a chargeback attachment
    question: Can I download one file from a chargeback?
  phrasing_ops: 3
  slug: payabli-chargebacks-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The checkCapture API from Payabli — 1 operation(s) for checkcapture.
  name: Payabli Check Capture API
  phrasing_intents:
  - id: CheckProcessing
    intent: Capture a check for remote deposit
    question: How do I deposit a check remotely using the check capture endpoint?
  phrasing_ops: 1
  slug: payabli-checkcapture-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The Cloud API from Payabli — 4 operation(s) for cloud.
  name: Payabli Cloud API
  phrasing_intents:
  - id: addDevice
    intent: Register a cloud device to an entrypoint
    question: How do I register a new card reader as a cloud device?
  - id: ListDevice
    intent: List cloud devices registered to an entrypoint
    question: Which cloud devices are registered to my entrypoint?
  - id: HistoryDevice
    intent: Get a device's registration history
    question: What is the registration history of a cloud device?
  - id: RemoveDevice
    intent: Unregister a cloud device
    question: How do I remove a cloud device from an entrypoint?
  phrasing_ops: 4
  slug: payabli-cloud-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The Customer API from Payabli — 4 operation(s) for customer.
  name: Payabli Customer API
  phrasing_intents:
  - id: AddCustomer
    intent: Create a customer record
    question: How do I add a new customer to an entrypoint?
  - id: GetCustomer
    intent: Get a customer record
    question: What details are stored for a customer?
  - id: UpdateCustomer
    intent: Update a customer record
    question: How do I change a customer's address or phone number?
  - id: DeleteCustomer
    intent: Delete a customer record
    question: How do I permanently remove a customer?
  - id: LinkCustomerTransaction
    intent: Link a customer to a transaction
    question: How do I attach a transaction to a customer?
  - id: RequestConsent
    intent: Send a consent opt-in email
    question: How do I send a consent email to a customer?
  phrasing_ops: 6
  slug: payabli-customer-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The Export API from Payabli — 29 operation(s) for export.
  name: Payabli Export API
  phrasing_intents:
  - id: ExportBatches
    intent: Export a paypoint's batches
    question: Can I export the batches for one paypoint?
  - id: ExportBatchesOrg
    intent: Export an organization's batches
    question: Can I export the batches for an organization?
  - id: ExportBatchDetails
    intent: Export batch details for a paypoint
    question: Can I export the details of each batch for a paypoint?
  - id: ExportBatchDetailsOrg
    intent: Export an org's batch details
    question: Can I export the batch details for a whole organization?
  - id: ExportSettlements
    intent: Export settled transactions for a paypoint
    question: Can I export the transactions that have settled for a paypoint?
  - id: ExportSettlementsOrg
    intent: Export settled transactions for an organization
    question: Can I export settled transactions for an organization?
  - id: ExportTransactions
    intent: Export transactions for an entrypoint
    question: Can I download an entrypoint's transactions as XLSX or CSV?
  - id: ExportTransactionsOrg
    intent: Export transactions for an org
    question: Can I export all transactions for an organization?
  phrasing_ops: 29
  slug: payabli-export-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The Funding API from Payabli — 1 operation(s) for funding.
  name: Payabli Funding API
  phrasing_intents:
  - id: DepositFunds
    intent: Deposit funds into a paypoint
    question: How do I add money to a paypoint's available balance?
  phrasing_ops: 1
  slug: payabli-funding-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The ghostCard API from Payabli — 2 operation(s) for ghostcard.
  name: Payabli Ghost Card API
  phrasing_intents:
  - id: CreateGhostCard
    intent: Create a multi-use ghost card for a vendor
    question: How do I issue reusable virtual cards to vendors for recurring payments?
  - id: UpdateCard
    intent: Activate or deactivate a virtual card
    question: How do I cancel a ghost card I issued to a vendor?
  phrasing_ops: 2
  slug: payabli-ghostcard-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The Import API from Payabli — 3 operation(s) for import.
  name: Payabli Import API
  phrasing_intents:
  - id: ImportCustomer
    intent: Import a list of customers from a CSV
    question: How do I bulk import a list of customers from a CSV file?
  - id: ImportVendor
    intent: Import a list of vendors from a CSV
    question: Can I bulk import vendors from a CSV file?
  - id: ImportBills
    intent: Import a list of bills from a CSV
    question: How do I import a batch of bills from a CSV?
  phrasing_ops: 3
  slug: payabli-import-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The Invoice API from Payabli — 8 operation(s) for invoice.
  name: Payabli Invoice API
  phrasing_intents:
  - id: AddInvoice
    intent: Create an invoice in an entrypoint
    question: How do I create an invoice for a customer in a paypoint?
  - id: GetInvoice
    intent: Get an invoice by ID
    question: How do I look up one invoice by its ID?
  - id: EditInvoice
    intent: Update an invoice's details
    question: How do I change the amount or due date on an invoice?
  - id: DeleteInvoice
    intent: Delete an invoice
    question: How do I delete an invoice from a paypoint?
  - id: SendInvoice
    intent: Email an invoice to the customer
    question: How do I email an invoice to the customer?
  - id: GetAttachedFileFromInvoice
    intent: Download a file attached to an invoice
    question: How do I download a file that was attached to an invoice?
  - id: deleteAttachedFromInvoice
    intent: Remove an attached file from an invoice
    question: How do I remove a file from an invoice?
  - id: GetInvoiceNumber
    intent: Get the next invoice number for an entrypoint
    question: What invoice number will the next invoice get in a paypoint?
  phrasing_ops: 11
  slug: payabli-invoice-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The Management API from Payabli — 1 operation(s) for management.
  name: Payabli Management API
  phrasing_intents:
  - id: VerifyAccountDetails
    intent: Verify a bank account's details
    question: How do I check whether a bank account routing and account number actually exist?
  phrasing_ops: 1
  slug: payabli-management-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The moneyIn API from Payabli — 19 operation(s) for moneyin.
  name: Payabli Money In API
  phrasing_intents:
  - id: getpaidv2
    intent: Charge a card or ACH in one step (v2)
    question: How do I take a card or ACH payment in a single step with the v2 API?
  - id: authorizev2
    intent: Authorize a card payment (v2)
    question: How do I authorize a card payment without capturing it yet, using the v2 API?
  - id: capturev2
    intent: Capture an authorized transaction (v2)
    question: How do I capture an authorized transaction with the v2 API?
  - id: voidv2
    intent: Void an uncaptured transaction (v2)
    question: How do I void a transaction that hasn't been settled yet, using the v2 API?
  - id: refundv2
    intent: Refund a settled transaction (v2)
    question: How do I give a full refund to a customer after their transaction has settled, using the v2 API?
  - id: refundv2amount
    intent: Partially refund a settled transaction (v2)
    question: How do I refund only part of a settled transaction with the v2 API?
  - id: getpaid
    intent: Make a transaction (legacy)
    question: How do I take a payment in one step with the older Make a transaction endpoint?
  - id: Authorize
    intent: Authorize a card transaction (legacy)
    question: Can I authorize a card transaction with the legacy Authorize endpoint?
  phrasing_ops: 19
  slug: payabli-moneyin-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The moneyOut API from Payabli — 12 operation(s) for moneyout.
  name: Payabli Money Out API
  phrasing_intents:
  - id: AuthorizeOut
    intent: Authorize a vendor payout
    question: How do I authorize a vendor payout before it settles?
  - id: CaptureOut
    intent: Capture one authorized payout
    question: How do I capture a single authorized vendor payout?
  - id: CaptureAllOut
    intent: Capture many authorized payouts
    question: Can I capture a batch of authorized vendor payouts in one request?
  - id: CancelOutDelete
    intent: Cancel a payout by ID (DELETE)
    question: Can I cancel a vendor payout by its ID with a DELETE request?
  - id: CancelOutGet
    intent: Cancel a payout by ID (GET)
    question: Can I cancel a vendor payout by its ID with a GET request?
  - id: CancelAllOut
    intent: Cancel a list of payouts
    question: Can I cancel several vendor payouts at once?
  - id: PayoutDetails
    intent: Get a processed payout
    question: What happened to a vendor payout that has already processed?
  - id: GetCheckImage
    intent: Get a check image for a payout
    question: Can I retrieve the check image for a processed payout?
  phrasing_ops: 13
  slug: payabli-moneyout-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The Notification API from Payabli — 3 operation(s) for notification.
  name: Payabli Notification API
  phrasing_intents:
  - id: AddNotification
    intent: Create a notification or auto-generated report
    question: How do I create a new notification or auto-generated report?
  - id: GetNotification
    intent: Get a notification or auto-generated report
    question: How do I look up one notification's details?
  - id: UpdateNotification
    intent: Update a notification or auto-generated report
    question: How do I edit an existing notification?
  - id: DeleteNotification
    intent: Delete a notification or auto-generated report
    question: How do I delete a notification?
  - id: GetReportFile
    intent: Download an exported report
    question: How do I download a generated report as a file?
  phrasing_ops: 5
  slug: payabli-notification-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The Notificationlogs API from Payabli — 4 operation(s) for notificationlogs.
  name: Payabli Notificationlogs API
  phrasing_intents:
  - id: searchNotificationLogs
    intent: Search notification logs
    question: How do I see which payment notifications failed for my organization last month?
  - id: getNotificationLog
    intent: Get a notification log entry
    question: What happened when a particular notification was sent?
  - id: retryNotificationLog
    intent: Retry a single notification
    question: Can I resend one notification that failed?
  - id: bulkRetryNotificationLogs
    intent: Retry many notifications at once
    question: Can I retry up to 50 failed notifications in one request?
  phrasing_ops: 4
  slug: payabli-notificationlogs-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The Ocr API from Payabli — 2 operation(s) for ocr.
  name: Payabli Ocr API
  phrasing_intents:
  - id: OcrDocumentForm
    intent: Upload a scanned image for OCR
    question: How do I send a scanned bill image to Payabli for OCR processing?
  - id: OcrDocumentJson
    intent: Submit OCR results from a JSON document
    question: Can I send OCR results as JSON instead of uploading a file?
  phrasing_ops: 2
  slug: payabli-ocr-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The Organization API from Payabli — 6 operation(s) for organization.
  name: Payabli Organization API
  phrasing_intents:
  - id: AddOrganization
    intent: Create a suborganization
    question: How do I create a suborganization under a parent organization?
  - id: GetOrganization
    intent: Get full details of an organization
    question: What are the full details of a suborganization by its ID?
  - id: GetBasicOrganization
    intent: Get basic details by entry name
    question: How do I get an organization's basic details from its entry name?
  - id: GetBasicOrganizationById
    intent: Get basic details by organization ID
    question: Can I get just the basic details of an organization from its ID?
  - id: GetSettingsOrganization
    intent: Get an organization's settings
    question: What settings are configured for an organization?
  - id: EditOrganization
    intent: Update an organization's details
    question: How do I change an organization's name or website?
  - id: DeleteOrganization
    intent: Delete an organization
    question: How do I delete a suborganization?
  phrasing_ops: 7
  slug: payabli-organization-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The paymentMethodDomain API from Payabli — 5 operation(s) for paymentmethoddomain.
  name: Payabli Payment Method Domain API
  phrasing_intents:
  - id: AddPaymentMethodDomain
    intent: Add a payment method domain
    question: How do I add a domain so Apple Pay and Google Pay work on my site?
  - id: CascadePaymentMethodDomain
    intent: Cascade a payment method domain to children
    question: How do I push a payment method domain down to all my paypoints and suborganizations?
  - id: VerifyPaymentMethodDomain
    intent: Verify a payment method domain
    question: How do I verify a new payment method domain?
  - id: GetPaymentMethodDomain
    intent: Get a payment method domain
    question: What settings does a payment method domain have?
  - id: UpdatePaymentMethodDomain
    intent: Update a payment method domain
    question: How do I change the Apple Pay or Google Pay settings on a domain?
  - id: DeletePaymentMethodDomain
    intent: Delete a payment method domain
    question: How do I delete a payment method domain?
  - id: ListPaymentMethodDomains
    intent: List payment method domains
    question: Which payment method domains belong to my organization?
  phrasing_ops: 7
  slug: payabli-paymentmethoddomain-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The payoutSubscription API from Payabli — 2 operation(s) for payoutsubscription.
  name: Payabli Payout Subscription API
  phrasing_intents:
  - id: CreatePayoutSubscription
    intent: Create a recurring payout subscription
    question: How do I set up automatic payouts to a vendor on a schedule?
  - id: GetPayoutSubscription
    intent: Get a payout subscription
    question: What are the details of a payout subscription?
  - id: UpdatePayoutSubscription
    intent: Update a payout subscription
    question: Can I change the payment method on an existing payout subscription?
  - id: DeletePayoutSubscription
    intent: Delete a payout subscription
    question: How do I stop future payouts to a vendor by deleting its subscription?
  phrasing_ops: 4
  slug: payabli-payoutsubscription-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The Paypoint API from Payabli — 7 operation(s) for paypoint.
  name: Payabli Paypoint API
  phrasing_intents:
  - id: getEntryConfig
    intent: Get a paypoint's details
    question: What are the details of a paypoint?
  - id: getPage
    intent: Get a payment page on a paypoint
    question: What does a payment page on a paypoint look like?
  - id: removePage
    intent: Delete a payment page
    question: How do I delete a payment page from a paypoint?
  - id: getBasicEntry
    intent: Get a paypoint's basic details
    question: What basic details are stored for a paypoint?
  - id: getBasicEntryById
    intent: Get a paypoint by ID
    question: Can I look up a paypoint using its paypoint ID?
  - id: settingsPage
    intent: Get a paypoint's settings
    question: What custom fields and invoicing settings does a paypoint have?
  - id: saveLogo
    intent: Upload a logo to a paypoint
    question: How do I upload a logo to a paypoint?
  - id: migrate
    intent: Migrate a paypoint to another organization
    question: How do I move a paypoint to a different parent organization?
  phrasing_ops: 8
  slug: payabli-paypoint-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The Query API from Payabli — 42 operation(s) for query.
  name: Payabli Query API
  phrasing_intents:
  - id: ListTransactions
    intent: List a paypoint's transactions
    question: How do I see all the transactions processed through one of my paypoints?
  - id: ListTransactionsOrg
    intent: List an organization's transactions
    question: How do I pull every transaction for an organization?
  - id: ListSettlements
    intent: List a paypoint's settled transactions
    question: Which transactions on a paypoint have settled?
  - id: ListSettlementsOrg
    intent: List an organization's settled transactions
    question: How do I get the settled transactions for an organization?
  - id: ListBatches
    intent: List a paypoint's batches
    question: What batches have been run on a paypoint?
  - id: ListBatchesOrg
    intent: List an organization's batches
    question: How do I see the batches run for an organization?
  - id: ListBatchDetails
    intent: List settled and unsettled transactions in batches
    question: Which transactions have settled and which are still pending for a paypoint?
  - id: ListBatchDetailsOrg
    intent: List batch details for an organization
    question: How do I see the settled and unsettled transactions in an org's batches?
  phrasing_ops: 42
  slug: payabli-query-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The Statistic API from Payabli — 4 operation(s) for statistic.
  name: Payabli Statistic API
  phrasing_intents:
  - id: SubStats
    intent: Get subscription statistics for a paypoint or organization
    question: How many subscriptions has a paypoint had in the last 30 days?
  - id: CustomerBasicStats
    intent: Get a customer's basic statistics
    question: What has a customer paid so far this year?
  - id: VendorBasicStats
    intent: Get a vendor's basic statistics
    question: How much has a vendor processed this year to date?
  - id: BasicStats
    intent: Get basic statistics for a paypoint or organization
    question: What has an organization earned this month?
  phrasing_ops: 4
  slug: payabli-statistic-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The Subscription API from Payabli — 2 operation(s) for subscription.
  name: Payabli Subscription API
  phrasing_intents:
  - id: NewSubscription
    intent: Create a subscription or scheduled payment
    question: How do I set up a subscription that runs on a schedule?
  - id: GetSubscription
    intent: Get a subscription's details
    question: What are the details of a subscription?
  - id: UpdateSubscription
    intent: Update a subscription
    question: How do I change a subscription's schedule?
  - id: RemoveSubscription
    intent: Delete a subscription
    question: How do I stop a subscription and prevent future charges?
  phrasing_ops: 4
  slug: payabli-subscription-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The Templates API from Payabli — 4 operation(s) for templates.
  name: Payabli Templates API
  phrasing_intents:
  - id: getlinkTemplate
    intent: Generate a boarding link from a template
    question: How do I generate a boarding link from a boarding template?
  - id: getTemplate
    intent: Get a boarding template's details
    question: What fields does a boarding template contain?
  - id: ListTemplates
    intent: List boarding templates for an organization
    question: Which boarding templates exist for my organization?
  - id: DeleteTemplate
    intent: Delete a boarding template
    question: How do I delete a boarding template?
  phrasing_ops: 4
  slug: payabli-templates-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The Token API from Payabli — 1 operation(s) for token.
  name: Payabli Token API
  phrasing_intents:
  - id: createServerSideToken
    intent: Get a server-side access token
    question: How do I get a short-lived bearer token for my server-to-server integration?
  phrasing_ops: 1
  slug: payabli-token-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The tokenStorage API from Payabli — 2 operation(s) for tokenstorage.
  name: Payabli Token Storage API
  phrasing_intents:
  - id: AddMethod
    intent: Save a payment method for reuse
    question: How do I tokenize a card or ACH so I can charge it later?
  - id: GetMethod
    intent: Get a saved payment method
    question: What card or ACH is stored under a given method ID?
  - id: UpdateMethod
    intent: Update a saved payment method
    question: Can I change the description on a payment method I already saved?
  - id: RemoveMethod
    intent: Delete a saved payment method
    question: How do I remove a card or ACH from a customer's stored methods?
  phrasing_ops: 4
  slug: payabli-tokenstorage-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The User API from Payabli — 10 operation(s) for user.
  name: Payabli User API
  phrasing_intents:
  - id: AddUser
    intent: Add a user to an organization
    question: How do I add a new employee to my Payabli organization?
  - id: GetUser
    intent: Get a user's details
    question: What are the details of a specific user in my organization?
  - id: EditUser
    intent: Update a user's details
    question: How do I change a user's phone number or language?
  - id: DeleteUser
    intent: Delete a user from an organization
    question: How do I remove a user from my organization?
  - id: EditMfaUser
    intent: Enable or disable MFA for a user
    question: How do I turn multi-factor authentication on or off for a user?
  - id: AuthUser
    intent: Authenticate a user
    question: How do I log in a user with their email and password?
  - id: AuthRefreshUser
    intent: Refresh a user's authentication token
    question: How do I get a fresh authentication token for a logged-in user?
  - id: LogoutUser
    intent: Log a user out of the system
    question: How do I log a user out of the Payabli system?
  phrasing_ops: 12
  slug: payabli-user-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The Vendor API from Payabli — 5 operation(s) for vendor.
  name: Payabli Vendor API
  phrasing_intents:
  - id: AddVendor
    intent: Create a vendor
    question: How do I add a new vendor to my entrypoint?
  - id: GetVendor
    intent: Get a vendor's details
    question: What is the status and payment acceptance info of a vendor?
  - id: EditVendor
    intent: Update a vendor's information
    question: How do I change a vendor's address or phone number?
  - id: DeleteVendor
    intent: Delete a vendor record
    question: Can I delete a vendor from the system by their ID?
  - id: EnrichVendor
    intent: Enrich a vendor with AI
    question: Can AI scan a vendor's invoices and web presence to fill in their details?
  - id: ScheduleEnrichmentCall
    intent: Schedule an AI outreach call to a vendor
    question: How do I get a vendor's preferred payment method by phone?
  - id: GetEnrichmentCallStatus
    intent: Check a vendor's outreach call status
    question: Has the AI outreach call to a vendor gone through?
  phrasing_ops: 7
  slug: payabli-vendor-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The Wallet API from Payabli — 4 operation(s) for wallet.
  name: Payabli Wallet API
  phrasing_intents:
  - id: ConfigureApplePayOrganization
    intent: Configure Apple Pay for an organization
    question: How do I turn on Apple Pay for my whole organization?
  - id: ConfigureApplePayPaypoint
    intent: Enable Apple Pay on a paypoint
    question: How do I activate Apple Pay for a Payabli paypoint?
  - id: ConfigureGooglePayOrganization
    intent: Configure Google Pay for an organization
    question: How do I activate Google Pay for my organization?
  - id: ConfigureGooglePayPaypoint
    intent: Enable Google Pay on a paypoint
    question: How do I activate Google Pay for a Payabli paypoint?
  phrasing_ops: 4
  slug: payabli-wallet-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The Webhooks API from Payabli — 0 operation(s) for webhooks.
  name: Payabli Webhooks API
  slug: payabli-webhooks-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The Hosted Payment Pages API from Payabli — 3 operation(s) for hosted payment pages.
  name: Payabli Hosted Payment Pages API
  phrasing_intents:
  - id: newPage
    intent: Create a payment page for a paypoint
    question: How do I create a payment page for an existing paypoint?
  - id: savePage
    intent: Update a payment page
    question: How do I change the amount or settings on an existing payment page?
  - id: loadPage
    intent: Get a payment page's details
    question: What amount and receipt settings does a payment page have?
  phrasing_ops: 3
  slug: payabli-hosted-payment-pages-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The Line Item API from Payabli — 3 operation(s) for line item.
  name: Payabli Line Item API
  phrasing_intents:
  - id: AddItem
    intent: Add a product or service to an entrypoint catalog
    question: How do I add a new product or service to an entrypoint's catalog?
  - id: GetItem
    intent: Get an item from an entrypoint
    question: What is the cost and description of a specific item in my entrypoint?
  - id: UpdateItem
    intent: Update an item in an entrypoint
    question: How do I change the price of an item already in my entrypoint?
  - id: DeleteItem
    intent: Delete an item from an entrypoint
    question: How do I remove a product from my entrypoint's catalog?
  - id: ListLineItems
    intent: List items in an entrypoint
    question: What products and services are in my entrypoint's catalog?
  phrasing_ops: 5
  slug: payabli-line-item-api
- baseURL: https://api.payabli.com/api
  baseurl_source: declared
  description: The Payment Link API from Payabli — 11 operation(s) for payment link.
  name: Payabli Payment Link API
  phrasing_intents:
  - id: AddPayLinkFromInvoice
    intent: Generate a payment link from an invoice
    question: How do I send a payment link for a customer invoice?
  - id: AddPayLinkFromBill
    intent: Generate a payment link from a bill
    question: How do I generate a payment link for a vendor bill?
  - id: getPayLinkFromId
    intent: Get a payment link by ID
    question: How do I look up a payment link I already generated?
  - id: pushPayLinkFromId
    intent: Send a payment link by email or text
    question: How do I text a payment link to a customer's phone number?
  - id: updatePayLinkFromId
    intent: Update a payment link's details
    question: How do I change the message or logo on an existing payment link?
  - id: refreshPayLinkFromId
    intent: Refresh a payment link's content
    question: How do I refresh a payment link after I changed its details?
  - id: deletePayLinkFromId
    intent: Delete a payment link
    question: How do I delete a payment link I no longer need?
  - id: sendPayLinkFromId
    intent: Email a payment link to an address
    question: How do I email a payment link to a customer?
  phrasing_ops: 11
  slug: payabli-payment-link-api
artifact_total: 124
collections:
- collection_type: postman
  name: API reference Bill API
  slug: postman-payabli-bill-api
- collection_type: postman
  name: API reference Bill Boarding API
  slug: postman-payabli-boarding-api
- collection_type: postman
  name: API reference Bill chargeBacks API
  slug: postman-payabli-chargebacks-api
- collection_type: postman
  name: API reference Bill checkCapture API
  slug: postman-payabli-checkcapture-api
- collection_type: postman
  name: API reference Bill Cloud API
  slug: postman-payabli-cloud-api
- collection_type: postman
  name: API reference Bill Customer API
  slug: postman-payabli-customer-api
- collection_type: postman
  name: API reference Bill Export API
  slug: postman-payabli-export-api
- collection_type: postman
  name: API reference Bill Funding API
  slug: postman-payabli-funding-api
- collection_type: postman
  name: API reference Bill ghostCard API
  slug: postman-payabli-ghostcard-api
- collection_type: postman
  name: API reference Bill hostedPaymentPages API
  slug: postman-payabli-hostedpaymentpages-api
- collection_type: postman
  name: API reference Bill Import API
  slug: postman-payabli-import-api
- collection_type: postman
  name: API reference Bill Invoice API
  slug: postman-payabli-invoice-api
- collection_type: postman
  name: API reference Bill lineItem API
  slug: postman-payabli-lineitem-api
- collection_type: postman
  name: API reference Bill Management API
  slug: postman-payabli-management-api
- collection_type: postman
  name: API reference Bill moneyIn API
  slug: postman-payabli-moneyin-api
- collection_type: postman
  name: API reference Bill moneyOut API
  slug: postman-payabli-moneyout-api
- collection_type: postman
  name: API reference Bill Notification API
  slug: postman-payabli-notification-api
- collection_type: postman
  name: API reference Bill Notificationlogs API
  slug: postman-payabli-notificationlogs-api
- collection_type: postman
  name: API reference Bill Ocr API
  slug: postman-payabli-ocr-api
- collection_type: postman
  name: API reference Bill Organization API
  slug: postman-payabli-organization-api
- collection_type: postman
  name: API reference Bill paymentLink API
  slug: postman-payabli-paymentlink-api
- collection_type: postman
  name: API reference Bill paymentMethodDomain API
  slug: postman-payabli-paymentmethoddomain-api
- collection_type: postman
  name: API reference Bill payoutSubscription API
  slug: postman-payabli-payoutsubscription-api
- collection_type: postman
  name: API reference Bill Paypoint API
  slug: postman-payabli-paypoint-api
- collection_type: postman
  name: API reference Bill Query API
  slug: postman-payabli-query-api
- collection_type: postman
  name: API reference Bill Statistic API
  slug: postman-payabli-statistic-api
- collection_type: postman
  name: API reference Bill Subscription API
  slug: postman-payabli-subscription-api
- collection_type: postman
  name: API reference Bill Templates API
  slug: postman-payabli-templates-api
- collection_type: postman
  name: API reference Bill Token API
  slug: postman-payabli-token-api
- collection_type: postman
  name: API reference Bill tokenStorage API
  slug: postman-payabli-tokenstorage-api
- collection_type: postman
  name: API reference Bill User API
  slug: postman-payabli-user-api
- collection_type: postman
  name: API reference Bill Vendor API
  slug: postman-payabli-vendor-api
- collection_type: postman
  name: API reference Bill Wallet API
  slug: postman-payabli-wallet-api
- collection_type: open
  name: API reference Bill API
  slug: open-payabli-bill-api
- collection_type: open
  name: API reference Bill Boarding API
  slug: open-payabli-boarding-api
- collection_type: open
  name: API reference Bill chargeBacks API
  slug: open-payabli-chargebacks-api
- collection_type: open
  name: API reference Bill checkCapture API
  slug: open-payabli-checkcapture-api
- collection_type: open
  name: API reference Bill Cloud API
  slug: open-payabli-cloud-api
- collection_type: open
  name: API reference Bill Customer API
  slug: open-payabli-customer-api
- collection_type: open
  name: API reference Bill Export API
  slug: open-payabli-export-api
- collection_type: open
  name: API reference Bill Funding API
  slug: open-payabli-funding-api
- collection_type: open
  name: API reference Bill ghostCard API
  slug: open-payabli-ghostcard-api
- collection_type: open
  name: API reference Bill hostedPaymentPages API
  slug: open-payabli-hostedpaymentpages-api
- collection_type: open
  name: API reference Bill Import API
  slug: open-payabli-import-api
- collection_type: open
  name: API reference Bill Invoice API
  slug: open-payabli-invoice-api
- collection_type: open
  name: API reference Bill lineItem API
  slug: open-payabli-lineitem-api
- collection_type: open
  name: API reference Bill Management API
  slug: open-payabli-management-api
- collection_type: open
  name: API reference Bill moneyIn API
  slug: open-payabli-moneyin-api
- collection_type: open
  name: API reference Bill moneyOut API
  slug: open-payabli-moneyout-api
- collection_type: open
  name: API reference Bill Notification API
  slug: open-payabli-notification-api
- collection_type: open
  name: API reference Bill Notificationlogs API
  slug: open-payabli-notificationlogs-api
- collection_type: open
  name: API reference Bill Ocr API
  slug: open-payabli-ocr-api
- collection_type: open
  name: API reference Bill Organization API
  slug: open-payabli-organization-api
- collection_type: open
  name: API reference Bill paymentLink API
  slug: open-payabli-paymentlink-api
- collection_type: open
  name: API reference Bill paymentMethodDomain API
  slug: open-payabli-paymentmethoddomain-api
- collection_type: open
  name: API reference Bill payoutSubscription API
  slug: open-payabli-payoutsubscription-api
- collection_type: open
  name: API reference Bill Paypoint API
  slug: open-payabli-paypoint-api
- collection_type: open
  name: API reference Bill Query API
  slug: open-payabli-query-api
- collection_type: open
  name: API reference Bill Statistic API
  slug: open-payabli-statistic-api
- collection_type: open
  name: API reference Bill Subscription API
  slug: open-payabli-subscription-api
- collection_type: open
  name: API reference Bill Templates API
  slug: open-payabli-templates-api
- collection_type: open
  name: API reference Bill Token API
  slug: open-payabli-token-api
- collection_type: open
  name: API reference Bill tokenStorage API
  slug: open-payabli-tokenstorage-api
- collection_type: open
  name: API reference Bill User API
  slug: open-payabli-user-api
- collection_type: open
  name: API reference Bill Vendor API
  slug: open-payabli-vendor-api
- collection_type: open
  name: API reference Bill Wallet API
  slug: open-payabli-wallet-api
common:
- group: commercial
  href: https://artifacts.apis.io/payabli/plans/payabli-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/payabli-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/payabli/capabilities/payabli-capability-edges.yml
  title: Payabli Business Capability Map
  type: CapabilityMap
  url: capabilities/payabli-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/payabli/overview
- group: auth
  href: https://artifacts.apis.io/payabli/security/payabli-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/payabli-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/payabli/security/payabli-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/payabli-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/payabli/agentic-access/payabli-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/payabli-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/payabli/authentication/payabli-authentication.yml
  title: ''
  type: Authentication
  url: authentication/payabli-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://payabli.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://payabli.com/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.payabli.com/home
- group: docs
  title: ''
  type: APIReference
  url: https://docs.payabli.com/developers/api-reference/api-overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.payabli.com/guides/platform-getting-started-overview
- group: operate
  title: ''
  type: Support
  url: https://payabli.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://payabli.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/payabli
- group: commercial
  title: ''
  type: Pricing
  url: https://payabli.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.payabli.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://payabli.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://payabli.com/privacy-policy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.payabli.com/changelog
- group: agent
  href: https://artifacts.apis.io/payabli/llms/payabli-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/payabli-llms.txt
- group: agent
  href: https://artifacts.apis.io/payabli/mcp/payabli-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/payabli-mcp.yml
- group: build
  href: https://artifacts.apis.io/payabli/packages/payabli-packages.yml
  title: ''
  type: Packages
  url: packages/payabli-packages.yml
- group: build
  href: https://artifacts.apis.io/payabli/packages/payabli-packages.yml
  title: ''
  type: SDKs
  url: packages/payabli-packages.yml
- group: build
  href: https://artifacts.apis.io/payabli/cli/payabli-cli.yml
  title: ''
  type: CLI
  url: cli/payabli-cli.yml
- group: design
  href: https://artifacts.apis.io/payabli/components/payabli-components.yml
  title: ''
  type: Components
  url: components/payabli-components.yml
- group: start
  href: https://artifacts.apis.io/payabli/sandbox/payabli-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/payabli-sandbox.yml
- group: design
  href: https://artifacts.apis.io/payabli/conventions/payabli-conventions.yml
  title: ''
  type: Conventions
  url: conventions/payabli-conventions.yml
- group: design
  href: https://artifacts.apis.io/payabli/conventions/payabli-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/payabli-conventions.yml
- group: design
  href: https://artifacts.apis.io/payabli/errors/payabli-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/payabli-problem-types.yml
- group: build
  href: https://artifacts.apis.io/payabli/errors/payabli-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/payabli-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/payabli/lifecycle/payabli-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/payabli-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.payabli.com
- group: design
  href: https://artifacts.apis.io/payabli/conformance/payabli-conformance.yml
  title: ''
  type: Conformance
  url: conformance/payabli-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://payabli.com/security/
- group: design
  href: https://artifacts.apis.io/payabli/data-model/payabli-data-model.yml
  title: ''
  type: DataModel
  url: data-model/payabli-data-model.yml
- group: operate
  href: https://artifacts.apis.io/payabli/changelog/payabli-changelog.yml
  title: ''
  type: Changelog
  url: changelog/payabli-changelog.yml
- group: agent
  href: https://artifacts.apis.io/payabli/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/payabli/openapi/_original/payabli-webhooks-openapi.json
  title: ''
  type: Webhooks
  url: openapi/_original/payabli-webhooks-openapi.json
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.payabli.com/changelog
- group: other
  href: https://artifacts.apis.io/payabli/overlays/payabli-api-reference-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/payabli-api-reference-overlay.yaml
- group: other
  href: https://artifacts.apis.io/payabli/overlays/payabli-webhooks-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/payabli-webhooks-overlay.yaml
- group: other
  href: https://artifacts.apis.io/payabli/skills/payabli-AGENTS.md
  title: ''
  type: AgentsMd
  url: skills/payabli-AGENTS.md
- group: commercial
  href: https://artifacts.apis.io/payabli/terms/payabli-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/payabli-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/payabli/privacy/payabli-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/payabli-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/payabli/compliance/payabli-compliance.yml
  title: ''
  type: Attestations
  url: compliance/payabli-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/payabli/integration-skills
created: '2026-07-17'
description: Payabli is an embedded payments platform and fintech operating system that lets software companies integrate and monetize financial services directly inside their products through a single API. Its "three Ps" cover Pay In (payment acceptance and receivables), Pay Out (payables and disbursements), and Pay Ops (boarding, operations, reporting, and money movement). The platform provides card and ACH processing, tokenization, PCI-certified embedded checkout components, subscriptions and recurring billing, invoicing, vendor and customer management, disputes, and a webhook event surface, along with official server SDKs in eight languages, a hosted MCP server, and packaged agent skills.
finops:
- has_sources: true
  method: derived
  name: Payabli Finops
  primary_unit: ''
  service_category: ''
  slug: payabli-finops
  template: true
image: https://www.payabli.com/wp-content/uploads/Payablis-Brand-Refresh-and-Elevated-Website_Blog-Image-1.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.inkeep.com over HTTP; 2 tools listed.
  name: Payabli MCP Server
  slug: payabli
modified: '2026-07-20'
name: Payabli
nav: Providers
network: true
overview: 'Payabli publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Bill API, Boarding API, Charge Backs API, and 31 more. Tagged areas include Company, Payments, Embedded Payments, Fintech, and Payment Processing.


  The Payabli catalog on APIs.io includes 1 Spectral governance ruleset.


  Payabli''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 40 more developer resources.'
plans:
- name: Payabli Plans Pricing
  plan_count: 0
  slug: payabli-plans-pricing
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Payabli API Rules
  rule_count: 55
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 13
  slug: payabli-rules
score:
  band: strong
  composite: 61.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.45
      facet: regulatory
      mean: 19.5
      score: 29.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.5
  coverage:
    artifact_dirs: 43
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 57.9
    developer_ergonomics: 87.2
    discoverability: 75.0
    operational_transparency: 52.4
  previous_composite: 61.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 97.1
      total: 34
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 29.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/payabli/payabli-2026-08-07T191624.png
security:
- kind: authentication
  name: Payabli Authentication
  slug: payabli-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Payabli Domain Security
  slug: payabli-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Payabli Trust Center
  slug: payabli-trust-center
  summary_line: SOC 2, PCI DSS, GDPR
skill_count: 16
skills:
- name: payabli-accept-payments
  slug: payabli-accept-payments
  url: https://artifacts.apis.io/payabli/skills/payabli-accept-payments.md
- name: payabli-bills
  slug: payabli-bills
  url: https://artifacts.apis.io/payabli/skills/payabli-bills.md
- name: payabli-certification-prep
  slug: payabli-certification-prep
  url: https://artifacts.apis.io/payabli/skills/payabli-certification-prep.md
- name: payabli-customers
  slug: payabli-customers
  url: https://artifacts.apis.io/payabli/skills/payabli-customers.md
- name: payabli-disputes
  slug: payabli-disputes
  url: https://artifacts.apis.io/payabli/skills/payabli-disputes.md
- name: payabli-fundamentals
  slug: payabli-fundamentals
  url: https://artifacts.apis.io/payabli/skills/payabli-fundamentals.md
- name: payabli-getting-started
  slug: payabli-getting-started
  url: https://artifacts.apis.io/payabli/skills/payabli-getting-started.md
- name: payabli-invoices
  slug: payabli-invoices
  url: https://artifacts.apis.io/payabli/skills/payabli-invoices.md
- name: payabli-mcp-setup
  slug: payabli-mcp-setup
  url: https://artifacts.apis.io/payabli/skills/payabli-mcp-setup.md
- name: payabli-reporting
  slug: payabli-reporting
  url: https://artifacts.apis.io/payabli/skills/payabli-reporting.md
- name: payabli-send-payments
  slug: payabli-send-payments
  url: https://artifacts.apis.io/payabli/skills/payabli-send-payments.md
- name: payabli-subscriptions
  slug: payabli-subscriptions
  url: https://artifacts.apis.io/payabli/skills/payabli-subscriptions.md
- name: payabli-testing
  slug: payabli-testing
  url: https://artifacts.apis.io/payabli/skills/payabli-testing.md
- name: payabli-tokenization
  slug: payabli-tokenization
  url: https://artifacts.apis.io/payabli/skills/payabli-tokenization.md
- name: payabli-vendors
  slug: payabli-vendors
  url: https://artifacts.apis.io/payabli/skills/payabli-vendors.md
- name: payabli-webhooks
  slug: payabli-webhooks
  url: https://artifacts.apis.io/payabli/skills/payabli-webhooks.md
slug: payabli
tags:
- Company
- Payments
- Embedded Payments
- Fintech
- Payment Processing
- Payments API
- Payouts
- Billing
- ACH
- Cards
- Tokenization
- Webhook
website: https://payabli.com
---
