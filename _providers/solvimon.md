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
  - rate-limits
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: documented
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 268
  human_in_the_loop: 4
  name: Solvimon Agentic Access
  operation_count: 438
  slug: solvimon-agentic-access
  summary_line: 438 operations · 268 acting · 4 human-in-the-loop
api_count: 4
apis:
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The alerts API from Solvimon — 2 operation(s) for alerts.
  name: Solvimon Alerts API
  phrasing_intents:
  - id: getAlerts
    intent: List alerts
    question: Which alerts have been raised for a customer?
  - id: postAlerts
    intent: Raise an alert
    question: How do I raise a new alert on a customer?
  - id: getAlertsByResourceId
    intent: Get an alert
    question: What data is inside a specific alert?
  phrasing_ops: 3
  slug: solvimon-alerts-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The approvalPolicy API from Solvimon — 5 operation(s) for approvalpolicy.
  name: Solvimon Approval Policy API
  phrasing_intents:
  - id: getApprovalPolicies
    intent: List approval policies
    question: Which approval policies are configured on my account?
  - id: postApprovalPolicies
    intent: Create an approval policy
    question: How do I require approval for a certain type of configuration change?
  - id: getApprovalPoliciesByResourceId
    intent: Get an approval policy
    question: Is a specific approval policy active?
  - id: deleteApprovalPoliciesByResourceId
    intent: Delete an approval policy
    question: Can I remove an approval policy completely?
  - id: patchApprovalPoliciesByResourceId
    intent: Update an existing approval policy
    question: How do I change who the approvers are on an existing approval policy?
  - id: postApprovalPoliciesByResourceIdActivate
    intent: Activate an approval policy
    question: How do I turn an inactive approval policy on again?
  - id: postApprovalPoliciesByResourceIdDeprecate
    intent: Deprecate an approval policy
    question: How do I mark an approval policy as deprecated?
  - id: postApprovalPoliciesByResourceIdArchive
    intent: Archive an approval policy
    question: How do I archive an approval policy I no longer use?
  phrasing_ops: 8
  slug: solvimon-approvalpolicy-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The attachments API from Solvimon — 2 operation(s) for attachments.
  name: Solvimon Attachments API
  phrasing_intents:
  - id: getAttachments
    intent: List attachments for a resource
    question: Which attachments are linked to a particular resource?
  - id: postAttachments
    intent: Attach a document to a resource
    question: How do I attach a document to a resource?
  - id: getAttachmentsByResourceId
    intent: Get an attachment by ID
    question: What are the details of a specific attachment?
  - id: deleteAttachmentsByResourceId
    intent: Delete an attachment
    question: Can I remove an attachment I no longer need?
  phrasing_ops: 4
  slug: solvimon-attachments-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The authentication API from Solvimon — 9 operation(s) for authentication.
  name: Solvimon Authentication API
  phrasing_intents:
  - id: postOauthToken
    intent: Get an access token with credentials
    question: How do I exchange a username and password for an access token?
  - id: postOauthDemoToken
    intent: Get a read-only demo token
    question: Can I get read-only demo access with just my email?
  - id: postOauthSandboxToken
    intent: Get a short-lived sandbox provisioning token
    question: How do I get a temporary token to provision a sandbox platform?
  - id: postOauthRefreshToken
    intent: Exchange a refresh token for a new access token
    question: How do I renew an expired access token with my refresh token?
  - id: postOauthLogout
    intent: Log out the current user
    question: How do I log the current user out?
  - id: postOauthRequestPasswordReset
    intent: Request a password reset for a user
    question: How do I start a password reset for a user who forgot their password?
  - id: postOauthResetPassword
    intent: Set a new password with a reset token
    question: How do I set a new password after receiving a reset token?
  - id: postOauthActivateUser
    intent: Activate a new user account
    question: How do I activate a newly invited user account?
  phrasing_ops: 9
  slug: solvimon-authentication-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The contacts API from Solvimon — 2 operation(s) for contacts.
  name: Solvimon Contacts API
  phrasing_intents:
  - id: getContacts
    intent: List contacts, optionally for one customer
    question: Which contacts belong to a given customer in Solvimon?
  - id: postContacts
    intent: Create a new contact for a customer
    question: How do I add a new contact to a customer?
  - id: putContacts
    intent: Create or update a contact by upsert
    question: Can I create a contact or update it if it already exists in one call?
  - id: getContactsByResourceId
    intent: Get a single contact by ID
    question: How do I look up one contact by its ID?
  - id: deleteContactsByResourceId
    intent: Delete a contact
    question: How do I permanently delete a contact?
  - id: patchContactsByResourceId
    intent: Update an existing contact's details
    question: Can I change just one contact's email without resending everything?
  phrasing_ops: 6
  slug: solvimon-contacts-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The coupons API from Solvimon — 7 operation(s) for coupons.
  name: Solvimon Coupons API
  phrasing_intents:
  - id: getCoupons
    intent: List coupons
    question: What coupons do I have set up?
  - id: postCoupons
    intent: Create a coupon
    question: How do I create a discount coupon for customers?
  - id: getCouponsByResourceIdOrReference
    intent: Get a coupon
    question: How do I look up one coupon by its ID or reference?
  - id: patchCouponsByResourceIdOrReference
    intent: Update an existing coupon's details
    question: Can I change the discount on a coupon I already created?
  - id: getCouponsByResourceIdOrReferenceRedemptions
    intent: List redemptions of a coupon
    question: How many times has a coupon been redeemed?
  - id: postCouponsByResourceIdOrReferenceActivate
    intent: Activate a coupon
    question: How do I turn a coupon back on?
  - id: postCouponsByResourceIdOrReferenceDeactivate
    intent: Deactivate a coupon
    question: Can I stop customers from using a coupon for now?
  - id: postCouponsByResourceIdOrReferenceDeprecate
    intent: Deprecate a coupon
    question: How do I phase out a coupon without deleting it?
  phrasing_ops: 9
  slug: solvimon-coupons-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The creditTypes API from Solvimon — 6 operation(s) for credittypes.
  name: Solvimon Credit Types API
  phrasing_intents:
  - id: getCreditTypes
    intent: List credit types
    question: What credit type units are available to customers?
  - id: postCreditTypes
    intent: Create a credit type
    question: How do I add a new unit of credit?
  - id: getCreditTypesByResourceIdOrReference
    intent: Get a credit type
    question: What are the settings of one credit type?
  - id: patchCreditTypesByResourceIdOrReference
    intent: Update a credit type
    question: Can I rename an existing credit type?
  - id: postCreditTypesByResourceIdOrReferenceActivate
    intent: Activate a credit type
    question: How do I turn a credit type back on?
  - id: postCreditTypesByResourceIdOrReferenceDeactivate
    intent: Deactivate a credit type
    question: Can I stop a credit type from being used?
  - id: postCreditTypesByResourceIdOrReferenceDeprecate
    intent: Deprecate a credit type
    question: How do I mark a credit type as deprecated?
  - id: postCreditTypesByResourceIdOrReferenceArchive
    intent: Archive a credit type
    question: How do I archive a credit type I no longer use?
  phrasing_ops: 8
  slug: solvimon-credittypes-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The customers API from Solvimon — 10 operation(s) for customers.
  name: Solvimon Customers API
  phrasing_intents:
  - id: getCustomers
    intent: List all customers
    question: Which customers exist in my Solvimon account?
  - id: postCustomers
    intent: Create a customer
    question: How do I add a brand new customer?
  - id: putCustomers
    intent: Create or update a customer (upsert)
    question: How do I create a customer if it doesn't exist yet, or update it if it does?
  - id: getCustomersByResourceIdOrReference
    intent: Get a customer by ID or reference
    question: How do I look up one customer by its reference?
  - id: deleteCustomersByResourceIdOrReference
    intent: Delete a customer
    question: How do I delete a customer by its reference?
  - id: patchCustomersByResourceIdOrReference
    intent: Update an existing customer
    question: How do I change an existing customer's email?
  - id: getCustomersByResourceIdOrReferenceEntitlements
    intent: Get a customer's entitlements
    question: What entitlements does a particular customer have?
  - id: postCustomersByResourceIdOrReferenceActivate
    intent: Activate a customer
    question: How do I activate a draft customer?
  phrasing_ops: 14
  slug: solvimon-customers-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The documents API from Solvimon — 3 operation(s) for documents.
  name: Solvimon Documents API
  phrasing_intents:
  - id: postDocuments
    intent: Upload a document
    question: How do I upload a new document to Solvimon?
  - id: getDocumentsByResourceId
    intent: Get a document by ID
    question: How do I look up a document by its ID?
  - id: deleteDocumentsByResourceId
    intent: Delete a document
    question: How do I delete a document I no longer need?
  - id: postDocumentsByResourceIdDownload
    intent: Download a document
    question: How do I download the file for a stored document?
  phrasing_ops: 4
  slug: solvimon-documents-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The features API from Solvimon — 2 operation(s) for features.
  name: Solvimon Features API
  phrasing_intents:
  - id: getFeatures
    intent: List features
    question: Which features are available in a given feature version?
  - id: postFeatures
    intent: Create a feature
    question: How do I add a new feature to a feature version?
  - id: putFeatures
    intent: Create or replace a feature (upsert)
    question: How do I create a feature that is not yet in the catalog?
  - id: getFeaturesByResourceId
    intent: Get a feature by resource ID
    question: What type and values does a specific feature have?
  - id: deleteFeaturesByResourceId
    intent: Delete a feature
    question: How do I remove a feature from a feature version?
  - id: patchFeaturesByResourceId
    intent: Update a feature
    question: How do I change the description of an existing feature?
  phrasing_ops: 6
  slug: solvimon-features-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The fileProcessingSettings API from Solvimon — 2 operation(s) for fileprocessingsettings.
  name: Solvimon File Processing Settings API
  phrasing_intents:
  - id: getFileProcessingSettingsByResourceId
    intent: Get file processing settings for a resource
    question: What file processing settings are configured for a given resource?
  - id: patchFileProcessingSettingsByResourceId
    intent: Update existing file processing settings
    question: Can I change the bucket location on file processing settings I already created?
  - id: postFileProcessingSettings
    intent: Create file processing settings
    question: How do I set up new file processing settings for meter data?
  phrasing_ops: 3
  slug: solvimon-fileprocessingsettings-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The files API from Solvimon — 3 operation(s) for files.
  name: Solvimon Files API
  phrasing_intents:
  - id: getFiles
    intent: List files
    question: Which files have been uploaded to Solvimon?
  - id: postFiles
    intent: Upload a meter data file for processing
    question: How do I upload a meter data file to Solvimon for processing?
  - id: getFilesByResourceIdLines
    intent: Get a file's lines
    question: How do I read the lines of a file?
  - id: getFilesByResourceId
    intent: Get a file
    question: What is the status of a file?
  - id: patchFilesByResourceId
    intent: Update a file
    question: How do I update a file's status or content?
  phrasing_ops: 5
  slug: solvimon-files-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The ingest API from Solvimon — 15 operation(s) for ingest.
  name: Solvimon Ingest API
  phrasing_intents:
  - id: getIngestMeterData
    intent: List ingested meter data events
    question: How do I list the usage events recorded for a meter through the ingest meter-data endpoint?
  - id: postIngestMeterData
    intent: Ingest a single meter data event
    question: How do I send one usage event to be metered through the ingest meter-data endpoint?
  - id: postIngestMeterDataDelete
    intent: Delete a meter data event by reference
    question: How do I mark an ingested meter data event as deleted using its reference?
  - id: getIngestMeterDataByResourceId
    intent: Get an ingested meter data event by ID
    question: Can I look up one ingested meter data event by its ID?
  - id: getIngestMeterDataByResourceIdEvent_trace
    intent: Get the trace history of a meter data event
    question: Can I see the processing history of one ingested meter data event?
  - id: postIngestMeterDataByResourceIdDelete
    intent: Delete a meter data event by its ID
    question: How do I delete an ingested meter data event when I only know its resource ID?
  - id: postIngestMeterDatas
    intent: Ingest a batch of meter data events
    question: Can I send several meter data events in a single ingest request?
  - id: postIngestPersistData
    intent: Ingest persisted usage events
    question: How do I record persisted usage or included volume for a pricing plan subscription?
  phrasing_ops: 16
  slug: solvimon-ingest-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The integrations API from Solvimon — 7 operation(s) for integrations.
  name: Solvimon Integrations API
  phrasing_intents:
  - id: getIntegrations
    intent: List integrations
    question: Which integrations are connected to my Solvimon account?
  - id: postIntegrations
    intent: Create an integration
    question: How do I connect a new payment gateway integration?
  - id: getIntegrationsEInvoicingDefaultMandates
    intent: List default e-invoicing mandates
    question: What default mandates are available for e-invoicing?
  - id: postIntegrationsTestConnection
    intent: Test an integration connection
    question: Is my e-invoicing integration actually connected?
  - id: getIntegrationsByResourceId
    intent: Get an integration
    question: What are the settings of a specific integration?
  - id: deleteIntegrationsByResourceId
    intent: Delete an integration
    question: How do I remove an integration I no longer use?
  - id: patchIntegrationsByResourceId
    intent: Update an integration
    question: How do I change the status of an existing integration?
  - id: postIntegrationsByResourceIdDeprecate
    intent: Deprecate an integration
    question: How do I mark an integration as deprecated?
  phrasing_ops: 10
  slug: solvimon-integrations-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The invoices API from Solvimon — 26 operation(s) for invoices.
  name: Solvimon Invoices API
  phrasing_intents:
  - id: getInvoices
    intent: List invoices with filters
    question: Which invoices have been issued to a particular customer?
  - id: postInvoices
    intent: Create a one-off or credit invoice
    question: How do I bill a customer a one-off charge outside their subscription?
  - id: postInvoicesPreview
    intent: Preview upcoming subscription invoices
    question: What will a customer's next subscription invoice look like before it is issued?
  - id: postInvoicesSearch
    intent: Search invoices by text or rules
    question: How can I find invoices by searching on a customer's details?
  - id: postInvoicesChargeOnDemandPricingItems
    intent: Charge on-demand pricing items
    question: How do I bill on-demand pricing items for a subscription schedule?
  - id: getInvoicesByResourceId
    intent: Get a single invoice
    question: What are the amount and due date of a specific invoice?
  - id: patchInvoicesByResourceId
    intent: Update an existing invoice
    question: How do I change the due date on an invoice that already exists?
  - id: postInvoicesByResourceIdAddLine
    intent: Add a line via the add-line action
    question: How do I add a one-off charge line to an existing invoice using the add-line action?
  phrasing_ops: 29
  slug: solvimon-invoices-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The meterProperties API from Solvimon — 2 operation(s) for meterproperties.
  name: Solvimon Meter Properties API
  phrasing_intents:
  - id: getMeterProperties
    intent: List meter properties
    question: What meter properties are defined in Solvimon Meter Properties?
  - id: postMeterProperties
    intent: Create a meter property
    question: How do I add a new meter property like gas meter readings?
  - id: getMeterPropertiesByResourceIdOrReference
    intent: Get a meter property
    question: What type and status does a given meter property have?
  - id: deleteMeterPropertiesByResourceIdOrReference
    intent: Delete a meter property
    question: How do I remove a meter property I no longer need?
  - id: patchMeterPropertiesByResourceIdOrReference
    intent: Update a meter property
    question: How do I change the description of an existing meter property?
  phrasing_ops: 5
  slug: solvimon-meterproperties-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The meters API from Solvimon — 3 operation(s) for meters.
  name: Solvimon Meters API
  phrasing_intents:
  - id: getMeters
    intent: List meters by status
    question: Which meters do I have in my Solvimon account?
  - id: postMeters
    intent: Create a meter
    question: How do I register a new meter to bill usage against?
  - id: getMetersByResourceIdOrReference
    intent: Get a meter by ID or reference
    question: How can I look up a single meter by its reference?
  - id: deleteMetersByResourceIdOrReference
    intent: Delete a meter
    question: How can I remove a meter I no longer bill on?
  - id: patchMetersByResourceIdOrReference
    intent: Update an existing meter
    question: Can I deactivate a meter after creating it?
  - id: getMetersByResourceIdOrReferenceMeterDataFile
    intent: Get the event ingestion file for a meter
    question: Where do I get the headers for ingesting events into a meter?
  phrasing_ops: 6
  slug: solvimon-meters-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The meterValueCalculations API from Solvimon — 2 operation(s) for metervaluecalculations.
  name: Solvimon Meter Value Calculations API
  phrasing_intents:
  - id: getMeterValueCalculations
    intent: List all meter value calculations
    question: Which meter value calculations have been set up for my billing?
  - id: postMeterValueCalculations
    intent: Create a meter value calculation
    question: How do I set up a new calculation for a meter's values?
  - id: getMeterValueCalculationsByResourceId
    intent: Get one meter value calculation
    question: What reference and type does a specific meter value calculation have?
  - id: deleteMeterValueCalculationsByResourceId
    intent: Delete a meter value calculation
    question: How do I remove a meter value calculation I no longer need?
  - id: patchMeterValueCalculationsByResourceId
    intent: Update a meter value calculation
    question: Can I change the calculation type of an existing meter value calculation?
  phrasing_ops: 5
  slug: solvimon-metervaluecalculations-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The meterValues API from Solvimon — 2 operation(s) for metervalues.
  name: Solvimon Meter Values API
  phrasing_intents:
  - id: getMeterValues
    intent: List meter values
    question: Which meter values are configured for my platform?
  - id: postMeterValues
    intent: Create a meter value
    question: How do I add a new meter value?
  - id: getMeterValuesByResourceIdOrReference
    intent: Get a meter value
    question: What are the details of one specific meter value?
  - id: deleteMeterValuesByResourceIdOrReference
    intent: Delete a meter value
    question: How do I remove a meter value I no longer need?
  - id: patchMeterValuesByResourceIdOrReference
    intent: Update a meter value
    question: Can I rename or change the status of an existing meter value?
  phrasing_ops: 5
  slug: solvimon-metervalues-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The paymentAcceptors API from Solvimon — 3 operation(s) for paymentacceptors.
  name: Solvimon Payment Acceptors API
  phrasing_intents:
  - id: getPaymentAcceptors
    intent: List payment acceptors
    question: Which payment acceptors are set up for a customer?
  - id: postPaymentAcceptors
    intent: Create a payment acceptor
    question: How do I let a customer pay by bank account?
  - id: postPaymentAcceptorsPaymentMethodOptions
    intent: Get payment method options for acceptors
    question: Which payment methods will work for a given amount?
  - id: getPaymentAcceptorsByResourceId
    intent: Get a payment acceptor
    question: What bank details and type does one acceptor have?
  - id: deletePaymentAcceptorsByResourceId
    intent: Delete a payment acceptor
    question: How do I remove a payment acceptor?
  - id: patchPaymentAcceptorsByResourceId
    intent: Update a payment acceptor
    question: How do I change the status of an existing acceptor?
  phrasing_ops: 6
  slug: solvimon-paymentacceptors-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The payments API from Solvimon — 8 operation(s) for payments.
  name: Solvimon Payments API
  phrasing_intents:
  - id: getPayments
    intent: List payments
    question: Which payments have I collected so far?
  - id: postPayments
    intent: Record a payment
    question: How do I record a payment that was received outside my system?
  - id: getPaymentsByResourceId
    intent: Get a payment by ID
    question: What is the status of a specific payment?
  - id: postPaymentsByResourceIdRefund
    intent: Refund a payment
    question: How do I refund a payment that was recorded by mistake?
  - id: postPaymentsByResourceIdReverse
    intent: Reverse a payment
    question: Can I undo a payment by reversing it?
  - id: postPaymentsAuthorize
    intent: Authorize a payment
    question: How do I pre-authorize a payment through a payment acceptor?
  - id: postPaymentsVerifyDetails
    intent: Verify payment details
    question: Can I verify payment details with a gateway before finalizing a payment?
  - id: getPaymentRequests
    intent: List payment requests
    question: Which payment requests are still pending for a customer?
  phrasing_ops: 9
  slug: solvimon-payments-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The platforms API from Solvimon — 4 operation(s) for platforms.
  name: Solvimon Platforms API
  phrasing_intents:
  - id: getPlatformsByResourceId
    intent: Get a platform's details
    question: What are the timezone and currency settings of my platform?
  - id: patchPlatformsByResourceId
    intent: Update a platform
    question: How do I change a platform's default pricing currency?
  - id: getPlatformsByResourceIdEntitlements
    intent: List a platform's entitlements
    question: Which entitlements has my platform been granted?
  - id: getPlatformsByResourceIdCurrencies
    intent: List a platform's currencies
    question: Which currencies does my platform accept?
  - id: getPlatformsByResourceIdUpToDate
    intent: Check a platform is up to date
    question: Is my platform synchronized with its latest data?
  phrasing_ops: 5
  slug: solvimon-platforms-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The portalUrls API from Solvimon — 3 operation(s) for portalurls.
  name: Solvimon Portal URLs API
  phrasing_intents:
  - id: getPortalUrls
    intent: List transaction portal URLs
    question: How do I get transaction portal URLs for a customer?
  - id: postPortalUrls
    intent: Create a transaction portal URL
    question: How do I send a customer a link to pay a bill or view a quote?
  - id: getPortalUrlsByResourceId
    intent: Get a transaction portal URL
    question: What expiry date and status does a specific portal URL have?
  - id: patchPortalUrlsByResourceId
    intent: Update a transaction portal URL
    question: How do I change the expiry date of a portal URL I already created?
  - id: postPortalUrlsByResourceIdRevoke
    intent: Revoke a transaction portal URL
    question: How do I invalidate a customer's payment portal link?
  phrasing_ops: 5
  slug: solvimon-portalurls-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The pricingGroups API from Solvimon — 2 operation(s) for pricinggroups.
  name: Solvimon Pricing Groups API
  phrasing_intents:
  - id: postPricingGroups
    intent: Create a pricing group
    question: How do I group several pricings together under one plan version in Solvimon?
  - id: getPricingGroupsByResourceId
    intent: Get a pricing group
    question: What pricings make up a particular pricing group?
  - id: deletePricingGroupsByResourceId
    intent: Delete a pricing group
    question: How do I remove a pricing group I no longer need?
  - id: patchPricingGroupsByResourceId
    intent: Update a pricing group
    question: How do I change the pricings inside an existing pricing group?
  phrasing_ops: 4
  slug: solvimon-pricinggroups-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The pricingPlanSchedules API from Solvimon — 5 operation(s) for pricingplanschedules.
  name: Solvimon Pricing Plan Schedules API
  phrasing_intents:
  - id: getPricingPlanSchedules
    intent: List pricing plan schedules
    question: Which pricing plan schedules are set up for a subscription?
  - id: postPricingPlanSchedules
    intent: Create a pricing plan schedule
    question: How do I add a new pricing plan schedule to a subscription?
  - id: getPricingPlanSchedulesByResourceId
    intent: Get a pricing plan schedule
    question: What dates and pricing does one pricing plan schedule cover?
  - id: deletePricingPlanSchedulesByResourceId
    intent: Delete a pricing plan schedule
    question: How do I remove a pricing plan schedule?
  - id: patchPricingPlanSchedulesByResourceId
    intent: Update a pricing plan schedule
    question: Can I change the start and end dates of an active pricing plan schedule?
  - id: getPricingPlanSchedulesByResourceIdOnDemandPricingItems
    intent: List on-demand pricing items for a schedule
    question: Which on-demand pricing items apply to a pricing plan schedule?
  - id: postPricingPlanSchedulesByResourceIdCopy
    intent: Copy a pricing plan schedule
    question: How do I duplicate a pricing plan schedule?
  - id: postPricingPlanSchedulesByResourceIdMigrate
    intent: Migrate a schedule to a pricing plan version
    question: How do I move a pricing plan schedule to a newer pricing plan version?
  phrasing_ops: 8
  slug: solvimon-pricingplanschedules-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The pricingPlanSubscriptionGroups API from Solvimon — 2 operation(s) for pricingplansubscriptiongroups.
  name: Solvimon Pricing Plan Subscription Groups API
  phrasing_intents:
  - id: getPricingPlanSubscriptionGroups
    intent: List subscription groups
    question: Which subscription groups are set up for a customer?
  - id: postPricingPlanSubscriptionGroups
    intent: Create a subscription group
    question: How do I group several subscriptions under one reference?
  - id: getPricingPlanSubscriptionGroupsByResourceId
    intent: Get a subscription group
    question: What subscriptions are in one subscription group?
  - id: deletePricingPlanSubscriptionGroupsByResourceId
    intent: Delete a subscription group
    question: How do I remove a subscription group?
  - id: patchPricingPlanSubscriptionGroupsByResourceId
    intent: Update a subscription group
    question: How do I rename an existing subscription group?
  phrasing_ops: 5
  slug: solvimon-pricingplansubscriptiongroups-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The pricingPlanSubscriptions API from Solvimon — 9 operation(s) for pricingplansubscriptions.
  name: Solvimon Pricing Plan Subscriptions API
  phrasing_intents:
  - id: getPricingPlanSubscriptions
    intent: List pricing plan subscriptions
    question: Which subscriptions has a customer signed up for?
  - id: postPricingPlanSubscriptions
    intent: Create a pricing plan subscription
    question: How do I create a new subscription for a customer?
  - id: putPricingPlanSubscriptions
    intent: Upsert a pricing plan subscription
    question: How do I create a subscription or update it if it already exists, in one call?
  - id: postPricingPlanSubscriptionsInit
    intent: Create a subscription together with its schedule
    question: Can I create a subscription and its schedules in a single request?
  - id: postPricingPlanSubscriptionsSearch
    intent: Search pricing plan subscriptions
    question: How do I search subscriptions with search and filter fields?
  - id: getPricingPlanSubscriptionsByResourceId
    intent: Get a pricing plan subscription by ID
    question: What are the details of one specific subscription?
  - id: deletePricingPlanSubscriptionsByResourceId
    intent: Delete a pricing plan subscription
    question: How do I delete a subscription a customer no longer uses?
  - id: patchPricingPlanSubscriptionsByResourceId
    intent: Update a pricing plan subscription
    question: Can I change the billing period or currency of an existing subscription?
  phrasing_ops: 13
  slug: solvimon-pricingplansubscriptions-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The pricingPlanVersions API from Solvimon — 2 operation(s) for pricingplanversions.
  name: Solvimon Pricing Plan Versions API
  phrasing_intents:
  - id: getPricingPlanVersionsByResourceId
    intent: Get a pricing plan version
    question: How do I look up one version of a pricing plan?
  - id: deletePricingPlanVersionsByResourceId
    intent: Delete a pricing plan version
    question: How do I delete an old version of a pricing plan?
  - id: patchPricingPlanVersionsByResourceId
    intent: Update a pricing plan version
    question: Can I change the status or currency settings of an existing pricing plan version?
  - id: postPricingPlanVersions
    intent: Create a pricing plan version
    question: How do I create a new version of a pricing plan?
  - id: putPricingPlanVersions
    intent: Create or update a pricing plan version
    question: How do I create a new pricing plan version for a plan?
  phrasing_ops: 5
  slug: solvimon-pricingplanversions-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The pricings API from Solvimon — 2 operation(s) for pricings.
  name: Solvimon Pricings API
  phrasing_intents:
  - id: postPricings
    intent: Create a product pricing
    question: How do I create a pricing entry for my products?
  - id: deletePricingsByResourceId
    intent: Delete a pricing
    question: How do I remove a pricing I no longer charge?
  - id: patchPricingsByResourceId
    intent: Update a product pricing
    question: Can I change the products a pricing applies to?
  phrasing_ops: 3
  slug: solvimon-pricings-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The productItems API from Solvimon — 6 operation(s) for productitems.
  name: Solvimon Product Items API
  phrasing_intents:
  - id: getProductItems
    intent: List product items
    question: Which product items are on my plans?
  - id: postProductItems
    intent: Create a product item
    question: How do I add a new plan item to a product?
  - id: putProductItems
    intent: Upsert a product item
    question: Can I create a product item and update it in one request?
  - id: getProductItemsByResourceIdOrReference
    intent: Get a product item
    question: What reference and status does a product item have?
  - id: deleteProductItemsByResourceIdOrReference
    intent: Delete a product item
    question: Is there a way to delete a product item?
  - id: patchProductItemsByResourceIdOrReference
    intent: Update a product item
    question: How do I change a product item's status?
  - id: postProductItemsByResourceIdOrReferenceActivate
    intent: Activate a product item
    question: How do I bring an archived product item back online?
  - id: postProductItemsByResourceIdOrReferenceDeprecate
    intent: Deprecate a product item
    question: How do I phase out a product item?
  phrasing_ops: 10
  slug: solvimon-productitems-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The products API from Solvimon — 6 operation(s) for products.
  name: Solvimon Products API
  phrasing_intents:
  - id: getProducts
    intent: List products
    question: What products are available to sell?
  - id: postProducts
    intent: Create a product
    question: How do I create a new product?
  - id: putProducts
    intent: Upsert products
    question: How do I create a product or update it in one call?
  - id: getProductsByResourceIdOrReference
    intent: Get a product
    question: What details come back for a single product?
  - id: deleteProductsByResourceIdOrReference
    intent: Delete a product
    question: How do I delete a product?
  - id: patchProductsByResourceIdOrReference
    intent: Update a product
    question: How do I change a product's reference or status?
  - id: postProductsByResourceIdOrReferenceActivate
    intent: Activate a product
    question: How do I activate a product?
  - id: postProductsByResourceIdOrReferenceDeprecate
    intent: Deprecate a product
    question: How do I deprecate a product?
  phrasing_ops: 10
  slug: solvimon-products-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The quotes API from Solvimon — 5 operation(s) for quotes.
  name: Solvimon Quotes API
  phrasing_intents:
  - id: getQuotes
    intent: List quotes with filters
    question: Which quotes do I have for a particular customer?
  - id: postQuotes
    intent: Create a quote
    question: How do I issue a new quote to a customer?
  - id: postQuotesInit
    intent: Create a quote with a subscription and schedule
    question: How do I create a quote together with a pricing plan subscription and schedule?
  - id: postQuotesUpgrade
    intent: Create a quote from an existing subscription
    question: Can I create a quote based on a customer's existing subscription?
  - id: getQuotesApprovalRequests
    intent: List quotes awaiting my approval
    question: Which quotes are waiting on me to approve?
  - id: getQuotesByResourceId
    intent: Get a single quote by ID
    question: How do I look up one quote by its ID?
  - id: deleteQuotesByResourceId
    intent: Delete a quote
    question: How do I delete a quote I created by mistake?
  - id: patchQuotesByResourceId
    intent: Update an existing quote
    question: Can I change the status of an existing quote?
  phrasing_ops: 8
  slug: solvimon-quotes-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The reports API from Solvimon — 11 operation(s) for reports.
  name: Solvimon Reports API
  phrasing_intents:
  - id: getReports
    intent: List report generation requests
    question: Which report generation requests are in progress?
  - id: getReportsByResourceId
    intent: Get one report generation request
    question: How do I check whether a specific report request succeeded?
  - id: getReportsByResourceIdDownloadUrl
    intent: Get a download URL for a generated report
    question: Can I get a download link for a report once it's generated?
  - id: getReportsInvoiceLinesOverview
    intent: Report on invoice lines
    question: How much revenue comes from invoice line items?
  - id: getReportsInvoiceTaxOverview
    intent: Report on invoice taxes
    question: How much tax did we collect on invoices?
  - id: getReportsInvoiceHeadersOverview
    intent: Report on invoice headers
    question: What is the summary total of our invoices?
  - id: postReportsSearch
    intent: Search reports
    question: Can I search the report definitions by name?
  - id: getReportGenerateRequests
    intent: List report generation requests
    question: Which report generation requests have been made so far?
  phrasing_ops: 12
  slug: solvimon-reports-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The reprocess API from Solvimon — 2 operation(s) for reprocess.
  name: Solvimon Reprocess API
  phrasing_intents:
  - id: getReprocess
    intent: List reprocessing jobs
    question: Which meter-data reprocessing jobs are currently in progress?
  - id: postReprocess
    intent: Start a meter-data reprocess
    question: How do I reprocess meter data for an invoice?
  - id: getReprocessByResourceId
    intent: Get a reprocessing job by ID
    question: Has a particular reprocessing job finished yet?
  phrasing_ops: 3
  slug: solvimon-reprocess-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The roles API from Solvimon — 2 operation(s) for roles.
  name: Solvimon Roles API
  phrasing_intents:
  - id: getRoles
    intent: List all roles
    question: What roles exist in the platform?
  - id: postRoles
    intent: Create a role
    question: How do I create a new role like admin or editor?
  - id: getRolesByResourceId
    intent: Get a single role by ID
    question: What description and settings does one specific role have?
  - id: deleteRolesByResourceId
    intent: Delete a role
    question: Can I delete a role I no longer use?
  - id: patchRolesByResourceId
    intent: Update a role
    question: How do I rename an existing role?
  phrasing_ops: 5
  slug: solvimon-roles-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The taxIdTypes API from Solvimon — 1 operation(s) for taxidtypes.
  name: Solvimon Tax ID Types API
  phrasing_intents:
  - id: getTaxIdTypes
    intent: List tax ID types allowed per country
    question: Which tax ID types are valid in a given country?
  phrasing_ops: 1
  slug: solvimon-taxidtypes-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The teams API from Solvimon — 3 operation(s) for teams.
  name: Solvimon Teams API
  phrasing_intents:
  - id: getTeams
    intent: List all teams
    question: Which teams exist in our Solvimon identity setup?
  - id: postTeams
    intent: Create a team
    question: How do I create a new team for my organization?
  - id: getTeamsByResourceId
    intent: Get a team by id
    question: Can I fetch one team by its id?
  - id: postTeamsByResourceIdMemberships
    intent: Add an account membership to a team
    question: How do I add a user's account to an existing team?
  phrasing_ops: 4
  slug: solvimon-teams-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The users API from Solvimon — 8 operation(s) for users.
  name: Solvimon Users API
  phrasing_intents:
  - id: getUsers
    intent: List users
    question: Which users have a given username in the identity system?
  - id: postUsers
    intent: Create a user
    question: How do I create a new user directly with a username and password?
  - id: getUsersByResourceId
    intent: Get a user
    question: What are the details of one specific user?
  - id: patchUsersByResourceId
    intent: Change a user's password or username
    question: Can I reset a user's password through the API?
  - id: getUsersByResourceIdMemberships
    intent: List a user's account memberships
    question: Which accounts has a given user been assigned to?
  - id: postUsersByResourceIdMemberships
    intent: Add an account membership to a user
    question: How do I give a user access to a specific account?
  - id: patchUsersByResourceIdMembershipsByMembershipResourceId
    intent: Change a user's account membership
    question: Can I change the roles on an existing account membership?
  - id: getUsersByResourceIdTeams
    intent: List a user's team memberships
    question: Which teams is a user a member of?
  phrasing_ops: 12
  slug: solvimon-users-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The walletGrants API from Solvimon — 2 operation(s) for walletgrants.
  name: Solvimon Wallet Grants API
  phrasing_intents:
  - id: getWalletGrants
    intent: List wallet grants
    question: Which wallet grants have been issued to a particular customer?
  - id: postWalletGrants
    intent: Grant funds or credits to a wallet
    question: How do I give a customer credits in their wallet?
  - id: getWalletGrantsByResourceId
    intent: Get a wallet grant by ID
    question: How do I look up one wallet grant by its ID?
  phrasing_ops: 3
  slug: solvimon-walletgrants-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The wallets API from Solvimon — 7 operation(s) for wallets.
  name: Solvimon Wallets API
  phrasing_intents:
  - id: getWallets
    intent: List wallets
    question: Which wallets exist on my Solvimon platform?
  - id: postWallets
    intent: Create a wallet
    question: How do I create a new wallet for a customer?
  - id: getWalletsByResourceIdOrReference
    intent: Get a wallet by ID or reference
    question: What are the details of one particular wallet?
  - id: postWalletsByResourceIdOrReferenceActivate
    intent: Activate a wallet
    question: Can I activate a wallet I previously deactivated?
  - id: postWalletsByResourceIdOrReferenceDeactivate
    intent: Deactivate a wallet
    question: How do I pause a customer's wallet?
  - id: postWalletsByResourceIdOrReferenceDeprecate
    intent: Deprecate a wallet
    question: Can I mark a wallet as deprecated?
  - id: postWalletsByResourceIdOrReferenceArchive
    intent: Archive a wallet
    question: How do I archive a wallet I no longer use?
  - id: postWalletsByResourceIdOrReferenceBalance
    intent: Get a wallet's balance
    question: What is the current balance of a wallet?
  phrasing_ops: 8
  slug: solvimon-wallets-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The walletTypes API from Solvimon — 6 operation(s) for wallettypes.
  name: Solvimon Wallet Types API
  phrasing_intents:
  - id: getWalletTypes
    intent: List wallet types
    question: What wallet types are defined in my Solvimon account?
  - id: postWalletTypes
    intent: Create a wallet type
    question: How do I add a new wallet type for my customers?
  - id: getWalletTypesByResourceIdOrReference
    intent: Get a wallet type
    question: What are the details of one specific wallet type?
  - id: patchWalletTypesByResourceIdOrReference
    intent: Update a wallet type
    question: Can I rename a wallet type that already exists?
  - id: postWalletTypesByResourceIdOrReferenceActivate
    intent: Activate a wallet type
    question: How do I activate a wallet type so it can be used?
  - id: postWalletTypesByResourceIdOrReferenceDeactivate
    intent: Deactivate a wallet type
    question: Can I pause a wallet type so it can't be used?
  - id: postWalletTypesByResourceIdOrReferenceDeprecate
    intent: Deprecate a wallet type
    question: How do I mark a wallet type as deprecated?
  - id: postWalletTypesByResourceIdOrReferenceArchive
    intent: Archive a wallet type
    question: How do I archive a wallet type I no longer need?
  phrasing_ops: 8
  slug: solvimon-wallettypes-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The webhooks API from Solvimon — 7 operation(s) for webhooks.
  name: Solvimon Webhooks API
  phrasing_intents:
  - id: getWebhooksByResourceId
    intent: Get one webhook
    question: What URL and status does one particular webhook have?
  - id: deleteWebhooksByResourceId
    intent: Delete a webhook
    question: How do I stop a webhook from sending for good?
  - id: patchWebhooksByResourceId
    intent: Update a webhook
    question: How do I change which actions trigger an existing webhook?
  - id: deleteWebhooksByResourceIdSecretKey
    intent: Remove a webhook's secret key
    question: What happens to a webhook's signing when I remove its secret key?
  - id: patchWebhooksByResourceIdSecretKey
    intent: Replace a webhook's secret key
    question: How do I get a fresh secret for an existing webhook?
  - id: postWebhooksByResourceIdSendPenaltyBoxPayload
    intent: Send a notification to a penalty-box webhook
    question: Can I trigger a notification for a webhook that's in the penalty box?
  - id: postWebhooksByResourceIdSendTest
    intent: Send a test to an existing webhook
    question: Can I fire a test event at a webhook I already created?
  - id: getWebhooks
    intent: List all webhooks
    question: What webhooks do I have set up?
  phrasing_ops: 11
  slug: solvimon-webhooks-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The workflows API from Solvimon — 6 operation(s) for workflows.
  name: Solvimon Workflows API
  phrasing_intents:
  - id: getWorkflows
    intent: List workflow definitions
    question: Which workflows are defined in my Solvimon platform?
  - id: postWorkflows
    intent: Create a workflow definition
    question: How do I define a new workflow for invoices or payments?
  - id: getWorkflowsByResourceIdOrReference
    intent: Get a workflow by ID or reference
    question: What are the settings of one workflow?
  - id: patchWorkflowsByResourceIdOrReference
    intent: Update an existing workflow
    question: Can I rename a workflow I already created?
  - id: postWorkflowsByResourceIdOrReferenceDeactivate
    intent: Deactivate a workflow
    question: How do I stop a workflow from running without archiving it?
  - id: postWorkflowsByResourceIdOrReferenceActivate
    intent: Activate a workflow
    question: Can I turn an inactive workflow back on?
  - id: postWorkflowsByResourceIdOrReferenceArchive
    intent: Archive a workflow
    question: Can I archive a workflow I no longer need?
  - id: postWorkflowsSearch
    intent: Search workflow definitions
    question: How do I search workflows by filter fields?
  phrasing_ops: 8
  slug: solvimon-workflows-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Alert Rules API from Solvimon — 2 operation(s) for alert rules.
  name: Solvimon Alert Rules API
  phrasing_intents:
  - id: getAlertRules
    intent: List alert rules
    question: Which alert rules are configured on my account?
  - id: postAlertRules
    intent: Create an alert rule
    question: How do I set up a new alert rule for customer entitlements or invoices in Solvimon?
  - id: getAlertRulesByResourceId
    intent: Get one alert rule
    question: What trigger type and status does a given alert rule have?
  - id: deleteAlertRulesByResourceId
    intent: Delete an alert rule
    question: How do I remove an alert rule I no longer need?
  - id: patchAlertRulesByResourceId
    intent: Update an alert rule
    question: Can I rename or change the status of an existing alert rule?
  phrasing_ops: 5
  slug: solvimon-alert-rules-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The API Keys API from Solvimon — 4 operation(s) for api keys.
  name: Solvimon API Keys API
  phrasing_intents:
  - id: getApiKeys
    intent: List API keys
    question: Which API keys exist for my user account?
  - id: postApiKeys
    intent: Create an API key
    question: How do I create a new API key for an account?
  - id: postApiKeysSearch
    intent: Search API keys by filter
    question: Can I search API keys by username?
  - id: getApiKeysByResourceId
    intent: Get an API key by ID
    question: Can I look up one API key by ID?
  - id: patchApiKeysByResourceId
    intent: Update an API key
    question: Can I deactivate an API key?
  - id: getApiKeysByResourceIdDecrypt
    intent: Decrypt an API key
    question: Is it possible to retrieve the actual secret of an API key?
  phrasing_ops: 6
  slug: solvimon-api-keys-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Approval Request API from Solvimon — 5 operation(s) for approval request.
  name: Solvimon Approval Request API
  phrasing_intents:
  - id: getApprovalRequests
    intent: List approval requests
    question: Which approval requests are waiting for me to review?
  - id: getApprovalRequestsByResourceId
    intent: Get an approval request
    question: Has an approval request been submitted for a given resource?
  - id: postApprovalRequestsByResourceIdApprove
    intent: Approve an approval request
    question: How do I approve a pending approval request?
  - id: postApprovalRequestsByResourceIdDecline
    intent: Decline an approval request
    question: How do I reject an approval request?
  - id: postApprovalRequestsByResourceIdCancel
    intent: Cancel an approval request
    question: Can I cancel an approval request myself?
  phrasing_ops: 5
  slug: solvimon-approval-request-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Audit Records API from Solvimon — 2 operation(s) for audit records.
  name: Solvimon Audit Records API
  phrasing_intents:
  - id: getAuditRecords
    intent: List audit trail records
    question: Who changed what in our system, and when?
  - id: getAuditRecordsByResourceId
    intent: Get an audit record by resource ID
    question: What happened on a resource with a given audit record ID?
  phrasing_ops: 2
  slug: solvimon-audit-records-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Authentication Providers API from Solvimon — 3 operation(s) for authentication providers.
  name: Solvimon Authentication Providers API
  phrasing_intents:
  - id: postAuthenticationProvidersEnabled
    intent: List enabled authentication providers
    question: Which identity providers are currently enabled for login?
  - id: getAuthenticationProviders
    intent: List configured authentication providers
    question: Which identity providers are configured for my platform?
  - id: postAuthenticationProviders
    intent: Create an authentication provider
    question: How do I add a new SSO or email-based auth provider?
  - id: getAuthenticationProvidersByResourceId
    intent: Get an authentication provider
    question: What type and status is one authentication provider?
  - id: patchAuthenticationProvidersByResourceId
    intent: Update an authentication provider
    question: How do I change the name or status of an existing auth provider?
  phrasing_ops: 5
  slug: solvimon-authentication-providers-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Billing/Entities API from Solvimon — 2 operation(s) for billing/entities.
  name: Solvimon Billing/Entities API
  phrasing_intents:
  - id: getBillingEntities
    intent: List billing entities
    question: Which billing entities exist in my billing system?
  - id: postBillingEntities
    intent: Create a billing entity
    question: How do I create a new billing entity?
  - id: putBillingEntities
    intent: Upsert billing entities
    question: Can I create a billing entity if it doesn't exist, or update it if it does?
  - id: getBillingEntitiesByResourceIdOrReference
    intent: Get a billing entity
    question: How do I look up one billing entity by ID or reference?
  - id: patchBillingEntitiesByResourceIdOrReference
    intent: Update a billing entity
    question: How do I change the tax settings of an existing billing entity?
  phrasing_ops: 5
  slug: solvimon-billing-entities-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Bulk Actions API from Solvimon — 5 operation(s) for bulk actions.
  name: Solvimon Bulk Actions API
  phrasing_intents:
  - id: getBulkActions
    intent: List bulk actions
    question: Which bulk actions have been run on my platform?
  - id: postBulkActions
    intent: Run a bulk action
    question: How do I schedule a bulk action to finalize invoices or request usage reports?
  - id: getBulkActionsByResourceId
    intent: Get a bulk action
    question: What state is one bulk action in?
  - id: getBulkActionsByResourceIdItems
    intent: List items of a bulk action
    question: Which items are still pending in a bulk action?
  - id: postBulkActionsCheck
    intent: Check a bulk action before running it
    question: Can I do a dry-run check of a bulk action before actually running it?
  - id: postBulkActionsSearch
    intent: Search bulk actions
    question: Which bulk actions match a search?
  phrasing_ops: 6
  slug: solvimon-bulk-actions-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Custom Fields API from Solvimon — 2 operation(s) for custom fields.
  name: Solvimon Custom Fields API
  phrasing_intents:
  - id: getCustomFields
    intent: List custom fields with filters
    question: What custom fields are set up for customers in Solvimon?
  - id: postCustomFields
    intent: Create a custom field for a customer
    question: How do I add a new custom field to a customer?
  - id: getCustomFieldsByResourceId
    intent: Get a custom field by ID
    question: How do I look up a single custom field by its ID?
  - id: deleteCustomFieldsByResourceId
    intent: Delete a custom field
    question: Can I delete a custom field I no longer need?
  - id: patchCustomFieldsByResourceId
    intent: Update an existing custom field
    question: How do I change the allowed values of a custom field I already created?
  phrasing_ops: 5
  slug: solvimon-custom-fields-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Payment Methods API from Solvimon — 4 operation(s) for payment methods.
  name: Solvimon Payment Methods API
  phrasing_intents:
  - id: getPaymentMethods
    intent: List a customer's payment methods
    question: Which saved payment methods does a customer have?
  - id: postPaymentMethods
    intent: Create a payment method
    question: How do I add a brand new payment method for a customer?
  - id: putPaymentMethods
    intent: Create or update a payment method
    question: How do I save a customer's payment method so it is created or updated in one call?
  - id: getPaymentMethodsByResourceIdOrReference
    intent: Get a payment method
    question: How do I look up a single saved payment method by its ID?
  - id: patchPaymentMethodsByResourceIdOrReference
    intent: Update a payment method
    question: How do I change the details of an existing payment method?
  - id: postPaymentMethodsRefresh
    intent: Refresh a customer's payment methods
    question: How do I sync a customer's stored payment methods with their payment acceptor?
  - id: postPaymentMethodsTokenize
    intent: Tokenize a payment method
    question: How do I tokenize a customer's payment method through a payment acceptor?
  phrasing_ops: 7
  slug: solvimon-payment-methods-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Payment Schedules API from Solvimon — 6 operation(s) for payment schedules.
  name: Solvimon Payment Schedules API
  phrasing_intents:
  - id: getPaymentSchedules
    intent: List payment schedules
    question: Which customers have scheduled payments set up?
  - id: postPaymentSchedules
    intent: Create a payment schedule
    question: How do I set up a new payment schedule for a customer?
  - id: postPaymentSchedulesInit
    intent: Initialize resources for a payment schedule
    question: How do I initialize the customer, payment method and schedule in one step?
  - id: getPaymentSchedulesByResourceIdOrReference
    intent: Get a payment schedule by ID or reference
    question: What are the details of one specific payment schedule?
  - id: patchPaymentSchedulesByResourceIdOrReference
    intent: Update a payment schedule
    question: Can I change the payment method on an existing payment schedule?
  - id: postPaymentSchedulesByResourceIdOrReferenceCancel
    intent: Cancel a payment schedule
    question: How do I stop a payment schedule so no further payments are collected?
  - id: postPaymentSchedulesByResourceIdOrReferencePause
    intent: Pause a payment schedule
    question: Can I put a payment schedule on hold temporarily?
  - id: postPaymentSchedulesByResourceIdOrReferenceActivate
    intent: Activate a payment schedule
    question: How do I restart a payment schedule that was paused?
  phrasing_ops: 8
  slug: solvimon-payment-schedules-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Pricing Plans API from Solvimon — 3 operation(s) for pricing plans.
  name: Solvimon Pricing Plans API
  phrasing_intents:
  - id: getPricingPlans
    intent: List pricing plans
    question: What pricing plans are available for my customers?
  - id: postPricingPlans
    intent: Create a pricing plan
    question: How do I create a new pricing plan?
  - id: putPricingPlans
    intent: Upsert a pricing plan
    question: How do I create or update a pricing plan in one call?
  - id: postPricingPlansSearch
    intent: Search pricing plans
    question: Can I search pricing plans by name or reference?
  - id: getPricingPlansByResourceIdOrReference
    intent: Get a pricing plan
    question: How do I fetch one pricing plan by ID or reference?
  - id: deletePricingPlansByResourceIdOrReference
    intent: Delete a pricing plan
    question: How do I delete a pricing plan?
  - id: patchPricingPlansByResourceIdOrReference
    intent: Update a pricing plan
    question: How do I change an existing pricing plan?
  phrasing_ops: 7
  slug: solvimon-pricing-plans-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Product Categories API from Solvimon — 3 operation(s) for product categories.
  name: Solvimon Product Categories API
  phrasing_intents:
  - id: getProductCategories
    intent: List product categories
    question: What product categories are configured?
  - id: postProductCategories
    intent: Create a product category
    question: How do I add a new product category?
  - id: putProductCategories
    intent: Upsert a product category
    question: How do I create or update a product category in a single call by its reference?
  - id: getProductCategoriesByResourceIdOrReference
    intent: Get a product category
    question: How do I look up one product category by its ID or reference?
  - id: deleteProductCategoriesByResourceIdOrReference
    intent: Delete a product category
    question: How do I delete a product category I no longer need?
  - id: patchProductCategoriesByResourceIdOrReference
    intent: Update a product category
    question: How do I rename an existing product category?
  - id: postProductCategoriesSearch
    intent: Search product categories
    question: Which product categories match a name filter?
  phrasing_ops: 7
  slug: solvimon-product-categories-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Promotion Codes API from Solvimon — 7 operation(s) for promotion codes.
  name: Solvimon Promotion Codes API
  phrasing_intents:
  - id: getPromotionCodes
    intent: List promotion codes
    question: What promotion codes do I have across my account?
  - id: postPromotionCodes
    intent: Create a promotion code
    question: How do I create a promotion code for a coupon?
  - id: getPromotionCodesByResourceIdOrReference
    intent: Get a promotion code
    question: What are the details of one specific promotion code?
  - id: getPromotionCodesByResourceIdOrReferenceRedemptions
    intent: List redemptions of a promotion code
    question: How many times has a promotion code been redeemed?
  - id: postPromotionCodesByResourceIdOrReferenceActivate
    intent: Activate a promotion code
    question: How do I switch a promotion code on so customers can use it?
  - id: postPromotionCodesByResourceIdOrReferenceDeactivate
    intent: Deactivate a promotion code
    question: How do I turn off a promotion code?
  - id: postPromotionCodesByResourceIdOrReferenceDeprecate
    intent: Deprecate a promotion code
    question: How do I retire a promotion code I'm phasing out?
  - id: postPromotionCodesByResourceIdOrReferenceArchive
    intent: Archive a promotion code
    question: How do I archive a promotion code I no longer need?
  phrasing_ops: 8
  slug: solvimon-promotion-codes-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Quote Templates API from Solvimon — 4 operation(s) for quote templates.
  name: Solvimon Quote Templates API
  phrasing_intents:
  - id: getQuoteTemplates
    intent: List quote templates
    question: Which quote templates are available for creating quotes?
  - id: postQuoteTemplates
    intent: Create a quote template
    question: How do I create a quote template for one pricing plan?
  - id: getQuoteTemplatesByResourceIdOrReference
    intent: Get a quote template
    question: What are the details of one quote template?
  - id: patchQuoteTemplatesByResourceIdOrReference
    intent: Update a quote template
    question: How do I rename or deactivate an existing quote template?
  - id: postQuoteTemplatesByResourceIdOrReferenceActivate
    intent: Activate a quote template
    question: How do I make a quote template available for creating quotes?
  - id: postQuoteTemplatesByResourceIdOrReferenceArchive
    intent: Archive a quote template
    question: How do I stop a quote template from being used?
  phrasing_ops: 6
  slug: solvimon-quote-templates-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The quote Versions API from Solvimon — 9 operation(s) for quote versions.
  name: Solvimon quote Versions API
  phrasing_intents:
  - id: getQuoteVersions
    intent: List quote versions for a quote
    question: Which versions exist for a given quote?
  - id: postQuoteVersions
    intent: Create a quote version
    question: How do I create a new version of an existing quote?
  - id: getQuoteVersionsByResourceId
    intent: Get a quote version
    question: What are the current details of a quote version?
  - id: deleteQuoteVersionsByResourceId
    intent: Delete a quote version
    question: How do I delete a quote version?
  - id: patchQuoteVersionsByResourceId
    intent: Update a quote version
    question: Can I change the pricing plan information on a quote version?
  - id: getQuoteVersionsByResourceIdPdf
    intent: Download a quote version as PDF
    question: How do I get a quote version as a PDF?
  - id: postQuoteVersionsByResourceIdFinalize
    intent: Finalize a quote version
    question: How do I mark a quote version as finalized?
  - id: postQuoteVersionsByResourceIdSend
    intent: Send a quote version to recipients
    question: How do I email a quote version to the customer?
  phrasing_ops: 12
  slug: solvimon-quote-versions-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Report Configurations API from Solvimon — 2 operation(s) for report configurations.
  name: Solvimon Report Configurations API
  phrasing_intents:
  - id: getReportConfigurations
    intent: List report configurations
    question: Which report configurations are available for my platform?
  - id: postReportConfigurations
    intent: Create a report configuration
    question: How do I add a new report configuration for a report code?
  - id: getReportConfigurationsByResourceId
    intent: Get a report configuration
    question: What columns and definition does a specific report configuration have?
  - id: patchReportConfigurationsByResourceId
    intent: Update a report configuration
    question: How do I change the column override on an existing report configuration?
  phrasing_ops: 4
  slug: solvimon-report-configurations-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Report Definitions API from Solvimon — 1 operation(s) for report definitions.
  name: Solvimon Report Definitions API
  phrasing_intents:
  - id: getReportDefinitions
    intent: List report definitions
    question: Which report definitions are configured in my Solvimon account?
  phrasing_ops: 1
  slug: solvimon-report-definitions-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Report Subscriptions API from Solvimon — 3 operation(s) for report subscriptions.
  name: Solvimon Report Subscriptions API
  phrasing_intents:
  - id: getReportSubscriptions
    intent: List report subscriptions
    question: Which report subscriptions are set up to export reports?
  - id: postReportSubscriptions
    intent: Subscribe to a report configuration
    question: How do I get a report sent to me automatically on a schedule?
  - id: getReportSubscriptionsByResourceId
    intent: Get a report subscription
    question: What schedule and export location does one report subscription have?
  - id: deleteReportSubscriptionsByResourceId
    intent: Delete a report subscription
    question: How do I stop a report subscription from sending any more reports?
  - id: patchReportSubscriptionsByResourceId
    intent: Update a report subscription
    question: Can I change the schedule of an existing report subscription?
  - id: postReportSubscriptionsByResourceIdTrigger
    intent: Trigger a report subscription now
    question: How do I run a report subscription immediately instead of waiting for its schedule?
  phrasing_ops: 6
  slug: solvimon-report-subscriptions-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Signature Requests API from Solvimon — 3 operation(s) for signature requests.
  name: Solvimon Signature Requests API
  phrasing_intents:
  - id: postSignatureRequestsByResourceIdVoid
    intent: Void a signature request
    question: How do I cancel a signature request that was sent by mistake?
  - id: postSignatureRequestsByResourceIdComplete
    intent: Complete a signature request
    question: How do I mark a signature request as complete after the signer signed?
  - id: postSignatureRequestsByResourceIdRecipientAction
    intent: Record a recipient's action on a signature request
    question: How can a signer acknowledge or decline a signature request?
  phrasing_ops: 3
  slug: solvimon-signature-requests-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The workflow Actions API from Solvimon — 2 operation(s) for workflow actions.
  name: Solvimon workflow Actions API
  phrasing_intents:
  - id: getWorkflowActions
    intent: List workflow actions
    question: Which actions are defined for my workflows?
  - id: postWorkflowActions
    intent: Create a workflow action
    question: How do I add a new action to an existing workflow?
  - id: getWorkflowActionsByResourceId
    intent: Get a workflow action
    question: What type and status does one workflow action have?
  - id: deleteWorkflowActionsByResourceId
    intent: Delete a workflow action
    question: How do I remove a workflow action I no longer use?
  - id: patchWorkflowActionsByResourceId
    intent: Update a workflow action
    question: Can I change the status or description of a workflow action I already created?
  phrasing_ops: 5
  slug: solvimon-workflow-actions-api
