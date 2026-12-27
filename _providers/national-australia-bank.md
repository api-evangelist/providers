---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 50.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://apitest.cybersource.com
  baseurl_source: declared
  description: NAB's first-party merchant payments REST API platform (the NAB Gateway / NAB Transact developer portal at nabgateway-developer.nab.com.au), distinct from the CDR Open Banking surface. Documents a full
  name: National Australia Bank (NAB) Gateway Payments API
  slug: national-australia-bank-gateway-payments-api
- baseURL: https://mtls.dh.example.com/cds-au/v1
  baseurl_source: spec
  description: Banking Account Balance endpoints
  name: National Australia Bank Banking Account Balances API
  phrasing_intents:
  - id: listBankingBalancesBulk
    intent: Get balances for many accounts at once
    question: How do I get the balances of all my accounts in one call?
  - id: listBankingBalancesSpecificAccounts
    intent: Get balances for a list of accounts
    question: How do I fetch balances for a specific set of account IDs?
  - id: getBankingBalance
    intent: Get the balance of one account
    question: What is the current balance of a single account?
  phrasing_ops: 3
  slug: national-australia-bank-banking-account-balances-api
- baseURL: https://mtls.dh.example.com/cds-au/v1
  baseurl_source: spec
  description: Banking Account Direct Debit endpoints
  name: National Australia Bank Banking Account Direct Debits API
  phrasing_intents:
  - id: listDirectDebits
    intent: List direct debit authorisations for an account
    question: Which direct debit authorisations are set up on one of my accounts?
  - id: listDirectDebitsBulk
    intent: List direct debit authorisations across accounts
    question: Which direct debit authorisations exist across all my accounts?
  - id: listDirectDebitsSpecificAccounts
    intent: List direct debit authorisations for a list of accounts
    question: Can I look up direct debit authorisations for several specific accounts at once?
  phrasing_ops: 3
  slug: national-australia-bank-banking-account-direct-debits-api
- baseURL: https://mtls.dh.example.com/cds-au/v1
  baseurl_source: spec
  description: Banking Account Scheduled Payment endpoints
  name: National Australia Bank Banking Account Scheduled Payments API
  phrasing_intents:
  - id: listScheduledPayments
    intent: List scheduled payments for one account
    question: Which recurring payments are set up on one of my accounts?
  - id: listScheduledPaymentsBulk
    intent: List scheduled payments across many accounts
    question: What scheduled payments are set up across several of my accounts?
  - id: listScheduledPaymentsSpecificAccounts
    intent: List scheduled payments for a list of accounts
    question: Can I get scheduled payments for a specific set of accounts in one request?
  - id: listInstalmentPlans
    intent: List instalment plans for one account
    question: What instalment plans are set up on one account?
  - id: listInstalmentPlansBulk
    intent: List instalment plans across many accounts
    question: What instalment plans exist across several of my accounts?
  phrasing_ops: 5
  slug: national-australia-bank-banking-account-scheduled-payments-api
- baseURL: https://mtls.dh.example.com/cds-au/v1
  baseurl_source: spec
  description: Banking Account Transaction endpoints
  name: National Australia Bank Banking Account Transactions API
  phrasing_intents:
  - id: listBankingTransactions
    intent: List transactions on an account
    question: How do I see all transactions on a bank account?
  - id: getBankingTransactionDetail
    intent: Get a transaction's details
    question: How do I see the full details of one transaction?
  phrasing_ops: 2
  slug: national-australia-bank-banking-account-transactions-api
- baseURL: https://mtls.dh.example.com/cds-au/v1
  baseurl_source: spec
  description: Banking Account endpoints
  name: National Australia Bank Banking Accounts API
  phrasing_intents:
  - id: listBankingAccounts
    intent: List a customer's bank accounts
    question: Which of a customer's bank accounts are open?
  - id: getBankingAccountDetail
    intent: Get a single bank account's details
    question: What are the details of one specific bank account?
  phrasing_ops: 2
  slug: national-australia-bank-banking-accounts-api
- baseURL: https://mtls.dh.example.com/cds-au/v1
  baseurl_source: spec
  description: Banking Payee endpoints
  name: National Australia Bank Banking Payees API
  phrasing_intents:
  - id: listBankingPayees
    intent: List registered payees
    question: Which payees have I registered for future payments?
  - id: getBankingPayeeDetail
    intent: Get a payee's details
    question: What details are stored for one of my payees?
  phrasing_ops: 2
  slug: national-australia-bank-banking-payees-api
