---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 87
  human_in_the_loop: 1
  name: JPMorgan Chase Agentic Access
  operation_count: 185
  slug: jp-morgan-chase-agentic-access
  summary_line: 185 operations · 87 acting · 1 human-in-the-loop
api_count: 22
apis:
- baseURL: https://api.payments.jpmorgan.com/trust-safety/v1
  baseurl_source: contract
  description: Notification API enables merchants to subscribe to and receive notifications in real-time.
  name: Notifications API
  phrasing_intents:
  - id: v1GetNotificationByNotificationId
    intent: Get one notification by ID
    question: How do I fetch a single notification when I have its ID?
  - id: v1SubscriptionsTypeGet
    intent: List notification event types for subscriptions
    question: Which notification event types can I subscribe to?
  - id: v1GetNotification
    intent: List notifications in a date range
    question: How do I pull all notifications sent to an entity within a date range?
  - id: getPublicKeys
    intent: Get the JWK public key for signature verification
    question: Where do I get the public keys to verify webhook signatures?
  phrasing_ops: 4
  slug: notifications-api
- baseURL: https://api.payments.jpmorgan.com/embedded/v2
  baseurl_source: declared
  description: Manage your accounts programmatically. Create new accounts, retrieve details and balances, and organize all your client accounts in one place. This allows you to automate account operations and keep y
  name: Accounts API
  phrasing_intents:
  - id: postAccountsV2
    intent: Create an account for a client
    question: How do I open a new account for a client through the API?
  - id: getAccountsV2
    intent: Look up an account by ID
    question: What are the details of a specific account?
  - id: manageAccountsV2
    intent: Change an account's state or limits
    question: How do I close an account?
  - id: getAccountBalance
    intent: Get an account's balance
    question: What is the current balance of an account?
  phrasing_ops: 4
  slug: accounts-api
- baseURL: https://api.payments.jpmorgan.com/embedded/v1
  baseurl_source: declared
  description: Streamline how you set up, manage, and verify payees by creating, updating, listing, and validating recipients for your payment transactions. This helps keep your payment workflows organized and secur
  name: Recipients API
  phrasing_intents:
  - id: getAllRecipients
    intent: List recipients
    question: Which payees have I set up for my payments?
  - id: createRecipient
    intent: Create a recipient
    question: How do I add a new payee for ACH payments?
  - id: getRecipient
    intent: Get a recipient
    question: What bank account details are on file for a recipient?
  - id: amendRecipient
    intent: Update a recipient
    question: How do I change a recipient's bank account details?
  - id: recipientsVerification
    intent: Send microdeposits to verify a recipient
    question: How do I verify a recipient's account by sending microdeposits?
  phrasing_ops: 5
  slug: recipients-api
- baseURL: https://api.payments.jpmorgan.com/embedded/v1
  baseurl_source: declared
  description: Set up and manage webhook subscriptions to receive real-time notifications about key events, like transactions, account changes, or client onboarding, directly to your platform, so you can automate wo
  name: Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List my webhook subscriptions
    question: Which webhook subscriptions have I set up?
  - id: createWebhook
    intent: Subscribe to webhook events
    question: How do I start receiving webhook notifications for events?
  - id: getWebhook
    intent: Get a webhook subscription
    question: What events does a specific webhook subscription cover?
  - id: updateWebhook
    intent: Update a webhook subscription
    question: Can I pause a webhook subscription without deleting it?
  phrasing_ops: 4
  slug: webhooks-api
- baseURL: https://api-ms.payments.jpmorgan.com/api/v2
  baseurl_source: contract
  description: Create, track, and manage payments, such as ACH, wire, and real-time transfers, while easily filtering and retrieving transaction details by type, status, account, or date. This lets you automate fund
  name: Transactions API
  phrasing_intents:
  - id: postWalletDecryptions
    intent: Decrypt a wallet encrypted bundle
    question: How do I get the payment details from an encrypted Apple Pay or Google Pay bundle?
  - id: createTransactionV2
    intent: Create a payment transaction
    question: How do I send a wire payment from my account?
  - id: getTransactionV2
    intent: Get a transaction
    question: What are the details of a specific transaction?
  phrasing_ops: 3
  slug: transactions-api
- baseURL: https://api.payments.jpmorgan.com/onboarding/v1
  baseurl_source: contract
  description: Manage your documents programmatically. Generate new documents and retrieve documents relevant to your accounts. This allows you to obtain important documentation with ease.
  name: Documents API
  phrasing_intents:
  - id: smbdo-uploadDocument
    intent: Upload a document
    question: How do I attach a file and metadata for a document?
  - id: smbdo-getAllDocumentDetails
    intent: List document details
    question: Which documents have been uploaded for a client?
  - id: smbdo-getDocumentDetail
    intent: Get a document's details
    question: What are the details of a specific document?
  - id: smbdo-downloadDocument
    intent: Download a document
    question: How do I download a document by its ID?
  phrasing_ops: 4
  slug: documents-api
- baseURL: https://api.payments.jpmorgan.com/fdx/v6
  baseurl_source: contract
  description: To retrieve the account details
  name: JPMorgan Chase Account Information API
  phrasing_intents:
  - id: searchForAccounts
    intent: Search the customer's accounts
    question: Which checking, savings and money market accounts does the customer consent to share?
  - id: getAccount
    intent: Get full details for one account
    question: What are the full details of a single account?
  phrasing_ops: 2
  slug: jp-morgan-chase-account-information-api
- baseURL: https://api.payments.jpmorgan.com/embedded/v2
  baseurl_source: contract
  description: Add, Remove restrictions on the accounts.
  name: JPMorgan Chase Account Restrictions API
  phrasing_intents:
  - id: addAccountRestriction
    intent: Restrict an account from debits
    question: How do I stop a customer's account from making debit transactions?
  - id: removeAccountRestriction
    intent: Remove a restriction from an account
    question: How do I lift a restriction I placed on an account?
  phrasing_ops: 2
  slug: jp-morgan-chase-account-restrictions-api
- baseURL: https://api.payments.jpmorgan.com/paybybank/v2
  baseurl_source: contract
  description: Account Information - Services
  name: JPMorgan Chase Account Services API
  phrasing_intents:
  - id: getAccounts
    intent: Get a report of linked bank accounts
    question: Which bank accounts have I given consent to share?
  - id: getAccountBalances
    intent: Get balances for linked bank accounts
    question: What are the current balances of my linked accounts?
  - id: getAccountTransactions
    intent: Get transaction history for linked bank accounts
    question: Where can I see the transaction history of my linked accounts?
  - id: getAccountSummaries
    intent: Get account information with a view
    question: Can I get a summary of my linked bank accounts with a specific view?
  phrasing_ops: 4
  slug: jp-morgan-chase-account-services-api
- baseURL: https://api.payments.jpmorgan.com/fdx/v6
  baseurl_source: contract
  description: The Account Statements API from JPMorgan Chase — 2 operation(s) for account statements.
  name: JPMorgan Chase Account Statements API
  phrasing_intents:
  - id: searchForAccountStatements
    intent: List account statements
    question: How do I get the statements for a business account?
  - id: getAccountStatement
    intent: Download an account statement as PDF
    question: How do I download a statement as a PDF?
  phrasing_ops: 2
  slug: jp-morgan-chase-account-statements-api
- baseURL: https://api.payments.jpmorgan.com/fdx/v6
  baseurl_source: contract
  description: The Account Transactions API from JPMorgan Chase — 1 operation(s) for account transactions.
  name: JPMorgan Chase Account Transactions API
  phrasing_intents:
  - id: searchForAccountTransactions
    intent: Search an account's transactions
    question: How do I pull all transactions for a business checking account between two dates?
  phrasing_ops: 1
  slug: jp-morgan-chase-account-transactions-api
- baseURL: https://api-ms.payments.jpmorgan.com/api/v1
  baseurl_source: contract
  description: Request updates to an account.
  name: JPMorgan Chase Account Updates API
  phrasing_intents:
  - id: postAccountUpdates
    intent: Request an account number update
    question: How do I get a cardholder's new account number after a replacement card?
  - id: getAccountUpdatesByAccountIdentifier
    intent: Get an account update request
    question: Did my account update request succeed?
  phrasing_ops: 2
  slug: jp-morgan-chase-account-updates-api
- baseURL: https://apigateway.jpmorgan.com/tsapi/v2
  baseurl_source: contract
  description: API to validate accounts
  name: JPMorgan Chase Account Validation API
  phrasing_intents:
  - id: accountValidation
    intent: Validate an account
    question: How do I confirm an account number and routing number are valid?
  phrasing_ops: 1
  slug: jp-morgan-chase-account-validation-api
- baseURL: https://profiles-api.merchant.jpmorgan.com/api/v2/mmp
  baseurl_source: contract
  description: Addresses API
  name: JPMorgan Chase Addresses API
  phrasing_intents:
  - id: v1PostConsumerProfilesAddresses
    intent: Add an address to a consumer profile
    question: How do I add a home or work address to a customer's profile?
  - id: v1PatchConsumerProfilesAddressesId
    intent: Update an address on a consumer profile
    question: How do I correct the zip code on an existing address?
  - id: v1DeleteConsumerProfilesAddressesId
    intent: Remove an address from a consumer profile
    question: Can I remove one address from a consumer profile?
  phrasing_ops: 3
  slug: jp-morgan-chase-addresses-api
