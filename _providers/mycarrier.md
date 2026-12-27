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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 38.0
  scored_at: '2026-12-26'
api_count: 6
apis:
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The CarrierInvoiceSetting API from MyCarrier — 5 operation(s) for carrierinvoicesetting.
  name: MyCarrier Carrier Invoice Setting API
  phrasing_intents:
  - id: getApiCarrierSettingsDisputeEmailList
    intent: List dispute email addresses for carriers
    question: Which email addresses are set for carrier invoice disputes?
  - id: getApiCarrierSettingsDisputeEmailSCACByCarrierCode
    intent: Get a carrier's dispute email by SCAC
    question: What dispute email address is set for a given carrier code?
  - id: getApiCarrierSettingsDisputeEmailByInvoiceRecordId
    intent: Get a carrier's dispute email by invoice record
    question: Can I find a carrier's dispute email from an invoice record?
  - id: postApiCarrierSettings
    intent: Set a carrier's dispute email
    question: How do I set the dispute email for a carrier?
  - id: deleteApiCarrierSettingsByCarrierCode
    intent: Remove a carrier's dispute email settings
    question: How do I clear the dispute email for a carrier?
  phrasing_ops: 5
  slug: mycarrier-carrierinvoicesetting-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The CustomerInvoiceSetting API from MyCarrier — 6 operation(s) for customerinvoicesetting.
  name: MyCarrier Customer Invoice Setting API
  phrasing_intents:
  - id: getApiCustomerSettingsCustomerByCustomerId
    intent: Get a customer's invoice settings
    question: What auto-approval and notification settings does a customer have for freight invoices?
  - id: postApiCustomerSettings
    intent: Set a customer's invoice settings
    question: How do I set the auto-approval threshold for a customer's freight invoices?
  - id: postApiCustomerSettingsEdiMapping
    intent: Map an EDI identification code to a carrier
    question: How do I map an EDI ID to a carrier so invoices flow correctly?
  - id: deleteApiCustomerSettingsEdiMapping
    intent: Remove an EDI identification code mapping
    question: How do I stop a carrier from receiving invoices by EDI code?
  - id: getApiCustomerSettingsDisputeEmailByCarrierScac
    intent: Get a carrier's dispute email
    question: Which email address should I send freight invoice disputes to for a carrier?
  - id: getApiCustomerSettingsDisputeEmailByInvoiceRecordId
    intent: Get a carrier's dispute email for an invoice
    question: What email should I dispute a specific freight invoice with?
  - id: postApiCustomerSettingsDisputeEmail
    intent: Set a carrier's dispute email
    question: How do I set the email address for freight invoice disputes with a carrier?
  phrasing_ops: 7
  slug: mycarrier-customerinvoicesetting-api