- baseURL: https://openbank.api.nab.com.au/cds-au/v1
  baseurl_source: declared
  description: Banking Product endpoints
  name: National Australia Bank Banking Products API
  phrasing_intents:
  - id: listBankingProducts
    intent: List products offered to the market
    question: What savings and transaction accounts are currently on offer?
  - id: getBankingProductDetail
    intent: Get details of one product
    question: What are the rates and fees for a specific product?
  phrasing_ops: 2
  slug: national-australia-bank-banking-products-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: 'Enables ACP Agent to securely initiate and route transactions using network tokenization, while establishing verifiable identity and intent signals. This allows merchants and infrastructure providers '
  name: National Australia Bank ACP Checkout API
  phrasing_intents:
  - id: createCheckoutSession
    intent: Start a guest checkout session
    question: How do I start a guest checkout session for a buyer's cart?
  - id: getCheckoutSession
    intent: Get an ACP checkout session
    question: What are the line items and totals in an ACP checkout session?
  - id: updateCheckoutSession
    intent: Update an ACP checkout session
    question: How do I change the quantity of an item in an ACP session?
  - id: completeCheckout
    intent: Complete an ACP checkout session
    question: How do I submit payment and place the order in an ACP session?
  - id: cancelCheckout
    intent: Cancel an ACP checkout session
    question: How do I cancel an ACP checkout session without charging the buyer?
  phrasing_ops: 5
  slug: national-australia-bank-acp-checkout-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: Endpoints for Activation Codes and Certificates.
  name: National Australia Bank Activation Codes and Certificates API
  phrasing_intents:
  - id: generateActivationCodes
    intent: Generate activation codes for devices
    question: How do I generate activation codes for my acceptance devices?
  - id: getRootCA
    intent: Get the root CA certificate
    question: Where do I get the root certificate for device TLS connections?
  - id: getCertificateExpirations
    intent: Check certificate expiry dates
    question: When do the certificates on my devices expire?
  - id: revokeCertificates
    intent: Revoke a device certificate
    question: How do I revoke a certificate from a stolen device?
  phrasing_ops: 4
  slug: national-australia-bank-activation-codes-and-certificates-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: The Agent_Registration API from National Australia Bank, for agent_registration.
  name: National Australia Bank Agent Registration API
  phrasing_intents:
  - id: registerAgent
    intent: Register an AI agent in the Visa Agent Registry
    question: How do I register my AI agent so merchants can verify its requests?
  - id: getAgent
    intent: Get an agent's details and keys
    question: What contact email and domain are registered for my agent?
  - id: updateAgent
    intent: Update an agent's details
    question: Can I change the contact email on an existing agent?
  - id: listAgentKeys
    intent: List an agent's public keys
    question: Which public keys are registered for my agent?
  - id: addAgentKey
    intent: Add a public key to an agent
    question: How do I upload a new public key for my agent?
  - id: getAgentKey
    intent: Get one public key of an agent
    question: What algorithm and expiration does a specific agent key have?
  - id: updateAgentKey
    intent: Update an agent's public key
    question: Can I rotate the public key on an existing agent?
  - id: activateAgentKey
    intent: Activate a deactivated agent key
    question: How do I make a deactivated agent key usable for signature verification?
  phrasing_ops: 8
  slug: national-australia-bank-agent-registration-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: The Visa Bank Account Validation Service is a new standalone product designed to validate customer's routing and bank account number combination for ACH transactions. Merchant's can use this standalon
  name: National Australia Bank Bank Account Validation API
  phrasing_intents:
  - id: bankAccountValidationRequest
    intent: Validate a bank account for ACH
    question: Can I check a customer's bank account and routing number before sending an ACH payment?
  phrasing_ops: 1
  slug: national-australia-bank-bankaccountvalidation-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: Once a batch is created its status can be checked using the status resource. When the batch status is COMPLETED its report can then be retrieved.
  name: National Australia Bank Batches API
  phrasing_intents:
  - id: postBatch
    intent: Submit an account updater batch
    question: How do I check card numbers for updates with a batch?
  - id: getBatchesList
    intent: List account updater batches
    question: Which account updater batches have been processed recently?
  - id: getBatchStatus
    intent: Get an account updater batch status
    question: Has my account updater batch finished processing?
  - id: getBatchReport
    intent: Download an account updater batch report
    question: Where do I get the results of an account updater batch?
  phrasing_ops: 4
  slug: national-australia-bank-batches-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: A billingAgreement is a stand-alone transaction that is not linked to any previous transactions. It takes money from your merchant bank account and returns it to the customer.
  name: National Australia Bank Billing Agreements API
  phrasing_intents:
  - id: billingAgreementsRegistration
    intent: Register a billing agreement
    question: How do I set up a recurring direct debit with a customer?
  - id: billingAgreementsDeRegistration
    intent: Revoke a billing agreement
    question: How do I cancel a customer's recurring direct debit?
  - id: billingAgreementsIntimation
    intent: Send a standing instruction intimation
    question: How do I notify a customer before a recurring payment?
  phrasing_ops: 3
  slug: national-australia-bank-billing-agreements-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: The Bin Lookup API from National Australia Bank, for bin lookup.
  name: National Australia Bank Bin Lookup API
  phrasing_intents:
  - id: getAccountInfo
    intent: Look up a card's bank details from its BIN
    question: Which bank issued a card number?
  phrasing_ops: 1
  slug: national-australia-bank-bin-lookup-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: When you are ready to fulfill a customer’s order and transfer funds from the customer’s bank to your bank, capture the payment for that order.
  name: National Australia Bank Capture API
  phrasing_intents:
  - id: capturePayment
    intent: Capture a payment
    question: How do I capture a payment after it has been authorized?
  phrasing_ops: 1
  slug: national-australia-bank-capture-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: API for requesting Chargeback Details.
  name: National Australia Bank Chargeback Details API
  phrasing_intents:
  - id: getChargebackDetails
    intent: Get chargeback details for a period
    question: What chargebacks were filed against my card payments last month?
  phrasing_ops: 1
  slug: national-australia-bank-chargeback-details-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: API for requesting Chargeback Summaries.
  name: National Australia Bank Chargeback Summaries API
  phrasing_intents:
  - id: getChargebackSummaries
    intent: Summarize chargeback activity
    question: How many chargebacks did I receive last month?
  phrasing_ops: 1
  slug: national-australia-bank-chargeback-summaries-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: API for retrieving conversion data for merchant
  name: National Australia Bank Conversion Details API
  phrasing_intents:
  - id: getConversionDetail
    intent: Get conversion details for transactions
    question: How do I get conversion details for a merchant's transactions?
  phrasing_ops: 1
  slug: national-australia-bank-conversion-details-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: Create and update terminal devices.
  name: National Australia Bank Create and Update devices API
  phrasing_intents:
  - id: createDevice
    intent: Create a payment device or terminal
    question: How do I register a new card terminal for a merchant?
  - id: updateDevice
    intent: Update a payment device or terminal
    question: Can I change the status of a terminal after it ships?
  phrasing_ops: 2
  slug: national-australia-bank-create-and-update-devices-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: Create a new webhook connection
  name: National Australia Bank Create New Webhooks API
  phrasing_intents:
  - id: saveSymEgressKey
    intent: Create a webhook signature key
    question: How do I generate a key for validating webhook messages?
  - id: findProductsToSubscribe
    intent: List webhook products and event types
    question: Which products and event types can my account subscribe to?
  - id: postNotificationSubscriptionsV2Webhooks
    intent: Create a webhook subscription
    question: How do I subscribe to webhook events for my merchant?
  phrasing_ops: 3
  slug: national-australia-bank-create-new-webhooks-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: MPP (Machine Payment Protocol) token provisioning and encrypted credential generation. Use these APIs to provision encrypted payment credentials for use in MPP Authorization Payment headers. Accepts a
  name: National Australia Bank Credentials API
  phrasing_intents:
  - id: provisionMppCredentials
    intent: Provision MPP credentials for a payment header
    question: 'How do I get an encrypted MPP credential for the Authorization: Payment header?'
  phrasing_ops: 1
  slug: national-australia-bank-credentials-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: A credit is a stand-alone transaction that is not linked to any previous transactions. It takes money from your merchant bank account and returns it to the customer.
  name: National Australia Bank Credit API
  phrasing_intents:
  - id: createCredit
    intent: Credit funds to a card
    question: How do I credit money back to a card?
  phrasing_ops: 1
  slug: national-australia-bank-credit-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: A Customer can be linked to multiple Payment Instruments and Shipping Addresses. With one Payment Instrument and Shipping Address designated as the default. It stores merchant reference information fo
  name: National Australia Bank Customer API
  phrasing_intents:
  - id: postCustomer
    intent: Create a customer record
    question: How do I create a customer record with a payment instrument and shipping address?
  - id: getCustomer
    intent: Retrieve a customer record
    question: How do I get a customer's default payment instrument and shipping address?
  - id: patchCustomer
    intent: Update a customer record
    question: How do I change a customer's default payment instrument?
  - id: deleteCustomer
    intent: Delete a customer record
    question: How do I delete a customer and all their payment instruments?
  phrasing_ops: 4
  slug: national-australia-bank-customer-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: A Customer Payment Instrument is linked to a Customer and an Instrument Identifier. It stores additional information in relation to a card number(PAN) or bank account (echeck).
  name: National Australia Bank Customer Payment Instrument API
  phrasing_intents:
  - id: postCustomerPaymentInstrument
    intent: Save a new payment instrument for a customer
    question: How do I save a card or bank account for a customer?
  - id: getCustomerPaymentInstrumentsList
    intent: List a customer's saved payment instruments
    question: Which cards and bank accounts does a customer have saved?
  - id: getCustomerPaymentInstrument
    intent: Get one saved payment instrument
    question: What card details are stored for a specific payment instrument?
  - id: patchCustomersPaymentInstrument
    intent: Update a saved payment instrument
    question: Can I change the billing address on a saved card?
  - id: deleteCustomerPaymentInstrument
    intent: Remove a saved payment instrument
    question: How do I remove a card or bank account a customer no longer uses?
  phrasing_ops: 5
  slug: national-australia-bank-customer-payment-instrument-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: A Customer Shipping Address is linked to a Customer. It stores shipping information in relation to the Customer.
  name: National Australia Bank Customer Shipping Address API
  phrasing_intents:
  - id: postCustomerShippingAddress
    intent: Add a shipping address for a customer
    question: How do I save a new shipping address for a customer?
  - id: getCustomerShippingAddressesList
    intent: List a customer's shipping addresses
    question: Which shipping addresses are saved for a customer?
  - id: getCustomerShippingAddress
    intent: Retrieve one customer shipping address
    question: What does one saved shipping address contain?
  - id: patchCustomersShippingAddress
    intent: Update a customer shipping address
    question: How do I change the details of a saved shipping address?
  - id: deleteCustomerShippingAddress
    intent: Delete a customer shipping address
    question: Can I remove a saved shipping address?
  phrasing_ops: 5
  slug: national-australia-bank-customer-shipping-address-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: Endpoints for Customizations.
  name: National Australia Bank Customizations API
  phrasing_intents:
  - id: customization
    intent: Get a device or organization customization
    question: What customization settings are stored for a merchant?
  - id: deleteCustomization
    intent: Delete a device or organization customization
    question: How do I wipe all customization settings for a merchant?
  - id: deleteCustomizationKey
    intent: Delete one key from a device or organization customization
    question: Can I remove just one customization key from a merchant?
  - id: addCustomization
    intent: Create a device or organization customization
    question: How do I set initial customization values for a device?
  - id: replaceCustomizations
    intent: Update a device or organization customization
    question: How do I change existing customization values for a merchant?
  phrasing_ops: 5
  slug: national-australia-bank-customizations-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: REST API for the Decision Manager Service
  name: National Australia Bank Decision Manager API
  phrasing_intents:
  - id: createBundledDecisionManagerCase
    intent: Get a fraud decision for a transaction
    question: Can Decision Manager decide whether a transaction is fraudulent?
  - id: addNegative
    intent: Add a buyer to a negative list
    question: How do I add a buyer to the negative list?
  - id: actionDecisionManagerCase
    intent: Take an action on a post-transactional case
    question: Can I mark a post-transactional case as reviewed?
  - id: commentDecisionManagerCase
    intent: Comment on a post-transactional case
    question: Can I add a note to a post-transactional case?
  - id: fraudUpdate
    intent: Mark a transaction as fraudulent
    question: How do I mark a transaction as known fraudulent?
  phrasing_ops: 5
  slug: national-australia-bank-decision-manager-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: Remove Association of a Device.
  name: National Australia Bank Device De-Association API
  phrasing_intents:
  - id: postDeAssociateV3Terminal
    intent: Move a device up the hierarchy
    question: How do I move a device to a different account or reseller?
  phrasing_ops: 1
  slug: national-australia-bank-device-de-association-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: The Device Operations API from National Australia Bank, for device operations.
  name: National Australia Bank Device Operations API
  phrasing_intents:
  - id: postTransferTerminalAssociation
    intent: Transfer a device within the hierarchy
    question: How do I move a terminal device to another location in the hierarchy?
  phrasing_ops: 1
  slug: national-australia-bank-device-operations-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: Search and Retrieve Devices.
  name: National Australia Bank Device Search API
  phrasing_intents:
  - id: postSearchQueryV3
    intent: Search payment terminals by serial number or status
    question: How do I find a payment terminal by its serial number?
  phrasing_ops: 1
  slug: national-australia-bank-device-search-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: API to download report DTDs
  name: National Australia Bank Download DTD API
  phrasing_intents:
  - id: getDTDV2
    intent: Download a report definition's DTD
    question: How do I download the DTD for a report definition?
  phrasing_ops: 1
  slug: national-australia-bank-download-dtd-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: API to download report XSDs
  name: National Australia Bank Download XSD API
  phrasing_intents:
  - id: getXSDV2
    intent: Download an XSD for a report
    question: Where can I download the XSD for a report definition?
  phrasing_ops: 1
  slug: national-australia-bank-download-xsd-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: Register a consumer's payment card for agentic and e-commerce transactions, creating a tokenized reference that can be used in subsequent purchase intents and payment credential retrieval.
  name: National Australia Bank Enrollment API
  phrasing_intents:
  - id: enrollCard
    intent: Enroll a card for tokenized payments
    question: How do I register a consumer's card so it can be used for agentic or e-commerce payments?
  phrasing_ops: 1
  slug: national-australia-bank-enrollment-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: Retrieve current foreign exchange rates for cross-border payouts.
  name: National Australia Bank Foreign Exchange Rates API
  phrasing_intents:
  - id: createFxRates
    intent: Get cross-border payout exchange rates
    question: What are the current exchange rates for cross-border payouts?
  phrasing_ops: 1
  slug: national-australia-bank-foreign-exchange-rates-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: An Instrument Identifier represents a unique card number(PAN) or bank account (echeck). It can also be associated with a Network Token that can be used for payment transactions.
  name: National Australia Bank Instrument Identifier API
  phrasing_intents:
  - id: postInstrumentIdentifier
    intent: Create a card or bank account instrument identifier
    question: How do I create an instrument identifier for a card number or bank account?
  - id: getInstrumentIdentifier
    intent: Retrieve an instrument identifier
    question: What state is a card's instrument identifier in?
  - id: patchInstrumentIdentifier
    intent: Update an instrument identifier
    question: How do I close a card's instrument identifier?
  - id: deleteInstrumentIdentifier
    intent: Delete an instrument identifier
    question: How do I delete an instrument identifier I no longer use?
  - id: getInstrumentIdentifierPaymentInstrumentsList
    intent: List payment instruments using an identifier
    question: Which payment instruments use a given instrument identifier?
  - id: postInstrumentIdentifierEnrollment
    intent: Enroll an identifier for a network token
    question: How do I enroll a card's instrument identifier for a payment network token?
  phrasing_ops: 6
  slug: national-australia-bank-instrument-identifier-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: API for requesting Interchange Clearing Level data for an account or a merchant.
  name: National Australia Bank Interchange Clearing Level Details API
  phrasing_intents:
  - id: getInterchangeClearingLevelDetails
    intent: Get interchange clearing level details
    question: What interchange clearing level data was reported for my account last month?
  phrasing_ops: 1
  slug: national-australia-bank-interchange-clearing-level-details-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: Update the settings for the invoice payment page.
  name: National Australia Bank Invoice Settings API
  phrasing_intents:
  - id: updateInvoiceSettings
    intent: Update invoice settings
    question: How do I change the logo and colors on my invoices?
  - id: getInvoiceSettings
    intent: Get invoice settings
    question: What invoice settings are configured for my payment page?
  phrasing_ops: 2
  slug: national-australia-bank-invoice-settings-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: Offer your customers a simple, convenient, and fast way to pay with the new online invoicing tool.
  name: National Australia Bank Invoices API
  phrasing_intents:
  - id: createInvoice
    intent: Create an invoice
    question: How do I bill a customer and accept digital payments?
  - id: getAllInvoices
    intent: List invoices
    question: Which invoices have been created in my account?
  - id: getInvoice
    intent: Get an invoice
    question: What is the status of a specific invoice?
  - id: updateInvoice
    intent: Update an invoice
    question: Can I change an invoice after a payment has been made?
  - id: performSendAction
    intent: Send an invoice
    question: Can I send an invoice that is still a draft?
  - id: performCancelAction
    intent: Cancel an invoice
    question: Can I cancel an invoice that has already been paid?
  - id: performPublishAction
    intent: Publish a draft invoice
    question: How do I change a draft invoice to created?
  phrasing_ops: 7
  slug: national-australia-bank-invoices-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: '- Manage your webhooks. This will allow for you to update existing webhooks, test webhooks, or delete them.'
  name: National Australia Bank Manage Webhooks API
  phrasing_intents:
  - id: getWebhookSubscriptionsByOrg
    intent: List webhooks for an organization
    question: Which webhooks have I created for my organization?
  - id: getWebhookSubscriptionById
    intent: Get a webhook's details
    question: What URL and scope does a specific webhook use?
  - id: patchNotificationSubscriptionsV2WebhooksByWebhookId
    intent: Update a webhook's URL or scope
    question: How do I change the URL a webhook posts to?
  - id: deleteWebhookSubscription
    intent: Delete a webhook
    question: How do I stop a webhook from firing without deleting its history?
  - id: postNotificationSubscriptionsV1WebhooksByWebhookId
    intent: Test a webhook's configuration
    question: How do I send a sample webhook to my endpoint to check it works?
  - id: putNotificationSubscriptionsV2WebhooksByWebhookIdStatus
    intent: Activate or deactivate a webhook
    question: How do I pause a webhook so it stops delivering notifications?
  - id: saveAsymEgressKey
    intent: Store an asymmetric certificate for MLE
    question: How do I store a certificate for message-level encryption?
  phrasing_ops: 7
  slug: national-australia-bank-manage-webhooks-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: Manage Boarding Registrations
  name: National Australia Bank Merchant Boarding API
  phrasing_intents:
  - id: postRegistration
    intent: Start a merchant boarding registration
    question: How do I onboard a new merchant to resell payment services?
  - id: getRegistration
    intent: Get a merchant boarding registration
    question: What information is stored on a merchant boarding registration?
  - id: patchRegistration
    intent: Update a merchant boarding registration
    question: Can I change a merchant's integration settings after they start boarding?
  phrasing_ops: 3
  slug: national-australia-bank-merchant-boarding-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: Define reusable custom fields for Purchase and Donation pay by link types.
  name: National Australia Bank Merchant Defined Fields API
  phrasing_intents:
  - id: getMerchantDefinedFieldsDefinitions
    intent: List merchant defined fields for invoicing
    question: What merchant defined fields are available for invoices?
  - id: createMerchantDefinedFieldDefinition
    intent: Create a merchant defined field for invoicing
    question: How do I add a custom field to an invoice?
  - id: putMerchantDefinedFieldsDefinitions
    intent: Update a merchant defined field for invoicing
    question: Can I change the label or type of an existing merchant defined field?
  - id: deleteMerchantDefinedFieldsDefinitions
    intent: Delete a merchant defined field for invoicing
    question: How do I remove a custom field from invoices?
  - id: getPblMerchantDefinedFieldsDefinitions
    intent: List merchant defined fields for PayByLink
    question: What custom fields are set up for PayByLink?
  - id: createPblMerchantDefinedFieldDefinition
    intent: Create a PayByLink merchant defined field
    question: How do I add a custom field to a PayByLink payment?
  - id: putPblMerchantDefinedFieldsDefinitions
    intent: Update a PayByLink merchant defined field
    question: Can I rename or change the type of a PayByLink field?
  - id: deletePblMerchantDefinedFieldsDefinitions
    intent: Delete a PayByLink merchant defined field
    question: How do I remove a custom field from PayByLink?
  phrasing_ops: 8
  slug: national-australia-bank-merchant-defined-fields-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: The Merchant_Registration API from National Australia Bank, for merchant_registration.
  name: National Australia Bank Merchant Registration API
  phrasing_intents:
  - id: registerMerchant
    intent: Register a merchant with the ICC service
    question: How do I onboard a new merchant into the ICC service?
  - id: activateMerchantKey
    intent: Activate a deactivated merchant key
    question: How do I reactivate a key that was turned off?
  - id: getMerchant
    intent: Get a merchant and its keys
    question: What details are stored for a merchant, including its keys?
  - id: updateMerchant
    intent: Update a merchant's configuration
    question: Can I change a merchant's URL or payment payload type?
  - id: listMerchantKeys
    intent: List a merchant's encryption keys
    question: Which encryption keys belong to a merchant?
  - id: addMerchantKey
    intent: Add a new encryption key to a merchant
    question: How do I add a fresh encryption key to a merchant?
  - id: getMerchantKey
    intent: Get one merchant key
    question: What algorithm and expiration does a specific merchant key have?
  - id: updateMerchantKey
    intent: Update a merchant key
    question: Can I rotate the public key on an existing merchant key?
  phrasing_ops: 8
  slug: national-australia-bank-merchant-registration-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: The Microform Integration API from National Australia Bank, for microform integration.
  name: National Australia Bank Microform Integration API
  phrasing_intents:
  - id: generateCaptureContext
    intent: Generate a microform capture context
    question: How do I get the capture context needed to launch a microform payment field?
  phrasing_ops: 1
  slug: national-australia-bank-microform-integration-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: API for retrieving the netfunding data for an account or a merchant
  name: National Australia Bank Net Fundings API
  phrasing_intents:
  - id: getNetFundingDetails
    intent: Get net funding totals for a merchant
    question: How much has a merchant net funded over a period?
  phrasing_ops: 1
  slug: national-australia-bank-net-fundings-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: A Network Token represents a tokenized version of a card number (PAN) that can be used for payment transactions and, it's represented by a Tokenized Card in TMS.
  name: National Australia Bank Network Tokens API
  phrasing_intents:
  - id: postTokenizedCard
    intent: Create a network token for a card
    question: How do I tokenize a cardholder's card so it can be used for token payments?
  - id: getTokenizedCard
    intent: Get a tokenized card's details
    question: What is the status of a network token I created?
  - id: postTokenizedCardDelete
    intent: Delete a network token
    question: How do I delete a network token from the card association?
  - id: postTokenPaymentCredentialsV3
    intent: Get payment credentials for a token (v3)
    question: How do I get the network token and cryptogram for a tokenized card in JWE format?
  - id: postTokenPaymentCredentials
    intent: Get payment credentials for a token (v2)
    question: Can I still use the older v2 endpoint to get payment credentials for a token?
  - id: getCardArtAsset
    intent: Get a tokenized card's card art
    question: Where do I get the visual card art for a network token?
  - id: postIssuerLifeCycleSimulation
    intent: Simulate issuer lifecycle events on a token
    question: Can I simulate an issuer changing a token's status in the test environment?
  phrasing_ops: 7
  slug: national-australia-bank-network-tokens-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: API for Notification Of Change
  name: National Australia Bank Notification Of Changes API
  phrasing_intents:
  - id: getNotificationOfChangeReport
    intent: Download the eCheck settlement change report
    question: Which eCheck fields changed after a settlement transaction?
  phrasing_ops: 1
  slug: national-australia-bank-notification-of-changes-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: Operations related to creating, retrieving, and updating offers.
  name: National Australia Bank Offers API
  phrasing_intents:
  - id: getOffer
    intent: Get a currency conversion offer
    question: What does a currency conversion offer record contain?
  phrasing_ops: 1
  slug: national-australia-bank-offers-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: An order is a service that is used for initiating a transaction with itemized details, shipping, billing and buyer information.
  name: National Australia Bank Orders API
  phrasing_intents:
  - id: createOrder
    intent: Create a payment intent
    question: How do I start a payment by sending itemized order details?
  - id: updateOrder
    intent: Update an order intent
    question: Can I change an order after creating it?
  phrasing_ops: 2
  slug: national-australia-bank-orders-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: The Payer Authentication API from National Australia Bank, for payer authentication.
  name: National Australia Bank Payer Authentication API
  phrasing_intents:
  - id: payerAuthSetup
    intent: Set up payer authentication for a card
    question: How do I get a reference ID for a card enrolled in payer authentication?
  - id: checkPayerAuthEnrollment
    intent: Check if a card is enrolled in payer authentication
    question: Is the card enrolled in a card authentication program?
  - id: validateAuthenticationResults
    intent: Validate payer authentication results
    question: How do I validate the issuer's authentication results?
  phrasing_ops: 3
  slug: national-australia-bank-payer-authentication-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: API for payment batch summary reports
  name: National Australia Bank Payment Batch Summaries API
  phrasing_intents:
  - id: getPaymentBatchSummary
    intent: Get a payment batch summary
    question: How do I get the summary of payment batches for a date range?
  phrasing_ops: 1
  slug: national-australia-bank-payment-batch-summaries-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: Retrieve tokenized payment credentials for an authorized purchase intent and confirm transaction events across the payment lifecycle.
  name: National Australia Bank Payment Events API
  phrasing_intents:
  - id: retrievePaymentCredentials
    intent: Get payment credentials for a purchase intent
    question: How do I get the encrypted payment credentials for a completed purchase intent?
  - id: confirmTransactionEvents
    intent: Confirm a completed purchase
    question: How do I tell Intelligent Commerce Connect the payment went through?
  phrasing_ops: 2
  slug: national-australia-bank-payment-events-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: A stand-alone Payment Instrument is linked to an Instrument Identifier. It stores additional information in relation to a card number(PAN) or bank account (echeck).
  name: National Australia Bank Payment Instrument API
  phrasing_intents:
  - id: postPaymentInstrument
    intent: Create a standalone payment instrument
    question: How do I tokenize a card or bank account without linking it to a customer?
  - id: getPaymentInstrument
    intent: Retrieve a standalone payment instrument
    question: What card details are stored on a payment instrument I created?
  - id: patchPaymentInstrument
    intent: Update a stored card or bank account
    question: How do I change the expiry date on a customer's stored card?
  - id: deletePaymentInstrument
    intent: Delete a standalone payment instrument
    question: How do I remove a card token I no longer need?
  phrasing_ops: 4
  slug: national-australia-bank-payment-instrument-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: Offer your customers a simple, convenient, and fast way to pay with the new online pay by link tool.
  name: National Australia Bank Payment Links API
  phrasing_intents:
  - id: createPaymentLink
    intent: Create a payment link
    question: How do I send a customer a link to pay me?
  - id: getAllPaymentLinks
    intent: List payment links
    question: Which payment links have I created?
  - id: getPaymentLink
    intent: Get a payment link
    question: What are the details of a payment link?
  - id: updatePaymentLink
    intent: Update a payment link
    question: Can I deactivate a payment link?
  phrasing_ops: 4
  slug: national-australia-bank-payment-links-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: A payment-tokens is a service that is used for retrieving vault details or deleting vault id/payment method.
  name: National Australia Bank Payment Tokens API
  phrasing_intents:
  - id: retrieveOrDeletePaymentToken
    intent: Retrieve or delete a vaulted card token
    question: How do I look up a card token I stored in the vault?
  phrasing_ops: 1
  slug: national-australia-bank-payment-tokens-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: A payment authorizes the amount for the transaction. There are a number of supported payment instruments, such as Credit Card, Debit Card, e-Wallet, and Alternative Payments. A payment response includ
  name: National Australia Bank Payments API
  phrasing_intents:
  - id: createPayment
    intent: Process a payment authorization
    question: How do I authorize a card payment for a customer?
  - id: incrementAuth
    intent: Add charges to an existing authorization
    question: How do I charge more on a hotel booking authorization?
  - id: refreshPaymentStatus
    intent: Check and update a payment's status
    question: How do I check whether a payment went through?
  - id: createOrderRequest
    intent: Request a payment order
    question: How do I request a payment order for a payment reference?
  - id: createSessionRequest
    intent: Create a session for alternative payments
    question: How do I start an alternative payment session for a customer?
  - id: updateSessionRequest
    intent: Update an alternative payments session
    question: How do I update an existing alternative payments session?
  phrasing_ops: 6
  slug: national-australia-bank-payments-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: A payout enables an originator to send funds on behalf of itself, merchants, or customers to credit card accounts using an Original Credit Transaction (OCT). An originator is a merchant, government en
  name: National Australia Bank Payouts API
  phrasing_intents:
  - id: octCreatePayment
    intent: Send a payout to a card
    question: How do I send money to a recipient's card with a payout?
  phrasing_ops: 1
  slug: national-australia-bank-payouts-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: Create and manage Plans for subscriptions.
  name: National Australia Bank Plans API
  phrasing_intents:
  - id: createPlan
    intent: Create a billing plan
    question: How do I set up a new recurring billing plan?
  - id: getPlans
    intent: List billing plans
    question: Which billing plans are available for recurring payments?
  - id: getPlan
    intent: Get a billing plan
    question: What are the details of a specific billing plan?
  - id: updatePlan
    intent: Update a billing plan
    question: Can I change a billing plan's schedule or amount?
  - id: deletePlan
    intent: Delete a billing plan
    question: Can I delete a billing plan?
  - id: activatePlan
    intent: Activate a billing plan
    question: How do I activate a billing plan so it can start billing?
  - id: deactivatePlan
    intent: Deactivate a billing plan
    question: Can I pause a billing plan without deleting it?
  - id: getPlanCode
    intent: Get a unique plan code
    question: How do I get a unique code for a new billing plan?
  phrasing_ops: 8
  slug: national-australia-bank-plans-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: Enables merchants to expose structured, discoverable endpoints, product catalogs, and commerce capabilities to agent platforms. This allows agents to identify the right merchant interfaces, ingest rel
  name: National Australia Bank Product Feed API
  phrasing_intents:
  - id: submitProductFeedJson
    intent: Submit a product catalog feed
    question: How do I push my product catalog to Google Merchant Center through ACG?
  - id: getFeedJobStatus
    intent: Check a product feed job
    question: Has my product feed finished processing and syndication?
  - id: getAllProducts
    intent: List all products in the ACG catalog
    question: What products are in the ACG catalog?
  - id: getProduct
    intent: Get a product by SKU
    question: Did a specific product get ingested into ACG?
  phrasing_ops: 4
  slug: national-australia-bank-product-feed-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: Cybersource Payouts Funds Transfer REST API for Account Funding Transaction (AFT)
  name: National Australia Bank Pull Funds API
  phrasing_intents:
  - id: createPullFundsTransfer
    intent: Receive funds with an Account Funding Transaction
    question: How do I pull funds from a payer's account into my own?
  - id: createPullFundsReversal
    intent: Reverse an Account Funding Transaction
    question: How do I reverse a pull funds transfer I already processed?
  - id: createPullFundsRefund
    intent: Refund an Account Funding Transaction
    question: How do I refund money from an Account Funding Transaction?
  phrasing_ops: 3
  slug: national-australia-bank-pull-funds-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: API for Purchase and Refund Details
  name: National Australia Bank Purchase And Refund Details API
  phrasing_intents:
  - id: getPurchaseAndRefundDetails
    intent: Download purchase and refund details
    question: How do I get every purchase and refund transaction for a date range?
  phrasing_ops: 1
  slug: national-australia-bank-purchase-and-refund-details-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: Create, update, and cancel purchase intents (instructions) that define what a consumer wants to buy, including payment instrument references, mandates, spending limits, and merchant preferences.
  name: National Australia Bank Purchase Intent API
  phrasing_intents:
  - id: initiatePurchaseIntent
    intent: Start a purchase intent for a cardholder
    question: How does an agent start a purchase intent after a card is enrolled?
  - id: updatePurchaseIntent
    intent: Update a purchase intent
    question: Can I change the quantity or payment instrument on a purchase intent?
  - id: cancelPurchaseIntent
    intent: Cancel a purchase intent
    question: Can a consumer abandon a purchase before paying?
  phrasing_ops: 3
  slug: national-australia-bank-purchase-intent-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: A refund is a follow-on transaction that uses the ID returned from either a payment or capture request.
  name: National Australia Bank Refund API
  phrasing_intents:
  - id: refundPayment
    intent: Refund a pre-authorized payment
    question: How do I refund a payment that was authorized and captured together?
  - id: refundCapture
    intent: Refund a separately captured amount
    question: Can I refund only the captured amount of a payment?
  phrasing_ops: 2
  slug: national-australia-bank-refund-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: Get report definition information
  name: National Australia Bank Report Definitions API
  phrasing_intents:
  - id: getResourceInfoByReportDefinition
    intent: Get one report definition's attributes
    question: What fields does a particular report type include?
  - id: getResourceV2Info
    intent: List supported report types
    question: Which report types can I subscribe to?
  phrasing_ops: 2
  slug: national-australia-bank-report-definitions-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: API for creation and retrieval of Reports
  name: National Australia Bank Report Downloads API
  phrasing_intents:
  - id: downloadReport
    intent: Download a report for a date
    question: How do I download a report for a specific date?
  phrasing_ops: 1
  slug: national-australia-bank-report-downloads-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: API for creation and retrieval of Report Subscriptions
  name: National Australia Bank Report Subscriptions API
  phrasing_intents:
  - id: getAllSubscriptions
    intent: List report subscriptions
    question: Which reports is my organization subscribed to?
  - id: createSubscription
    intent: Subscribe to a custom report
    question: How do I get a daily CSV of my transactions?
  - id: getSubscription
    intent: Get a report subscription
    question: What frequency and format is a report subscription set to?
  - id: deleteSubscription
    intent: Delete a report subscription
    question: How do I stop a report subscription I no longer need?
  - id: createStandardOrClassicSubscription
    intent: Subscribe to a standard or classic report
    question: Can I subscribe to a standard report that runs daily?
  phrasing_ops: 5
  slug: national-australia-bank-report-subscriptions-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: API for creation and retrieval of Reports
  name: National Australia Bank Reports API
  phrasing_intents:
  - id: searchReports
    intent: List available reports
    question: Which reports have I subscribed to and what status are they in?
  - id: createReport
    intent: Create an ad hoc report
    question: How do I generate a one-time report for a custom date range?
  - id: getReportByReportId
    intent: Download a report by ID
    question: How do I download a report once I have its report ID?
  phrasing_ops: 3
  slug: national-australia-bank-reports-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: API for requesting Retrieval Details.
  name: National Australia Bank Retrieval Details API
  phrasing_intents:
  - id: getRetrievalDetails
    intent: Get retrieval details for chargebacks
    question: How do I get retrieval details for a chargeback?
  phrasing_ops: 1
  slug: national-australia-bank-retrieval-details-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: API for requesting Retrieval Summaries
  name: National Australia Bank Retrieval Summaries API
  phrasing_intents:
  - id: getRetrievalSummary
    intent: Get retrieval summaries for a period
    question: How do I get retrieval summaries for a date range?
  phrasing_ops: 1
  slug: national-australia-bank-retrieval-summaries-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: An authorization reversal releases the hold that the payment placed on the customer’s funds.
  name: National Australia Bank Reversal API
  phrasing_intents:
  - id: authReversal
    intent: Reverse an authorization reversal
    question: How do I reverse an authorization reversal?
  - id: mitReversal
    intent: Reverse a timed-out payment
    question: How do I reverse a payment that timed out?
  phrasing_ops: 2
  slug: national-australia-bank-reversal-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: The SearchTransactions API from National Australia Bank, for searchtransactions.
  name: National Australia Bank Search Transactions API
  phrasing_intents:
  - id: createSearch
    intent: Create a search request
    question: How do I run a search across transactions and save it for later?
  - id: getSearch
    intent: Get a search's results
    question: How do I fetch the results of a search I already ran?
  phrasing_ops: 2
  slug: national-australia-bank-searchtransactions-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: The SecureFileShare API from National Australia Bank, for securefileshare.
  name: National Australia Bank Secure File Share API
  phrasing_intents:
  - id: getFileDetail
    intent: List files in the secure file share
    question: Which files were uploaded to the secure file share between two dates?
  - id: getFile
    intent: Download a file from the secure file share
    question: How do I download a file from the secure file share?
  phrasing_ops: 2
  slug: national-australia-bank-securefileshare-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: Create and manage Recurring Subscriptions. You have option to link subscription to plan or create independent subscriptions.
  name: National Australia Bank Subscriptions API
  phrasing_intents:
  - id: createSubscription
    intent: Create a recurring billing subscription
    question: How do I set up a subscription that bills a customer automatically?
  - id: getAllSubscriptions
    intent: List recurring billing subscriptions
    question: Which subscriptions are active or paused for a customer?
  - id: getSubscription
    intent: Get a subscription
    question: What are the details of a specific subscription?
  - id: updateSubscription
    intent: Update a subscription
    question: How do I change the plan on a subscription?
  - id: cancelSubscription
    intent: Cancel a subscription
    question: How do I cancel a subscription so it stops billing?
  - id: suspendSubscription
    intent: Suspend a subscription
    question: Can I pause a subscription temporarily without canceling it?
  - id: activateSubscription
    intent: Reactivate a suspended subscription
    question: How do I bring a suspended subscription back to life?
  - id: getSubscriptionCode
    intent: Get a new subscription code
    question: How do I generate a unique subscription code for a customer?
  phrasing_ops: 10
  slug: national-australia-bank-subscriptions-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: Create a Follow-On Subscription from an already existing successful Transaction. You have option to link subscription to plan or create independent subscriptions.
  name: National Australia Bank Subscriptions Follow-Ons API
  phrasing_intents:
  - id: getFollowOnSubscription
    intent: Get a follow-on subscription
    question: What are the details of a subscription being created from a successful transaction?
  - id: createFollowOnSubscription
    intent: Create a follow-on subscription
    question: How do I create a subscription from a successful transaction?
  phrasing_ops: 2
  slug: national-australia-bank-subscriptions-follow-ons-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: tax calculation service
  name: National Australia Bank Taxes API
  phrasing_intents:
  - id: calculateTax
    intent: Calculate sales tax or VAT for an order
    question: How do I calculate the sales tax on an order I'm about to charge?
  - id: voidTax
    intent: Void a committed tax calculation
    question: Can I cancel a tax calculation I committed by mistake?
  phrasing_ops: 2
  slug: national-australia-bank-taxes-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: An orchestration resource used to combine multiple API calls into a single request.
  name: National Australia Bank Tokenize API
  phrasing_intents:
  - id: tokenize
    intent: Create TMS tokens in one request
    question: Can I create a customer, payment instrument and shipping address token in one call?
  phrasing_ops: 1
  slug: national-australia-bank-tokenize-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: Query the status and details of payouts transactions.
  name: National Australia Bank Transaction Query API
  phrasing_intents:
  - id: createQueryApi
    intent: Query a payout transaction
    question: Has my pull funds payout been processed?
  phrasing_ops: 1
  slug: national-australia-bank-transaction-query-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: Get a list of batch files or details of Individual file processed through the Offline Transaction Submission Services.
  name: National Australia Bank Transaction Batches API
  phrasing_intents:
  - id: getTransactionBatches
    intent: List batch files ready for settlement
    question: Which batch files are ready to settle between two dates?
  - id: getTransactionBatchId
    intent: Get a settlement batch
    question: What is the status of a particular settlement batch?
  - id: getTransactionBatchDetails
    intent: Get transaction details for a batch
    question: Which transactions in a batch were rejected?
  phrasing_ops: 3
  slug: national-australia-bank-transactionbatches-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: The TransactionDetails API from National Australia Bank, for transactiondetails.
  name: National Australia Bank Transaction Details API
  phrasing_intents:
  - id: getTransaction
    intent: Get a transaction's details
    question: How do I look up a transaction by its request ID?
  phrasing_ops: 1
  slug: national-australia-bank-transactiondetails-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: The Transient Token Data v2 API from National Australia Bank, for transient token data v2.
  name: National Australia Bank Transient Token Data v2 API
  phrasing_intents:
  - id: getTransactionForTransientToken
    intent: Get data behind a transient token
    question: What details were captured against a transient token from Unified Checkout?
  - id: getTransactionForTransientTokenJTI
    intent: Get flex v2 transient token data
    question: How do I look up a flex v2 transient token by its jti claim?
  - id: getPaymentCredentialsForTransientToken
    intent: Get the payment credentials behind a token
    question: Can I retrieve the actual payment credentials a customer entered in Unified Checkout?
  phrasing_ops: 3
  slug: national-australia-bank-transient-token-data-v2-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: 'Enables UCP Agent to securely initiate and route transactions using network tokenization, while establishing verifiable identity and intent signals. This allows merchants and infrastructure providers '
  name: National Australia Bank UCP Checkout API
  phrasing_intents:
  - id: ucpCreateCheckoutSession
    intent: Create a Universal Commerce Protocol checkout session
    question: How do I start a Universal Commerce Protocol checkout session?
  - id: ucpGetCheckoutSession
    intent: Get a Universal Commerce Protocol checkout session
    question: What is the current state of my UCP checkout session?
  - id: ucpUpdateCheckoutSession
    intent: Update a Universal Commerce Protocol checkout session
    question: Can I change the quantity of an item in a UCP session?
  - id: ucpCompleteCheckout
    intent: Complete a Universal Commerce Protocol checkout session
    question: How do I finalize a Universal Commerce Protocol checkout session?
  - id: ucpCancelCheckout
    intent: Cancel a Universal Commerce Protocol checkout session
    question: Can I cancel a UCP checkout session before the customer pays?
  phrasing_ops: 5
  slug: national-australia-bank-ucp-checkout-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: The Unified Checkout Capture Context API from National Australia Bank, for unified checkout capture context.
  name: National Australia Bank Unified Checkout Capture Context API
  phrasing_intents:
  - id: generateUnifiedCheckoutCaptureContext
    intent: Generate a capture context for Unified Checkout
    question: How do I get a capture context for a digital checkout button?
  phrasing_ops: 1
  slug: national-australia-bank-unified-checkout-capture-context-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: The Unified Checkout V1 Capture Context API from National Australia Bank, for unified checkout v1 capture context.
  name: National Australia Bank Unified Checkout V1 Capture Context API
  phrasing_intents:
  - id: generateUnifiedCheckoutV1CaptureContext
    intent: Generate a Unified Checkout capture context
    question: How do I get a capture context for a Unified Checkout session?
  phrasing_ops: 1
  slug: national-australia-bank-unified-checkout-v1-capture-context-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: The User Management API from National Australia Bank, for user management.
  name: National Australia Bank User Management API
  phrasing_intents:
  - id: getUsers
    intent: Get a user's details (deprecated)
    question: How do I look up a user's details with the deprecated user endpoint?
  phrasing_ops: 1
  slug: national-australia-bank-user-management-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: The UserManagementSearch API from National Australia Bank, for usermanagementsearch.
  name: National Australia Bank User Management Search API
  phrasing_intents:
  - id: searchUsers
    intent: Search user information
    question: How do I find a user by name in the user management system?
  phrasing_ops: 1
  slug: national-australia-bank-usermanagementsearch-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: The Verification API from National Australia Bank, for verification.
  name: National Australia Bank Verification API
  phrasing_intents:
  - id: verifyCustomerAddress
    intent: Verify a customer's address
    question: Is the billing address on file for this customer valid?
  - id: validateExportCompliance
    intent: Check export compliance against watch lists
    question: Is this customer on any export watch lists?
  phrasing_ops: 2
  slug: national-australia-bank-verification-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: REST API for Visa Protect Risk Insights — Transaction Risk Scoring and Transaction Risk Labeling
  name: National Australia Bank Visa Protect Risk Insights API
  phrasing_intents:
  - id: submitVpri
    intent: Get Visa Protect risk insights for a transaction
    question: Can I get a real-time risk score for a Visa transaction before deciding?
  phrasing_ops: 1
  slug: national-australia-bank-visa-protect-risk-insights-api