- baseURL: https://apigateway.jpmorgan.com/tsapi/v1
  baseurl_source: contract
  description: The AIS API from JPMorgan Chase — 6 operation(s) for ais.
  name: JPMorgan Chase AIS API
  phrasing_intents:
  - id: retrieveAISProviders
    intent: List ASPSPs available for account info
    question: Which ASPSPs can I access account information from in a given country?
  - id: createAccountConsents
    intent: Request consent to access a bank account
    question: How do I get a customer's consent to read their bank account data?
  - id: createAuthorization
    intent: Submit the bank's authorization token
    question: What do I send to J.P. Morgan after the customer approves data sharing with their bank?
  - id: retrieveAccountInfo
    intent: Get a customer's bank account details
    question: What accounts does a customer have at their bank?
  - id: retrieveTransactions
    intent: Get a customer's transaction history
    question: How do I pull a customer's transaction history from their bank?
  - id: retrieveAccountHolderInfo
    intent: Get a payer's name and account details (deprecated)
    question: Can I still retrieve the account holder's name and address for Pay by Bank?
  phrasing_ops: 6
  slug: jp-morgan-chase-ais-api
- baseURL: https://api-ms.payments.jpmorgan.com/api/v2
  baseurl_source: contract
  description: Authentication
  name: JPMorgan Chase Authentication API
  phrasing_intents:
  - id: V2SuthenticationPost
    intent: Prepare a 3D Secure authentication
    question: How do I start a 3D Secure authentication for a cardholder?
  - id: V2SuthenticationByIdPost
    intent: Complete a 3D Secure authentication
    question: How do I send the cardholder's authentication response after they finish 3D Secure?
  - id: V2SuthenticationByIdGet
    intent: Retrieve a 3D Secure authentication
    question: Has the cardholder finished the 3D Secure authentication I prepared?
  phrasing_ops: 3
  slug: jp-morgan-chase-authentication-api
- baseURL: https://api.payments.jpmorgan.com/account/v2
  baseurl_source: contract
  description: Balance Information
  name: JPMorgan Chase Balances API
  phrasing_intents:
  - id: getAccountsBalances
    intent: Get current balances for all eligible accounts
    question: What is the current balance of every eligible account I have?
  - id: inquireAccountsBalances
    intent: Get historical balances for specific accounts
    question: Can I pull a month's worth of daily balances for certain accounts?
  phrasing_ops: 2
  slug: jp-morgan-chase-balances-api
- baseURL: https://profiles-api.merchant.jpmorgan.com/api/v2/mmp
  baseurl_source: contract
  description: The Bulk Import API from JPMorgan Chase — 1 operation(s) for bulk import.
  name: JPMorgan Chase Bulk Import API
  phrasing_intents:
  - id: v1GetBulkImportFileStatus
    intent: Check the status of a bulk import file
    question: Has my bulk import file been processed yet?
  phrasing_ops: 1
  slug: jp-morgan-chase-bulk-import-api
- baseURL: https://api.merchant.jpmorgan.com/payments/v1
  baseurl_source: contract
  description: Bulk Key Management
  name: JPMorgan Chase Bulk Key Management API
  phrasing_intents:
  - id: v1BulkTokenKeyManagementPost
    intent: Submit a public key for bulk tokenization
    question: How does a merchant submit its public key for bulk tokenization?
  - id: v1BulkTokenKeyManagementGet
    intent: Request the public key for bulk tokenization
    question: How does a merchant get the public key needed for bulk tokenization?
  phrasing_ops: 2
  slug: jp-morgan-chase-bulk-key-management-api
- baseURL: https://api.merchant.jpmorgan.com/payments/v1
  baseurl_source: contract
  description: Bulk Token Operation.
  name: JPMorgan Chase Bulk Operation API
  phrasing_intents:
  - id: v1BulkTokenPost
    intent: Upload a bulk file of token requests
    question: How do I upload a batch of card tokenization requests?
  - id: v1BulkTokenByIdGet
    intent: Check the status of a bulk file
    question: Has my bulk token request file been processed yet?
  - id: v1BulkTokenDownloadGet
    intent: Download the results of a bulk file
    question: Where do I download the results of a bulk token request?
  phrasing_ops: 3
  slug: jp-morgan-chase-bulk-operation-api
- baseURL: https://merchant-api.checkout.merchant.jpmorgan.com/v1
  baseurl_source: contract
  description: Operations related to setting up and managing checkout sessions.
  name: JPMorgan Chase Checkout Intent API
  phrasing_intents:
  - id: postCheckoutIntent
    intent: Start a checkout session
    question: How do I start a checkout session for a consumer?
  phrasing_ops: 1
  slug: jp-morgan-chase-checkout-intent-api
- baseURL: https://api.payments.jpmorgan.com/onboarding/v1
  baseurl_source: declared
  description: Onboard and manage clients.
  name: JPMorgan Chase Clients API
  phrasing_intents:
  - id: smbdo-listClients
    intent: List clients on the platform
    question: Which clients are associated with my platform?
  - id: smbdo-postClients
    intent: Create a client
    question: How do I onboard a new client?
  - id: smbdo-getClient
    intent: Get a client's details
    question: What details are stored for a client?
  - id: smbdo-updateClientLegacy
    intent: Update a client (legacy POST)
    question: Can I still update a client with a POST request?
  - id: smbdo-updateClient
    intent: Update a client with a PATCH request
    question: How do I patch a client's products or parties?
  - id: smbdo-postClientVerifications
    intent: Verify a client
    question: How do I run identity verifications on a client?
  phrasing_ops: 6
  slug: jp-morgan-chase-clients-api
- baseURL: https://profiles-api.merchant.jpmorgan.com/api/v2/mmp
  baseurl_source: contract
  description: Communication Update
  name: JPMorgan Chase Communication API
  phrasing_intents:
  - id: v1PostConsumerCommunication
    intent: Add a communication to a consumer profile
    question: How do I add a phone number to a customer's profile?
  - id: v1PatchConsumerCommunicationDefaultById
    intent: Make a communication the default on a profile
    question: How do I make a phone number the default contact method for a customer?
  - id: v1PatchConsumerCommunicationById
    intent: Update a communication on a consumer profile
    question: How do I change an existing phone number on a customer's profile?
  - id: v1DeleteConsumerCommunicationById
    intent: Delete a communication from a consumer profile
    question: How do I remove an outdated phone number from a customer's profile?
  phrasing_ops: 4
  slug: jp-morgan-chase-communication-api
- baseURL: https://apigateway.jpmorgan.com/tsapi/paybybank/v2
  baseurl_source: contract
  description: Pay By Bank - Connectivity
  name: JPMorgan Chase Connectivity API
  phrasing_intents:
  - id: getProviders
    intent: List payment providers in a market
    question: Which payment providers are available in a given market?
  phrasing_ops: 1
  slug: jp-morgan-chase-connectivity-api
- baseURL: https://api.payments.jpmorgan.com/paybybank/v2
  baseurl_source: contract
  description: Account Information - Consents
  name: JPMorgan Chase Consents API
  phrasing_intents:
  - id: initiateConsent
    intent: Start a consent journey for account data access
    question: How do I get a user's consent to access their bank account data?
  - id: getConsentStatus
    intent: Check a consent's status
    question: Has the user granted consent yet?
  - id: revokeConsent
    intent: Revoke a consent
    question: How do I revoke a consent that was granted for continuous access?
  - id: renewConsent
    intent: Renew a consent
    question: How do I prompt a user to continue granting access to their data?
  phrasing_ops: 4
  slug: jp-morgan-chase-consents-api
- baseURL: https://profiles-api.merchant.jpmorgan.com/api/v2/mmp
  baseurl_source: contract
  description: Consumer Profiles API
  name: JPMorgan Chase Consumer Profiles API
  phrasing_intents:
  - id: v1PostConsumerProfiles
    intent: Create a consumer profile
    question: How do I store a new customer's profile with their card on file?
  - id: v1PatchConsumerProfiles
    intent: Update a consumer profile
    question: How do I change a customer's profile status or addresses?
  - id: v1GetConsumerProfiles
    intent: Retrieve a consumer profile
    question: How do I look up a customer's profile by its ID?
  - id: v1DeleteConsumerProfiles
    intent: Delete a consumer profile
    question: How do I remove a customer's profile from my system?
  phrasing_ops: 4
  slug: jp-morgan-chase-consumer-profiles-api
- baseURL: https://api.merchant.jpmorgan.com/payments/v1
  baseurl_source: contract
  description: Request cryptograms for a token.
  name: JPMorgan Chase Cryptograms Request API
  phrasing_intents:
  - id: v1CreateCryptogram
    intent: Request a cryptogram for a network token
    question: How do I get a cryptogram for a Mastercard or Visa token?
  phrasing_ops: 1
  slug: jp-morgan-chase-cryptograms-request-api