- baseURL: https://api.solvimon.com
  baseurl_source: declared
  description: The Workflow Triggers API from Solvimon — 3 operation(s) for workflow triggers.
  name: Solvimon Workflow Triggers API
  phrasing_intents:
  - id: getWorkflowTriggers
    intent: List all workflow triggers
    question: Which workflows have been triggered, and on which resources?
  - id: postWorkflowTriggers
    intent: Trigger a workflow manually
    question: How do I kick off a workflow for a specific customer?
  - id: getWorkflowTriggersByResourceId
    intent: Get a workflow trigger by ID
    question: What happened in a specific workflow trigger?
  - id: postWorkflowTriggersSearch
    intent: Search workflow triggers with filters
    question: Which workflows were triggered for a given customer or resource?
  phrasing_ops: 4
  slug: solvimon-workflow-triggers-api
artifact_total: 143
collections:
- collection_type: open
  name: Configuration alertRules API
  slug: open-solvimon-alertrules-api
- collection_type: open
  name: Configuration alertRules alerts API
  slug: open-solvimon-alerts-api
- collection_type: open
  name: Configuration alertRules apiKeys API
  slug: open-solvimon-apikeys-api
- collection_type: open
  name: Configuration alertRules approvalPolicy API
  slug: open-solvimon-approvalpolicy-api