- baseURL: https://apitest.cybersource.com/
  baseurl_source: declared
  description: A void cancels a payment or capture. A transaction can be voided only when CyberSource has not already submitted the capture to your processor. You cannot undo a void.
  name: National Australia Bank Void API
  phrasing_intents:
  - id: voidPayment
    intent: Void a payment that was authorized and captured together
    question: Can I cancel a payment that was authorized and captured in one step?
  - id: voidCapture
    intent: Void a capture made separately from a payment
    question: Can I reverse a capture I took on a payment without voiding the original payment?
  - id: voidRefund
    intent: Void a refund that was issued
    question: Can I cancel a refund I already issued?
  - id: voidCredit
    intent: Void a credit that was issued
    question: Can I cancel a credit I issued to a cardholder?
  - id: mitVoid
    intent: Void a transaction that timed out
    question: Can I reverse a payment, capture, refund or credit that timed out?
  phrasing_ops: 5
  slug: national-australia-bank-void-api
artifact_total: 108
collections:
- collection_type: open
  name: CDR Banking Banking Account Balances API
  slug: open-national-australia-bank-banking-account-balances-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Direct Debits API
  slug: open-national-australia-bank-banking-account-direct-debits-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Scheduled Payments API
  slug: open-national-australia-bank-banking-account-scheduled-payments-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Account Transactions API
  slug: open-national-australia-bank-banking-account-transactions-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Accounts API
  slug: open-national-australia-bank-banking-accounts-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Payees API
  slug: open-national-australia-bank-banking-payees-api