- baseURL: https://api.payments.jpmorgan.com/commerce/v1
  baseurl_source: contract
  description: Operations for executing actions on disputes, such as challenging, accepting, and fulfilling requests.
  name: JPMorgan Chase Disputes Actions API
  phrasing_intents:
  - id: challengeDispute
    intent: Challenge a chargeback dispute
    question: How do I fight a chargeback by submitting evidence?
  - id: fulfillDispute
    intent: Fulfill a retrieval request dispute
    question: How do I respond to a retrieval request with evidence?
  - id: acceptDispute
    intent: Accept a chargeback dispute
    question: How do I accept a chargeback and take liability?
  phrasing_ops: 3
  slug: jp-morgan-chase-disputes-actions-api
- baseURL: https://api.payments.jpmorgan.com/commerce/v1
  baseurl_source: contract
  description: Operations for fetching dispute-related data, such as list of disputes, details, status, and issuer documents
  name: JPMorgan Chase Disputes Data Retrieval API
  phrasing_intents:
  - id: fetchDisputes
    intent: List chargebacks and retrieval requests
    question: How do I list all chargebacks and retrieval requests for my merchants?
  - id: getDisputeDetails
    intent: Get details of one dispute
    question: What are the details of a specific chargeback?
  - id: fetchDisputeStatuses
    intent: Check the status of several disputes
    question: How do I check the status of a batch of disputes at once?
  - id: getDisputeDocuments
    intent: List documents attached to a dispute
    question: Where do I find the issuer documents for a chargeback?
  phrasing_ops: 4
  slug: jp-morgan-chase-disputes-data-retrieval-api
- baseURL: https://api.payments.jpmorgan.com/onboarding/v1
  baseurl_source: declared
  description: View details of requests for documents.
  name: JPMorgan Chase Document requests API
  phrasing_intents:
  - id: smbdo-listDocumentRequests
    intent: List document requests
    question: Which documents are still outstanding for a client or party?
  - id: smbdo-getDocumentRequest
    intent: Get a document request
    question: What is the status of a specific document request?
  - id: smbdo-submitDocumentRequest
    intent: Submit a document request
    question: How do I mark a document request as fulfilled?
  phrasing_ops: 3
  slug: jp-morgan-chase-document-requests-api
- baseURL: https://apigateway.jpmorgan.com/tsapi/v2
  baseurl_source: contract
  description: API to validate entities
  name: JPMorgan Chase Entity Validation API
  phrasing_intents:
  - id: entityValidation
    intent: Validate an entity
    question: How do I confirm an individual's or business's identity before onboarding them?
  phrasing_ops: 1
  slug: jp-morgan-chase-entity-validation-api
- baseURL: https://api.payments.jpmorgan.com/commerce/configuration/v1
  baseurl_source: contract
  description: Merchant entity information
  name: JPMorgan Chase Merchant API
  phrasing_intents:
  - id: getMerchantAccount
    intent: Get a merchant account's configuration
    question: What processing status does my merchant account have?
  phrasing_ops: 1
  slug: jp-morgan-chase-merchant-api
- baseURL: https://merchant-api.checkout.merchant.jpmorgan.com/v1
  baseurl_source: contract
  description: Operations related to generating and managing payment links
  name: JPMorgan Chase Merchant Catalog API
  phrasing_intents:
  - id: postCatalogProducts
    intent: Add a product to the merchant catalog
    question: How do I add a product to the catalog so it can be used in payment links?
  phrasing_ops: 1
  slug: jp-morgan-chase-merchant-catalog-api
- baseURL: https://merchant-api.checkout.merchant.jpmorgan.com/v1
  baseurl_source: contract
  description: Operations related to merchant notifications.
  name: JPMorgan Chase Merchant Notification API
  phrasing_intents:
  - id: getCheckoutNotifications
    intent: List checkout notifications for a period
    question: How do I pull all checkout notifications for a date range?
  - id: postCheckoutNotificationsAck
    intent: Acknowledge checkout notifications
    question: How do I acknowledge receipt of checkout notifications?
  - id: getCheckoutNotificationsReceive
    intent: Receive pending checkout notifications
    question: How do I fetch the latest pending checkout notifications?
  phrasing_ops: 3
  slug: jp-morgan-chase-merchant-notification-api
- baseURL: https://api.payments.jpmorgan.com/commerce/configuration/v1
  baseurl_source: contract
  description: The Merchant Onboarding API from JPMorgan Chase — 2 operation(s) for merchant onboarding.
  name: JPMorgan Chase Merchant Onboarding API
  phrasing_intents:
  - id: createMerchantOnboardingReq
    intent: Start a merchant onboarding request
    question: How do I start onboarding a new merchant account?
  - id: updateMerchantOnboardingReq
    intent: Update a merchant onboarding request
    question: How do I add more data to an existing merchant onboarding request?
  - id: getMerchantOnboardingReq
    intent: Get a merchant onboarding request
    question: What data was collected for a merchant onboarding request?
  phrasing_ops: 3
  slug: jp-morgan-chase-merchant-onboarding-api
- baseURL: https://api.payments.jpmorgan.com/fdx/v6
  baseurl_source: contract
  description: The Money Movement API from JPMorgan Chase — 1 operation(s) for money movement.
  name: JPMorgan Chase Money Movement API
  phrasing_intents:
  - id: getAccountPaymentNetworks
    intent: List payment networks an account supports
    question: Which payment networks can my account send or receive money through?
  phrasing_ops: 1
  slug: jp-morgan-chase-money-movement-api
- baseURL: https://api.payments.jpmorgan.com/onboarding/v1
  baseurl_source: declared
  description: Create and manage legal parties.
  name: JPMorgan Chase Party API
  phrasing_intents:
  - id: getAllParties
    intent: List parties
    question: Which parties are on file for a client?
  - id: postParty
    intent: Create a party
    question: How do I add a new client or organization to the onboarding system?
  - id: getParty
    intent: Get a party
    question: What are the details of a specific party?
  - id: updatePartyLegacy
    intent: Update a party (legacy POST)
    question: Can I update a party's details with a legacy POST request?
  - id: updateParty
    intent: Update a party (PATCH)
    question: How do I change a party's email or details with a PATCH request?
  - id: postPartyValidations
    intent: Start validation for a party
    question: How do I kick off validation for a party?
  phrasing_ops: 6
  slug: jp-morgan-chase-party-api
- baseURL: https://api.payments.jpmorgan.com/trust-safety/v1
  baseurl_source: contract
  description: Manage Payment Holds
  name: JPMorgan Chase Payment Holds API
  phrasing_intents:
  - id: getPaymentHolds
    intent: List payment holds
    question: Which payment holds are still pending review?
  - id: getPaymentHoldDetails
    intent: Get a payment hold
    question: What are the details of one payment hold?
  - id: decisionPaymentHold
    intent: Approve or reject a payment hold
    question: How do I approve a single payment hold?
  - id: decisionPaymentHoldsBulk
    intent: Approve or reject many payment holds at once
    question: Can I approve or reject a batch of payment holds in one call?
  phrasing_ops: 4
  slug: jp-morgan-chase-payment-holds-api
- baseURL: https://apigateway.jpmorgan.com/tsapi/v1
  baseurl_source: contract
  description: APIs to retrieve status and details of a payment
  name: JPMorgan Chase Payment Information Retrieval API
  phrasing_intents:
  - id: getPaymentDetails
    intent: Look up a payment's details
    question: What are the full details of a payment I sent?
  - id: getPaymentStatus
    intent: Check a payment's status
    question: Has my payment been settled yet?
  phrasing_ops: 2
  slug: jp-morgan-chase-payment-information-retrieval-api
- baseURL: https://apigateway.jpmorgan.com/tsapi/v1
  baseurl_source: contract
  description: API to initiate a payment
  name: JPMorgan Chase Payment Initiation API
  phrasing_intents:
  - id: initiatePayments
    intent: Initiate a payment
    question: How do I send a payment to a recipient?
  phrasing_ops: 1
  slug: jp-morgan-chase-payment-initiation-api
- baseURL: https://api.payments.jpmorgan.com/receivables/request-to-pay/v1
  baseurl_source: contract
  description: Manage Payment Links
  name: JPMorgan Chase Payment Link API
  phrasing_intents:
  - id: generatePaymentLink
    intent: Generate a payment link
    question: How do I create a shareable payment link for a customer?
  - id: retrievePaymentLinks
    intent: List payment links
    question: Which payment links have been generated in a date range?
  - id: retrievePaymentLink
    intent: Get a payment link
    question: What are the details of one payment link?
  phrasing_ops: 3
  slug: jp-morgan-chase-payment-link-api
- baseURL: https://merchant-api.checkout.merchant.jpmorgan.com/v1
  baseurl_source: contract
  description: Operations related to catalog services
  name: JPMorgan Chase Payment Links API
  phrasing_intents:
  - id: postPaymentLinks
    intent: Create a payment link
    question: How do I create a shareable link for a customer to pay?
  - id: getPaymentLinks
    intent: List payment links
    question: Which payment links have I created?
  - id: patchPaymentLinksByLinkId
    intent: Deactivate a payment link
    question: How do I deactivate a payment link so it can't be paid?
  - id: getPaymentLinksByLinkId
    intent: Get a payment link
    question: What are the details of one payment link?
  phrasing_ops: 4
  slug: jp-morgan-chase-payment-links-api