- collection_type: open
  name: Configuration alertRules approvalRequest API
  slug: open-solvimon-approvalrequest-api
- collection_type: open
  name: Configuration alertRules attachments API
  slug: open-solvimon-attachments-api
- collection_type: open
  name: Configuration alertRules auditRecords API
  slug: open-solvimon-auditrecords-api
- collection_type: open
  name: Configuration alertRules authentication API
  slug: open-solvimon-authentication-api
- collection_type: open
  name: Configuration alertRules authenticationProviders API
  slug: open-solvimon-authenticationproviders-api
- collection_type: open
  name: Configuration alertRules billingEntities API
  slug: open-solvimon-billingentities-api
- collection_type: open
  name: Configuration alertRules bulkActions API
  slug: open-solvimon-bulkactions-api
- collection_type: open
  name: Configuration alertRules contacts API
  slug: open-solvimon-contacts-api
- collection_type: open
  name: Configuration alertRules coupons API
  slug: open-solvimon-coupons-api
- collection_type: open
  name: Configuration alertRules creditTypes API
  slug: open-solvimon-credittypes-api
- collection_type: open
  name: Configuration alertRules customers API
  slug: open-solvimon-customers-api
- collection_type: open
  name: Configuration alertRules customFields API
  slug: open-solvimon-customfields-api