- baseURL: https://api.mycarriertms.com
  baseurl_source: declared
  description: The Dispatch API from MyCarrier — 1 operation(s) for dispatch.
  name: MyCarrier Dispatch API
  phrasing_intents:
  - id: DispatchQuote
    intent: Dispatch a freight quote
    question: How do I dispatch a freight quote I already quoted?
  phrasing_ops: 1
  slug: mycarrier-dispatch-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The Dispute API from MyCarrier — 6 operation(s) for dispute.
  name: MyCarrier Dispute API
  phrasing_intents:
  - id: postApiDisputeSave
    intent: File a freight invoice dispute
    question: How do I dispute an invoice because the freight was never delivered?
  - id: postApiDisputeBulkCreate
    intent: File several freight invoice disputes at once
    question: Can I dispute many freight invoices in one request?
  - id: getApiDisputeByDisputeId
    intent: Get a freight dispute
    question: What are the details of a freight dispute I filed?
  - id: postApiDisputeFile
    intent: Upload a file to a freight dispute
    question: How do I attach a bill of lading to a freight dispute?
  - id: deleteApiDisputeFile
    intent: Remove a file from a freight dispute
    question: Can I delete a file I uploaded to a freight dispute?
  - id: deleteApiDisputeRemove
    intent: Remove a freight dispute
    question: How do I delete a freight dispute I filed by mistake?
  - id: postApiDisputeSendEmail
    intent: Email a freight dispute to the shipper and carrier
    question: How do I email a freight dispute to both the shipper and carrier?
  phrasing_ops: 7
  slug: mycarrier-dispute-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The Download API from MyCarrier — 1 operation(s) for download.
  name: MyCarrier Download API
  phrasing_intents:
  - id: getApiV1ByEnvironmentCustomerByCustomerIdTransactionByTransactionIdReceipt
    intent: Download a freight receipt for a transaction
    question: Can I download the receipt for a freight transaction?
  phrasing_ops: 1
  slug: mycarrier-download-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The Export API from MyCarrier — 6 operation(s) for export.
  name: MyCarrier Export API
  phrasing_intents:
  - id: postApiExportTemplateSave
    intent: Save a custom invoice export template
    question: How do I save a custom column order for my invoice exports?
  - id: getApiExportTemplateList
    intent: List invoice export templates
    question: Which invoice export templates are available for my customer?
  - id: deleteApiExportTemplateByTemplateId
    intent: Delete an invoice export template
    question: How do I delete a custom invoice export template?
  - id: postApiExportInvoicesCsv
    intent: Export invoices as CSV
    question: How do I export specific invoices as a CSV file?
  - id: postApiExportInvoicesPdf
    intent: Export invoices as PDF
    question: How do I get an invoice PDF for a single record?
  - id: postApiV2ExportInvoicesCsv
    intent: Export invoices as CSV (v2)
    question: Is there a v2 endpoint for exporting invoices to CSV?
  phrasing_ops: 6
  slug: mycarrier-export-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The FreightAssist API from MyCarrier — 2 operation(s) for freightassist.
  name: MyCarrier Freight Assist API
  phrasing_intents:
  - id: getApiV1InvoiceByRecordIdQuoteAudit
    intent: Audit a freight invoice quote
    question: How do I see the quote audit trail for a freight invoice?
  - id: patchApiV1InvoiceByRecordIdQuoteAuditVote
    intent: Vote on a freight invoice quote audit
    question: How do I vote on a freight invoice quote audit?
  phrasing_ops: 2
  slug: mycarrier-freightassist-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The FreightAudit API from MyCarrier — 11 operation(s) for freightaudit.
  name: MyCarrier Freight Audit API
  phrasing_intents:
  - id: postApiFreightAuditInvoiceFilter
    intent: Search freight audit invoices
    question: Which freight invoices did my carriers bill me for?
  - id: postApiFreightAuditInvoiceCount
    intent: Count freight audit invoices matching a filter
    question: How many freight invoices match a set of filters?
  - id: postApiFreightAuditInvoiceFilterValues
    intent: Get filter values for freight invoices
    question: What carrier names or PO numbers can I filter freight invoices by?
  - id: getApiFreightAuditInvoiceByRecordId
    intent: Get a freight audit invoice
    question: What are the details of one freight invoice?
  - id: putApiFreightAuditInvoiceByRecordId
    intent: Replace a freight audit invoice
    question: How do I update the amount or carrier on a freight invoice?
  - id: getApiFreightAuditInvoiceTransactionByTransactionId
    intent: Get a freight audit invoice transaction
    question: What transaction history exists for a freight invoice?
  - id: getApiFreightAuditInvoiceVersionByRecordIdByVersionRecordId
    intent: Get a freight invoice version
    question: Can I see an earlier version of a freight invoice?
  - id: getApiFreightAuditInvoiceSummaryAnalyticsByCustomerIdByNumberOfDays
    intent: Get freight invoice summary analytics
    question: What freight invoice totals has a customer had over the last 30 days?
  phrasing_ops: 12
  slug: mycarrier-freightaudit-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The Import API from MyCarrier — 2 operation(s) for import.
  name: MyCarrier Import API
  phrasing_intents:
  - id: postApiV2ImportInvoicesValidate
    intent: Validate invoices before importing
    question: Can I check a batch of invoices for errors before importing them?
  - id: postApiV2ImportInvoices
    intent: Import invoices from a batch
    question: How do I import invoices that were already validated?
  phrasing_ops: 2
  slug: mycarrier-import-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The Integrations API from MyCarrier — 5 operation(s) for integrations.
  name: MyCarrier Integrations API
  phrasing_intents:
  - id: getApiV1IntegrationsByEncodedKey
    intent: Look up an integration by its encoded key
    question: How do I find an integration when I only have its encoded key?
  - id: postApiV1IntegrationsYourEDICreate
    intent: Create an integration for my own EDI
    question: How do I set up an integration for my own EDI?
  - id: patchApiFreightAuditInvoiceUpdate
    intent: Update a freight audit invoice
    question: How do I update the status of a freight audit invoice?
  - id: patchApiV1IntegrationsInvoicesUpdateStatus
    intent: Update an invoice's status
    question: How do I change the status of an invoice through the integrations API?
  - id: postApiV2IntegrationsMailgunInbound
    intent: Ingest an inbound Mailgun email
    question: How do I process inbound emails from Mailgun?
  phrasing_ops: 5
  slug: mycarrier-integrations-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The Invoice API from MyCarrier — 3 operation(s) for invoice.
  name: MyCarrier Invoice API
  phrasing_intents:
  - id: patchApiV2InvoiceBulkUpdateStatusByStatus
    intent: Bulk update invoice status
    question: How do I change the status of many invoices at once?
  - id: postApiV2InvoiceByStatusReason
    intent: Add a reason for an invoice status
    question: How do I record a reason for an invoice's status change?
  - id: deleteApiV2InvoiceByStatusReason
    intent: Remove an invoice status reason
    question: How do I clear the reason on an invoice status?
  - id: patchApiV2InvoiceBulkActivityExport
    intent: Export bulk invoice activity
    question: How do I export activity for many invoices at once?
  phrasing_ops: 4
  slug: mycarrier-invoice-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The Invoice Management API from MyCarrier — 4 operation(s) for invoice management.
  name: MyCarrier Invoice Management API
  phrasing_intents:
  - id: patchApiV2IntegrationsInvoicesStatusByStatus
    intent: Set an invoice's status
    question: How do I mark an invoice as paid or rejected?
  - id: patchApiV2IntegrationsInvoicesStatusApproveReason
    intent: Record why an invoice was approved
    question: How do I document the reason an invoice was approved?
  - id: patchApiV2IntegrationsInvoicesArchiveToggleByType
    intent: Archive or unarchive an invoice
    question: How do I archive an invoice?
  - id: postApiV2IntegrationsInvoicesCreate
    intent: Create invoices a customer must pay
    question: How do I create invoices for a customer to pay?
  phrasing_ops: 4
  slug: mycarrier-invoice-management-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The InvoiceAnalytics API from MyCarrier — 5 operation(s) for invoiceanalytics.
  name: MyCarrier Invoice Analytics API
  phrasing_intents:
  - id: postApiInvoiceAnalyticsOvercharges
    intent: Find freight invoices with overcharges
    question: Which freight invoices were overcharged in my billing?
  - id: postApiInvoiceAnalyticsCarrierPerformance
    intent: Compare freight carrier performance
    question: How do my freight carriers perform on average?
  - id: postApiInvoiceAnalyticsApprovalAndDisputeFrequency
    intent: Track invoice approval and dispute frequency
    question: How often are freight invoices approved versus disputed?
  - id: postApiInvoiceAnalyticsOverchargeFrequency
    intent: Count freight overcharges over time
    question: How frequently are freight invoices overcharged?
  - id: postApiInvoiceAnalyticsSummary
    intent: Summarize freight invoice analytics
    question: What does a high-level summary of my freight invoice analytics look like?
  phrasing_ops: 5
  slug: mycarrier-invoiceanalytics-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The InvoiceOverviewV3 API from MyCarrier — 3 operation(s) for invoiceoverviewv3.
  name: MyCarrier Invoice Overview V3 API
  phrasing_intents:
  - id: getApiV3InvoicesOverviewActionRequired
    intent: List invoices needing action
    question: Which freight invoices need my attention right now?
  - id: patchApiV3InvoicesOverviewActionRequiredByIdDismiss
    intent: Dismiss an invoice action required
    question: How do I mark an invoice as handled when I've dealt with it?
  - id: getApiV3InvoicesOverviewAnalytics
    intent: Get invoice overview analytics
    question: What are the overall freight invoice statistics?
  phrasing_ops: 3
  slug: mycarrier-invoiceoverviewv3-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The InvoiceV3 API from MyCarrier — 4 operation(s) for invoicev3.
  name: MyCarrier Invoice V3 API
  phrasing_intents:
  - id: postApiV3InvoicesFilter
    intent: Search freight invoices
    question: How do I find freight invoices from a specific carrier?
  - id: getApiV3InvoicesById
    intent: Get a freight invoice
    question: What are the details of one freight invoice?
  - id: deleteApiV3InvoicesById
    intent: Delete a freight invoice
    question: How do I delete a freight invoice?
  - id: patchApiV3InvoicesByIdViewed
    intent: Mark a freight invoice as viewed
    question: How do I mark a freight invoice as viewed?
  - id: getApiV3InvoicesByIdDocuments
    intent: Get documents for a freight invoice
    question: What documents are attached to a freight invoice?
  phrasing_ops: 5
  slug: mycarrier-invoicev3-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The Notes API from MyCarrier — 2 operation(s) for notes.
  name: MyCarrier Notes API
  phrasing_intents:
  - id: postApiNotesSave
    intent: Save notes against a record
    question: Can I attach notes to a freight audit record?
  - id: deleteApiNotesDelete
    intent: Delete a note from an invoice
    question: How do I remove a note from an invoice?
  phrasing_ops: 2
  slug: mycarrier-notes-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The Notes Management API from MyCarrier — 2 operation(s) for notes management.
  name: MyCarrier Notes Management API
  phrasing_intents:
  - id: postApiV2IntegrationsNotesSave
    intent: Save a note on an invoice
    question: How do I add a note to an invoice for freight audit?
  - id: deleteApiV2IntegrationsNotesRemove
    intent: Delete a note from an invoice
    question: How do I remove a note from an invoice?
  phrasing_ops: 2
  slug: mycarrier-notes-management-api