- baseURL: https://profiles-api.merchant.jpmorgan.com/api/v2/mmp
  baseurl_source: contract
  description: Payment Methods API
  name: JPMorgan Chase Payment Methods API
  phrasing_intents:
  - id: v1PostConsumerProfilesPymt
    intent: Add a payment method to a consumer profile
    question: How do I add a card or bank account to a customer's profile?
  - id: v1PatchConsumerProfilesPymtIdDefault
    intent: Make a payment method the default
    question: How do I make a specific card the default payment method?
  - id: v1PatchConsumerProfilesPymtId
    intent: Update a payment method on a profile
    question: How do I update card details on a customer's profile?
  - id: v1DeleteConsumerProfilesPymtId
    intent: Remove a payment method from a profile
    question: How do I remove a card from a customer's profile?
  - id: v1GetInternalConsumerProfiles
    intent: Check a payment method's 3DS status
    question: Has the 3D Secure check passed for a payment method?
  phrasing_ops: 5
  slug: jp-morgan-chase-payment-methods-api
- baseURL: https://api.payments.jpmorgan.com/receivables/request-to-pay/v1
  baseurl_source: contract
  description: Manage Payment Requests
  name: JPMorgan Chase Payment Request API
  phrasing_intents:
  - id: createPaymentRequest
    intent: Create a payment request with a QR code or link
    question: How do I send a customer a payment request they can pay instantly with a QR code?
  - id: retrievePaymentRequest
    intent: Get one payment request's details
    question: What are the details of a specific payment request?
  - id: updatePaymentRequest
    intent: Update a payment request
    question: How do I change the amount or expiry of a payment request?
  - id: cancelPaymentRequest
    intent: Cancel a payment request
    question: How do I cancel a payment request before it is paid?
  - id: retrievePaymentRequests
    intent: Search payment requests
    question: Which payment requests were created in a date range?
  phrasing_ops: 5
  slug: jp-morgan-chase-payment-request-api
- baseURL: https://api.payments.jpmorgan.com/receivables/request-to-pay/v1
  baseurl_source: contract
  description: Manage Payment Requests in Bulk
  name: JPMorgan Chase Payment Request - Bulk API
  phrasing_intents:
  - id: createPaymentRequests
    intent: Create a batch of payment requests
    question: How do I create many payment requests at once?
  - id: retrievePaymentRequestBulk
    intent: Get a batch of payment requests
    question: What are the details of a batch of payment requests?
  - id: updatePaymentRequestBulk
    intent: Update a batch of payment requests
    question: How do I change the details of a batch of payment requests?
  phrasing_ops: 3
  slug: jp-morgan-chase-payment-request-bulk-api
- baseURL: https://api.payments.jpmorgan.com/payment/v2
  baseurl_source: contract
  description: API to initiate payment returns
  name: JPMorgan Chase Payment Returns API
  phrasing_intents:
  - id: createPaymentReturns
    intent: Initiate a payment return
    question: How do I reverse a payment that was made to the wrong recipient?
  - id: getPaymentReturn
    intent: Get a payment return
    question: What is the status of a payment return I initiated?
  phrasing_ops: 2
  slug: jp-morgan-chase-payment-returns-api
- baseURL: https://apigateway.jpmorgan.com/tsapi/paybybank/v2
  baseurl_source: contract
  description: Pay By Bank - PayoutsPayments
  name: JPMorgan Chase Payouts API
  phrasing_intents:
  - id: createPayout
    intent: Refund or withdraw money to a beneficiary
    question: How do I refund a customer's payment with a payout?
  - id: getPayoutId
    intent: Get a payout
    question: What are the details of a payout?
  phrasing_ops: 2
  slug: jp-morgan-chase-payouts-api
- baseURL: https://api.payments.jpmorgan.com/fdx/v6
  baseurl_source: contract
  description: The Personal Information API from JPMorgan Chase — 1 operation(s) for personal information.
  name: JPMorgan Chase Personal Information API
  phrasing_intents:
  - id: getAccountContact
    intent: Get an account's contact information
    question: Who is the contact person for a bank account?
  phrasing_ops: 1
  slug: jp-morgan-chase-personal-information-api
- baseURL: https://apigateway.jpmorgan.com/tsapi/v1
  baseurl_source: contract
  description: Payment Initiation Services
  name: JPMorgan Chase PIS API
  phrasing_intents:
  - id: retrievePISProviders
    intent: List ASPSPs a country can pay to
    question: Which ASPSPs can I pay into from a given country?
  - id: createPaymentIntent
    intent: Initiate a payment on the PSU's behalf
    question: How do I start a payment on a payer's behalf?
  - id: createPaymentAuthorization
    intent: Authorize a payment with a token
    question: How do I authorize a payment with the token from the redirect URL?
  - id: retrievePaymentStatus
    intent: Check a payment's status
    question: Has a payment I initiated been completed yet?
  phrasing_ops: 4
  slug: jp-morgan-chase-pis-api
- baseURL: https://api.payments.jpmorgan.com/onboarding/v1
  baseurl_source: declared
  description: View details about answering questions by id.
  name: JPMorgan Chase Questions API
  phrasing_intents:
  - id: smbdo-listQuestions
    intent: List KYC due diligence questions
    question: What KYC questions does a customer have to answer?
  - id: smbdo-getQuestion
    intent: Get one KYC due diligence question
    question: What does a single KYC question ask?
  phrasing_ops: 2
  slug: jp-morgan-chase-questions-api
- baseURL: https://api.payments.jpmorgan.com/onboarding/v1
  baseurl_source: declared
  description: Generates recommendations based on the provided input.
  name: JPMorgan Chase Recommendations API
  phrasing_intents:
  - id: smbdo-postRecommendations
    intent: Generate onboarding recommendations
    question: What recommendations does the onboarding system generate for a new business customer?
  phrasing_ops: 1
  slug: jp-morgan-chase-recommendations-api
- baseURL: https://apigateway.jpmorgan.com/tsapi/v1
  baseurl_source: contract
  description: Refund initiation services.
  name: JPMorgan Chase Refunds API
  phrasing_intents:
  - id: createRefunds
    intent: Request a refund on a payment
    question: How do I refund a payment made through Pay by Bank?
  - id: getRefunds
    intent: Check a refund's status
    question: Has my refund been processed yet?
  phrasing_ops: 2
  slug: jp-morgan-chase-refunds-api
- baseURL: https://api.reports.jpmorgan.com/api/v1
  baseurl_source: contract
  description: Endpoints for report configurations.
  name: JPMorgan Chase Report Configurations API
  phrasing_intents:
  - id: v1ListReportConfigurations
    intent: List report configurations
    question: Which report configurations are available for my merchant?
  - id: v1GetReportConfigurationByReportConfigurationId
    intent: Get a report configuration
    question: What frequency and format does a specific report configuration use?
  - id: v1UpdateReportConfigurationByReportConfigurationId
    intent: Update a report configuration
    question: How do I change the frequency of an existing report configuration?
  phrasing_ops: 3
  slug: jp-morgan-chase-report-configurations-api
- baseURL: https://api.reports.jpmorgan.com/api/v1
  baseurl_source: contract
  description: Endpoints for report files.
  name: JPMorgan Chase Report Files API
  phrasing_intents:
  - id: v1GetReportFileByReportId
    intent: Get a report file
    question: How do I download a specific report file by its ID?
  phrasing_ops: 1
  slug: jp-morgan-chase-report-files-api
- baseURL: https://api.reports.jpmorgan.com/api/v1
  baseurl_source: contract
  description: Endpoints for report types.
  name: JPMorgan Chase Report Types API
  phrasing_intents:
  - id: v1ListReportTypes
    intent: List available report types
    question: Which report types can I request?
  - id: v1ListReportTypesByReportTypeId
    intent: Get a report type's details
    question: What does a specific report type include?
  phrasing_ops: 2
  slug: jp-morgan-chase-report-types-api
- baseURL: https://api.reports.jpmorgan.com/api/v1
  baseurl_source: contract
  description: Reporting Group Information
  name: JPMorgan Chase Reporting Groups API
  phrasing_intents:
  - id: v1ReportingGroupPost
    intent: Create a reporting group
    question: How do I create a new reporting group?
  - id: v1ReportingGroupGet
    intent: List reporting groups
    question: Which reporting groups are available for my reporting?
  - id: v1ReportingGroupPut
    intent: Update a reporting group
    question: How do I change the type of an existing reporting group?
  phrasing_ops: 3
  slug: jp-morgan-chase-reporting-groups-api
- baseURL: https://api.reports.jpmorgan.com/api/v1
  baseurl_source: contract
  description: Endpoints for reports.
  name: JPMorgan Chase Reports API
  phrasing_intents:
  - id: v1ListReports
    intent: List available report configurations
    question: Which report configurations are available to me?
  - id: v1CreateReportConfiguration
    intent: Create a report configuration
    question: How do I set up a new report configuration for a report type?
  - id: v1GetReportByReportId
    intent: Get a report's details
    question: What are the details of a specific report?
  phrasing_ops: 3
  slug: jp-morgan-chase-reports-api