- collection_type: open
  name: Configuration alertRules documents API
  slug: open-solvimon-documents-api
- collection_type: open
  name: Configuration alertRules features API
  slug: open-solvimon-features-api
- collection_type: open
  name: Configuration alertRules fileProcessingSettings API
  slug: open-solvimon-fileprocessingsettings-api
- collection_type: open
  name: Configuration alertRules files API
  slug: open-solvimon-files-api
- collection_type: open
  name: Configuration alertRules ingest API
  slug: open-solvimon-ingest-api
- collection_type: open
  name: Configuration alertRules integrations API
  slug: open-solvimon-integrations-api
- collection_type: open
  name: Configuration alertRules invoices API
  slug: open-solvimon-invoices-api
- collection_type: open
  name: Configuration alertRules meterProperties API
  slug: open-solvimon-meterproperties-api
- collection_type: open
  name: Configuration alertRules meters API
  slug: open-solvimon-meters-api
- collection_type: open
  name: Configuration alertRules meterValueCalculations API
  slug: open-solvimon-metervaluecalculations-api
- collection_type: open
  name: Configuration alertRules meterValues API
  slug: open-solvimon-metervalues-api
- collection_type: open
  name: Configuration alertRules paymentAcceptors API
  slug: open-solvimon-paymentacceptors-api