- baseURL: https://order-public-api.api.mycarriertms.com
  baseurl_source: contract
  description: The Orders API from MyCarrier — 5 operation(s) for orders.
  name: MyCarrier Orders API
  phrasing_intents:
  - id: UploadOrder
    intent: Create or update an order by reference ID
    question: How do I create an order or update an existing one using a reference ID?
  - id: DeleteOrder
    intent: Delete an order by reference ID
    question: How do I delete an order using its reference ID?
  - id: Order
    intent: Get an order by reference ID
    question: How do I look up an order by its reference ID?
  - id: postApiV1Orders
    intent: Create or update orders via the v1 API
    question: How do I create or update orders using the v1 API?
  - id: deleteApiV1OrdersReferenceIdByReferenceId
    intent: Cancel a purchase order
    question: How do I cancel a customer's order by its reference ID?
  - id: getApiV1OrdersReferenceIdByReferenceId
    intent: Get an order by reference ID via v1
    question: How do I fetch an order by reference ID through the v1 API?
  phrasing_ops: 6
  slug: mycarrier-orders-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The Payment API from MyCarrier — 5 operation(s) for payment.
  name: MyCarrier Payment API
  phrasing_intents:
  - id: deleteApiPaymentDeletePayment
    intent: Delete a payment
    question: Can I remove a payment from an invoice?
  - id: postApiPaymentRecord
    intent: Record a freight payment
    question: How do I log a payment made on a freight invoice?
  - id: postApiPaymentBulkPay
    intent: Pay many invoices in one request
    question: Can I pay several invoices in a single request?
  - id: postApiPaymentPayNow
    intent: Pay invoices now
    question: How do I pay invoices immediately with a payment method?
  - id: getApiPaymentReceiptByTransactionId
    intent: Get a payment receipt
    question: Where can I get a receipt for a payment?
  phrasing_ops: 5
  slug: mycarrier-payment-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The Payment Management API from MyCarrier — 2 operation(s) for payment management.
  name: MyCarrier Payment Management API
  phrasing_intents:
  - id: postApiV2IntegrationsPaymentsRecord
    intent: Record a payment on an invoice
    question: How do I record a payment against an invoice?
  - id: putApiV2IntegrationsPaymentsByPaymentId
    intent: Modify a payment on an invoice
    question: Can I change the amount of a payment already recorded on an invoice?
  phrasing_ops: 2
  slug: mycarrier-payment-management-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The PaymentV3 API from MyCarrier — 1 operation(s) for paymentv3.
  name: MyCarrier Payment V3 API
  phrasing_intents:
  - id: deleteApiV3PaymentsManualPayments
    intent: Delete manual payments
    question: How do I remove manual payments from an invoice?
  phrasing_ops: 1
  slug: mycarrier-paymentv3-api
