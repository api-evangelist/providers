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
    event_surface_described: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 141
  human_in_the_loop: 0
  name: Vic.ai Agentic Access
  operation_count: 217
  slug: vicai-agentic-access
  summary_line: 217 operations · 141 acting
api_count: 1
apis:
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: GL (General Ledger) accounts are part of your *ERP* **Masterdata**. In order to be associated with an invoice line item, key data about the account must be stored in Vic.ai. These operations allow que
  name: Vic.ai Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List GL accounts in Vic.ai
    question: Which general ledger accounts are stored in Vic.ai?
  - id: synchronizeAccounts
    intent: Synchronize accounts with the ERP
    question: How do I trigger a sync of my GL accounts with the ERP?
  - id: getAccount
    intent: Get one GL account
    question: What number and name does a specific GL account have?
  - id: upsertAccount
    intent: Upsert a GL account
    question: How do I create or update a general ledger account?
  - id: deleteAccount
    intent: Delete a GL account
    question: How do I delete a GL account from Vic.ai?
  phrasing_ops: 5
  slug: vicai-accounts-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: Restricts which sender addresses an email endpoint will accept. Each entry is either an `exact` match (full email address) or a `domain` match (everything from that domain). When the restriction is ac
  name: Vic.ai Allowed Senders API
  phrasing_intents:
  - id: listEmailEndpointAllowedSendersV2
    intent: List allowed senders on an email endpoint
    question: Which email addresses are allowed to send to my email endpoint?
  - id: createEmailEndpointAllowedSendersV2
    intent: Add allowed senders to an email endpoint
    question: How do I restrict an email endpoint to only certain senders?
  - id: deleteEmailEndpointAllowedSenderV2
    intent: Remove an allowed sender from an email endpoint
    question: Can I stop one sender from emailing my endpoint?
  phrasing_ops: 3
  slug: vicai-allowed-senders-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: 'Attachments are original invoice documents that can be processed by Vic.ai. ## Supported content types - `application/msword` - `application/pdf` - `application/vnd.ms-word.document.macroEnabled.12` -'
  name: Vic.ai Attachments API
  phrasing_intents:
  - id: uploadAttachment
    intent: Upload a file for processing
    question: How do I upload a scanned invoice so it gets turned into an invoice record?
  - id: getAttachmentStatus
    intent: Check an attachment's processing status
    question: Has my uploaded file been processed yet?
  phrasing_ops: 2
  slug: vicai-attachments-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: 'To initiate the authentication process, send a POST request to `/v0/token` with the payload as shown in the example below: ```json { "client_id": "VIC_CLIENT_ID", "client_secret": "VIC_CLIENT_SECRET" '
  name: Vic.ai Authentication API
  phrasing_intents:
  - id: obtainToken
    intent: Get an access token for the API
    question: How do I get an access token to call the Vic.ai API?
  phrasing_ops: 1
  slug: vicai-authentication-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: These are features that are not quite ready for general consumption and are liable to change. We will try not to break what is provided, but we can not guarantee that breakages won't happen.
  name: Vic.ai Beta Features API
  phrasing_intents:
  - id: listCsvReportsStatuses
    intent: List the status of analytics CSV reports
    question: Which analytics CSV reports are ready to download?
  - id: startCsvReportsGeneration
    intent: Generate analytics CSV reports
    question: How do I kick off a batch of analytics CSV reports?
  - id: downloadCsvReport
    intent: Download an analytics CSV report
    question: How do I download a specific analytics CSV report?
  - id: createBillV2
    intent: Import a bill from my system
    question: How do I import a bill from my ERP into Vic?
  - id: updateBillV2
    intent: Update an imported bill
    question: Can I edit a bill that was imported from my system?
  phrasing_ops: 5
  slug: vicai-beta-features-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: Bills are imported invoices that can be created and updated through the API. These operations allow you to create new bills and update existing ones that were previously imported via the API.
  name: Vic.ai Bills API
  phrasing_intents:
  - id: createBillV2
    intent: Import a bill from my ERP
    question: How do I import a bill from my ERP system so it shows up in Vic.ai?
  - id: updateBillV2
    intent: Update an imported bill
    question: Can I change the amount or due date of a bill I imported?
  phrasing_ops: 2
  slug: vicai-bills-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: The companies in the Vic system.
  name: Vic.ai Companies API
  phrasing_intents:
  - id: createOrganizationCompanyV2
    intent: Create a company under an organization
    question: How do I create a company under an organization I already have access to?
  - id: listCompaniesV2
    intent: Search companies across organizations
    question: Which companies exist across all organizations I have access to?
  - id: createCompanyV2
    intent: Create a company under my organization
    question: How do I create a company under the organization my OAuth client belongs to?
  - id: listCompanyTagsV2
    intent: List tags on a company
    question: What tags are assigned to a company?
  - id: createCompanyTagV2
    intent: Assign a tag to a company
    question: How do I mark a company as a group leader?
  - id: getCompanyV2
    intent: Get a company
    question: What details are stored for a company?
  - id: listCompanyUsersV2
    intent: List users attached to a company
    question: Who are the users attached to a company?
  - id: createCompanyUserV2
    intent: Create and attach a user to a company
    question: How do I add a new user to my company?
  phrasing_ops: 23
  slug: vicai-companies-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: Per-company configuration options that an integration partner can read and tune programmatically rather than by asking Vic.ai support. Requires partner authentication (obtain a token via `POST /v0/tok
  name: Vic.ai Company Settings API
  phrasing_intents:
  - id: getCompanySettingsV2
    intent: Get a company's configuration settings
    question: What backend mode and tax handling is a company configured with?
  - id: updateCompanySettingsV2
    intent: Update a company's settings
    question: How do I turn on purchase order matching for a company?
  phrasing_ops: 2
  slug: vicai-company-settings-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: Confirm or mark credits as failed after processing in your ERP.
  name: Vic.ai Credit Confirmations API
  phrasing_intents:
  - id: confirmCredit
    intent: Confirm a credit in the v0 API
    question: How do I confirm a credit in the v0 API so its confirmedAt timestamp is set?
  - id: bulkConfirmCredits
    intent: Bulk confirm credits in the v0 API
    question: Can I confirm many credits in one v0 request?
  - id: failCredit
    intent: Mark a credit as failed in the v0 API
    question: How do I record a remote error on a credit in the v0 API?
  - id: bulkFailCredits
    intent: Bulk mark credits as failed in the v0 API
    question: Can I bulk mark several credits as failed in the v0 API?
  - id: confirmCreditV2
    intent: Confirm a credit in the v2 API
    question: How do I confirm a credit for a company in the v2 API?
  - id: bulkConfirmCreditsV2
    intent: Bulk confirm credits in the v2 API
    question: Can I confirm many credits for one company in a single v2 request?
  - id: failCreditV2
    intent: Mark a credit as failed in the v2 API
    question: How do I record a remote error on a credit for a company in the v2 API?
  - id: bulkFailCreditsV2
    intent: Bulk mark credits as failed in the v2 API
    question: Can I bulk mark several credits as failed for one company in the v2 API?
  phrasing_ops: 8
  slug: vicai-credit-confirmations-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: Generate and retrieve reports
  name: Vic.ai CSV Reports API
  phrasing_intents:
  - id: listCsvReportsStatuses
    intent: List CSV report statuses
    question: Which CSV reports are ready to download?
  - id: startCsvReportsGeneration
    intent: Generate CSV reports
    question: How do I generate all CSV reports at once?
  - id: downloadCsvReport
    intent: Download a CSV report
    question: How do I download a CSV report?
  phrasing_ops: 3
  slug: vicai-csv-reports-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: Dimensions are part of your *ERP* **Masterdata**, and represent business categories that are associated with invoice line items, that Vic.ai can automatically assign to invoice line items. These opera
  name: Vic.ai Dimensions API
  phrasing_intents:
  - id: listDimensions
    intent: List dimensions
    question: What dimensions are stored in Vic.ai?
  - id: createDimension
    intent: Create a dimension
    question: How do I add a new dimension to Vic.ai?
  - id: synchronizeDimensions
    intent: Sync dimensions with the ERP
    question: How do I trigger a dimension sync from the ERP?
  - id: getDimension
    intent: Get a stored dimension
    question: Can I fetch one dimension that is stored in Vic.ai?
  - id: upsertDimension
    intent: Upsert a dimension
    question: How do I update an existing dimension or create a new one?
  - id: deleteDimension
    intent: Delete a stored dimension
    question: Can I delete a dimension that is stored in Vic.ai?
  - id: listDimensionDependencies
    intent: List dimensions that depend on a dimension
    question: Which dimensions depend on a given dimension?
  - id: replaceDimensionDependencies
    intent: Set a dimension's dependencies
    question: How do I set which dimensions depend on a dimension?
  phrasing_ops: 14
  slug: vicai-dimensions-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: Email endpoints are dedicated email addresses that Vic.ai monitors so your team can forward or send invoices, contracts, or receipts in by email. Each company can have multiple endpoints, each configu
  name: Vic.ai Email Endpoints API
  phrasing_intents:
  - id: listEmailEndpointsV2
    intent: List a company's email endpoints
    question: Which email endpoints does a company have for inbound emails?
  - id: createEmailEndpointV2
    intent: Create an email endpoint
    question: How do I create a new email endpoint for inbound emails?
  - id: getEmailEndpointV2
    intent: Get an email endpoint
    question: What are the details of a single email endpoint?
  - id: updateEmailEndpointV2
    intent: Update an email endpoint
    question: Can I change the local-part or domain of an existing email endpoint?
  - id: deleteEmailEndpointV2
    intent: Delete an email endpoint
    question: How do I permanently delete an email endpoint?
  phrasing_ops: 5
  slug: vicai-email-endpoints-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: 'Invoice approval flows define the criteria and steps for processing invoices through an approval workflow. These operations allow you to create, update, and manage approval flows with selection rules '
  name: Vic.ai Invoice Approval Flows API
  phrasing_intents:
  - id: listInvoiceApprovalFlowsV2
    intent: List invoice approval flows
    question: What invoice approval flows are set up for my company?
  - id: createInvoiceApprovalFlowV2
    intent: Create an invoice approval flow
    question: How do I route invoices automatically to an approval flow?
  - id: getInvoiceApprovalFlowV2
    intent: Get an invoice approval flow
    question: What steps and selection rules does a particular approval flow have?
  - id: updateInvoiceApprovalFlowV2
    intent: Update an invoice approval flow
    question: How do I change the steps of an existing approval flow?
  - id: deleteInvoiceApprovalFlowV2
    intent: Delete an invoice approval flow
    question: How do I remove an approval flow I no longer use?
  phrasing_ops: 5
  slug: vicai-invoice-approval-flows-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: 'These routes give you read-only access to two types of invoices: - Invoices which have not yet been posted to the ERP system (restricted access). - Invoices which have been posted to the ERP system.'
  name: Vic.ai Invoices API
  phrasing_intents:
  - id: listInvoices
    intent: List invoices in the legacy v0 API
    question: How do I list invoices in the older v0 API?
  - id: createInvoice
    intent: Create an invoice in the legacy v0 API
    question: How do I create an invoice through the v0 API?
  - id: getInvoice
    intent: Get raw data for a stored invoice
    question: What does Vic.ai store about an invoice I already uploaded?
  - id: ackInvoice
    intent: Confirm or reject an invoice post in the v0 API
    question: How do I tell the v0 API that an invoice was posted to my ERP?
  - id: deleteInvoice
    intent: Delete an invoice in the legacy v0 API
    question: How do I delete an invoice through the v0 API?
  - id: startProcessingInvoice
    intent: Start processing an invoice in the legacy v0 API
    question: How do I kick off invoice processing in the v0 API?
  - id: getInvoiceDocument
    intent: Get the invoice document file
    question: How do I download the scanned invoice image that was uploaded to Vic.ai?
  - id: uploadDocumentInvoice
    intent: Attach a scanned invoice document
    question: How do I attach a PDF of a scanned invoice so it can be processed?
  phrasing_ops: 21
  slug: vicai-invoices-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: Organizations within the Vic system. The old name for this resource is Account Firm. We are transitioning to the name of Organization.
  name: Vic.ai Organizations API
  phrasing_intents:
  - id: listOrganizationsV2
    intent: List organizations I can access
    question: Which organizations can my partner token see?
  - id: createOrganizationV2
    intent: Create an organization
    question: How do I create a new organization under my partner account?
  - id: getOrganizationV2
    intent: Get an organization
    question: What timezone and billing settings does an organization have?
  - id: listOrganizationUsersV2
    intent: List users in an organization
    question: Who are the users attached to an organization?
  - id: createOrganizationUserV2
    intent: Create a user in an organization
    question: How do I add a new user to an organization?
  - id: attachUserToOrganizationV2
    intent: Attach an existing user to an organization
    question: How do I attach a user who already exists to an organization?
  - id: removeUserFromOrganizationV2
    intent: Remove a user from an organization
    question: How do I remove a user from an organization?
  phrasing_ops: 7
  slug: vicai-organizations-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: Partner API for integration providers to provision new organizations and companies. Requires partner-level credentials obtained from Vic.
  name: Vic.ai Partners API
  phrasing_intents:
  - id: listOrganizationsV2
    intent: List organizations a partner can access
    question: Which organizations can my partner token see?
  - id: createOrganizationV2
    intent: Create an organization under a partner
    question: How do I create a new organization for my partner integration?
  - id: getOrganizationV2
    intent: Get an organization
    question: What timezone and details does a specific organization have?
  - id: createOrganizationCompanyV2
    intent: Create a company under an organization
    question: How do I create a company under an organization I already have access to?
  - id: listCompanyTagsV2
    intent: List tags assigned to a company
    question: Which tags are assigned to a company?
  - id: createCompanyTagV2
    intent: Assign a tag to a company
    question: How do I mark a company as a group leader?
  - id: getCompanySettingsV2
    intent: Get a company's settings
    question: What settings are configured on a company?
  - id: updateCompanySettingsV2
    intent: Update a company's settings
    question: How do I turn on invoice automation for a company?
  phrasing_ops: 8
  slug: vicai-partners-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: List and inspect payment batches.
  name: Vic.ai Payment Batches API
  phrasing_intents:
  - id: listPaymentBatches
    intent: List payment batches
    question: Which payment batches have been processed recently?
  - id: getPaymentBatch
    intent: Get a payment batch
    question: What payments and credits are in a specific batch?
  phrasing_ops: 2
  slug: vicai-payment-batches-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: Confirm or mark payments as failed after processing in your ERP.
  name: Vic.ai Payment Confirmations API
  phrasing_intents:
  - id: confirmPayment
    intent: Confirm a payment in the v0 API
    question: How do I confirm a payment through the v0 payments endpoint?
  - id: bulkConfirmPayments
    intent: Bulk confirm payments in the v0 API
    question: Can I confirm many payments in one v0 request?
  - id: failPayment
    intent: Mark a payment as failed in the v0 API
    question: How do I record a payment failure in the v0 API?
  - id: bulkFailPayments
    intent: Bulk mark payments as failed in the v0 API
    question: Can I mark several payments as failed in one v0 request?
  - id: confirmPaymentV2
    intent: Confirm a payment for a company
    question: How do I confirm a payment for one company through the v2 API?
  - id: bulkConfirmPaymentsV2
    intent: Bulk confirm payments for a company
    question: Can I confirm many payments for one company in a single v2 request?
  - id: failPaymentV2
    intent: Mark a company's payment as failed
    question: How do I record a payment failure for one company through the v2 API?
  - id: bulkFailPaymentsV2
    intent: Bulk mark a company's payments as failed
    question: Can I mark several of one company's payments as failed in a single v2 request?
  phrasing_ops: 8
  slug: vicai-payment-confirmations-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: Payment terms are part of your *ERP* **Masterdata**, and represent payment terms that Vic.ai can automatically assign to invoices. Some vendors may have a default payment term, and some invoices may h
  name: Vic.ai Payment Terms API
  phrasing_intents:
  - id: listPaymentTerms
    intent: List payment terms
    question: What payment terms are set up for our customers?
  - id: createPaymentTerm
    intent: Create a payment term
    question: How do I add a new payment term like Net 30?
  - id: synchronizePaymentTerms
    intent: Synchronize payment terms with the ERP
    question: How do I sync our payment terms back to the ERP?
  - id: getPaymentTerm
    intent: Get a payment term
    question: What are the details of a specific payment term?
  - id: updatePaymentTerm
    intent: Update a payment term
    question: How do I change the number of days a customer has to pay?
  - id: deletePaymentTerm
    intent: Delete a payment term
    question: How do I remove a payment term we no longer use?
  phrasing_ops: 6
  slug: vicai-payment-terms-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: Manage individual line items within a purchase order.
  name: Vic.ai Purchase Order Line Items API
  phrasing_intents:
  - id: createPurchaseOrderLineItem
    intent: Add a line item to a purchase order
    question: How do I add a new product line to a purchase order?
  - id: getPurchaseOrderLineItem
    intent: Get a purchase order line item
    question: What product and quantity does a purchase order line item describe?
  - id: updatePurchaseOrderLineItem
    intent: Update a purchase order line item
    question: Can I change the quantity received on a purchase order line item?
  - id: deletePurchaseOrderLineItem
    intent: Delete a purchase order line item
    question: Can I remove a line item from a purchase order?
  - id: closePurchaseOrderLineItem
    intent: Close a purchase order line item
    question: How do I close a purchase order line item?
  - id: openPurchaseOrderLineItem
    intent: Open a purchase order line item
    question: How do I reopen a closed purchase order line item?
  phrasing_ops: 6
  slug: vicai-purchase-order-line-items-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: The purchase orders.
  name: Vic.ai Purchase Orders API
  phrasing_intents:
  - id: listPurchaseOrders
    intent: List purchase orders
    question: Which purchase orders have been issued in the last month?
  - id: createPurchaseOrder
    intent: Create a purchase order
    question: How do I create a purchase order from my ERP?
  - id: synchronizePurchaseOrders
    intent: Synchronize purchase orders with the ERP
    question: How do I force the ERP to sync its purchase orders?
  - id: getPurchaseOrder
    intent: Get a purchase order
    question: How do I look up a purchase order by its number?
  - id: updatePurchaseOrder
    intent: Update a purchase order
    question: Can I change the vendor or amount on an existing purchase order?
  - id: deletePurchaseOrder
    intent: Delete a purchase order
    question: How do I delete a purchase order?
  - id: processPurchaseOrder
    intent: Process a purchase order
    question: How do I trigger purchase order processing manually?
  - id: closePurchaseOrder
    intent: Close a purchase order
    question: How do I close a purchase order?
  phrasing_ops: 9
  slug: vicai-purchase-orders-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: Status requests on the state of the Vic.ai system.
  name: Vic.ai Status API
  phrasing_intents:
  - id: healthCheck
    intent: Check the API health
    question: Is the Vic.ai API up and responding?
  phrasing_ops: 1
  slug: vicai-status-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: 'Synchronization is explicit and it is up to the integration to call each resource in the order deemed appropriate. When calling any synchronization functions. Care must be taken by the integration to '
  name: Vic.ai Synchronizing API
  phrasing_intents:
  - id: synchronizeAccounts
    intent: Sync the Accounts resource with the ERP
    question: How do I push my customer accounts into the ERP?
  - id: synchronizeDimensions
    intent: Sync the Dimensions resource with the ERP
    question: How do I sync my cost centers or departments with the ERP?
  - id: synchronizeVendors
    intent: Sync the Vendors resource with the ERP
    question: How do I push my supplier vendors into the ERP?
  - id: synchronizeVatCodes
    intent: Sync the VAT codes with the ERP
    question: How do I sync my VAT or tax codes with the ERP?
  - id: synchronizePurchaseOrders
    intent: Sync the Purchase Orders resource with the ERP
    question: How do I push my purchase orders into the ERP?
  - id: synchronizePaymentTerms
    intent: Sync the Payment Terms resource with the ERP
    question: How do I sync my payment terms with the ERP?
  phrasing_ops: 6
  slug: vicai-synchronizing-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: Tags are part of your *ERP* **Masterdata**, and represent business categories that are associated with certain entities, like Vendor.
  name: Vic.ai Tags API
  phrasing_intents:
  - id: listTags
    intent: List tags
    question: What tags are available to categorize vendors?
  - id: createTag
    intent: Create a tag
    question: How do I create a new tag for vendors?
  - id: updateTag
    intent: Update a tag
    question: Can I rename an existing tag?
  - id: deleteTag
    intent: Delete a tag
    question: What happens to vendors when I delete a tag?
  phrasing_ops: 4
  slug: vicai-tags-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: The tax codes.
  name: Vic.ai Tax Codes API
  phrasing_intents:
  - id: createTaxCode
    intent: Create a company tax code
    question: How do I add a new tax code for our company?
  - id: getTaxCodes
    intent: List a company's tax codes
    question: What tax codes are set up for my company?
  phrasing_ops: 2
  slug: vicai-tax-codes-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: Training invoices are historical invoices used to train your company's AI model. By providing past invoices with their correct GL coding, vendor assignments, Vic.ai learns your accounting patterns and
  name: Vic.ai Training Invoices API
  phrasing_intents:
  - id: listTrainingInvoices
    intent: List training invoices
    question: Which training invoices have been stored in Vic.ai?
  - id: getTrainingInvoice
    intent: Get a training invoice
    question: What are the details of one training invoice?
  - id: upsertTrainingInvoice
    intent: Upsert a training invoice
    question: How do I create a training invoice in Vic.ai?
  - id: deleteTrainingInvoice
    intent: Delete a training invoice
    question: Can I delete a training invoice?
  - id: getTrainingInvoiceDocument
    intent: Get a training invoice's document
    question: Where can I download the document attached to a training invoice?
  phrasing_ops: 5
  slug: vicai-training-invoices-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: Managing users in the Vic system. You are allowed to add and remove users from companies and organizations along with managing some of their attributes. However, you are not allowed edit a user's `ema
  name: Vic.ai Users API
  phrasing_intents:
  - id: listOrganizationUsersV2
    intent: List users in an organization
    question: Which users are attached to my organization?
  - id: createOrganizationUserV2
    intent: Create a user and attach them to an organization
    question: How do I add a new person to my organization?
  - id: attachUserToOrganizationV2
    intent: Attach an existing user to an organization
    question: How do I add someone who already has a user account to my organization?
  - id: removeUserFromOrganizationV2
    intent: Remove a user from an organization
    question: How do I take a person out of my organization?
  - id: listCompanyUsersV2
    intent: List users in a company
    question: Who are the employees in a particular company?
  - id: createCompanyUserV2
    intent: Create a user and attach them to a company
    question: How do I add a new employee to a company?
  - id: attachUserToCompanyV2
    intent: Attach an existing user to a company
    question: How do I add an existing user to a company?
  - id: removeUserFromCompanyV2
    intent: Remove a user from a company
    question: How do I take a person out of a company?
  phrasing_ops: 14
  slug: vicai-users-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: In some regions, VAT codes are part of your *ERP* **Masterdata**, that represent timeboxed VAT codes and VAT values that Vic.ai can automatically assign to invoice line items.
  name: Vic.ai VAT Codes API
  phrasing_intents:
  - id: listVatCodes
    intent: List VAT codes
    question: What VAT codes are configured in Vic.ai?
  - id: synchronizeVatCodes
    intent: Synchronize VAT codes with the ERP
    question: How do I push VAT codes from my ERP into Vic.ai?
  - id: getVatCode
    intent: Get a VAT code
    question: What rate and accounts does a VAT code have?
  - id: upsertVatCode
    intent: Create or update a VAT code
    question: How do I add a new VAT code?
  - id: deleteVatCode
    intent: Delete a VAT code
    question: Can I delete a VAT code from Vic.ai?
  phrasing_ops: 5
  slug: vicai-vat-codes-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: Vendors can be grouped together in Vic.ai. This is especially useful for purchase order matching where you want to match a purchase order to a group of vendors.
  name: Vic.ai Vendor Groups API
  phrasing_intents:
  - id: listVendorGroups
    intent: List vendor groups
    question: Which vendor groups exist in my account?
  - id: createVendorGroup
    intent: Create a vendor group
    question: How do I group vendors together?
  - id: updateVendorGroup
    intent: Rename a vendor group
    question: Can I rename an existing vendor group?
  - id: deleteVendorGroup
    intent: Delete a vendor group
    question: How do I remove a vendor group?
  phrasing_ops: 4
  slug: vicai-vendor-groups-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: Vendor tags are used to categorize vendors using tags.
  name: Vic.ai Vendor Tags API
  phrasing_intents:
  - id: deleteTagFromVendor
    intent: Remove a tag from a vendor
    question: How do I remove a tag from a vendor when I know both IDs?
  - id: listVendorTags
    intent: List vendor tags
    question: Which tags are attached to a particular vendor?
  - id: createVendorTag
    intent: Attach a tag to a vendor
    question: How do I attach a tag to a vendor?
  - id: deleteVendorTag
    intent: Delete a vendor tag association
    question: How do I delete a vendor tag association by its own ID?
  phrasing_ops: 4
  slug: vicai-vendor-tags-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: Vendors are part of your *ERP* **Masterdata**, and represent companies that produce invoices. In order to be associated with an invoice, key data about the vendor must be stored in Vic.ai. These opera
  name: Vic.ai Vendors API
  phrasing_intents:
  - id: listVendors
    intent: List vendors
    question: Which vendors are in Vic.ai?
  - id: synchronizeVendors
    intent: Synchronize vendors with the ERP
    question: How do I trigger a vendor sync from the ERP?
  - id: getVendor
    intent: Get a vendor
    question: What is stored for one vendor?
  - id: upsertVendor
    intent: Create or update a vendor
    question: How do I add a new vendor?
  - id: deleteVendor
    intent: Delete a vendor
    question: How do I delete a vendor?
  - id: setVendorRemoteErrors
    intent: Report vendor sync errors
    question: How do I report vendor update failures back to Vic.ai?
  - id: clearVendorRemoteErrors
    intent: Clear vendor sync errors
    question: How do I clear errors that were fixed in the ERP?
  - id: deleteTagFromVendor
    intent: Remove a tag from a vendor
    question: How do I remove a tag from a vendor?
  phrasing_ops: 14
  slug: vicai-vendors-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: These are the `V1` events you can subscribe to. These will be sent as a `POST` to `https://yourCallbackUrl/events`. * `all` - This is a special form, that specifies that you want all events sent to yo
  name: Vic.ai Webhook Events API
  phrasing_intents:
  - id: listWebhookEvents
    intent: List stored webhook events
    question: Which webhook events have been stored for my company?
  - id: getWebhookEvent
    intent: Get a stored webhook event
    question: What data is stored for a specific webhook event?
  - id: listWebhookEventTypesV2
    intent: List webhook event types
    question: Which webhook event types can I subscribe to?
  - id: listCompanyWebhookEventsV2
    intent: List a company's stored webhook events
    question: Which webhook events has a company received?
  - id: getCompanyWebhookEventV2
    intent: Get a company's stored webhook event
    question: What payload and delivery status does a company's webhook event have?
  phrasing_ops: 5
  slug: vicai-webhook-events-api
- baseURL: https://api.us.vic.ai
  baseurl_source: declared
  description: Webhook subscriptions control which events your system receives and where they are delivered. Each company may have one V0 subscription or multiple V2 subscriptions. You can subscribe to all events or
  name: Vic.ai Webhook Subscriptions API
  phrasing_intents:
  - id: getSubscription
    intent: Get the V0 webhook subscription
    question: Is there a V0 webhook subscription configured right now?
  - id: subscribe
    intent: Create a V0 webhook subscription
    question: How do I start receiving webhook notifications about user actions?
  - id: unsubscribe
    intent: Delete the V0 webhook subscription
    question: How do I stop receiving user action webhooks?
  - id: listSubscriptions
    intent: List webhook subscriptions for a company
    question: Which webhook subscriptions exist for my company?
  - id: createSubscription
    intent: Create a webhook subscription for a company
    question: How do I subscribe a company to webhook events?
  - id: getSubscriptionById
    intent: Get a webhook subscription
    question: What events is a specific webhook subscription subscribed to?
  - id: updateSubscription
    intent: Update a webhook subscription
    question: How do I change the callback URL of an existing webhook subscription?
  - id: deleteSubscription
    intent: Delete a webhook subscription
    question: How do I remove a webhook subscription?
  phrasing_ops: 8
  slug: vicai-webhook-subscriptions-api
artifact_total: 78
asyncapis:
- description: ''
  name: Vicai Webhooks
  slug: vicai-webhooks
collections:
- collection_type: open
  name: Vic.ai Accounts API
  slug: open-vicai-accounts-api
- collection_type: open
  name: Vic.ai Accounts Allowed Senders API
  slug: open-vicai-allowed-senders-api
- collection_type: open
  name: Vic.ai Accounts Attachments API
  slug: open-vicai-attachments-api
- collection_type: open
  name: Vic.ai Accounts Authentication API
  slug: open-vicai-authentication-api
- collection_type: open
  name: Vic.ai Accounts Beta Features API
  slug: open-vicai-beta-features-api
- collection_type: open
  name: Vic.ai Accounts Bills API
  slug: open-vicai-bills-api
- collection_type: open
  name: Vic.ai Accounts Companies API
  slug: open-vicai-companies-api
- collection_type: open
  name: Vic.ai Accounts Company Settings API
  slug: open-vicai-company-settings-api
- collection_type: open
  name: Vic.ai Accounts Credit Confirmations API
  slug: open-vicai-credit-confirmations-api
- collection_type: open
  name: Vic.ai Accounts CSV Reports API
  slug: open-vicai-csv-reports-api
- collection_type: open
  name: Vic.ai Accounts Dimensions API
  slug: open-vicai-dimensions-api
- collection_type: open
  name: Vic.ai Accounts Email Endpoints API
  slug: open-vicai-email-endpoints-api
- collection_type: open
  name: Vic.ai Accounts Invoice Approval Flows API
  slug: open-vicai-invoice-approval-flows-api
- collection_type: open
  name: Vic.ai Accounts Invoices API
  slug: open-vicai-invoices-api
- collection_type: open
  name: Vic.ai Accounts Organizations API
  slug: open-vicai-organizations-api
- collection_type: open
  name: Vic.ai Accounts Partners API
  slug: open-vicai-partners-api
- collection_type: open
  name: Vic.ai Accounts Payment Batches API
  slug: open-vicai-payment-batches-api
- collection_type: open
  name: Vic.ai Accounts Payment Confirmations API
  slug: open-vicai-payment-confirmations-api
- collection_type: open
  name: Vic.ai Accounts Payment Terms API
  slug: open-vicai-payment-terms-api
- collection_type: open
  name: Vic.ai Accounts Purchase Order Line Items API
  slug: open-vicai-purchase-order-line-items-api
- collection_type: open
  name: Vic.ai Accounts Purchase Orders API
  slug: open-vicai-purchase-orders-api
- collection_type: open
  name: Vic.ai Accounts Status API
  slug: open-vicai-status-api
- collection_type: open
  name: Vic.ai Accounts Synchronizing API
  slug: open-vicai-synchronizing-api
- collection_type: open
  name: Vic.ai Accounts Tags API
  slug: open-vicai-tags-api
- collection_type: open
  name: Vic.ai Accounts Tax Codes API
  slug: open-vicai-tax-codes-api
- collection_type: open
  name: Vic.ai Accounts Training Invoices API
  slug: open-vicai-training-invoices-api
- collection_type: open
  name: Vic.ai Accounts Users API
  slug: open-vicai-users-api
- collection_type: open
  name: Vic.ai Accounts VAT Codes API
  slug: open-vicai-vat-codes-api
- collection_type: open
  name: Vic.ai Accounts Vendor Groups API
  slug: open-vicai-vendor-groups-api
- collection_type: open
  name: Vic.ai Accounts Vendor Tags API
  slug: open-vicai-vendor-tags-api
- collection_type: open
  name: Vic.ai Accounts Vendors API
  slug: open-vicai-vendors-api
- collection_type: open
  name: Vic.ai Accounts Webhook Events API
  slug: open-vicai-webhook-events-api
- collection_type: open
  name: Vic.ai Accounts Webhook Subscriptions API
  slug: open-vicai-webhook-subscriptions-api
common:
- group: commercial
  href: https://artifacts.apis.io/vicai/plans/vicai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vicai-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/vicai/capabilities/vicai-capability-edges.yml
  title: Vic.ai Business Capability Map
  type: CapabilityMap
  url: capabilities/vicai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/vicai/overlays/vicai-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vicai-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.vic.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vic.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.vic.ai
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.vic.ai
- group: operate
  title: ''
  type: Support
  url: https://www.vic.ai/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.vic.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vic.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.vic.ai/book-a-demo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vic.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vic.ai/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Vic-ai
- group: auth
  title: ''
  type: Compliance
  url: https://www.vic.ai/trust-and-security
- group: auth
  href: https://artifacts.apis.io/vicai/security/vicai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vicai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vicai/security/vicai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vicai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vicai/authentication/vicai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vicai-authentication.yml
- group: agent
  href: https://artifacts.apis.io/vicai/agentic-access/vicai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vicai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vicai/conventions/vicai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vicai-conventions.yml
- group: design
  href: https://artifacts.apis.io/vicai/lifecycle/vicai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vicai-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/vicai/changelog/vicai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vicai-changelog.yml
- group: design
  href: https://artifacts.apis.io/vicai/asyncapi/vicai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vicai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vicai/errors/vicai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/vicai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/vicai/conformance/vicai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vicai-conformance.yml
- group: design
  href: https://artifacts.apis.io/vicai/data-model/vicai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vicai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/vicai/rate-limits/vicai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vicai-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/vicai/mcp/vicai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/vicai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vicai/llms/vicai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vicai-llms.txt
- group: agent
  href: https://artifacts.apis.io/vicai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: company
  title: ''
  type: Website
  url: https://www.vic.ai
- group: commercial
  href: https://artifacts.apis.io/vicai/terms/vicai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vicai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vicai/privacy/vicai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vicai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vicai/compliance/vicai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/vicai-compliance.yml
- group: other
  href: https://artifacts.apis.io/vicai/eligibility/vicai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vicai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/vicai/ai-preferences/vicai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/vicai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/vicai/data-license/vicai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vicai-data-license.yml
created: '2026-07-17'
description: 'Vic.ai builds AI-native software for enterprise Accounts Payable and finance teams, automating the end-to-end AP workflow: invoice capture from email/SFTP/API/mobile, AI extraction of header and line-level data, GL coding, purchase-order matching, approval routing, bill pay and vendor portals, corporate-card expense management, and analytics. It integrates with major ERPs (SAP, Oracle, Microsoft Dynamics, NetSuite, Workday, Coupa). The public Vic.ai API (docs.vic.ai) is an ERP-integration surface with 173 operations across invoices, purchase orders, payments, masterdata sync, and webhooks, authenticated with client-credentials Bearer JWTs. Vic.ai holds SOC 1/SOC 2 Type II and operates on an ISO 27001 framework. Backed by Cowboy Ventures, GGV Capital, and ICONIQ Capital.'
finops:
- has_sources: true
  method: derived
  name: Vic.ai Finops
  primary_unit: ''
  service_category: ''
  slug: vicai-finops
  template: true
image: https://cdn.prod.website-files.com/67284e81c67879feb155c7f7/67dc61e47defbf433781d696_Home%20Page.png
layout: provider
modified: '2026-07-21'
name: Vic.ai
nav: Providers
network: true
overview: 'Vic.ai publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Accounts API, Allowed Senders API, Attachments API, and 30 more. Tagged areas include Company, Fintech, Accounts Payable, Invoicing, and Payments.


  The Vic.ai catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Vic.ai''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 30 more developer resources.'
plans:
- name: Vic.ai Plans Pricing
  plan_count: 0
  slug: vicai-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: Vic.ai Rate Limits
  slug: vicai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Vic.ai API Rules
  rule_count: 52
  severity_counts:
    error: 37
    hint: 0
    info: 3
    warn: 12
  slug: vicai-rules
score:
  band: strong
  composite: 62.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 19.5
      score: 21.9
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 56.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.13
  coverage:
    artifact_dirs: 38
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 63.4
    developer_ergonomics: 57.6
    discoverability: 73.2
    operational_transparency: 45.2
  previous_composite: 62.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 33
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/vicai/vicai-2026-08-17T082809.png
security:
- kind: authentication
  name: Vic.ai Authentication
  slug: vicai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Vic.ai Domain Security
  slug: vicai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Vic.ai Trust Center
  slug: vicai-trust-center
  summary_line: SOC 1 Type II, SOC 2 Type II, ISO 27001
skill_count: 3
skills:
- name: Post an approved invoice from Vic.ai to your ERP
  slug: vicai-post-invoice-to-erp
  url: https://artifacts.apis.io/vicai/skills/vicai-post-invoice-to-erp.md
- name: Sync purchase orders for invoice matching
  slug: vicai-purchase-order-matching
  url: https://artifacts.apis.io/vicai/skills/vicai-purchase-order-matching.md
- name: Sync ERP masterdata into Vic.ai
  slug: vicai-sync-erp-masterdata
  url: https://artifacts.apis.io/vicai/skills/vicai-sync-erp-masterdata.md
slug: vicai
tags:
- Company
- Fintech
- Accounts Payable
- Invoicing
- Payments
- ERP Integration
- Artificial Intelligence
- Finance Automation
- Webhook
website: https://www.vic.ai
---