- collection_type: open
  name: Configuration alertRules paymentMethods API
  slug: open-solvimon-paymentmethods-api
- collection_type: open
  name: Configuration alertRules payments API
  slug: open-solvimon-payments-api
- collection_type: open
  name: Configuration alertRules paymentSchedules API
  slug: open-solvimon-paymentschedules-api
- collection_type: open
  name: Configuration alertRules platforms API
  slug: open-solvimon-platforms-api
- collection_type: open
  name: Configuration alertRules portalUrls API
  slug: open-solvimon-portalurls-api
- collection_type: open
  name: Configuration alertRules pricingGroups API
  slug: open-solvimon-pricinggroups-api
- collection_type: open
  name: Configuration alertRules pricingPlans API
  slug: open-solvimon-pricingplans-api
- collection_type: open
  name: Configuration alertRules pricingPlanSchedules API
  slug: open-solvimon-pricingplanschedules-api
- collection_type: open
  name: Configuration alertRules pricingPlanSubscriptionGroups API
  slug: open-solvimon-pricingplansubscriptiongroups-api
- collection_type: open
  name: Configuration alertRules pricingPlanSubscriptions API
  slug: open-solvimon-pricingplansubscriptions-api
- collection_type: open
  name: Configuration alertRules pricingPlanVersions API
  slug: open-solvimon-pricingplanversions-api