- baseURL: https://api.mycarriertms.com
  baseurl_source: declared
  description: The Rating API from MyCarrier — 2 operation(s) for rating.
  name: MyCarrier Rating API
  phrasing_intents:
  - id: GetRates
    intent: Get freight rates for a quote
    question: How much will a freight shipment cost between these stops?
  - id: requestquote
    intent: Request a freight quote from carriers
    question: How do I ask carriers for a freight quote from a location?
  phrasing_ops: 2
  slug: mycarrier-rating-api
- baseURL: https://api.mycarriertms.com
  baseurl_source: declared
  description: The Routing Guide API from MyCarrier — 7 operation(s) for routing guide.
  name: MyCarrier Routing Guide API
  phrasing_intents:
  - id: DeleteRoutingGuide
    intent: Delete a routing guide entry
    question: How do I remove one saved carrier rule from my routing guide?
  - id: DownloadRoutingGuide
    intent: Download all saved routing guide rules
    question: Can I export every carrier rule I've saved to a spreadsheet?
  - id: DownloadRoutingGuideTemplate
    intent: Download the routing guide upload template
    question: Where do I get the Excel template for uploading routing guide rules?
  - id: FetchRoutingGuide
    intent: List all saved routing guide rules
    question: What carrier rules are currently saved in my routing guide?
  - id: MatchRoutingGuide
    intent: Find the best carrier for a shipment
    question: Which carrier should I use for a shipment from one zip to another?
  - id: UploadRoutingGuide
    intent: Upload routing guide rules from a file
    question: How do I bulk load carrier rules into my routing guide from an Excel file?
  - id: UpsertRoutingGuide
    intent: Create or update a routing guide rule
    question: How do I add a new carrier rule to my routing guide?
  phrasing_ops: 7
  slug: mycarrier-routing-guide-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The Shipments API from MyCarrier — 5 operation(s) for shipments.
  name: MyCarrier Shipments API
  phrasing_intents:
  - id: postApiShipmentSearch
    intent: Search shipments by text
    question: How do I find shipments whose tracking number matches a string?
  - id: patchApiShipmentLinkShipment
    intent: Link a shipment to a carrier record
    question: How do I attach a shipment to a carrier record?
  - id: postApiShipmentCreateShipmentFromInvoice
    intent: Create a shipment from an invoice
    question: How do I create a shipment from an invoice record?
  - id: getApiShipmentValidateShipmentCandidateByInvoiceRecordId
    intent: Validate a shipment candidate from an invoice
    question: Is a given invoice a valid shipment candidate?
  - id: postApiV2IntegrationsShipmentCreate
    intent: Create a shipment through the v2 integrations endpoint
    question: How do I create a shipment using the v2 integrations endpoint?
  phrasing_ops: 5
  slug: mycarrier-shipments-api
