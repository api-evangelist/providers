---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 112
  human_in_the_loop: 0
  name: CyberSource Agentic Access
  operation_count: 183
  slug: cybersource-agentic-access
  summary_line: 183 operations · 112 acting
api_count: 1
apis:
- description: Securely tokenizes, stores, and manages customer payment credentials and card data. Supports instrument identifiers, payment instruments, customer profiles, network tokens, and cryptograms. Reduces PC
  name: CyberSource Token Management Service (TMS) API
  slug: cybersource-token-management-service-tms-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: Provides AI-powered fraud detection and risk management using machine learning models trained on Visa and CyberSource transaction data. Offers real-time fraud scoring, custom rules, device fingerprint
  name: CyberSource Decision Manager API
  phrasing_intents:
  - id: createBundledDecisionManagerCase
    intent: Get a fraud decision on a transaction
    question: Can Decision Manager decide whether a transaction is fraudulent?
  - id: addNegative
    intent: Add a transaction to the negative list
    question: How do I add a transaction to the negative list?
  - id: actionDecisionManagerCase
    intent: Take an action on a post-transactional case
    question: How do I mark a post-transactional case as a chargeback?
  - id: commentDecisionManagerCase
    intent: Comment on a post-transactional case
    question: Can I add a note to a Decision Manager case?
  - id: fraudUpdate
    intent: Mark a transaction as fraudulent
    question: How do I mark a transaction as known fraudulent?
  phrasing_ops: 5
  slug: cybersource-decision-manager-api
- description: Enables subscription management and automated recurring payments without storing sensitive card data. Create and manage subscription plans, customer billing agreements, and on-demand charges. Supports
  name: CyberSource Recurring Billing API
  slug: cybersource-recurring-billing-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: 'Delivers funds directly to recipients via eligible Visa and Mastercard debit accounts using Account Funding Transactions (AFT) and Original Credit Transactions (OCT). Supports use cases including gig '
  name: CyberSource Payouts API
  phrasing_intents:
  - id: octCreatePayment
    intent: Send a payout to a card
    question: How do I send a cardholder a payout?
  phrasing_ops: 1
  slug: cybersource-payouts-api
- description: PCI DSS-compliant hosted payment field solution that replaces sensitive card input fields with secure CyberSource-hosted iFrame components. Encrypts card data on the customer's device before transmiss
  name: CyberSource Flex Microform API
  slug: cybersource-flex-microform-api
- description: Pre-built, customizable payment acceptance widget supporting multiple payment methods from a single integration. Supports credit/debit cards, digital wallets (Apple Pay, Google Pay, Click to Pay), buy
  name: CyberSource Unified Checkout API
  slug: cybersource-unified-checkout-api
- description: Implements 3D Secure 2.x authentication to reduce fraud liability and enable frictionless payment experiences. Checks enrollment, validates payer authentication responses, and integrates with issuer b
  name: CyberSource Payer Authentication (3D Secure) API
  slug: cybersource-payer-authentication-3d-secure-api
- description: Generates financial, reconciliation, and operational reports covering transaction history, settlement data, chargebacks, and OCT activity. Supports on-demand report generation, scheduled report subscr
  name: CyberSource Reporting API
  slug: cybersource-reporting-api
- description: Enables merchants to query, filter, and retrieve transaction records by various criteria including date range, amount, card type, merchant reference number, and transaction status. Supports both indiv
  name: CyberSource Transaction Search API
  slug: cybersource-transaction-search-api
- description: 'Event-driven notification system that delivers real-time alerts for payment events, fraud decisions, and system state changes to merchant-configured endpoints. Supports digital signatures for payload '
  name: CyberSource Webhooks API
  slug: cybersource-webhooks-api
- description: 'Programmatically creates and manages hierarchical merchant account structures representing business units, divisions, and sub-merchants. Enables ISOs, payment facilitators, and technology partners to '
  name: CyberSource Boarding API
  slug: cybersource-boarding-api
- description: 'Creates and manages payment invoices with customizable fields, due dates, and customer information. Generates shareable payment links, tracks invoice status, and enables merchants to collect payments '
  name: CyberSource Invoicing API
  slug: cybersource-invoicing-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: Identifies card type, issuing bank, country of origin, and fast funds eligibility based on the Bank Identification Number (BIN) extracted from payment card numbers. Helps merchants optimize checkout r
  name: CyberSource BIN Lookup API
  phrasing_intents:
  - id: getAccountInfo
    intent: Look up card BIN details
    question: What card network and issuer details can I get for a card's BIN?
  phrasing_ops: 1
  slug: cybersource-bin-lookup-api