- collection_type: open
  name: Configuration alertRules pricings API
  slug: open-solvimon-pricings-api
- collection_type: open
  name: Configuration alertRules productCategories API
  slug: open-solvimon-productcategories-api
- collection_type: open
  name: Configuration alertRules productItems API
  slug: open-solvimon-productitems-api
- collection_type: open
  name: Configuration alertRules products API
  slug: open-solvimon-products-api
- collection_type: open
  name: Configuration alertRules promotionCodes API
  slug: open-solvimon-promotioncodes-api
- collection_type: open
  name: Configuration alertRules quotes API
  slug: open-solvimon-quotes-api
- collection_type: open
  name: Configuration alertRules quoteTemplates API
  slug: open-solvimon-quotetemplates-api
- collection_type: open
  name: Configuration alertRules quoteVersions API
  slug: open-solvimon-quoteversions-api
- collection_type: open
  name: Configuration alertRules reportConfigurations API
  slug: open-solvimon-reportconfigurations-api
- collection_type: open
  name: Configuration alertRules reportDefinitions API
  slug: open-solvimon-reportdefinitions-api
- collection_type: open
  name: Configuration alertRules reports API
  slug: open-solvimon-reports-api
- collection_type: open
  name: Configuration alertRules reportSubscriptions API
  slug: open-solvimon-reportsubscriptions-api