- baseURL: https://api.mycarriertms.com
  baseurl_source: declared
  description: The ShippingLocations API from MyCarrier — 2 operation(s) for shippinglocations.
  name: MyCarrier Shipping Locations API
  phrasing_intents:
  - id: GetShippingLocations
    intent: List shipping locations
    question: Which shipping locations does my carrier offer?
  - id: GetShippingLocationByLocationId
    intent: Get a shipping location
    question: What are the details of one shipping location?
  phrasing_ops: 2
  slug: mycarrier-shippinglocations-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The Tags API from MyCarrier — 3 operation(s) for tags.
  name: MyCarrier Tags API
  phrasing_intents:
  - id: getApiTagsList
    intent: List freight audit tags
    question: Which tags are set on freight audit records?
  - id: postApiTagsBulkSave
    intent: Tag freight audit records
    question: How do I tag several freight audit records at once?
  - id: deleteApiTagsBulkDelete
    intent: Untag freight audit records
    question: How do I remove tags from freight audit records?
  phrasing_ops: 3
  slug: mycarrier-tags-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The UserInvoiceSettingV3 API from MyCarrier — 2 operation(s) for userinvoicesettingv3.
  name: MyCarrier User Invoice Setting V3 API
  phrasing_intents:
  - id: getApiV3UserSettings
    intent: Get my user settings
    question: What user settings are configured for my account?
  - id: patchApiV3UserSettingsNavigationTabsReorder
    intent: Reorder navigation tabs
    question: How do I change the order of the navigation tabs?
  phrasing_ops: 2
  slug: mycarrier-userinvoicesettingv3-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The View Invoices API from MyCarrier — 2 operation(s) for view invoices.
  name: MyCarrier View Invoices API
  phrasing_intents:
  - id: postApiV1IntegrationsInvoicesFilter
    intent: Search invoices by status or tag
    question: Can I find invoices with a particular status or tag?
  - id: getApiV2IntegrationsInvoicesByRecordId
    intent: Get an invoice by record ID
    question: Can I look up one invoice by its record ID?
  phrasing_ops: 2
  slug: mycarrier-view-invoices-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The View Notes API from MyCarrier — 1 operation(s) for view notes.
  name: MyCarrier View Notes API
  phrasing_intents:
  - id: getApiV2IntegrationsNotesByInvoiceRecordId
    intent: Get notes on an invoice
    question: What notes are attached to an invoice?
  phrasing_ops: 1
  slug: mycarrier-view-notes-api