- description: Unified API suite for secure, cross-network agent-initiated payments enabling seamless merchant onboarding, card enrollment, and transaction management. Designed to support AI agent workflows, automat
  name: CyberSource Intelligent Commerce API
  slug: cybersource-intelligent-commerce-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: The Visa Bank Account Validation Service is a new standalone product designed to validate customer's routing and bank account number combination for ACH transactions. Merchant's can use this standalon
  name: CyberSource Bank Account Validation API
  phrasing_intents:
  - id: bankAccountValidationRequest
    intent: Validate a customer's bank account for ACH
    question: How do I check a customer's bank account details before sending an ACH debit?
  phrasing_ops: 1
  slug: cybersource-bankaccountvalidation-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: Once a batch is created its status can be checked using the status resource. When the batch status is COMPLETED its report can then be retrieved.
  name: CyberSource Batches API
  phrasing_intents:
  - id: postBatch
    intent: Submit a batch of tokens for card number updates
    question: How do I check a batch of card numbers for new account numbers or expiry dates?
  - id: getBatchesList
    intent: List Account Updater batches
    question: Which Account Updater batches have been processed for a date range?
  - id: getBatchStatus
    intent: Get an Account Updater batch status
    question: Has my Account Updater batch finished processing?
  - id: getBatchReport
    intent: Download an Account Updater batch report
    question: Where do I get the full report of an Account Updater batch?
  phrasing_ops: 4
  slug: cybersource-batches-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: The Bin Lookup API from CyberSource — 1 operation(s) for bin lookup.
  name: CyberSource Bin Lookup API
  phrasing_intents:
  - id: getAccountInfo
    intent: Look up card BIN details
    question: What card network and issuer details can I get for a card's BIN?
  phrasing_ops: 1
  slug: cybersource-bin-lookup-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: When you are ready to fulfill a customer's order and transfer funds from the customer's bank to your bank, capture the payment for that order.
  name: CyberSource Capture API
  phrasing_intents:
  - id: capturePayment
    intent: Capture a captured payment
    question: How do I capture a payment that has been authorized but not yet captured?
  phrasing_ops: 1
  slug: cybersource-capture-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: API for requesting Chargeback Details.
  name: CyberSource Chargeback Details API
  phrasing_intents:
  - id: getChargebackDetails
    intent: Get chargeback details for a period
    question: What chargebacks were filed against my cards last month?
  phrasing_ops: 1
  slug: cybersource-chargeback-details-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: API for requesting Chargeback Summaries.
  name: CyberSource Chargeback Summaries API
  phrasing_intents:
  - id: getChargebackSummaries
    intent: Get chargeback summaries
    question: What chargebacks were filed against my card payments last month?
  phrasing_ops: 1
  slug: cybersource-chargeback-summaries-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: API for retrieving conversion data for merchant
  name: CyberSource Conversion Details API
  phrasing_intents:
  - id: getConversionDetail
    intent: Get conversion details for transactions
    question: What was my conversion rate for transactions last month?
  phrasing_ops: 1
  slug: cybersource-conversion-details-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: Create a new webhook connection
  name: CyberSource Create New Webhooks API
  phrasing_intents:
  - id: saveSymEgressKey
    intent: Create a webhook signature key
    question: How do I generate a key CyberSource can use to sign webhook messages?
  - id: findProductsToSubscribe
    intent: List webhook products and events I can subscribe to
    question: Which products and event types can my account subscribe to for webhooks?
  - id: postNotificationSubscriptionsV2Webhooks
    intent: Create a webhook subscription
    question: How do I subscribe to webhook events for my payment events?
  phrasing_ops: 3
  slug: cybersource-create-new-webhooks-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: MPP (Machine Payment Protocol) token provisioning and encrypted credential generation. Use these APIs to provision encrypted payment credentials for use in MPP Authorization Payment headers. Accepts a
  name: CyberSource Credentials API
  phrasing_intents:
  - id: provisionMppCredentials
    intent: Provision encrypted MPP credentials
    question: How do I get an encrypted MPP credential for a stored card?
  phrasing_ops: 1
  slug: cybersource-credentials-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: A credit is a stand-alone transaction that is not linked to any previous transactions. It takes money from your merchant bank account and returns it to the customer.
  name: CyberSource Credit API
  phrasing_intents:
  - id: createCredit
    intent: Issue a credit to a card
    question: How do I credit money back to a card?
  phrasing_ops: 1
  slug: cybersource-credit-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: A Customer can be linked to multiple Payment Instruments and Shipping Addresses. With one Payment Instrument and Shipping Address designated as the default. It stores merchant reference information fo
  name: CyberSource Customer API
  phrasing_intents:
  - id: postCustomer
    intent: Create a customer record
    question: How do I create a customer record with a payment instrument?
  - id: getCustomer
    intent: Retrieve a customer record
    question: What payment instrument and shipping address does a customer have?
  - id: patchCustomer
    intent: Update a customer record
    question: How do I change a customer's default payment instrument?
  - id: deleteCustomer
    intent: Delete a customer record
    question: How do I delete a customer and all their payment instruments?
  phrasing_ops: 4
  slug: cybersource-customer-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: A Customer Payment Instrument is linked to a Customer and an Instrument Identifier. It stores additional information in relation to a card number(PAN) or bank account (echeck).
  name: CyberSource Customer Payment Instrument API
  phrasing_intents:
  - id: postCustomerPaymentInstrument
    intent: Save a new payment instrument for a customer
    question: How do I add a card or bank account to a customer's saved payment instruments?
  - id: getCustomerPaymentInstrumentsList
    intent: List a customer's payment instruments
    question: What payment methods has a customer saved?
  - id: getCustomerPaymentInstrument
    intent: Retrieve one customer payment instrument
    question: What card type and expiration date are on a specific saved payment instrument?
  - id: patchCustomersPaymentInstrument
    intent: Update a customer payment instrument
    question: Can I change the default payment instrument for a customer?
  - id: deleteCustomerPaymentInstrument
    intent: Remove a customer payment instrument
    question: How do I remove a card or bank account from a customer's saved instruments?
  phrasing_ops: 5
  slug: cybersource-customer-payment-instrument-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: A Customer Shipping Address is linked to a Customer. It stores shipping information in relation to the Customer.
  name: CyberSource Customer Shipping Address API
  phrasing_intents:
  - id: postCustomerShippingAddress
    intent: Add a shipping address to a customer
    question: How do I save a new shipping address for a customer?
  - id: getCustomerShippingAddressesList
    intent: List a customer's shipping addresses
    question: Which shipping addresses are saved for a customer?
  - id: getCustomerShippingAddress
    intent: Retrieve one customer shipping address
    question: What does a specific saved shipping address contain?
  - id: patchCustomersShippingAddress
    intent: Update a customer shipping address
    question: Can I change the default shipping address for a customer?
  - id: deleteCustomerShippingAddress
    intent: Delete a customer shipping address
    question: How do I remove a saved shipping address?
  phrasing_ops: 5
  slug: cybersource-customer-shipping-address-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: REST API for the Decision Manager Service
  name: CyberSource Decision Manager API
  phrasing_intents:
  - id: createBundledDecisionManagerCase
    intent: Get a fraud decision on a transaction
    question: Can Decision Manager decide whether a transaction is fraudulent?
  - id: addNegative
    intent: Add a transaction to the negative list
    question: How do I add a transaction to the negative list?
  - id: actionDecisionManagerCase
    intent: Take an action on a post-transactional case
    question: How do I mark a post-transactional case as a chargeback?
  - id: commentDecisionManagerCase
    intent: Comment on a post-transactional case
    question: Can I add a note to a Decision Manager case?
  - id: fraudUpdate
    intent: Mark a transaction as fraudulent
    question: How do I mark a transaction as known fraudulent?
  phrasing_ops: 5
  slug: cybersource-decision-manager-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: Remove Association of a Device.
  name: CyberSource Device De-Association API
  phrasing_intents:
  - id: deleteTerminalAssociation
    intent: De-associate a device from its merchant or account
    question: How do I remove a terminal from its current merchant or account?
  - id: postDeAssociateV3Terminal
    intent: De-associate a device and move it up the hierarchy
    question: Can I move a terminal up the organization hierarchy by de-associating it?
  phrasing_ops: 2
  slug: cybersource-device-de-association-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: Search and Retrieve Devices.
  name: CyberSource Device Search API
  phrasing_intents:
  - id: postSearchQuery
    intent: Search devices with the v2 endpoint
    question: How do I find terminals by serial number with the v2 device search?
  - id: postSearchQueryV3
    intent: Search devices with the v3 endpoint
    question: Can I search terminals by status or status change reason with the v3 device search?
  phrasing_ops: 2
  slug: cybersource-device-search-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: API to download report DTDs
  name: CyberSource Download DTD API
  phrasing_intents:
  - id: getDTDV2
    intent: Download a report definition's DTD
    question: Where do I get the DTD for a report definition?
  phrasing_ops: 1
  slug: cybersource-download-dtd-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: API to download report XSDs
  name: CyberSource Download XSD API
  phrasing_intents:
  - id: getXSDV2
    intent: Download an XSD for a report
    question: How do I download the XSD for a report definition?
  phrasing_ops: 1
  slug: cybersource-download-xsd-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: The EMVTagDetails API from CyberSource — 1 operation(s) for emvtagdetails.
  name: CyberSource EMVTagDetails API
  phrasing_intents:
  - id: getEmvTags
    intent: Get the EMV tag dictionary
    question: What does the EMV tag dictionary contain?
  - id: parseEmvTags
    intent: Parse an EMV TLV string
    question: How do I decode an EMV tag-length-value string?
  phrasing_ops: 2
  slug: cybersource-emvtagdetails-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: Card enrollment and tokenization for agentic payments. Use these APIs to register a consumer's payment card, creating a tokenized reference that can be used in subsequent purchase instructions and pay
  name: CyberSource Enrollment API
  phrasing_intents:
  - id: enrollCard
    intent: Enroll a card for tokenized payments
    question: How do I tokenize a card so it can be used in agentic or e-commerce payments?
  phrasing_ops: 1
  slug: cybersource-enrollment-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: 'The Flex API enables merchants to securely accept customer payment information captured within a server-side application using a set of APIs. These APIs protect your customer''s primary account number '
  name: CyberSource Flex API
  phrasing_intents:
  - id: generateFlexAPICaptureContext
    intent: Get a JWT for a payment session with capture context
    question: How do I get a capture context for a payment session?
  phrasing_ops: 1
  slug: cybersource-flex-api-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: Purchase intent lifecycle management for agentic payments. Use these APIs to create, update, and cancel purchase intents (instructions) that define what a consumer wants to buy, including mandates, or
  name: CyberSource Instructions API
  phrasing_intents:
  - id: initiatePurchaseIntent
    intent: Create a purchase intent for an agentic transaction
    question: How do I start an agentic payment when the card is already enrolled?
  - id: updatePurchaseIntent
    intent: Update a purchase intent
    question: Can I change the quantity or payment instrument on a purchase intent?
  - id: cancelPurchaseIntent
    intent: Cancel a purchase intent
    question: How do I cancel a purchase intent before payment credentials are used?
  - id: retrievePaymentCredentials
    intent: Retrieve payment credentials for a purchase intent
    question: How does the merchant get the encrypted payment credentials after a purchase intent is approved?
  - id: confirmTransactionEvents
    intent: Confirm a completed purchase transaction
    question: How do I tell Intelligent Commerce Connect the transaction went through?
  phrasing_ops: 5
  slug: cybersource-instructions-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: An Instrument Identifier represents a unique card number(PAN) or bank account (echeck). It can also be associated with a Network Token that can be used for payment transactions.
  name: CyberSource Instrument Identifier API
  phrasing_intents:
  - id: postInstrumentIdentifier
    intent: Create an instrument identifier
    question: How do I create a token for a card number or bank account?
  - id: getInstrumentIdentifier
    intent: Retrieve an instrument identifier
    question: What state is a stored card in?
  - id: patchInstrumentIdentifier
    intent: Update an instrument identifier
    question: How do I close a card's instrument identifier?
  - id: deleteInstrumentIdentifier
    intent: Delete an instrument identifier
    question: How do I remove a stored card token?
  - id: getInstrumentIdentifierPaymentInstrumentsList
    intent: List payment instruments using an identifier
    question: Which payment instruments use a given instrument identifier?
  - id: postInstrumentIdentifierEnrollment
    intent: Enroll an instrument identifier for a network token
    question: How do I enroll a card for a network token?
  phrasing_ops: 6
  slug: cybersource-instrument-identifier-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: API for requesting Interchange Clearing Level data for an account or a merchant.
  name: CyberSource Interchange Clearing Level Details API
  phrasing_intents:
  - id: getInterchangeClearingLevelDetails
    intent: Get interchange clearing level details
    question: What interchange clearing level data was reported for my account last month?
  phrasing_ops: 1
  slug: cybersource-interchange-clearing-level-details-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: Update the settings for the invoice payment page.
  name: CyberSource Invoice Settings API
  phrasing_intents:
  - id: updateInvoiceSettings
    intent: Update the invoice settings
    question: How do I change the invoice settings for my payment page?
  - id: getInvoiceSettings
    intent: Get the invoice settings
    question: What invoice settings are configured for my payment page?
  phrasing_ops: 2
  slug: cybersource-invoice-settings-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: Offer your customers a simple, convenient, and fast way to pay with the new online invoicing tool.
  name: CyberSource Invoices API
  phrasing_intents:
  - id: createInvoice
    intent: Create an invoice
    question: How do I bill a customer with an invoice and accept digital payments?
  - id: getAllInvoices
    intent: List invoices
    question: Which invoices have been created in my account?
  - id: getInvoice
    intent: Get an invoice's details
    question: What is the status of a specific invoice?
  - id: updateInvoice
    intent: Update an invoice
    question: Can I change an invoice's details after a payment has been received?
  - id: performSendAction
    intent: Send an invoice
    question: How do I send a draft invoice to a customer?
  - id: performCancelAction
    intent: Cancel an invoice
    question: Can I cancel an invoice that has already been paid?
  - id: performPublishAction
    intent: Publish a draft invoice
    question: How do I change a draft invoice to created status?
  phrasing_ops: 7
  slug: cybersource-invoices-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: '- Manage your webhooks. This will allow for you to update existing webhooks, test webhooks, or delete them.'
  name: CyberSource Manage Webhooks API
  phrasing_intents:
  - id: getWebhookSubscriptionsByOrg
    intent: List webhooks for an organization
    question: Which webhooks have I created for my organization?
  - id: getWebhookSubscriptionById
    intent: Get a webhook's details
    question: What URL and events does a specific webhook deliver?
  - id: patchNotificationSubscriptionsV2WebhooksByWebhookId
    intent: Update a webhook's URL or scope
    question: Can I change the URL a webhook posts to?
  - id: deleteWebhookSubscription
    intent: Delete a webhook
    question: How do I stop a webhook from sending notifications?
  - id: postNotificationSubscriptionsV1WebhooksByWebhookId
    intent: Test a webhook's configuration
    question: Can I send a sample webhook to test my endpoint?
  - id: putNotificationSubscriptionsV2WebhooksByWebhookIdStatus
    intent: Activate or deactivate a webhook
    question: How do I temporarily stop a webhook from delivering notifications?
  - id: saveAsymEgressKey
    intent: Store an asymmetric certificate for MLE
    question: How do I store a certificate for message-level encryption?
  phrasing_ops: 7
  slug: cybersource-manage-webhooks-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: Manage Boarding Registrations
  name: CyberSource Merchant Boarding API
  phrasing_intents:
  - id: postRegistration
    intent: Start a merchant boarding registration
    question: How do I onboard a new merchant to resell my services?
  - id: getRegistration
    intent: Get a merchant boarding registration
    question: What information is on file for a merchant boarding registration?
  phrasing_ops: 2
  slug: cybersource-merchant-boarding-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: The Merchant Defined Fields API from CyberSource — 2 operation(s) for merchant defined fields.
  name: CyberSource Merchant Defined Fields API
  phrasing_intents:
  - id: getMerchantDefinedFieldsDefinitions
    intent: List merchant defined fields for a reference type
    question: Which merchant defined fields are set up for invoices?
  - id: createMerchantDefinedFieldDefinition
    intent: Create a merchant defined field
    question: How do I add a custom field to invoices?
  - id: putMerchantDefinedFieldsDefinitions
    intent: Update a merchant defined field
    question: Can I rename an existing merchant defined field?
  - id: deleteMerchantDefinedFieldsDefinitions
    intent: Delete a merchant defined field
    question: How do I remove a custom field from invoices?
  phrasing_ops: 4
  slug: cybersource-merchant-defined-fields-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: The Microform Integration API from CyberSource — 1 operation(s) for microform integration.
  name: CyberSource Microform Integration API
  phrasing_intents:
  - id: generateCaptureContext
    intent: Generate a microform capture context
    question: How do I get the capture context needed to launch Flex Microform on my checkout page?
  phrasing_ops: 1
  slug: cybersource-microform-integration-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: API for retrieving the netfunding data for an account or a merchant
  name: CyberSource Net Fundings API
  phrasing_intents:
  - id: getNetFundingDetails
    intent: Get net funding totals for a period
    question: How much has my account net funded over a date range?
  phrasing_ops: 1
  slug: cybersource-net-fundings-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: A Network Token represents a tokenized version of a card number (PAN) that can be used for payment transactions and, it's represented by a Tokenized Card in TMS.
  name: CyberSource Network Tokens API
  phrasing_intents:
  - id: postTokenizedCard
    intent: Create a network token from a card
    question: How do I turn a card number into a network token?
  - id: getTokenizedCard
    intent: Get a tokenized card's details
    question: What is the status of a tokenized card?
  - id: postTokenizedCardDelete
    intent: Delete a tokenized card
    question: How do I delete a network token from the card association?
  - id: postTokenPaymentCredentialsV3
    intent: Get payment credentials for a token (v3)
    question: How do I get the network token and cryptogram for a tokenized card?
  - id: postTokenPaymentCredentials
    intent: Get payment credentials for a token (v2)
    question: Can I still use the older v2 payment credentials endpoint?
  - id: getCardArtAsset
    intent: Get a tokenized card's card art
    question: Can I get the visual card art for a tokenized card?
  - id: postIssuerLifeCycleSimulation
    intent: Simulate issuer life cycle events on a token
    question: Can I simulate an issuer suspending or deleting a token?
  phrasing_ops: 7
  slug: cybersource-network-tokens-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: API for Notification Of Change
  name: CyberSource Notification Of Changes API
  phrasing_intents:
  - id: getNotificationOfChangeReport
    intent: Download the eCheck settlement change report
    question: Which eCheck fields changed after a settlement response?
  phrasing_ops: 1
  slug: cybersource-notification-of-changes-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: Operations related to creating, retrieving, and updating offers.
  name: CyberSource Offers API
  phrasing_intents:
  - id: createOffer
    intent: Create a currency conversion offer
    question: How do I let a shopper pay in their home currency at checkout?
  - id: getOffer
    intent: Retrieve a currency conversion offer
    question: What exchange rate and status does a currency conversion offer have?
  phrasing_ops: 2
  slug: cybersource-offers-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: An order is a service that is used for initiating a transaction with itemized details, shipping, billing and buyer information.
  name: CyberSource Orders API
  phrasing_intents:
  - id: createOrder
    intent: Create an order intent
    question: How do I start a new order with itemized details?
  - id: updateOrder
    intent: Update or save an order
    question: Can I change an order after creating it?
  phrasing_ops: 2
  slug: cybersource-orders-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: The Payer Authentication API from CyberSource — 3 operation(s) for payer authentication.
  name: CyberSource Payer Authentication API
  phrasing_intents:
  - id: payerAuthSetup
    intent: Set up payer authentication for a card
    question: How do I get a reference ID for a card so digital wallets can use it instead of the BIN?
  - id: checkPayerAuthEnrollment
    intent: Check if a card is enrolled in payer authentication
    question: Is the card enrolled in a card authentication program?
  - id: validateAuthenticationResults
    intent: Validate issuer authentication results
    question: How do I validate the issuer's authentication results before completing a payment?
  phrasing_ops: 3
  slug: cybersource-payer-authentication-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: API for payment batch summary reports
  name: CyberSource Payment Batch Summaries API
  phrasing_intents:
  - id: getPaymentBatchSummary
    intent: Get a payment batch summary
    question: How do I get a summary of payments processed in a date range?
  phrasing_ops: 1
  slug: cybersource-payment-batch-summaries-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: A stand-alone Payment Instrument is linked to an Instrument Identifier. It stores additional information in relation to a card number(PAN) or bank account (echeck).
  name: CyberSource Payment Instrument API
  phrasing_intents:
  - id: postPaymentInstrument
    intent: Create a standalone payment instrument
    question: How do I store a card or bank account token without a customer?
  - id: getPaymentInstrument
    intent: Retrieve a payment instrument
    question: What card details are stored on a payment instrument?
  - id: patchPaymentInstrument
    intent: Update a payment instrument
    question: Can I change the billing address on a stored card?
  - id: deletePaymentInstrument
    intent: Delete a payment instrument
    question: How do I remove a stored card token?
  phrasing_ops: 4
  slug: cybersource-payment-instrument-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: Offer your customers a simple, convenient, and fast way to pay with the new online pay by link tool.
  name: CyberSource Payment Links API
  phrasing_intents:
  - id: createPaymentLink
    intent: Create a payment link
    question: How do I create a payment link for a customer?
  - id: getAllPaymentLinks
    intent: List payment links
    question: Which payment links have I created?
  - id: getPaymentLink
    intent: Get a payment link
    question: What are the details of one payment link?
  - id: updatePaymentLink
    intent: Update a payment link
    question: Can I deactivate a payment link?
  phrasing_ops: 4
  slug: cybersource-payment-links-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: A payment-tokens is a service that is used for retrieving vault details or deleting vault id/payment method.
  name: CyberSource Payment Tokens API
  phrasing_intents:
  - id: retrieveOrDeletePaymentToken
    intent: Retrieve or delete a vaulted card token
    question: Can I look up a vaulted card token by its payment token?
  phrasing_ops: 1
  slug: cybersource-payment-tokens-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: A payment authorizes the amount for the transaction. There are a number of supported payment instruments, such as Credit Card, Debit Card, e-Wallet, and Alternative Payments. A payment response includ
  name: CyberSource Payments API
  phrasing_intents:
  - id: createPayment
    intent: Process a card, echeck or wallet payment
    question: How do I take a card payment and get back an authorization result?
  - id: incrementAuth
    intent: Increment an existing authorization
    question: Can I charge a guest more for incidentals after the initial hotel authorization?
  - id: refreshPaymentStatus
    intent: Check and update a payment's status
    question: Has my payment been authorized yet?
  - id: createOrderRequest
    intent: Request a payment to be captured later
    question: How can I request a future payment without capturing it right away?
  - id: CreateSessionRequest
    intent: Start an alternative payments session
    question: How do I start a session for a digital wallet or alternative payment?
  - id: UpdateSessionReq
    intent: Update an alternative payments session
    question: How do I change the order details on an alternative payments session I already created?
  phrasing_ops: 6
  slug: cybersource-payments-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: A payout enables an originator to send funds on behalf of itself, merchants, or customers to credit card accounts using an Original Credit Transaction (OCT). An originator is a merchant, government en
  name: CyberSource Payouts API
  phrasing_intents:
  - id: octCreatePayment
    intent: Send a payout to a card
    question: How do I send a cardholder a payout?
  phrasing_ops: 1
  slug: cybersource-payouts-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: Create and manage Plans for subscriptions.
  name: CyberSource Plans API
  phrasing_intents:
  - id: createPlan
    intent: Create a billing plan
    question: How do I set up a recurring billing schedule?
  - id: getPlans
    intent: List billing plans
    question: Which billing plans are set up for subscriptions?
  - id: getPlan
    intent: Get a billing plan
    question: What are the details of a billing plan?
  - id: updatePlan
    intent: Update a billing plan
    question: Can I change a plan's billing period or cycles?
  - id: deletePlan
    intent: Delete a billing plan
    question: Can I delete a billing plan?
  - id: activatePlan
    intent: Activate a billing plan
    question: How do I make a billing plan active?
  - id: deactivatePlan
    intent: Deactivate a billing plan
    question: Can I pause a billing plan?
  - id: getPlanCode
    intent: Get a unique plan code
    question: What plan code should I use for a new plan?
  phrasing_ops: 8
  slug: cybersource-plans-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: Cybersource Payouts Funds Transfer REST API for Account Funding Transaction (AFT)
  name: CyberSource Pull Funds API
  phrasing_intents:
  - id: createPullFundsTransfer
    intent: Receive funds with an Account Funding Transaction
    question: How do I pull funds from a sender's account into mine?
  - id: createPullFundsReversal
    intent: Reverse a pull funds transfer
    question: Can I reverse an Account Funding Transaction I already processed?
  - id: createPullFundsRefund
    intent: Refund a pull funds transfer
    question: How do I refund money from an Account Funding Transaction?
  phrasing_ops: 3
  slug: cybersource-pull-funds-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: API for Purchase and Refund Details
  name: CyberSource Purchase And Refund Details API
  phrasing_intents:
  - id: getPurchaseAndRefundDetails
    intent: Download purchase and refund details
    question: How do I get every purchase and refund transaction for a date range?
  phrasing_ops: 1
  slug: cybersource-purchase-and-refund-details-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: A payout enables an originator to send funds on behalf of itself, merchants, or customers to credit card accounts using an Original Credit Transaction (OCT). An originator is a merchant, government en
  name: CyberSource Push Funds API
  phrasing_intents:
  - id: createPushFundsTransfer
    intent: Receive funds with an Original Credit Transaction
    question: How do I receive funds through an Original Credit Transaction?
  phrasing_ops: 1
  slug: cybersource-push-funds-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: A refund is a follow-on transaction that uses the ID returned from either a payment or capture request.
  name: CyberSource Refund API
  phrasing_intents:
  - id: refundPayment
    intent: Refund a payment that was authorized and captured together
    question: How do I refund a payment that was authorized and captured in one step?
  - id: refundCapture
    intent: Refund a capture made separately
    question: How do I refund a capture I took on its own after authorization?
  phrasing_ops: 2
  slug: cybersource-refund-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: Get report definition information
  name: CyberSource Report Definitions API
  phrasing_intents:
  - id: getResourceInfoByReportDefinition
    intent: Get a report definition
    question: What attributes does a specific report type have?
  - id: getResourceV2Info
    intent: List supported report types
    question: Which report types can I subscribe to?
  phrasing_ops: 2
  slug: cybersource-report-definitions-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: API for creation and retrieval of Reports
  name: CyberSource Report Downloads API
  phrasing_intents:
  - id: downloadReport
    intent: Download a report for a date
    question: Can I download a report for a specific date?
  phrasing_ops: 1
  slug: cybersource-report-downloads-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: API for creation and retrieval of Report Subscriptions
  name: CyberSource Report Subscriptions API
  phrasing_intents:
  - id: getAllSubscriptions
    intent: List report subscriptions
    question: Which reports am I subscribed to?
  - id: createSubscription
    intent: Subscribe to a report
    question: How do I get a daily CSV of my reports?
  - id: getSubscription
    intent: Get a report subscription
    question: What frequency and format is a report subscription set to?
  - id: deleteSubscription
    intent: Delete a report subscription
    question: How do I stop a report subscription?
  - id: createStandardOrClassicSubscription
    intent: Subscribe to a standard or classic report
    question: How do I subscribe to a standard report?
  phrasing_ops: 5
  slug: cybersource-report-subscriptions-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: API for creation and retrieval of Reports
  name: CyberSource Reports API
  phrasing_intents:
  - id: searchReports
    intent: List available reports
    question: Which reports have I subscribed to and are ready to download?
  - id: createReport
    intent: Create a one-time ad hoc report
    question: How do I generate a one-time report for a date range?
  - id: getReportByReportId
    intent: Download a report by its report ID
    question: How do I download the file for a report I requested?
  phrasing_ops: 3
  slug: cybersource-reports-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: API for requesting Retrieval Details.
  name: CyberSource Retrieval Details API
  phrasing_intents:
  - id: getRetrievalDetails
    intent: Get retrieval details for chargebacks
    question: What retrieval details were reported for chargebacks in a date range?
  phrasing_ops: 1
  slug: cybersource-retrieval-details-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: API for requesting Retrieval Summaries
  name: CyberSource Retrieval Summaries API
  phrasing_intents:
  - id: getRetrievalSummary
    intent: Get retrieval summaries for a period
    question: How do I get retrieval summaries for a given date range?
  phrasing_ops: 1
  slug: cybersource-retrieval-summaries-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: An authorization reversal releases the hold that the payment placed on the customer's funds.
  name: CyberSource Reversal API
  phrasing_intents:
  - id: authReversal
    intent: Reverse an authorized payment
    question: How do I reverse a payment that was authorized but not settled?
  - id: mitReversal
    intent: Reverse a timed-out payment
    question: How do I reverse a payment when the merchant never got a reply?
  phrasing_ops: 2
  slug: cybersource-reversal-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: The SearchTransactions API from CyberSource — 2 operation(s) for searchtransactions.
  name: CyberSource SearchTransactions API
  phrasing_intents:
  - id: createSearch
    intent: Start a transaction search
    question: How do I search my transaction history for a customer?
  - id: getSearch
    intent: Get the results of a transaction search
    question: How do I get the results of a transaction search I requested?
  phrasing_ops: 2
  slug: cybersource-searchtransactions-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: The SecureFileShare API from CyberSource — 2 operation(s) for securefileshare.
  name: CyberSource SecureFileShare API
  phrasing_intents:
  - id: getFileDetail
    intent: List files in the report directory
    question: Which files are available in my report directory between two dates?
  - id: getFile
    intent: Download a file by identifier
    question: How do I download a file from the report directory by its file ID?
  phrasing_ops: 2
  slug: cybersource-securefileshare-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: Create and manage Recurring Subscriptions. You have option to link subscription to plan or create independent subscriptions.
  name: CyberSource Subscriptions API
  phrasing_intents:
  - id: createSubscription
    intent: Create a recurring billing subscription
    question: How do I set up a subscription that bills a customer automatically?
  - id: getAllSubscriptions
    intent: List recurring billing subscriptions
    question: Which subscriptions are still active for a customer?
  - id: getSubscription
    intent: Get a recurring billing subscription
    question: What plan and status does a subscription have?
  - id: updateSubscription
    intent: Change a recurring billing subscription
    question: Can I change the plan on an existing subscription?
  - id: cancelSubscription
    intent: Cancel a recurring billing subscription
    question: How do I end a subscription before its next billing cycle?
  - id: suspendSubscription
    intent: Suspend a recurring billing subscription
    question: Can I pause a subscription temporarily?
  - id: activateSubscription
    intent: Reactivate a suspended subscription
    question: Can I reactivate a subscription that was suspended?
  - id: getSubscriptionCode
    intent: Get a unique subscription code
    question: What subscription code should I use for a new recurring billing subscription?
  phrasing_ops: 10
  slug: cybersource-subscriptions-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: Create a Follow-On Subscription from an already existing successful Transaction. You have option to link subscription to plan or create independent subscriptions.
  name: CyberSource Subscriptions Follow-Ons API
  phrasing_intents:
  - id: getFollowOnSubscription
    intent: Get a follow-on subscription
    question: What are the details of a follow-on subscription created from a transaction?
  - id: createFollowOnSubscription
    intent: Create a follow-on subscription
    question: How do I create a subscription that follows on from a successful transaction?
  phrasing_ops: 2
  slug: cybersource-subscriptions-follow-ons-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: tax calculation service
  name: CyberSource Taxes API
  phrasing_intents:
  - id: calculateTax
    intent: Calculate sales tax and VAT for an order
    question: How do I calculate the sales tax on an order placed in a country I ship to?
  - id: voidTax
    intent: Void a committed tax calculation
    question: Can I cancel a tax calculation I committed by mistake?
  phrasing_ops: 2
  slug: cybersource-taxes-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: An orchestration resource used to combine multiple API calls into a single request.
  name: CyberSource Tokenize API
  phrasing_intents:
  - id: tokenize
    intent: Create a token for a payment instrument
    question: How do I tokenize a card to create a payment instrument token?
  phrasing_ops: 1
  slug: cybersource-tokenize-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: Get a list of batch files or details of Individual file processed through the Offline Transaction Submission Services.
  name: CyberSource TransactionBatches API
  phrasing_intents:
  - id: getTransactionBatches
    intent: List transaction batches ready for settlement
    question: Which transaction batches are ready to settle?
  - id: getTransactionBatchId
    intent: Get a transaction batch file
    question: What is the status of a particular transaction batch?
  - id: getTransactionBatchDetails
    intent: Get transaction details for a batch
    question: What is the real-time status of each transaction in a batch?
  - id: uploadTransactionBatch
    intent: Upload a batch file of transactions
    question: How do I submit a batch of transactions for processing?
  phrasing_ops: 4
  slug: cybersource-transactionbatches-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: The TransactionDetails API from CyberSource — 1 operation(s) for transactiondetails.
  name: CyberSource TransactionDetails API
  phrasing_intents:
  - id: getTransaction
    intent: Get a transaction's details
    question: How do I look up a transaction by its request ID?
  phrasing_ops: 1
  slug: cybersource-transactiondetails-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: The Transient Token Data v2 API from CyberSource — 3 operation(s) for transient token data v2.
  name: CyberSource Transient Token Data v2 API
  phrasing_intents:
  - id: getTransactionForTransientToken
    intent: Get data behind a transient token
    question: How do I see the details behind a transient token from Unified Checkout?
  - id: getTransactionForTransientTokenJTI
    intent: Get a transient token's transaction details
    question: How do I look up the details a shopper saved with a transient token?
  - id: getPaymentCredentialsForTransientToken
    intent: Get the payment data behind a transient token
    question: How do I retrieve the actual card number captured by Unified Checkout?
  phrasing_ops: 3
  slug: cybersource-transient-token-data-v2-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: The Unified Checkout Capture Context API from CyberSource — 1 operation(s) for unified checkout capture context.
  name: CyberSource Unified Checkout Capture Context API
  phrasing_intents:
  - id: generateUnifiedCheckoutCaptureContext
    intent: Generate a capture context for Unified Checkout
    question: How do I get a capture context for a digital checkout capture?
  phrasing_ops: 1
  slug: cybersource-unified-checkout-capture-context-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: The Unified Checkout V1 Capture Context API from CyberSource — 1 operation(s) for unified checkout v1 capture context.
  name: CyberSource Unified Checkout V1 Capture Context API
  phrasing_intents:
  - id: generateUnifiedCheckoutV1CaptureContext
    intent: Generate a Unified Checkout capture context
    question: How do I get a capture context for a digital checkout session?
  phrasing_ops: 1
  slug: cybersource-unified-checkout-v1-capture-context-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: The UserManagementSearch API from CyberSource — 1 operation(s) for usermanagementsearch.
  name: CyberSource UserManagementSearch API
  phrasing_intents:
  - id: searchUsers
    intent: Search user accounts
    question: Which users in my organization have a given role?
  phrasing_ops: 1
  slug: cybersource-usermanagementsearch-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: The Verification API from CyberSource — 2 operation(s) for verification.
  name: CyberSource Verification API
  phrasing_intents:
  - id: verifyCustomerAddress
    intent: Verify a customer's address
    question: Is the billing address on file for this customer valid?
  - id: validateExportCompliance
    intent: Check export compliance for a transaction
    question: Is this customer on any export watch lists?
  phrasing_ops: 2
  slug: cybersource-verification-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: A void cancels a payment or capture. A transaction can be voided only when CyberSource has not already submitted the capture to your processor. You cannot undo a void.
  name: CyberSource Void API
  phrasing_intents:
  - id: voidPayment
    intent: Void an authorization and capture payment
    question: Can I cancel a payment that was authorized and captured in one step?
  - id: voidCapture
    intent: Void a separately captured amount
    question: Can I reverse a capture that was taken on its own?
  - id: voidRefund
    intent: Void a refund
    question: Can I cancel a refund I already issued?
  - id: voidCredit
    intent: Void a credit
    question: Can I reverse a credit I issued?
  - id: mitVoid
    intent: Void a payment that timed out without a reply
    question: How do I void a payment when the request timed out and I never got a response?
  phrasing_ops: 5
  slug: cybersource-void-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: A billingAgreement is a stand-alone transaction that is not linked to any previous transactions. It takes money from your merchant bank account and returns it to the customer.
  name: CyberSource Billing Agreements API
  phrasing_intents:
  - id: billingAgreementsRegistration
    intent: Register a billing agreement
    question: How do I set up a recurring billing agreement for a customer?
  - id: billingAgreementsDeRegistration
    intent: Revoke a billing agreement
    question: How do I cancel a customer's billing agreement?
  - id: billingAgreementsIntimation
    intent: Send a standing instruction intimation
    question: How do I notify a customer before a standing instruction payment?
  phrasing_ops: 3
  slug: cybersource-billing-agreements-api