- collection_type: open
  name: CDR Banking Banking Account Balances Banking Products API
  slug: open-national-australia-bank-banking-products-api
common:
- group: commercial
  href: https://artifacts.apis.io/national-australia-bank/plans/national-australia-bank-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/national-australia-bank-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/national-australia-bank/components/national-australia-bank-components.yml
  title: ''
  type: Components
  url: components/national-australia-bank-components.yml
- group: design
  href: https://artifacts.apis.io/national-australia-bank/conventions/national-australia-bank-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/national-australia-bank-conventions.yml
- group: operate
  href: https://artifacts.apis.io/national-australia-bank/lifecycle/national-australia-bank-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/national-australia-bank-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/national-australia-bank/errors/national-australia-bank-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/national-australia-bank-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/national-australia-bank/errors/national-australia-bank-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/national-australia-bank-problem-types.yml
- group: other
  href: https://artifacts.apis.io/national-australia-bank/overlays/national-australia-bank-banking-account-balances-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/national-australia-bank-banking-account-balances-overlay.yaml
- group: build
  href: https://artifacts.apis.io/national-australia-bank/mcp/national-australia-bank-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/national-australia-bank-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/national-australia-bank/mcp/national-australia-bank-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/national-australia-bank-mcp.yml
- group: other
  href: https://artifacts.apis.io/national-australia-bank/hosts/national-australia-bank-hosts.yml
  title: ''
  type: Hosts
  url: hosts/national-australia-bank-hosts.yml