- baseURL: https://api.mycarriertms.com
  baseurl_source: declared
  description: The Webhook API from MyCarrier — 5 operation(s) for webhook.
  name: MyCarrier Webhook API
  phrasing_intents:
  - id: POST/carrierintegrations/webhook/smc3/documents
    intent: Submit scanned documents to a carrier
    question: How do I send scanned documents from my system to a carrier?
  - id: POST/carrierintegrations/webhook/smc3/status
    intent: Report a shipment's status
    question: How do I send a shipment status update to a carrier?
  - id: getFiltered
    intent: List carrier webhooks for one customer
    question: Which webhooks are registered for a particular customer?
  - id: getComposed
    intent: Get a carrier webhook with its headers
    question: What headers does a carrier webhook include?
  - id: getWebhook
    intent: List registered webhooks
    question: Which webhook URLs have I registered with MyCarrier?
  - id: deleteWebhook
    intent: Delete a registered webhook
    question: How do I remove a webhook I no longer use?
  - id: postWebhook
    intent: Create a registered webhook
    question: How do I register a new webhook for a customer?
  - id: putWebhook
    intent: Update a registered webhook
    question: How do I change the URL of an existing webhook?
  phrasing_ops: 8
  slug: mycarrier-webhook-api
- baseURL: https://api.mycarriertms.com
  baseurl_source: declared
  description: The WebhookHttpHeader API from MyCarrier — 2 operation(s) for webhookhttpheader.
  name: MyCarrier Webhook HTTP Header API
  phrasing_intents:
  - id: getHttpHeaderFiltered
    intent: List webhook HTTP headers
    question: Which HTTP headers are my webhooks sending?
  - id: postWebhookHttpHeader
    intent: Add an HTTP header to a webhook
    question: How do I add a custom header to a webhook?
  - id: putWebhookHttpHeader
    intent: Update a webhook HTTP header
    question: How do I change an existing header on a webhook?
  - id: deleteWebhookHttpHeader
    intent: Remove a webhook HTTP header
    question: How do I remove a header from a webhook?
  phrasing_ops: 4
  slug: mycarrier-webhookhttpheader-api
- baseURL: https://api.mycarriertms.com
  baseurl_source: declared
  description: The WebhookType API from MyCarrier — 2 operation(s) for webhooktype.
  name: MyCarrier Webhook Type API
  phrasing_intents:
  - id: getWebhookTypeByName
    intent: Look up a webhook type by name
    question: What does a particular webhook type registered on my carrier account look like?
  - id: deleteWebhookTypeByName
    intent: Delete a webhook type
    question: Can I remove a webhook type I no longer use?
  - id: putWebhookTypeByName
    intent: Update a webhook type
    question: Can I rename an existing webhook type?
  - id: getWebhookType
    intent: List registered webhook types
    question: Which webhook types are registered on my carrier account?
  - id: postWebhookType
    intent: Create a webhook type
    question: How do I register a new webhook type for my carrier account?
  phrasing_ops: 5
  slug: mycarrier-webhooktype-api