- baseURL: https://api.cybersource.com
  baseurl_source: declared
  description: The User Management API from CyberSource — 1 operation(s) for user management.
  name: CyberSource User Management API
  phrasing_intents:
  - id: getUsers
    intent: Get a user's information (deprecated)
    question: Can I still look up a user's details with the old user information endpoint?
  phrasing_ops: 1
  slug: cybersource-user-management-api
artifact_total: 163
collections:
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation API
  slug: open-cybersource-bankaccountvalidation-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Batches API
  slug: open-cybersource-batches-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation billingAgreements API
  slug: open-cybersource-billingagreements-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Bin Lookup API
  slug: open-cybersource-bin-lookup-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation capture API
  slug: open-cybersource-capture-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Chargeback Details API
  slug: open-cybersource-chargeback-details-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Chargeback Summaries API
  slug: open-cybersource-chargeback-summaries-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Conversion Details API
  slug: open-cybersource-conversion-details-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Create New Webhooks API
  slug: open-cybersource-create-new-webhooks-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Credentials API
  slug: open-cybersource-credentials-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation credit API
  slug: open-cybersource-credit-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Customer API
  slug: open-cybersource-customer-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Customer Payment Instrument API
  slug: open-cybersource-customer-payment-instrument-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Customer Shipping Address API
  slug: open-cybersource-customer-shipping-address-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Decision Manager API
  slug: open-cybersource-decision-manager-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Device De-Association API
  slug: open-cybersource-device-de-association-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Device Search API
  slug: open-cybersource-device-search-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Download DTD API
  slug: open-cybersource-download-dtd-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Download XSD API
  slug: open-cybersource-download-xsd-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation EMVTagDetails API
  slug: open-cybersource-emvtagdetails-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Enrollment API
  slug: open-cybersource-enrollment-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Flex API API
  slug: open-cybersource-flex-api-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Instructions API
  slug: open-cybersource-instructions-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Instrument Identifier API
  slug: open-cybersource-instrument-identifier-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Interchange Clearing Level Details API
  slug: open-cybersource-interchange-clearing-level-details-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Invoice Settings API
  slug: open-cybersource-invoice-settings-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Invoices API
  slug: open-cybersource-invoices-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Manage Webhooks API
  slug: open-cybersource-manage-webhooks-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Merchant Boarding API
  slug: open-cybersource-merchant-boarding-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Merchant Defined Fields API
  slug: open-cybersource-merchant-defined-fields-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Microform Integration API
  slug: open-cybersource-microform-integration-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Net Fundings API
  slug: open-cybersource-net-fundings-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Network Tokens API
  slug: open-cybersource-network-tokens-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Notification Of Changes API
  slug: open-cybersource-notification-of-changes-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Offers API
  slug: open-cybersource-offers-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation orders API
  slug: open-cybersource-orders-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Payer Authentication API
  slug: open-cybersource-payer-authentication-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Payment Batch Summaries API
  slug: open-cybersource-payment-batch-summaries-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Payment Instrument API
  slug: open-cybersource-payment-instrument-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Payment Links API
  slug: open-cybersource-payment-links-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation payment-tokens API
  slug: open-cybersource-payment-tokens-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation payments API
  slug: open-cybersource-payments-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Payouts API
  slug: open-cybersource-payouts-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Plans API
  slug: open-cybersource-plans-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Pull Funds API
  slug: open-cybersource-pull-funds-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Purchase And Refund Details API
  slug: open-cybersource-purchase-and-refund-details-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Push Funds API
  slug: open-cybersource-push-funds-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation refund API
  slug: open-cybersource-refund-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Report Definitions API
  slug: open-cybersource-report-definitions-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Report Downloads API
  slug: open-cybersource-report-downloads-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Report Subscriptions API
  slug: open-cybersource-report-subscriptions-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Reports API
  slug: open-cybersource-reports-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Retrieval Details API
  slug: open-cybersource-retrieval-details-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Retrieval Summaries API
  slug: open-cybersource-retrieval-summaries-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation reversal API
  slug: open-cybersource-reversal-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation SearchTransactions API
  slug: open-cybersource-searchtransactions-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation SecureFileShare API
  slug: open-cybersource-securefileshare-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Subscriptions API
  slug: open-cybersource-subscriptions-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Subscriptions Follow-Ons API
  slug: open-cybersource-subscriptions-follow-ons-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation taxes API
  slug: open-cybersource-taxes-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Tokenize API
  slug: open-cybersource-tokenize-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation TransactionBatches API
  slug: open-cybersource-transactionbatches-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation TransactionDetails API
  slug: open-cybersource-transactiondetails-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Transient Token Data v2 API
  slug: open-cybersource-transient-token-data-v2-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Unified Checkout Capture Context API
  slug: open-cybersource-unified-checkout-capture-context-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Unified Checkout V1 Capture Context API
  slug: open-cybersource-unified-checkout-v1-capture-context-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation UserManagement API
  slug: open-cybersource-usermanagement-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation UserManagementSearch API
  slug: open-cybersource-usermanagementsearch-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation Verification API
  slug: open-cybersource-verification-api