- baseURL: https://api.payments.jpmorgan.com/onboarding/v1
  baseurl_source: declared
  description: Create session for clients or parties.
  name: JPMorgan Chase Session API
  phrasing_intents:
  - id: smbdo-listSessions
    intent: List onboarding sessions for a client
    question: Which onboarding sessions have been created for a client?
  - id: smbdo-postSessions
    intent: Create an onboarding session
    question: How do I start an onboarding session for a client?
  phrasing_ops: 2
  slug: jp-morgan-chase-session-api
- baseURL: https://mns-aws.jpmchase.com/v1
  baseurl_source: contract
  description: Manage notification subscriptions
  name: JPMorgan Chase Subscriptions API
  phrasing_intents:
  - id: v1ListSubscriptions
    intent: List notification subscriptions
    question: Which notification subscriptions are set up for my entity?
  - id: v1CreateSubscription
    intent: Subscribe to notifications
    question: How do I get webhook notifications for payment events?
  - id: v1GetSubscriptionBySubscriptionId
    intent: Get a notification subscription
    question: How do I look up the details of one notification subscription?
  - id: v1UpdateSubscriptionBySubscriptionId
    intent: Update a notification subscription
    question: How do I change the webhook URL on an existing subscription?
  - id: v1DeleteSubscriptionBySubscriptionId
    intent: Remove a notification subscription
    question: Can I stop the platform from sending me notifications by deleting a subscription?
  - id: v1PublicKeyGet
    intent: Get a deprecated public key
    question: Can I still fetch the public key by entity ID?
  - id: getSubscriptionsVerificationsById
    intent: Check a pending subscription verification
    question: How do I check whether a subscription request has been verified yet?
  phrasing_ops: 7
  slug: jp-morgan-chase-subscriptions-api
- baseURL: https://api.merchant.jpmorgan.com/payments/v1
  baseurl_source: contract
  description: Manage or request token state information.
  name: JPMorgan Chase Token Lifecycle Management API
  phrasing_intents:
  - id: v1UpdateTokenStateByTokenReferenceId
    intent: Manage a token's lifecycle state
    question: How do I deactivate a stored card token?
  - id: v1GetTokenStateByTokenReferenceId
    intent: Get a token's lifecycle state
    question: Is a stored card token still active or expired?
  phrasing_ops: 2
  slug: jp-morgan-chase-token-lifecycle-management-api
- baseURL: https://api.merchant.jpmorgan.com/payments/v1
  baseurl_source: contract
  description: Manage or request tokens and cryptograms.
  name: JPMorgan Chase Token Processing API
  phrasing_intents:
  - id: v1ProvisionToken
    intent: Provision a token for a card on file
    question: How do I tokenize a card so I can store it securely?
  - id: v1GetTokenByTokenReferenceId
    intent: Get a token's information
    question: What is the status of a token I provisioned?
  - id: v1GetTokenDetailsByTokenReferenceId
    intent: Get detailed token information
    question: Where can I see the full details of a token?
  - id: v1GetTokenAssetsByTokenAndAssetReferenceIds
    intent: Get a token's card art or assets
    question: Can I get the card art for a token?
  - id: v1AcquirerTokenPost
    intent: Provision an acquirer token
    question: How do I provision a token for an acquirer?
  phrasing_ops: 5
  slug: jp-morgan-chase-token-processing-api
- baseURL: https://api.jpmorgan.com
  baseurl_source: contract
  description: Banking operations
  name: JPMorgan Chase Banking API
  phrasing_intents:
  - id: getStatus
    intent: Check the API status
    question: Is the API up and responding?
  phrasing_ops: 1
  slug: jp-morgan-chase-banking-api
- baseURL: https://api.payments.jpmorgan.com/trust-safety/v1
  baseurl_source: declared
  description: Service Health Checks
  name: JPMorgan Chase Health API
  phrasing_intents:
  - id: getHealth
    intent: Check the API service is up
    question: Is the JPMorgan Chase API service up and running?
  phrasing_ops: 1
  slug: jp-morgan-chase-health-api
- baseURL: https://api-ms.payments.jpmorgan.com/api/v1
  baseurl_source: declared
  description: Validate the health of the service.
  name: JPMorgan Chase Health Check API
  phrasing_intents:
  - id: getHealthcheck
    intent: Check the Account Updater service health
    question: Is the Account Updater service up?
  - id: getCheckoutHealthcheck
    intent: Check the checkout service health
    question: Is the checkout service healthy?
  - id: v1GetSubscriptionsHealth
    intent: Check the notification subscription service health
    question: Is the notification subscription service up?
  - id: getHealthCheck
    intent: Check the dispute service health
    question: Is the dispute management service up?
  phrasing_ops: 4
  slug: jp-morgan-chase-health-check-api
- baseURL: https://api.payments.jpmorgan.com/payment/v2
  baseurl_source: declared
  description: API to initiate payments
  name: JPMorgan Chase Payments API
  phrasing_intents:
  - id: createPayment
    intent: Initiate a payment
    question: How do I send a customer's money to a beneficiary?
  - id: getPayments
    intent: Query payments by end-to-end ID
    question: Can I look up a payment by the end-to-end ID my customer gave me?
  - id: getPayment
    intent: Get a payment by payment ID
    question: What is the status of a payment I already sent?
  - id: acknowledgePayments
    intent: Acknowledge a payment request
    question: How do I confirm a payment request I set up earlier?
  - id: retrievePaymentsDetails
    intent: Retrieve a payment request by ID
    question: Can I fetch the details of a payment request by its ID?
  phrasing_ops: 5
  slug: jp-morgan-chase-payments-api
artifact_total: 269
asyncapis:
- description: ''
  name: Jp Morgan Chase Webhooks
  slug: jp-morgan-chase-webhooks
collections:
- collection_type: open
  name: 3-D Secure API
  slug: open-jp-morgan-chase-3-d-secure-api
- collection_type: open
  name: Account Information Services
  slug: open-jp-morgan-chase-account-information-services
- collection_type: open
  name: Account Updater API
  slug: open-jp-morgan-chase-account-updater-api
- collection_type: open
  name: Accounts API
  slug: open-jp-morgan-chase-accounts-api
- collection_type: open
  name: Alerts and Decisioning API
  slug: open-jp-morgan-chase-alerts-and-decisioning-api
- collection_type: open
  name: Blockchain Deposit Account Balances API
  slug: open-jp-morgan-chase-blockchain-deposit-account-balances-api
- collection_type: open
  name: Checkout API
  slug: open-jp-morgan-chase-checkout-api
- collection_type: open
  name: Consumer Profile Management API
  slug: open-jp-morgan-chase-consumer-profile-management-api
- collection_type: open
  name: Digital Onboarding API
  slug: open-jp-morgan-chase-digital-onboarding-api
- collection_type: open
  name: Dispute Management API
  slug: open-jp-morgan-chase-dispute-management-api
- collection_type: open
  name: Documents API
  slug: open-jp-morgan-chase-documents-api
- collection_type: open
  name: Global Payments API
  slug: open-jp-morgan-chase-global-payments-api
- collection_type: open
  name: Global Payments
  slug: open-jp-morgan-chase-global-payments
- collection_type: open
  name: J.P. Morgan Business Direct Connect
  slug: open-jp-morgan-chase-j-p-morgan-business-direct-connect
- collection_type: open
  name: Notifications API
  slug: open-jp-morgan-chase-notifications-api
- collection_type: open
  name: Pay By Bank PIS
  slug: open-jp-morgan-chase-pay-by-bank-pis
- collection_type: open
  name: Payment Initiation Service
  slug: open-jp-morgan-chase-payment-initiation-service
- collection_type: open
  name: Product Configuration API
  slug: open-jp-morgan-chase-product-configuration-api
- collection_type: open
  name: Recipients API
  slug: open-jp-morgan-chase-recipients-api
- collection_type: open
  name: Reporting API
  slug: open-jp-morgan-chase-reporting-api
- collection_type: open
  name: Request to Pay via QR Code API
  slug: open-jp-morgan-chase-request-to-pay-via-qr-code-api
- collection_type: open
  name: Tokenization API
  slug: open-jp-morgan-chase-tokenization-api
- collection_type: open
  name: Transactions API
  slug: open-jp-morgan-chase-transactions-api
- collection_type: open
  name: Validation Services API
  slug: open-jp-morgan-chase-validation-services-api
- collection_type: open
  name: Wallet Decryption API
  slug: open-jp-morgan-chase-wallet-decryption-api
- collection_type: open
  name: Webhooks API
  slug: open-jp-morgan-chase-webhooks-api
common:
- group: agent
  href: https://artifacts.apis.io/jp-morgan-chase/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jpmorganchase.com/legal/privacy
- group: agent
  href: https://artifacts.apis.io/jp-morgan-chase/agentic-access/jp-morgan-chase-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/jp-morgan-chase-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/jp-morgan-chase/rules/jp-morgan-chase-rules.yml
  title: ''
  type: Spectral
  url: rules/jp-morgan-chase-rules.yml
- group: design
  href: https://artifacts.apis.io/jp-morgan-chase/json-ld/jp-morgan-chase-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jp-morgan-chase-context.jsonld
- group: design
  href: https://artifacts.apis.io/jp-morgan-chase/vocabulary/jp-morgan-chase-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jp-morgan-chase-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/jp-morgan-chase/data-model/jp-morgan-chase-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jp-morgan-chase-data-model.yml