- collection_type: open
  name: Configuration alertRules reprocess API
  slug: open-solvimon-reprocess-api
- collection_type: open
  name: Configuration alertRules roles API
  slug: open-solvimon-roles-api
- collection_type: open
  name: Configuration alertRules signatureRequests API
  slug: open-solvimon-signaturerequests-api
- collection_type: open
  name: Configuration alertRules taxIdTypes API
  slug: open-solvimon-taxidtypes-api
- collection_type: open
  name: Configuration alertRules teams API
  slug: open-solvimon-teams-api
- collection_type: open
  name: Configuration alertRules users API
  slug: open-solvimon-users-api
- collection_type: open
  name: Configuration alertRules walletGrants API
  slug: open-solvimon-walletgrants-api
- collection_type: open
  name: Configuration alertRules wallets API
  slug: open-solvimon-wallets-api
- collection_type: open
  name: Configuration alertRules walletTypes API
  slug: open-solvimon-wallettypes-api
- collection_type: open
  name: Configuration alertRules webhooks API
  slug: open-solvimon-webhooks-api
- collection_type: open
  name: Configuration alertRules workflowActions API
  slug: open-solvimon-workflowactions-api
- collection_type: open
  name: Configuration alertRules workflows API
  slug: open-solvimon-workflows-api