- collection_type: open
  name: CyberSource Merged Spec bankAccountValidation void API
  slug: open-cybersource-void-api
common:
- group: company
  title: ''
  type: Website
  url: https://cybersource.com
- group: other
  href: https://artifacts.apis.io/cybersource/capabilities/cybersource-capability-edges.yml
  title: CyberSource Business Capability Map
  type: CapabilityMap
  url: capabilities/cybersource-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/cybersource/agentic-access/cybersource-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/cybersource-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/cybersource/security/cybersource-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cybersource-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.cybersource.com/en-us/blog.html
- group: start
  title: ''
  type: Portal
  url: https://developer.cybersource.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.cybersource.com/en/main.html
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.cybersource.com/docs/cybs/en-us/platform/developer/all/rest/rest-getting-started.html
- group: docs
  title: ''
  type: APIReference
  url: https://developer.cybersource.com/api-reference-assets/index.html
- group: build
  title: ''
  type: SDKs
  url: https://developer.cybersource.com/api/developer-guides.html
- group: build
  title: ''
  type: GitHub
  url: https://github.com/CyberSource
- group: operate
  title: ''
  type: Status
  url: https://status.cybersource.com/
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.cybersource.com/en/release-notes/index.html
- group: operate
  title: ''
  type: Community
  url: https://community.developer.cybersource.com/