- baseURL: https://invoice.mycarriertms.com
  baseurl_source: contract
  description: The Bulk Import API from MyCarrier — 4 operation(s) for bulk import.
  name: MyCarrier Bulk Import API
  phrasing_intents:
  - id: postApiBulkImportValidate
    intent: Validate a bulk freight invoice import file
    question: How do I check a bulk freight invoice file before importing it?
  - id: postApiBulkImportValidateByCustomerId
    intent: Validate a customer's bulk freight import file
    question: Can I validate freight invoices for one customer's bulk upload?
  - id: getApiBulkImportTemplateDownload
    intent: Download the freight import template
    question: Where do I get the freight invoice import template?
  - id: postApiBulkImportImport
    intent: Import freight invoices from a file
    question: How do I import a batch of freight invoices from a file?
  phrasing_ops: 4
  slug: mycarrier-bulk-import-api
- baseURL: https://api.mycarriertms.com
  baseurl_source: declared
  description: The Shipment details API from MyCarrier — 1 operation(s) for shipment details.
  name: MyCarrier Shipment details API
  phrasing_intents:
  - id: ShipmentDetails
    intent: Get a shipment's full details
    question: What are the full details of a shipment when I only have its reference id?
  phrasing_ops: 1
  slug: mycarrier-shipment-details-api
artifact_total: 47
asyncapis:
- description: ''
  name: Mycarrier Events Webhooks
  slug: mycarrier-events-webhooks
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://go.mycarrier.io/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/mycarrier/capabilities/mycarrier-capability-edges.yml
  title: MyCarrier Business Capability Map
  type: CapabilityMap
  url: capabilities/mycarrier-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/mycarrier/overlays/mycarrier-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mycarrier-public-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mycarrier/overlays/mycarrier-order-public-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mycarrier-order-public-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/mycarrier/overlays/mycarrier-freightaudit-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/mycarrier-freightaudit-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://go.mycarrier.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.mycarrier.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.mycarrier.io/docs/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://developer.mycarrier.io/reference/getrates-1
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.mycarrier.io/docs/getting-started
- group: auth
  href: https://artifacts.apis.io/mycarrier/authentication/mycarrier-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mycarrier-authentication.yml
- group: operate
  title: ''
  type: Support
  url: https://help-center.mycarriertms.com/en/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help-center.mycarriertms.com/en/
- group: company
  title: ''
  type: Blog
  url: https://go.mycarrier.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://go.mycarrier.io/plans-and-pricing
- group: start
  title: ''
  type: SignUp
  url: https://go.mycarrier.io/sign-up
- group: start
  title: ''
  type: Login
  url: https://login.mycarriertms.com/a/b38da2f/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://go.mycarrier.io/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://go.mycarrier.io/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mycarriertms.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.mycarrier.io/
- group: auth
  href: https://artifacts.apis.io/mycarrier/security/mycarrier-trust-center.yml
  title: ''
  type: Compliance
  url: security/mycarrier-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/mycarrier/llms/mycarrier-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mycarrier-llms.txt
- group: commercial
  href: https://artifacts.apis.io/mycarrier/plans/mycarrier-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mycarrier-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/mycarrier/rate-limits/mycarrier-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mycarrier-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/mycarrier/errors/mycarrier-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mycarrier-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mycarrier/lifecycle/mycarrier-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mycarrier-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/mycarrier/conventions/mycarrier-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mycarrier-conventions.yml
- group: design
  href: https://artifacts.apis.io/mycarrier/conventions/mycarrier-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mycarrier-conventions.yml
- group: design
  href: https://artifacts.apis.io/mycarrier/conformance/mycarrier-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mycarrier-conformance.yml
- group: design
  href: https://artifacts.apis.io/mycarrier/data-model/mycarrier-data-model.yml
  title: ''
  type: DataModel
  url: data-model/mycarrier-data-model.yml
- group: start
  href: https://artifacts.apis.io/mycarrier/sandbox/mycarrier-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/mycarrier-sandbox.yml
- group: build
  href: https://artifacts.apis.io/mycarrier/packages/mycarrier-packages.yml
  title: ''
  type: Packages
  url: packages/mycarrier-packages.yml