- group: operate
  href: https://artifacts.apis.io/jp-morgan-chase/changelog/jp-morgan-chase-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/jp-morgan-chase-changelog.yml
- group: design
  href: https://artifacts.apis.io/jp-morgan-chase/conventions/jp-morgan-chase-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jp-morgan-chase-conventions.yml
- group: start
  href: https://artifacts.apis.io/jp-morgan-chase/sandbox/jp-morgan-chase-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/jp-morgan-chase-sandbox.yml
- group: design
  href: https://artifacts.apis.io/jp-morgan-chase/errors/jp-morgan-chase-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/jp-morgan-chase-problem-types.yml
- group: design
  href: https://artifacts.apis.io/jp-morgan-chase/conformance/jp-morgan-chase-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jp-morgan-chase-conformance.yml
- group: other
  href: https://artifacts.apis.io/jp-morgan-chase/overlays/jp-morgan-chase-account-information-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/jp-morgan-chase-account-information-api-certification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/jp-morgan-chase/hosts/jp-morgan-chase-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jp-morgan-chase-hosts.yml
- group: build
  href: https://artifacts.apis.io/jp-morgan-chase/integrations/jp-morgan-chase-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/jp-morgan-chase-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/jp-morgan-chase/vendors/jp-morgan-chase-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jp-morgan-chase-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.jpmorganchase.com/about/leadership
- group: other
  href: https://artifacts.apis.io/jp-morgan-chase/capabilities/jp-morgan-chase-capability-edges.yml
  title: JPMorgan Chase Business Capability Map
  type: CapabilityMap
  url: capabilities/jp-morgan-chase-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/jp-morgan-chase/security/jp-morgan-chase-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jp-morgan-chase-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jpmorganchase
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jpmorganchase
- group: company
  title: ''
  type: Website
  url: https://www.jpmorganchase.com
- group: other
  title: ''
  type: Developer
  url: https://developer.payments.jpmorgan.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://developer.payments.jpmorgan.com/llms.txt
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.payments.jpmorgan.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.payments.jpmorgan.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developer.payments.jpmorgan.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.payments.jpmorgan.com/docs/quick-start
- group: auth
  href: https://artifacts.apis.io/jp-morgan-chase/authentication/jp-morgan-chase-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jp-morgan-chase-authentication.yml
- group: design
  title: ''
  type: Versioning
  url: https://developer.payments.jpmorgan.com/api/versioning
- group: design
  href: https://artifacts.apis.io/jp-morgan-chase/errors/jp-morgan-chase-error-catalog.yml
  title: ''
  type: ErrorCodes
  url: errors/jp-morgan-chase-error-catalog.yml
- group: operate
  href: https://artifacts.apis.io/jp-morgan-chase/changelog/jp-morgan-chase-changelog-index.yml
  title: ''
  type: ChangeLog
  url: changelog/jp-morgan-chase-changelog-index.yml
- group: company
  title: ''
  type: Blog
  url: https://developer.payments.jpmorgan.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://developer.payments.jpmorgan.com/docs/become-a-client
- group: start
  title: Mock environment
  type: Sandbox
  url: https://developer.payments.jpmorgan.com/api/environments
- group: commercial
  href: https://artifacts.apis.io/jp-morgan-chase/plans/jp-morgan-chase-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jp-morgan-chase-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jp-morgan-chase/rate-limits/jp-morgan-chase-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jp-morgan-chase-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jp-morgan-chase/finops/jp-morgan-chase-finops.yml
  title: ''
  type: FinOps
  url: finops/jp-morgan-chase-finops.yml
- group: auth
  href: https://artifacts.apis.io/jp-morgan-chase/security/jp-morgan-chase-domain-security.yml
  title: ''
  type: Security
  url: security/jp-morgan-chase-domain-security.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jpmorgan.com/terms
- group: build
  href: https://artifacts.apis.io/jp-morgan-chase/examples/jp-morgan-chase-examples.yml
  title: ''
  type: Examples
  url: examples/jp-morgan-chase-examples.yml
- group: design
  href: https://artifacts.apis.io/jp-morgan-chase/conventions/jp-morgan-chase-idempotency.yml
  title: ''
  type: Idempotency
  url: conventions/jp-morgan-chase-idempotency.yml
- group: design
  href: https://artifacts.apis.io/jp-morgan-chase/asyncapi/jp-morgan-chase-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/jp-morgan-chase-webhooks.yml
- group: start
  title: Legacy J.P. Morgan Developer Portal (login-gated)
  type: Portal
  url: https://developer.jpmorgan.com/
- group: company
  title: ''
  type: About
  url: https://www.jpmorganchase.com/about
- group: company
  title: ''
  type: Newsroom
  url: https://www.jpmorganchase.com/news-stories
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.jpmorganchase.com/ir
- group: commercial
  href: https://artifacts.apis.io/jp-morgan-chase/terms/jp-morgan-chase-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jp-morgan-chase-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jp-morgan-chase/eligibility/jp-morgan-chase-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jp-morgan-chase-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jp-morgan-chase/ai-preferences/jp-morgan-chase-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jp-morgan-chase-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/jp-morgan-chase/data-license/jp-morgan-chase-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jp-morgan-chase-data-license.yml
created: '2026-03-24'
description: JPMorgan Chase is a leading global financial services firm and one of the largest banking institutions in the United States, with operations across investment banking, financial services, asset management, and private equity. Its J.P. Morgan Payments Developer Portal publishes 26 API definitions covering 194 operations across payments, treasury, onboarding, tokenization, disputes, reporting and blockchain deposit accounts, with OAuth 2.0, mTLS and digital-signature authentication and a Mock environment for client testing.
finops:
- has_sources: true
  method: generated
  name: JPMorgan Chase Finops
  primary_unit: ''
  service_category: Banking / Payments
  slug: jp-morgan-chase-finops
  template: false
graphqls:
- description: This GraphQL schema provides a conceptual representation of JPMorgan Chase's banking and financial services APIs. JPMorgan Chase operates one of the world's largest financial services platforms, offer
  name: JPMorgan Chase GraphQL Schema
  slug: jpmorgan-chase-graphql
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jp-morgan-chase.png
json_schemas:
- name: acceptDisputeResponse
  property_count: 6
  slug: jp-morgan-chase-accept-dispute-response
- name: acceptRequest
  property_count: 1
  slug: jp-morgan-chase-accept-request
- name: AccountBalanceResponseV2
  property_count: 2
  slug: jp-morgan-chase-account-balance-response-v2
- name: AccountBalances
  property_count: 2
  slug: jp-morgan-chase-account-balances
- name: Account Contact entity
  property_count: 1
  slug: jp-morgan-chase-account-contact
- name: AccountDetails
  property_count: 6
  slug: jp-morgan-chase-account-details
- name: accountGetUpdateResponse
  property_count: 11
  slug: jp-morgan-chase-account-get-update-response
- name: Account Payment Networks
  property_count: 3
  slug: jp-morgan-chase-account-payment-networks
- name: accountUpdateRequest
  property_count: 5
  slug: jp-morgan-chase-account-update-request
- name: accountUpdateResponse
  property_count: 10
  slug: jp-morgan-chase-account-update-response
- name: Account With Details entity
  property_count: 0
  slug: jp-morgan-chase-account-with-details
- name: Accounts entity
  property_count: 3
  slug: jp-morgan-chase-accounts
- name: ackMessagesRequest
  property_count: 1
  slug: jp-morgan-chase-ack-messages-request
- name: ackMessagesResponse
  property_count: 1
  slug: jp-morgan-chase-ack-messages-response
- name: acquirerTokenProvisionRequest
  property_count: 6
  slug: jp-morgan-chase-acquirer-token-provision-request
- name: acquirerTokenProvisionResponse
  property_count: 8
  slug: jp-morgan-chase-acquirer-token-provision-response
- name: AddAccountRestrictionRequestV2
  property_count: 1
  slug: jp-morgan-chase-add-account-restriction-request-v2
- name: AddAccountRestrictionResponseV2
  property_count: 2
  slug: jp-morgan-chase-add-account-restriction-response-v2
- name: authenticationByIdRequest
  property_count: 14
  slug: jp-morgan-chase-authentication-by-id-request
- name: authenticationByIdResponse
  property_count: 12
  slug: jp-morgan-chase-authentication-by-id-response
- name: authenticationRequest
  property_count: 9
  slug: jp-morgan-chase-authentication-request
- name: authenticationResponse
  property_count: 13
  slug: jp-morgan-chase-authentication-response
- name: AuthorizeRequest
  property_count: 3
  slug: jp-morgan-chase-authorize-request
- name: BalanceInquiry
  property_count: 4
  slug: jp-morgan-chase-balance-inquiry
- name: bulkImportFileStatusResponse
  property_count: 19
  slug: jp-morgan-chase-bulk-import-file-status-response
- name: catalogProduct
  property_count: 4
  slug: jp-morgan-chase-catalog-product
- name: challengeDisputeResponse
  property_count: 6
  slug: jp-morgan-chase-challenge-dispute-response
- name: challengeRequest
  property_count: 2
  slug: jp-morgan-chase-challenge-request