- group: operate
  title: ''
  type: Support
  url: https://support.cybersource.com/
- group: start
  title: ''
  type: Sandbox
  url: https://developer.cybersource.com/hello-world/sandbox.html
- group: docs
  title: ''
  type: TestingGuide
  url: https://developer.cybersource.com/hello-world/testing-guide.html
- group: build
  title: ''
  type: ResponseCodes
  url: https://developer.cybersource.com/api/reference/response-codes.html
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/cybersource/refs/heads/main/plans/plans.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/cybersource/refs/heads/main/rate-limits/rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/cybersource/refs/heads/main/finops/finops.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/cybersource/cybersource-developer-mcp
created: '2026-06-13'
description: CyberSource, a Visa solution, is a global payment management platform that enables businesses to accept payments online, in-app, and in-person. It provides REST APIs for payment authorization and processing, fraud management via Decision Manager, payment tokenization, recurring billing, payouts, and comprehensive post-transaction reporting. The platform operates across 190+ countries and supports card-present, card-not-present, digital wallets, alternative payment methods, and buy-now-pay-later integrations.
examples:
- key_count: 3
  name: CyberSource Api Examples
  slug: cybersource-api-examples
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/cybersource.png
json_schemas:
- name: CyberSource API Schemas
  property_count: 0
  slug: cybersource-api-schemas