- group: build
  href: https://artifacts.apis.io/national-australia-bank/integrations/national-australia-bank-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/national-australia-bank-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/national-australia-bank/vendors/national-australia-bank-vendors.yml
  title: ''
  type: Vendors
  url: vendors/national-australia-bank-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.nab.com.au/news
- group: start
  title: ''
  type: Login
  url: https://ib.nab.com.au/login
- group: other
  title: ''
  type: Leadership
  url: https://www.nab.com.au/about-us/nab-ventures/team
- group: company
  title: ''
  type: Blog
  url: https://www.nab.com.au/news
- group: other
  href: https://artifacts.apis.io/national-australia-bank/capabilities/national-australia-bank-capability-edges.yml
  title: National Australia Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/national-australia-bank-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/national-australia-bank/security/national-australia-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/national-australia-bank-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nab.com.au/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.nab.com.au/
- group: start
  title: ''
  type: Portal
  url: https://nabgateway-developer.nab.com.au/
- group: docs
  title: ''
  type: Documentation
  url: https://nabgateway-developer.nab.com.au/api/developer-guides.html
- group: docs
  title: NAB Open Banking (CDR) data sharing
  type: Documentation
  url: https://www.nab.com.au/customer-notices/open-banking
- group: docs
  title: ''
  type: APIReference
  url: https://nabgateway-developer.nab.com.au/api-reference-assets/index.html
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/national-australia-bank
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nab.com.au/common/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://nabgateway-developer.nab.com.au/hello-world.html
- group: operate
  title: ''
  type: Support
  url: https://nabgateway-developer.nab.com.au/support/contact-us.html