- group: design
  href: https://artifacts.apis.io/mycarrier/asyncapi/mycarrier-events-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/mycarrier-events-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/mycarrier/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/mycarrier/security/mycarrier-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mycarrier-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/mycarrier/terms/mycarrier-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mycarrier-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mycarrier/privacy/mycarrier-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mycarrier-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mycarrier/compliance/mycarrier-compliance.yml
  title: ''
  type: Attestations
  url: compliance/mycarrier-compliance.yml
- group: other
  href: https://artifacts.apis.io/mycarrier/eligibility/mycarrier-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mycarrier-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/mycarrier/data-license/mycarrier-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mycarrier-data-license.yml
created: '2026-08-26'
description: MyCarrier is a transportation management system (TMS) for less-than-truckload (LTL) and full-truckload freight, founded in 2018 by Michael Bookout and Chris Scheid. The platform lets shippers quote, book, dispatch, track, audit and pay freight from a single connected workspace using direct carrier rates rather than broker markups, and connects to more than a dozen national LTL carriers. MyCarrier publishes a public REST API on developer.mycarrier.io covering order creation and management, rate quoting and dispatch, routing-guide rules, shipping locations, shipment detail retrieval, and a FreightAudit / invoice surface for freight bill audit, disputes, notes and payments. It also publishes a webhook catalog for shipment and invoice lifecycle events.
finops:
- has_sources: true
  method: derived
  name: MyCarrier Finops
  primary_unit: user
  service_category: ''
  slug: mycarrier-finops
  template: false
image: https://apporderprocessprodsa.blob.core.windows.net/$web/images/tms-logo.svg
layout: provider
modified: '2026-10-06'
name: MyCarrier
nav: Providers
network: true
overview: 'MyCarrier publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Carrier Invoice Setting API, Customer Invoice Setting API, Dispatch API, and 31 more. Tagged areas include Company, Logistics, Transportation, Freight, and Shipping.


  The MyCarrier catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  MyCarrier''s developer surface includes documentation, API reference, getting-started guide, authentication, support, engineering blog, pricing, and 34 more developer resources.'
plans:
- name: MyCarrier Plans Pricing
  plan_count: 11
  slug: mycarrier-plans-pricing
- name: MyCarrier Price Estimates
  plan_count: 0
  slug: mycarrier-price-estimates
random_paper: 14
rate_limits:
- limit_count: 0
  name: MyCarrier Rate Limits
  slug: mycarrier-rate-limits
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: MyCarrier API Rules
  rule_count: 48
  severity_counts:
    error: 33
    hint: 0
    info: 8
    warn: 7
  slug: mycarrier-rules
score:
  band: strong
  composite: 63.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 60.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.37
  coverage:
    artifact_dirs: 37
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 97.9
    contract_governance: 18.2
    contract_quality: 58.8
    developer_ergonomics: 64.5
    discoverability: 78.6
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 58.8
      total: 34
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/mycarrier/mycarrier-2026-09-02T150703.png
security:
- kind: authentication
  name: MyCarrier Authentication
  slug: mycarrier-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: MyCarrier Domain Security
  slug: mycarrier-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: MyCarrier Vulnerability Disclosure
  slug: mycarrier-vulnerability-disclosure
  summary_line: Hackerone
- kind: trust-center
  name: MyCarrier Trust Center
  slug: mycarrier-trust-center
  summary_line: trust center published
skill_count: 3
skills:
- name: mycarrier-order-integration
  slug: mycarrier-order-integration
  url: https://artifacts.apis.io/mycarrier/skills/mycarrier-order-integration.md
- name: mycarrier-quote-and-dispatch
  slug: mycarrier-quote-and-dispatch
  url: https://artifacts.apis.io/mycarrier/skills/mycarrier-quote-and-dispatch.md
- name: mycarrier-routing-guide
  slug: mycarrier-routing-guide
  url: https://artifacts.apis.io/mycarrier/skills/mycarrier-routing-guide.md
slug: mycarrier
tags:
- Company
- Logistics
- Transportation
- Freight
- Shipping
- LTL
- Supply Chain
- Transportation Management
- Freight Audit
- Invoicing
website: https://go.mycarrier.io/
---