jsonld:
- class_count: 6
  name: Cybersource Api Context
  property_count: 0
  slug: cybersource-api
layout: provider
modified: '2026-09-16'
name: CyberSource
nav: Providers
network: true
overview: 'CyberSource publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 84 APIs, including Decision Manager API, Payouts API, BIN Lookup API, and 81 more. Tagged areas include Payments, Payment Processing, Fraud Prevention, Tokenization, and Recurring Billing.


  The CyberSource catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CyberSource''s developer surface includes engineering blog, developer portal, documentation, getting-started guide, API reference, GitHub presence, status page, and 15 more developer resources.'
plans:
- name: Plans
  plan_count: 2
  slug: plans
random_paper: 30
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: CyberSource — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: cybersource-jsonschema-spectral-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 19.5
      score: 10.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.99
  coverage:
    artifact_dirs: 20
    catalog_earned: 50.3
    catalog_earned_first_party: 0.0
    catalog_gap: 64.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 53.9
    developer_ergonomics: 62.1
    discoverability: 66.1
    operational_transparency: 19.0
  previous_composite: 35.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 70
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/cybersource/cybersource-2026-06-20T175413.png
security:
- kind: domain-security
  name: CyberSource Domain Security
  slug: cybersource-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cybersource
tags:
- Payments
- Payment Processing
- Fraud Prevention
- Tokenization
- Recurring Billing
- Payouts
- Payment Gateway
- Financial Technology
website: https://cybersource.com
---