- group: operate
  title: ''
  type: FAQ
  url: https://nabgateway-developer.nab.com.au/support/faqs.html
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.nab.com.au/help-support
- group: operate
  title: ''
  type: Contact
  url: https://www.nab.com.au/contact-us
- group: company
  title: ''
  type: Careers
  url: https://www.nab.com.au/about-us/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nab.com.au/content/dam/nabrwd/documents/terms-and-conditions/services/nab-use-of-apis-developer-terms.pdf
- group: auth
  href: https://artifacts.apis.io/national-australia-bank/authentication/national-australia-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/national-australia-bank-authentication.yml
- group: other
  href: https://artifacts.apis.io/national-australia-bank/well-known/national-australia-bank-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/national-australia-bank-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/national-australia-bank/scopes/national-australia-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/national-australia-bank-scopes.yml
- group: agent
  href: https://artifacts.apis.io/national-australia-bank/well-known/national-australia-bank-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/national-australia-bank-well-known.yml
- group: design
  href: https://artifacts.apis.io/national-australia-bank/conventions/national-australia-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/national-australia-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/national-australia-bank/errors/national-australia-bank-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/national-australia-bank-error-codes.yml
- group: design
  href: https://artifacts.apis.io/national-australia-bank/conformance/national-australia-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/national-australia-bank-conformance.yml