- name: checkoutIntentRequest
  property_count: 6
  slug: jp-morgan-chase-checkout-intent-request
- name: checkoutIntentResponse
  property_count: 2
  slug: jp-morgan-chase-checkout-intent-response
- name: ClientListResponse
  property_count: 2
  slug: jp-morgan-chase-client-list-response
- name: ClientResponse
  property_count: 11
  slug: jp-morgan-chase-client-response
- name: ClientUpdatedResponse
  property_count: 11
  slug: jp-morgan-chase-client-updated-response
- name: ClientVerificationRequest
  property_count: 1
  slug: jp-morgan-chase-client-verification-request
- name: communication
  property_count: 4
  slug: jp-morgan-chase-communication
- name: communicationUpdate
  property_count: 2
  slug: jp-morgan-chase-communication-update
- name: ConsentRequest
  property_count: 6
  slug: jp-morgan-chase-consent-request
- name: ConsentResponse
  property_count: 1
  slug: jp-morgan-chase-consent-response
- name: consumerProfileIdResponse
  property_count: 4
  slug: jp-morgan-chase-consumer-profile-id-response
- name: consumerProfileResponse
  property_count: 18
  slug: jp-morgan-chase-consumer-profile-response
- name: consumerProfile
  property_count: 13
  slug: jp-morgan-chase-consumer-profile
- name: consumerUpdatedProfileResponse
  property_count: 18
  slug: jp-morgan-chase-consumer-updated-profile-response
- name: CreateAccountRequestV2
  property_count: 7
  slug: jp-morgan-chase-create-account-request-v2
- name: CreateAccountResponseV2
  property_count: 8
  slug: jp-morgan-chase-create-account-response-v2
- name: createAddress
  property_count: 12
  slug: jp-morgan-chase-create-address
- name: CreateClientRequestSmbdo
  property_count: 5
  slug: jp-morgan-chase-create-client-request-smbdo
- name: CreatePartyRequest
  property_count: 11
  slug: jp-morgan-chase-create-party-request
- name: createPaymentMethod
  property_count: 12
  slug: jp-morgan-chase-create-payment-method
- name: CreateSessionRequest
  property_count: 2
  slug: jp-morgan-chase-create-session-request
- name: DecisionActionRequest
  property_count: 3
  slug: jp-morgan-chase-decision-action-request
- name: DecisionBulkRequest
  property_count: 1
  slug: jp-morgan-chase-decision-bulk-request
- name: DecisionBulkResponse
  property_count: 1
  slug: jp-morgan-chase-decision-bulk-response
- name: DecisionResponse
  property_count: 5
  slug: jp-morgan-chase-decision-response
- name: disputeDetailsResponse
  property_count: 3
  slug: jp-morgan-chase-dispute-details-response
- name: disputeDocumentsResponse
  property_count: 4
  slug: jp-morgan-chase-dispute-documents-response
- name: disputesRequest
  property_count: 11
  slug: jp-morgan-chase-disputes-request
- name: disputesResponse
  property_count: 4
  slug: jp-morgan-chase-disputes-response
- name: disputesStatusRequest
  property_count: 2
  slug: jp-morgan-chase-disputes-status-request
- name: disputesStatusResponse
  property_count: 4
  slug: jp-morgan-chase-disputes-status-response
- name: DocumentRequestListResponse
  property_count: 2
  slug: jp-morgan-chase-document-request-list-response
- name: DocumentRequestResponse
  property_count: 12
  slug: jp-morgan-chase-document-request-response
- name: DocumentResponse
  property_count: 3
  slug: jp-morgan-chase-document-response
- name: downloadResponse
  property_count: 6
  slug: jp-morgan-chase-download-response
- name: EntityDetails
  property_count: 4
  slug: jp-morgan-chase-entity-details
- name: fileContent
  property_count: 0
  slug: jp-morgan-chase-file-content
- name: fulfillDisputeResponse
  property_count: 6
  slug: jp-morgan-chase-fulfill-dispute-response
- name: fulfillRequest
  property_count: 2
  slug: jp-morgan-chase-fulfill-request
- name: GetAccountResponseV2
  property_count: 12
  slug: jp-morgan-chase-get-account-response-v2
- name: healthCheckResource_2
  property_count: 1
  slug: jp-morgan-chase-health-check-resource-2
- name: healthCheckResource_4
  property_count: 1
  slug: jp-morgan-chase-health-check-resource-4
- name: healthCheckResource_5_2
  property_count: 1
  slug: jp-morgan-chase-health-check-resource-5-2
- name: healthCheckResource
  property_count: 1
  slug: jp-morgan-chase-health-check-resource
- name: HealthStatus
  property_count: 5
  slug: jp-morgan-chase-health-status
- name: HolderInfoRequest
  property_count: 2
  slug: jp-morgan-chase-holder-info-request
- name: HolderInfoResponse
  property_count: 4
  slug: jp-morgan-chase-holder-info-response
- name: keyManagementRequest
  property_count: 3
  slug: jp-morgan-chase-key-management-request
- name: keyManagementResponse
  property_count: 1
  slug: jp-morgan-chase-key-management-response
- name: ListDocumentsResponse
  property_count: 2
  slug: jp-morgan-chase-list-documents-response
- name: listLinkResponse
  property_count: 2
  slug: jp-morgan-chase-list-link-response
- name: listMessagesResponse
  property_count: 2
  slug: jp-morgan-chase-list-messages-response
- name: ListPartyResponse
  property_count: 2
  slug: jp-morgan-chase-list-party-response
- name: ListRecipientsResponse
  property_count: 5
  slug: jp-morgan-chase-list-recipients-response
- name: ListSessionResponse
  property_count: 2
  slug: jp-morgan-chase-list-session-response
- name: ListWebhookResponse
  property_count: 2
  slug: jp-morgan-chase-list-webhook-response
- name: ManageAccountRequestV2
  property_count: 4
  slug: jp-morgan-chase-manage-account-request-v2
- name: ManageAccountResponseV2
  property_count: 5
  slug: jp-morgan-chase-manage-account-response-v2
- name: MerchantOnboardingUpdate
  property_count: 14
  slug: jp-morgan-chase-merchant-onboarding-patch-request
- name: MerchantOnboardingRequest
  property_count: 14
  slug: jp-morgan-chase-merchant-onboarding-request
- name: MerchantOnboardingResponse
  property_count: 16
  slug: jp-morgan-chase-merchant-onboarding-response
- name: MerchantResponse
  property_count: 17
  slug: jp-morgan-chase-merchant-response
- name: messages
  property_count: 4
  slug: jp-morgan-chase-messages
- name: MicrodepositAmounts
  property_count: 1
  slug: jp-morgan-chase-microdeposit-amounts
- name: MicrodepositVerificationResponse
  property_count: 1
  slug: jp-morgan-chase-microdeposit-verification-response
- name: notificationResponse
  property_count: 47
  slug: jp-morgan-chase-notification-response
- name: notificationSearchResponse
  property_count: 4
  slug: jp-morgan-chase-notification-search-response
- name: notificationTypeResponse
  property_count: 1
  slug: jp-morgan-chase-notification-type-response
- name: PartyResponse
  property_count: 17
  slug: jp-morgan-chase-party-response
- name: PaymentAuthStatusResponse
  property_count: 13
  slug: jp-morgan-chase-payment-auth-status-response
- name: PaymentAuthorizationRequest
  property_count: 2
  slug: jp-morgan-chase-payment-authorization-request
- name: PaymentHold
  property_count: 11
  slug: jp-morgan-chase-payment-hold
- name: PaymentHolds
  property_count: 2
  slug: jp-morgan-chase-payment-holds
- name: PaymentInitationDetails
  property_count: 1
  slug: jp-morgan-chase-payment-initation-details
- name: paymentLink
  property_count: 13
  slug: jp-morgan-chase-payment-link
- name: PaymentResponse
  property_count: 1
  slug: jp-morgan-chase-payment-response
- name: Payment
  property_count: 0
  slug: jp-morgan-chase-payment
- name: PaymentStatusRequest
  property_count: 2
  slug: jp-morgan-chase-payment-status-request
- name: Payout
  property_count: 6
  slug: jp-morgan-chase-payout
- name: PispProvidersRequest
  property_count: 1
  slug: jp-morgan-chase-pisp-providers-request
- name: PostTransactionRequestV2
  property_count: 13
  slug: jp-morgan-chase-post-transaction-request-v2
- name: publicKey
  property_count: 3
  slug: jp-morgan-chase-public-key
- name: publicKeys
  property_count: 1
  slug: jp-morgan-chase-public-keys
- name: QuestionListResponse
  property_count: 2
  slug: jp-morgan-chase-question-list-response
- name: QuestionResponse
  property_count: 7
  slug: jp-morgan-chase-question-response
- name: receiveMessagesResponse
  property_count: 2
  slug: jp-morgan-chase-receive-messages-response
- name: RecipientRequest
  property_count: 6
  slug: jp-morgan-chase-recipient-request
- name: Recipient
  property_count: 12
  slug: jp-morgan-chase-recipient
- name: RecommendationsRequest
  property_count: 2
  slug: jp-morgan-chase-recommendations-request