- collection_type: open
  name: Configuration alertRules workflowTriggers API
  slug: open-solvimon-workflowtriggers-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.solvimon.com/blog/feed.xml
- group: operate
  href: https://artifacts.apis.io/solvimon/rate-limits/solvimon-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/solvimon-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/solvimon/plans/solvimon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/solvimon-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/solvimon/capabilities/solvimon-capability-edges.yml
  title: Solvimon Business Capability Map
  type: CapabilityMap
  url: capabilities/solvimon-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/solvimon/overlays/solvimon-configuration-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/solvimon-configuration-api-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.solvimon.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.solvimon.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.solvimon.com/platform-guides/getting-started
- group: docs
  title: ''
  type: APIReference
  url: https://docs.solvimon.com/api-docs/solvimon-api/base-url
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.solvimon.com/platform-guides/getting-started/onboarding-and-tutorials/api-quickstart
- group: company
  title: ''
  type: Blog
  url: https://www.solvimon.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.solvimon.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.solvimon.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.solvimon.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.solvimon.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/solvimon
- group: auth
  href: https://artifacts.apis.io/solvimon/authentication/solvimon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/solvimon-authentication.yml
- group: agent
  href: https://artifacts.apis.io/solvimon/agentic-access/solvimon-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/solvimon-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/solvimon/security/solvimon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solvimon-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/solvimon/security/solvimon-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/solvimon-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.solvimon.com/
- group: design
  href: https://artifacts.apis.io/solvimon/conformance/solvimon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/solvimon-conformance.yml
- group: design
  href: https://artifacts.apis.io/solvimon/conventions/solvimon-conventions.yml
  title: ''
  type: Conventions
  url: conventions/solvimon-conventions.yml
- group: design
  href: https://artifacts.apis.io/solvimon/conventions/solvimon-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/solvimon-conventions.yml
- group: design
  href: https://artifacts.apis.io/solvimon/errors/solvimon-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/solvimon-error-codes.yml
- group: design
  href: https://artifacts.apis.io/solvimon/webhooks/solvimon-webhooks.yml
  title: ''
  type: Webhooks
  url: webhooks/solvimon-webhooks.yml
- group: design
  href: https://artifacts.apis.io/solvimon/lifecycle/solvimon-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/solvimon-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/solvimon/changelog/solvimon-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/solvimon-changelog.yml
- group: build
  href: https://artifacts.apis.io/solvimon/packages/solvimon-packages.yml
  title: ''
  type: Packages
  url: packages/solvimon-packages.yml
- group: build
  href: https://artifacts.apis.io/solvimon/packages/solvimon-packages.yml
  title: ''
  type: SDKs
  url: packages/solvimon-packages.yml
- group: design
  href: https://artifacts.apis.io/solvimon/components/solvimon-components.yml
  title: ''
  type: Components
  url: components/solvimon-components.yml
- group: agent
  href: https://artifacts.apis.io/solvimon/mcp/solvimon-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/solvimon-mcp.yml
- group: agent
  href: https://artifacts.apis.io/solvimon/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/solvimon/llms/solvimon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/solvimon-llms.txt
- group: agent
  href: https://artifacts.apis.io/solvimon/well-known/solvimon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/solvimon-well-known.yml
- group: other
  href: https://artifacts.apis.io/solvimon/well-known/solvimon-well-known.yml
  title: ''
  type: APICatalog
  url: well-known/solvimon-well-known.yml
- group: start
  href: https://artifacts.apis.io/solvimon/sandbox/solvimon-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/solvimon-sandbox.yml
- group: design
  href: https://artifacts.apis.io/solvimon/data-model/solvimon-data-model.yml
  title: ''
  type: DataModel
  url: data-model/solvimon-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/solvimon/terms/solvimon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/solvimon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/solvimon/privacy/solvimon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/solvimon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/solvimon/compliance/solvimon-compliance.yml
  title: ''
  type: Attestations
  url: compliance/solvimon-compliance.yml
- group: other
  href: https://artifacts.apis.io/solvimon/eligibility/solvimon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/solvimon-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/solvimon/solvimon-claude-plugin
created: '2026-07-17'
description: Solvimon is an IPO-ready billing and monetization platform for usage-based and hybrid pricing that unifies metering, CPQ (quote-to-cash), subscriptions, invoicing, payments and revenue recognition in a single system. It is PSP-agnostic (Stripe, Adyen, Checkout.com) with multi-currency support, and exposes four REST APIs - Configuration, Transaction, Identity and Event - secured with an X-API-KEY header, plus header-based idempotency, HMAC-signed webhooks, an official hosted MCP server, an embeddable Frontend SDK and two TypeScript client libraries. It targets AI-native usage-based startups through IPO-ready enterprises.
finops:
- has_sources: true
  method: derived
  name: Solvimon Finops
  primary_unit: transaction
  service_category: ''
  slug: solvimon-finops
  template: false
image: https://framerusercontent.com/images/7tUuus9NQ4rez9L2CYG3YjWDk.png
layout: provider
mcp_servers:
- description: Solvimon publishes an official hosted MCP server that exposes its billing API as 13 tools, letting an AI agent build pricing plans, meters, customers, subscriptions and hosted checkout links and query
  name: Solvimon MCP Server
  slug: solvimon
modified: '2026-10-06'
name: Solvimon
nav: Providers
network: true
overview: 'Solvimon publishes 4 API contracts, indexed on the [APIs.io](https://apis.io/) network as 64 APIs, including Alerts API, Approval Policy API, Attachments API, and 61 more. Tagged areas include Company, Fintech, Billing, Payments, and Monetization.


  The Solvimon catalog on APIs.io includes 1 Spectral governance ruleset.


  Solvimon''s developer surface includes documentation, API reference, getting-started guide, engineering blog, pricing, support, authentication, and 36 more developer resources.'
plans:
- name: Solvimon Plans Pricing
  plan_count: 9
  slug: solvimon-plans-pricing
- name: Solvimon Price Estimates
  plan_count: 0
  slug: solvimon-price-estimates
random_paper: 7
rate_limits:
- limit_count: 0
  name: Solvimon Rate Limits
  slug: solvimon-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Solvimon API Rules
  rule_count: 51
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 9
  slug: solvimon-rules
score:
  band: strong
  composite: 60.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.43
      facet: regulatory
      mean: 19.5
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 57.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.57
  coverage:
    artifact_dirs: 40
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 85.1
    contract_governance: 18.2
    contract_quality: 50.4
    developer_ergonomics: 71.5
    discoverability: 80.0
    operational_transparency: 26.2
  previous_composite: 60.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 23.4
      total: 64
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/solvimon/solvimon-2026-08-17T082000.png
security:
- kind: authentication
  name: Solvimon Authentication
  slug: solvimon-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Solvimon Domain Security
  slug: solvimon-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Solvimon Trust Center
  slug: solvimon-trust-center
  summary_line: SOC 2, GDPR
skill_count: 5
skills:
- name: Configure and secure a webhook
  slug: solvimon-configure-webhooks
  url: https://artifacts.apis.io/solvimon/skills/solvimon-configure-webhooks.md
- name: Create a customer and issue an invoice
  slug: solvimon-create-customer-and-invoice
  url: https://artifacts.apis.io/solvimon/skills/solvimon-create-customer-and-invoice.md
- name: Mint a hosted checkout / portal session
  slug: solvimon-hosted-checkout
  url: https://artifacts.apis.io/solvimon/skills/solvimon-hosted-checkout.md
- name: Ingest usage events against a meter
  slug: solvimon-ingest-usage-events
  url: https://artifacts.apis.io/solvimon/skills/solvimon-ingest-usage-events.md
- name: Create a pricing plan and subscribe a customer
  slug: solvimon-price-and-subscribe
  url: https://artifacts.apis.io/solvimon/skills/solvimon-price-and-subscribe.md
slug: solvimon
tags:
- Company
- Fintech
- Billing
- Payments
- Monetization
- Usage-Based Pricing
- Subscription
- Invoicing
- Metering
- Revenue Recognition
website: https://www.solvimon.com
---