- group: design
  href: https://artifacts.apis.io/national-australia-bank/lifecycle/national-australia-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/national-australia-bank-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/national-australia-bank/data-model/national-australia-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/national-australia-bank-data-model.yml
- group: agent
  href: https://artifacts.apis.io/national-australia-bank/mcp/national-australia-bank-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/national-australia-bank-mcp.yml
- group: agent
  href: https://artifacts.apis.io/national-australia-bank/llms/national-australia-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/national-australia-bank-llms.txt
- group: agent
  href: https://artifacts.apis.io/national-australia-bank/skills/national-australia-bank-browse-products.md
  title: ''
  type: AgentSkill
  url: skills/national-australia-bank-browse-products.md
- group: auth
  href: https://artifacts.apis.io/national-australia-bank/security/national-australia-bank-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/national-australia-bank-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.nab.com.au/about-us/security
- group: start
  href: https://artifacts.apis.io/national-australia-bank/sandbox/national-australia-bank-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/national-australia-bank-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/national-australia-bank/terms/national-australia-bank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/national-australia-bank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/national-australia-bank/privacy/national-australia-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/national-australia-bank-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/national-australia-bank/eligibility/national-australia-bank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/national-australia-bank-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/national-australia-bank/data-license/national-australia-bank-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/national-australia-bank-data-license.yml