- name: RecommendationsResponse
  property_count: 3
  slug: jp-morgan-chase-recommendations-response
- name: RefundsRequest
  property_count: 4
  slug: jp-morgan-chase-refunds-request
- name: RefundsResponse
  property_count: 1
  slug: jp-morgan-chase-refunds-response
- name: RemoveAccountRestrictionResponseV2
  property_count: 1
  slug: jp-morgan-chase-remove-account-restriction-response-v2
- name: reportConfigPutRequest
  property_count: 16
  slug: jp-morgan-chase-report-config-put-request
- name: reportConfigRequest
  property_count: 0
  slug: jp-morgan-chase-report-config-request
- name: reportConfigResponse
  property_count: 17
  slug: jp-morgan-chase-report-config-response
- name: reportConfigurationList
  property_count: 3
  slug: jp-morgan-chase-report-configuration-list
- name: reportList
  property_count: 3
  slug: jp-morgan-chase-report-list
- name: reportPostResponse
  property_count: 4
  slug: jp-morgan-chase-report-post-response
- name: report
  property_count: 9
  slug: jp-morgan-chase-report
- name: reportTypeFields
  property_count: 1
  slug: jp-morgan-chase-report-type-fields
- name: reportTypes
  property_count: 1
  slug: jp-morgan-chase-report-types
- name: reportingGroupResponse
  property_count: 3
  slug: jp-morgan-chase-reporting-group-response
- name: reportingGroup
  property_count: 6
  slug: jp-morgan-chase-reporting-group
- name: Validation Response Collection
  property_count: 4
  slug: jp-morgan-chase-response-collection
- name: SessionResponse
  property_count: 5
  slug: jp-morgan-chase-session-response
- name: An array of statements
  property_count: 3
  slug: jp-morgan-chase-statements
- name: subscriptionResponseList
  property_count: 2
  slug: jp-morgan-chase-subscription-response-list
- name: subscriptionResponse
  property_count: 13
  slug: jp-morgan-chase-subscription-response
- name: subscription
  property_count: 16
  slug: jp-morgan-chase-subscription
- name: subscriptionsResponse
  property_count: 14
  slug: jp-morgan-chase-subscriptions-response
- name: tokenAssetResponse
  property_count: 7
  slug: jp-morgan-chase-token-asset-response
- name: tokenBulkRequest
  property_count: 5
  slug: jp-morgan-chase-token-bulk-request
- name: tokenCryptogramRequest
  property_count: 5
  slug: jp-morgan-chase-token-cryptogram-request
- name: tokenCryptogramResponse
  property_count: 9
  slug: jp-morgan-chase-token-cryptogram-response
- name: tokenInformationResponse
  property_count: 8
  slug: jp-morgan-chase-token-information-response
- name: tokenLifecycleRequest
  property_count: 2
  slug: jp-morgan-chase-token-lifecycle-request
- name: tokenLifecycleResponse
  property_count: 11
  slug: jp-morgan-chase-token-lifecycle-response
- name: tokenProvisionRequest
  property_count: 6
  slug: jp-morgan-chase-token-provision-request
- name: tokenProvisionResponse
  property_count: 9
  slug: jp-morgan-chase-token-provision-response
- name: TransactionGetResponseV2
  property_count: 29
  slug: jp-morgan-chase-transaction-get-response-v2
- name: TransactionResponseV2
  property_count: 20
  slug: jp-morgan-chase-transaction-response-v2
- name: TransactionsRequest
  property_count: 3
  slug: jp-morgan-chase-transactions-request
- name: Transactions entity
  property_count: 3
  slug: jp-morgan-chase-transactions
- name: updateAddress
  property_count: 11
  slug: jp-morgan-chase-update-address
- name: UpdateClientRequestSmbdo
  property_count: 6
  slug: jp-morgan-chase-update-client-request-smbdo
- name: updateConsumerProfile
  property_count: 7
  slug: jp-morgan-chase-update-consumer-profile
- name: UpdatePartyRequest
  property_count: 9
  slug: jp-morgan-chase-update-party-request
- name: updatePaymentMethod
  property_count: 5
  slug: jp-morgan-chase-update-payment-method
- name: UpdateRecipientRequest
  property_count: 4
  slug: jp-morgan-chase-update-recipient-request
- name: updateReportingGroup
  property_count: 5
  slug: jp-morgan-chase-update-reporting-group
- name: walletRequest
  property_count: 9
  slug: jp-morgan-chase-wallet-request
- name: walletResponse
  property_count: 6
  slug: jp-morgan-chase-wallet-response
- name: WebhookRequest
  property_count: 3
  slug: jp-morgan-chase-webhook-request
- name: WebhookResponse
  property_count: 7
  slug: jp-morgan-chase-webhook-response
- name: WebhookUpdateRequest
  property_count: 4
  slug: jp-morgan-chase-webhook-update-request
jsonld:
- class_count: 120
  name: Jp Morgan Chase Context
  property_count: 255
  slug: jp-morgan-chase-context
layout: provider
modified: '2026-07-28'
name: JPMorgan Chase
nav: Providers
network: true
overview: 'JPMorgan Chase publishes 22 API contracts, indexed on the [APIs.io](https://apis.io/) network as 65 APIs, including Notifications API, Accounts API, Recipients API, and 62 more. Tagged areas include Banking, Financial Services, Payments, Treasury, and Fortune 100.


  The JPMorgan Chase catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  JPMorgan Chase''s developer surface includes changelog, sandbox, documentation, API reference, getting-started guide, authentication, engineering blog, and 44 more developer resources.'
plans:
- name: JPMorgan Chase Plans Pricing
  plan_count: 1
  slug: jp-morgan-chase-plans-pricing
press:
- date: ''
  title: Technology
  url: https://www.jpmorganchase.com/about/technology
- date: ''
  title: Artificial Intelligence at JPMorgan Chase
  url: https://emerj.com/artificial-intelligence-at-jpmorgan-chase/
- date: ''
  title: 'From the desks of Jonathan Cox, Jennifer Dooly and James Janoskey: Why permitting reform matters now'
  url: https://www.jpmorganchase.com/newsroom/from-the-desk-of/why-permitting-reform-matters-now
- date: ''
  title: Registration opens for San Francisco’s 40th JPMorganChase Corporate Challenge
  url: https://www.jpmorganchase.com/newsroom/press-releases/2026/sfo-40th-jmpcc-registration
- date: ''
  title: Artificial Intelligence Research
  url: https://www.jpmorganchase.com/about/technology/research/ai
- date: ''
  title: J.P. Morgan
  url: https://www.facebook.com/jpmorgan/posts/at-our-technology-media-communications-conference-lori-beer-sat-down-with-bloomb/1391490956354732/
- date: ''
  title: JPMorganChase announces $24 million to help strengthen shipbuilding in Philadelphia and America’s defense industrial base
  url: https://www.jpmorganchase.com/newsroom/press-releases/2026/24-million-strengthening-shipbuilding-philadelphia
- date: ''
  title: JPMorganChase doubles down on community banking to expand affordable access and financial health education through the American Dream Initiative
  url: https://www.jpmorganchase.com/newsroom/press-releases/2026/american-dream-initiative-doubling-down-on-community-banking
random_paper: 28
rate_limits:
- limit_count: 1
  name: JPMorgan Chase Rate Limits
  slug: jp-morgan-chase-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: JPMorgan Chase API Rules
  rule_count: 73
  severity_counts:
    error: 42
    hint: 0
    info: 6
    warn: 25
  slug: jp-morgan-chase-rules
score:
  band: strong
  composite: 59.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 20.4
      score: 27.8
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 55.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.74
  coverage:
    artifact_dirs: 45
    catalog_earned: 69.8
    catalog_earned_first_party: 0.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 34.0
    contract_governance: 22.0
    contract_quality: 82.2
    developer_ergonomics: 59.9
    discoverability: 82.1
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 59.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 65
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/jp-morgan-chase/jp-morgan-chase-2026-06-20T183806.png
security:
- kind: authentication
  name: JPMorgan Chase Authentication
  slug: jp-morgan-chase-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: JPMorgan Chase Domain Security
  slug: jp-morgan-chase-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: jp-morgan-chase-create-and-retrieve-payout
  slug: jp-morgan-chase-create-and-retrieve-payout
  url: https://artifacts.apis.io/jp-morgan-chase/skills/jp-morgan-chase-create-and-retrieve-payout.md
- name: jp-morgan-chase-create-manage-account
  slug: jp-morgan-chase-create-manage-account
  url: https://artifacts.apis.io/jp-morgan-chase/skills/jp-morgan-chase-create-manage-account.md
- name: jp-morgan-chase-payments-create-and-retrieve
  slug: jp-morgan-chase-payments-create-and-retrieve
  url: https://artifacts.apis.io/jp-morgan-chase/skills/jp-morgan-chase-payments-create-and-retrieve.md
- name: jp-morgan-chase-webhook-management
  slug: jp-morgan-chase-webhook-management
  url: https://artifacts.apis.io/jp-morgan-chase/skills/jp-morgan-chase-webhook-management.md
slug: jp-morgan-chase
tags:
- Banking
- Financial Services
- Payments
- Treasury
- Fortune 100
website: https://www.jpmorganchase.com
---