created: '2026-07-20'
description: National Australia Bank (NAB) is one of Australia's "Big Four" banks and a major Authorised Deposit-taking Institution (ADI), headquartered in Melbourne and publicly listed on the Australian Securities Exchange (ASX:NAB) - a shareholder-owned institution rather than a customer-owned mutual. NAB serves retail, business, corporate, and institutional customers across Australia and New Zealand. As a regulated ADI, NAB is a mandated data holder under Australia's Consumer Data Right (CDR / Open Banking) and exposes a public, unauthenticated Product Reference Data (PRD) API conforming to the DSB Consumer Data Standards (CDS), alongside its accredited-only consumer data sharing surface and a public developer portal.
finops:
- has_sources: true
  method: derived
  name: National Australia Bank Finops
  primary_unit: ''
  service_category: ''
  slug: national-australia-bank-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/national-australia-bank.png
layout: provider
mcp_servers:
- description: Local (stdio) MCP server requiring an API key; 10 tools listed.
  name: National Australia Bank MCP Server
  slug: visaacceptance-mcp
modified: '2026-10-20'
name: National Australia Bank
nav: Providers
network: true
overview: 'National Australia Bank publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 88 APIs, including (NAB) Gateway Payments API, Banking Account Balances API, Banking Account Direct Debits API, and 85 more. Tagged areas include Finance, Banks, Open Banking, CDR, and Consumer Banking.


  The National Australia Bank catalog on APIs.io includes 1 Spectral governance ruleset.


  National Australia Bank''s developer surface includes engineering blog, developer portal, documentation, API reference, getting-started guide, support, FAQ, and 45 more developer resources.'
plans:
- name: National Australia Bank Plans Pricing
  plan_count: 2
  slug: national-australia-bank-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: National Australia Bank Rate Limits
  slug: national-australia-bank-rate-limits
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: National Australia Bank API Rules
  rule_count: 35
  severity_counts:
    error: 22
    hint: 0
    info: 1
    warn: 12
  slug: national-australia-bank-rules
scopes:
- name: National Australia Bank Scopes
  scope_count: 11
  slug: national-australia-bank-scopes
  summary_line: 11 scopes · authorizationCode/clientCredentials/refreshToken
score:
  band: developing
  composite: 51.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.32
      facet: regulatory
      mean: 20.4
      score: 49.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.98
  coverage:
    artifact_dirs: 41
    catalog_earned: 44.5
    catalog_earned_first_party: 8.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 55.3
    developer_ergonomics: 55.2
    discoverability: 66.7
    operational_transparency: 16.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 51.0
  provenance:
    conformance: derived
    contracts:
      callable: 90.9
      derived: 0
      marker_coverage: 0.0
      total: 88
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: AU
      standard: consumer-data-standards
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 49.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/national-australia-bank/national-australia-bank-2026-07-21T114739.png
security:
- kind: authentication
  name: National Australia Bank Authentication
  slug: national-australia-bank-authentication
  summary_line: none/oauth2/openIdConnect/mutualTLS · 4 schemes
- kind: domain-security
  name: National Australia Bank Domain Security
  slug: national-australia-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: National Australia Bank Vulnerability Disclosure
  slug: national-australia-bank-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 4
skills:
- name: national-australia-bank-browse-products
  slug: national-australia-bank-browse-products
  url: https://artifacts.apis.io/national-australia-bank/skills/national-australia-bank-browse-products.md
- name: national-australia-bank-gateway-accept-payment
  slug: national-australia-bank-gateway-accept-payment
  url: https://artifacts.apis.io/national-australia-bank/skills/national-australia-bank-gateway-accept-payment.md
- name: national-australia-bank-gateway-invoices-and-pay-by-link
  slug: national-australia-bank-gateway-invoices-and-pay-by-link
  url: https://artifacts.apis.io/national-australia-bank/skills/national-australia-bank-gateway-invoices-and-pay-by-link.md
- name: national-australia-bank-read-consented-account-data
  slug: national-australia-bank-read-consented-account-data
  url: https://artifacts.apis.io/national-australia-bank/skills/national-australia-bank-read-consented-account-data.md
slug: national-australia-bank
tags:
- Finance
- Banks
- Open Banking
- CDR
- Consumer Banking
- Australia
- Product Reference Data
- ADI
website: https://www.nab.com.au/
---
