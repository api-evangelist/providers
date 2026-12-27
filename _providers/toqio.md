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
  trial: false
  try_now: false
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
    idempotency: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
api_count: 17
apis:
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Account API from Toqio — 7 operation(s) for account.
  name: Toqio Account API
  phrasing_intents:
  - id: createAccount
    intent: Create an account for a client
    question: How do I open a new account for a client in Toqio?
  - id: getAccounts
    intent: List a client's ledger accounts
    question: Which ledger accounts does a client have?
  - id: deleteAccount
    intent: Delete a ledger account
    question: How do I close a ledger account?
  - id: getAccount
    intent: Get a ledger account
    question: What address and status does a specific account have?
  - id: updateAccount
    intent: Update an account's address or status
    question: Can I change an account's address or city?
  - id: findAccountTransactionListStatement
    intent: Get a bank statement for an account
    question: Can I pull the bank statement for an account?
  - id: findAccountTransactionListStatement_1
    intent: Get a bank statement with an OTP
    question: Can I fetch a bank statement using a one-time password?
  - id: getAccountOwnershipCertificate
    intent: Get an account ownership certificate
    question: Can I download the ownership certificate for an account?
  phrasing_ops: 10
  slug: toqio-account-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Account information API from Toqio — 7 operation(s) for account information.
  name: Toqio Account information API
  phrasing_intents:
  - id: createAccountUsingPOST_1
    intent: Open a new account for a client
    question: How do I open a new bank account for one of my customers?
  - id: createProduct
    intent: Create a product for a customer
    question: How do I add a new product to a customer's catalog?
  - id: getProducts
    intent: List a customer's products
    question: Which products are available to a customer?
  - id: deleteAccountViaAPIUsingPUT
    intent: Cancel a customer's account
    question: How do I close an account a customer no longer needs?
  - id: getAccountUsingGET
    intent: Get a customer's account
    question: What are the details of a specific account for a customer?
  - id: getPartnerProductsUsingGET_1
    intent: List partner products for a client's account
    question: What partner products are available for a client's bank account in a country?
  - id: updateAccountAlias
    intent: Rename an account
    question: How do I change the alias on an account?
  - id: updateAccountReadOnlyStatus
    intent: Make an account read-only
    question: How do I stop a customer from changing an account?
  phrasing_ops: 9
  slug: toqio-account-information-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The API Endpoints API from Toqio — 2 operation(s) for api endpoints.
  name: Toqio API Endpoints API
  phrasing_intents:
  - id: getKYBDocumentsPerCompany
    intent: List a client's KYB documents
    question: Which Know Your Business documents does a client have on file?
  - id: getPreSignedUrlDownloadDocument
    intent: Get a download link for a client document
    question: How do I download a KYB document for a client?
  phrasing_ops: 2
  slug: toqio-api-endpoints-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Beneficiary actions API from Toqio — 3 operation(s) for beneficiary actions.
  name: Toqio Beneficiary actions API
  phrasing_intents:
  - id: createBeneficiaryUsingPOST
    intent: Add a beneficiary
    question: How do I add a new beneficiary to a client's address book?
  - id: getBeneficiariesUsingGET
    intent: List a client's beneficiaries
    question: Which beneficiaries has a client registered for payouts?
  - id: deleteBeneficiaryUsingDELETE
    intent: Remove a beneficiary
    question: How do I remove a beneficiary from a client's address book?
  - id: getBeneficiaryUsingGET
    intent: Get a beneficiary's details
    question: What bank details and address are stored for one beneficiary?
  - id: updateBeneficiaryUsingPUT
    intent: Edit a beneficiary's profile
    question: Can I change a beneficiary's name or address without touching their bank account details?
  - id: getInternalBeneficiaryUsingPOST
    intent: Get or create an internal beneficiary
    question: How do I get the internal beneficiary for an account on the same platform?
  phrasing_ops: 6
  slug: toqio-beneficiary-actions-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Beneficiary API from Toqio — 6 operation(s) for beneficiary.
  name: Toqio Beneficiary API
  phrasing_intents:
  - id: createBeneficiary
    intent: Add a beneficiary
    question: How do I add a new beneficiary to a client's account?
  - id: findBeneficiary
    intent: Find a beneficiary by bank details (deprecated)
    question: How do I look up a beneficiary's bank account details with the old find endpoint?
  - id: deleteBeneficiary
    intent: Delete a beneficiary
    question: How do I remove a beneficiary from a client's account?
  - id: updateBeneficiary
    intent: Update a beneficiary's profile
    question: Can I change a beneficiary's name or address?
  - id: getBeneficiary
    intent: Get one beneficiary
    question: How do I fetch a single beneficiary's details?
  - id: getBeneficiaryFilters
    intent: List permitted beneficiary countries and currencies
    question: Which countries and currencies can I create beneficiaries in?
  - id: searchBeneficiaries
    intent: Search beneficiaries by bank details (deprecated)
    question: How do I search beneficiaries by account number with the old search endpoint?
  - id: verifyBeneficiaryCompany
    intent: Verify a beneficiary before paying
    question: How do I check a beneficiary's details before making a payment?
  phrasing_ops: 8
  slug: toqio-beneficiary-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Card actions API from Toqio — 7 operation(s) for card actions.
  name: Toqio Card actions API
  phrasing_intents:
  - id: activateCard
    intent: Activate a suspended card
    question: How do I unfreeze a card that was suspended?
  - id: cancelCard
    intent: Cancel a card
    question: How do I permanently cancel a card?
  - id: getCard
    intent: Get a card's details
    question: What are the details of a specific card?
  - id: getCardsByClient
    intent: List a client's cards
    question: Which cards have been issued to a client?
  - id: issueCardUsingPOST
    intent: Issue a physical or virtual card
    question: How do I issue a new physical card to one of my users?
  - id: suspendCard
    intent: Suspend a card
    question: How do I freeze a card temporarily?
  - id: updateCard
    intent: Update a card's limits
    question: How do I raise the daily or monthly limit on a card?
  - id: updateCardAliasUsingPUT
    intent: Rename a card
    question: How do I change the alias on a card?
  phrasing_ops: 8
  slug: toqio-card-actions-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Card Details API from Toqio — 6 operation(s) for card details.
  name: Toqio Card Details API
  phrasing_intents:
  - id: getCardImageUrl
    intent: Get a card's artwork image URL
    question: Where do I get the image of a card's design for the app?
  - id: getCardImageUrlByTemplate
    intent: Get a card image URL from the default template
    question: What will a customer's card look like before it is issued?
  - id: getCardSettings
    intent: Get a card's provider settings
    question: What settings does the bank provider have for a specific card?
  - id: getPan
    intent: Get a card's PAN, CVV and expiry
    question: How do I show a cardholder their full card details?
  - id: getPin
    intent: Get a card's PIN
    question: How do I retrieve a cardholder's PIN for ATM use?
  - id: getPinAsync
    intent: Get a card PIN asynchronously (POC only)
    question: Is there an async PIN retrieval for proof-of-concept testing?
  phrasing_ops: 6
  slug: toqio-card-details-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Card Lifecycle API from Toqio — 9 operation(s) for card lifecycle.
  name: Toqio Card Lifecycle API
  phrasing_intents:
  - id: activateCard
    intent: Activate a suspended card with a token
    question: How do I unfreeze a card that was suspended?
  - id: activateCardOTP
    intent: Activate a card with an OTP
    question: Can I activate a card using a one-time password instead of a token?
  - id: cancelCard
    intent: Permanently cancel a card
    question: How do I permanently cancel a card so it can't be reactivated?
  - id: deleteCard
    intent: Permanently delete a card from the system
    question: How do I remove a card completely from the system and the banking provider?
  - id: getCard
    intent: Get a card's details and limits
    question: What are the current limits on a card?
  - id: issueCard
    intent: Issue a new card to a customer
    question: How do I issue a new virtual or physical card to a customer?
  - id: suspendCard
    intent: Suspend a card temporarily
    question: How do I freeze a card temporarily?
  - id: updateCard
    intent: Update a card's spending limits
    question: How do I raise the daily spending limit on a card?
  phrasing_ops: 10
  slug: toqio-card-lifecycle-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Card Limits API from Toqio — 3 operation(s) for card limits.
  name: Toqio Card Limits API
  phrasing_intents:
  - id: getAvailableCardLimits
    intent: List card limit types available for a customer
    question: Which card limit types can I set for a customer's card?
  - id: getCardLimitsMinMax
    intent: Get min and max values for card limits
    question: What is the minimum and maximum I can set for a card limit?
  - id: updateCard
    intent: Update a card's spending limits
    question: How do I raise a card's daily spending limit?
  phrasing_ops: 3
  slug: toqio-card-limits-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Client accounts information API from Toqio — 1 operation(s) for client accounts information.
  name: Toqio Client accounts information API
  phrasing_intents:
  - id: getClientAccounts
    intent: Get a client's accounts
    question: What accounts does a client have?
  phrasing_ops: 1
  slug: toqio-client-accounts-information-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Client actions API from Toqio — 4 operation(s) for client actions.
  name: Toqio Client actions API
  phrasing_intents:
  - id: deleteClientUsingDELETE
    intent: Delete a company
    question: How do I delete a company from a customer?
  - id: freezeCompanyUsingPUT
    intent: Freeze a company
    question: How do I freeze a company?
  - id: rejectClientUsingPUT
    intent: Reject a company
    question: How do I reject a company?
  - id: unfreezeCompanyUsingPUT
    intent: Unfreeze a company
    question: How do I unfreeze a company?
  phrasing_ops: 4
  slug: toqio-client-actions-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Client information API from Toqio — 2 operation(s) for client information.
  name: Toqio Client information API
  phrasing_intents:
  - id: getClientsUsingGET
    intent: List a customer's clients
    question: Which clients belong to a customer?
  - id: getClientUsingGET
    intent: Get a client
    question: What information is stored for one client?
  phrasing_ops: 2
  slug: toqio-client-information-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Compliance API from Toqio — 7 operation(s) for compliance.
  name: Toqio Compliance API
  phrasing_intents:
  - id: deleteKybDocumentByKey
    intent: Delete a KYB document
    question: How do I remove a KYB document a merchant uploaded?
  - id: getComplianceBlocksStatusesPerProvider
    intent: Get a company's compliance status per provider
    question: What compliance blocks are in place for a company with a given provider?
  - id: updateComplianceBlocksStatusesPerProvider
    intent: Update a company's compliance status per provider
    question: How do I update a company's compliance status for a provider?
  - id: updateClientComplianceStatus
    intent: Update a merchant's compliance status
    question: How do I change a merchant's compliance status?
  - id: updateCompanyKybDocumentsStatus
    intent: Update a company's KYB document statuses
    question: How do I mark KYB documents as approved or rejected?
  - id: updateShareholderDocumentStatus
    intent: Update a shareholder's document status
    question: How do I approve or reject a shareholder's documents?
  - id: updateUserComplianceStatus
    intent: Update a user or shareholder's compliance status
    question: How do I set the compliance status of a single user or shareholder for a given provider?
  - id: updateUserDocumentStatus
    intent: Update a user's document status
    question: How do I approve a user's documents?
  phrasing_ops: 8
  slug: toqio-compliance-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The compliance-controller API from Toqio — 1 operation(s) for compliance-controller.
  name: Toqio Compliance Controller API
  phrasing_intents:
  - id: uploadKybDocuments
    intent: Upload KYB documents for a merchant
    question: How do I upload Know Your Business documents for a merchant?
  phrasing_ops: 1
  slug: toqio-compliance-controller-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Create transaction API from Toqio — 1 operation(s) for create transaction.
  name: Toqio Create transaction API
  phrasing_intents:
  - id: createTransactionUsingPOST
    intent: Pay a beneficiary from a customer's account
    question: How do I pay a supplier from a customer's bank account?
  phrasing_ops: 1
  slug: toqio-create-transaction-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Credit Cards API from Toqio — 10 operation(s) for credit cards.
  name: Toqio Credit Cards API
  phrasing_intents:
  - id: cancelScheduledPayment
    intent: Cancel a scheduled credit card payment
    question: Can I stop a credit card payment that hasn't gone through yet?
  - id: fetchCreditStatement
    intent: Get a credit card billing statement
    question: Where can I see the transactions and payments on my credit card?
  - id: getCreditDetails
    intent: Get credit card account details
    question: What is my current credit card balance and available credit?
  - id: getPartnerToken
    intent: Get a partner token for credit card linking
    question: How do I get a token to link a credit card with a third-party service?
  - id: linkedExternalAccounts
    intent: List external accounts linked to a credit card
    question: Which bank accounts are linked to my credit card for payments?
  - id: linkExternalAccount
    intent: Link an external bank account to a credit card
    question: How do I add a bank account so I can pay my credit card balance?
  - id: removeLinkedExternalAccount
    intent: Unlink a bank account from a credit card
    question: How do I stop a credit card from drawing payments from a linked bank account?
  - id: scheduleAutoPay
    intent: Set up automatic credit card payments
    question: Can my credit card balance be paid automatically every month?
  phrasing_ops: 10
  slug: toqio-credit-cards-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Custom Faculties API from Toqio — 1 operation(s) for custom faculties.
  name: Toqio Custom Faculties API
  phrasing_intents:
  - id: getCustomFaculties
    intent: Get a marketplace's custom faculties
    question: What custom faculties are configured on a marketplace?
  - id: updateCustomFaculties
    intent: Update a marketplace's custom faculties
    question: How do I change the custom faculties on a marketplace?
  phrasing_ops: 2
  slug: toqio-custom-faculties-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Custom Ledger App Texts API from Toqio — 2 operation(s) for custom ledger app texts.
  name: Toqio Custom Ledger App Texts API
  phrasing_intents:
  - id: getLedgerTypeTexts
    intent: Get custom ledger app texts
    question: What custom texts are configured for my ledger app?
  - id: updateLedgerTypeTexts
    intent: Update custom ledger app texts
    question: How do I change the custom texts in my ledger app?
  phrasing_ops: 2
  slug: toqio-custom-ledger-app-texts-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Custom Notifications API from Toqio — 3 operation(s) for custom notifications.
  name: Toqio Custom Notifications API
  phrasing_intents:
  - id: sendUserCenterNotification
    intent: Send a custom notification to a webhook
    question: How do I send a custom notification to a webhook integration?
  - id: notifyCustomNotificationErrors
    intent: Report custom notification errors
    question: How do I report errors that occurred while sending custom notifications?
  - id: sendEmailNotification
    intent: Send an email notification to a customer
    question: How do I send an email notification to a customer?
  phrasing_ops: 3
  slug: toqio-custom-notifications-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Customer API from Toqio — 7 operation(s) for customer.
  name: Toqio Customer API
  phrasing_intents:
  - id: createCustomer
    intent: Create a customer
    question: How do I create a customer in Toqio?
  - id: findCustomer
    intent: Look up a customer
    question: How do I find a customer by ID?
  - id: getAssetTypes
    intent: List asset types available to a customer
    question: Which asset types can a customer hold?
  - id: getBillingCurrencies
    intent: List currencies a customer can bill in
    question: Which currencies can a customer bill in?
  - id: getCapabilities
    intent: Get a customer's capabilities
    question: What capabilities does a customer have?
  - id: getCustomerConnectionStatus
    intent: Check a customer's connection status
    question: Is a customer connected to its provider?
  - id: getPartnerProducts
    intent: List partner products a customer can buy
    question: Which partner products can a customer purchase?
  phrasing_ops: 7
  slug: toqio-customer-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Delete Account API from Toqio — 1 operation(s) for delete account.
  name: Toqio Delete Account API
  phrasing_intents:
  - id: deleteAccountStatusViaAPIUsingDELETE
    intent: Cancel or delete a merchant account
    question: How do I cancel a merchant account?
  phrasing_ops: 1
  slug: toqio-delete-account-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Direct debit API from Toqio — 3 operation(s) for direct debit.
  name: Toqio Direct debit API
  phrasing_intents:
  - id: applyDirectDebit
    intent: Apply a direct debit mandate
    question: How do I set up a direct debit for a customer?
  - id: getMandateDetail
    intent: Get a direct debit mandate
    question: What are the details of a specific direct debit mandate?
  - id: getMandates
    intent: List direct debit mandates on an account
    question: Which direct debit mandates exist on an account?
  phrasing_ops: 3
  slug: toqio-direct-debit-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Dynamic Account Button Configuration API from Toqio — 1 operation(s) for dynamic account button configuration.
  name: Toqio Dynamic Account Button Configuration API
  phrasing_intents:
  - id: createDynamicAccountConfiguration
    intent: Create a dynamic account button configuration
    question: How do I set the dynamic account button text for a new marketplace?
  - id: deleteDynamicAccountConfiguration
    intent: Delete a marketplace's dynamic account button configuration
    question: Can I remove the dynamic account button text for a marketplace?
  - id: getDynamicAccountButtonConfiguration
    intent: Get a marketplace's dynamic account button texts
    question: What text appears on the dynamic account button for a marketplace?
  - id: updateDynamicAccountConfiguration
    intent: Update a marketplace's dynamic account button texts
    question: How do I change the text on the dynamic account button?
  phrasing_ops: 4
  slug: toqio-dynamic-account-button-configuration-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Email Configuration API from Toqio — 1 operation(s) for email configuration.
  name: Toqio Email Configuration API
  phrasing_intents:
  - id: createEmailConfiguration
    intent: Add an email configuration for a customer
    question: How do I add a new email type for a customer?
  - id: deleteEmailConfiguration
    intent: Delete a customer's email configuration
    question: How do I remove an email configuration from a customer?
  - id: getEmailConfiguration
    intent: Get a customer's email configuration
    question: What email configuration is set up for a customer?
  - id: updateEmailConfiguration
    intent: Edit a customer's email configuration
    question: How do I change the email settings for a customer?
  phrasing_ops: 4
  slug: toqio-email-configuration-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Fees API from Toqio — 3 operation(s) for fees.
  name: Toqio Fees API
  phrasing_intents:
  - id: getCardFees
    intent: Get legacy card fees (deprecated)
    question: What were the card fees for a client in a given currency?
  - id: getNewAccountFees
    intent: Get account fees
    question: What fees apply to a client's account?
  - id: TransactionFeeUsingPOST
    intent: Estimate a transaction fee
    question: How much will a payment cost in fees?
  phrasing_ops: 3
  slug: toqio-fees-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Get Customer account information API from Toqio — 1 operation(s) for get customer account information.
  name: Toqio Get Customer account information API
  phrasing_intents:
  - id: getAccountsUsingGET
    intent: Get a customer's accounts
    question: Which bank accounts does a customer hold?
  phrasing_ops: 1
  slug: toqio-get-customer-account-information-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The JWT validation API from Toqio — 1 operation(s) for jwt validation.
  name: Toqio JWT validation API
  phrasing_intents:
  - id: validateJWTSecure
    intent: Validate a JWT token for a customer
    question: Is the JWT token I sent for a customer valid?
  phrasing_ops: 1
  slug: toqio-jwt-validation-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Lending API from Toqio — 1 operation(s) for lending.
  name: Toqio Lending API
  phrasing_intents:
  - id: getDefaultRepaymentTerms
    intent: Get default repayment terms for a customer
    question: What default repayment terms does a customer qualify for?
  phrasing_ops: 1
  slug: toqio-lending-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Lending - Lender API from Toqio — 1 operation(s) for lending - lender.
  name: Toqio Lending - Lender API
  phrasing_intents:
  - id: createLenderConfiguration
    intent: Create a customer's lending configuration
    question: How do I set up lending for a new customer?
  - id: getLenderConfiguration
    intent: Get a customer's lending configuration
    question: What product types and webhook URL does a customer have set up for lending?
  - id: updateLenderConfiguration
    intent: Update a customer's lending configuration
    question: How do I change the webhook URL on a customer's lending configuration?
  phrasing_ops: 3
  slug: toqio-lending-lender-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Lending - Loan API from Toqio — 4 operation(s) for lending - loan.
  name: Toqio Lending - Loan API
  phrasing_intents:
  - id: getContract
    intent: Get a loan contract
    question: Can I download the signed contract for a loan?
  - id: getLoan
    intent: Get a lending loan
    question: What are the details of a lending loan?
  - id: getLoansByFilter
    intent: Find lending loans by filter
    question: Which loans did a merchant fund on a given date?
  - id: getLoanTransactions
    intent: Get a loan's transactions
    question: What payments and charges have been posted to a loan?
  phrasing_ops: 4
  slug: toqio-lending-loan-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Lending - Loan - Offer API from Toqio — 2 operation(s) for lending - loan - offer.
  name: Toqio Lending - Loan - Offer API
  phrasing_intents:
  - id: acceptLoanOffer
    intent: Accept a loan offer
    question: How do I accept a loan offer for a customer?
  - id: getLoanOffer
    intent: Get a loan offer
    question: What are the terms of a loan offer?
  phrasing_ops: 2
  slug: toqio-lending-loan-offer-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Lending - Loan - Request API from Toqio — 3 operation(s) for lending - loan - request.
  name: Toqio Lending - Loan - Request API
  phrasing_intents:
  - id: createLendingRequest
    intent: Submit a lending request for a customer
    question: How do I apply for a loan on behalf of a customer?
  - id: getLendingRequest
    intent: Get one lending request
    question: What is the status of a specific lending request?
  - id: updateLendingRequest
    intent: Update a lending request
    question: Can I change the loan amount on a lending request I already submitted?
  - id: getLendingRequestsByFilter
    intent: Find lending requests by filter
    question: Which loan applications has a customer submitted?
  phrasing_ops: 4
  slug: toqio-lending-loan-request-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Manage requests API from Toqio — 5 operation(s) for manage requests.
  name: Toqio Manage requests API
  phrasing_intents:
  - id: changeStatus_1
    intent: Update a payment request's status
    question: How does a merchant mark a payment request as paid or rejected?
  - id: getRevenueDetails_1
    intent: Get a payment request's details
    question: What status is a specific payment request in?
  - id: saveAndSendNotification_1
    intent: Send payment requests to merchants
    question: How do I email payment requests to all merchants on a validated file?
  - id: getRevenueFilters_1
    intent: List payment requests
    question: Which payment requests match a given filter?
  - id: payRevenue
    intent: Pay a payment request
    question: Can a merchant pay an invoice request immediately from their account?
  - id: validateAndConvertFile_1
    intent: Validate a collection of unpaid invoices
    question: Can I check a file of unpaid invoices before sending payment requests?
  phrasing_ops: 6
  slug: toqio-manage-requests-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The MeaWallet API from Toqio — 1 operation(s) for meawallet.
  name: Toqio MeaWallet API
  phrasing_intents:
  - id: deleteMeaWalletApiConfig
    intent: Delete a customer's Mea Wallet
    question: How do I remove a customer's Mea Wallet entirely?
  - id: getMeaWalletApiConfig
    intent: Get a customer's Mea Wallet API config
    question: What Mea Wallet API key and TOTP key does a customer have?
  - id: updateMeaWalletApiConfig
    intent: Update a customer's Mea Wallet API config
    question: How do I rotate the Mea Wallet API key for a customer?
  phrasing_ops: 3
  slug: toqio-meawallet-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Merchant API from Toqio — 2 operation(s) for merchant.
  name: Toqio Merchant API
  phrasing_intents:
  - id: getCompany
    intent: Get a merchant's details
    question: How do I look up a merchant's details by customer and client ID?
  - id: validateCompany
    intent: Validate a merchant for the Toqio Hub
    question: How do I check that a merchant account is valid before connecting it?
  phrasing_ops: 2
  slug: toqio-merchant-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Onboarding API from Toqio — 4 operation(s) for onboarding.
  name: Toqio Onboarding API
  phrasing_intents:
  - id: createMerchant
    intent: Create a merchant for a customer
    question: How do I create a merchant for a customer in the onboarding flow?
  - id: hostedOnboarding
    intent: Get a hosted onboarding link for a merchant
    question: How does a merchant complete onboarding after the merchant is created?
  - id: updateEndUser
    intent: Update a merchant's details
    question: How do I update a merchant's industry code or citizenship?
  - id: updateEndUserDirectors
    intent: Update a merchant's directors
    question: How do I add or update the directors of a merchant?
  phrasing_ops: 4
  slug: toqio-onboarding-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The onboarding-controller API from Toqio — 2 operation(s) for onboarding-controller.
  name: Toqio Onboarding Controller API
  phrasing_intents:
  - id: createBasicCompanyLeadViaAPIUsingPOST
    intent: Create a company lead without documents
    question: How do I create a company lead without uploading documents?
  - id: createCompanyLeadViaAPIUsingPOST
    intent: Create a corporate or sole trader client lead
    question: How do I add a sole trader or company as a client lead?
  phrasing_ops: 2
  slug: toqio-onboarding-controller-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The OTP API from Toqio — 1 operation(s) for otp.
  name: Toqio OTP API
  phrasing_intents:
  - id: resendOtp
    intent: Resend a customer's one-time password
    question: How do I send a customer a new one-time password?
  phrasing_ops: 1
  slug: toqio-otp-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The pre-signed-url-controller API from Toqio — 1 operation(s) for pre-signed-url-controller.
  name: Toqio Pre Signed URL Controller API
  phrasing_intents:
  - id: getPreSignedUrls
    intent: Get pre-signed URLs to upload documents
    question: How do I get upload URLs for a customer's documents?
  phrasing_ops: 1
  slug: toqio-pre-signed-url-controller-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Products API from Toqio — 1 operation(s) for products.
  name: Toqio Products API
  phrasing_intents:
  - id: notifyProductChanges
    intent: Notify banking providers of product changes
    question: How does the wallet sync product changes to a bank's connector?
  phrasing_ops: 1
  slug: toqio-products-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Provider API from Toqio — 1 operation(s) for provider.
  name: Toqio Provider API
  phrasing_intents:
  - id: getProviderPartnerProducts
    intent: List partner products
    question: Which partner products are available to me?
  phrasing_ops: 1
  slug: toqio-provider-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Receive request payment API from Toqio — 2 operation(s) for receive request payment.
  name: Toqio Receive request payment API
  phrasing_intents:
  - id: createCustomerAccount_1
    intent: Add a bank account for invoice payments
    question: How do I let a customer receive payments in GBP by adding their UK bank account?
  - id: getRevenueAccounts_1
    intent: List a customer's payment accounts
    question: Which bank accounts has a customer added for receiving payments?
  phrasing_ops: 2
  slug: toqio-receive-request-payment-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Security API from Toqio — 8 operation(s) for security.
  name: Toqio Security API
  phrasing_intents:
  - id: activateCard
    intent: Activate a suspended card
    question: How do I unfreeze a card that was suspended?
  - id: activateCardOTP
    intent: Activate a card with an OTP
    question: Can I activate a card with a one-time password?
  - id: getPan
    intent: Get a card's PAN, CVV and expiry
    question: How do I see a card's full number and expiry date?
  - id: getPartnerToken
    intent: Get a partner integration token
    question: How do I get a token to link a card with a third-party service?
  - id: getPin
    intent: Get a card PIN
    question: How do I retrieve my card PIN?
  - id: getPinAsync
    intent: Fetch a card PIN asynchronously (POC only)
    question: Is there an asynchronous PIN retrieval endpoint I can try in a proof-of-concept?
  - id: getTOTPSecret
    intent: Get a card's TOTP secret
    question: How do I set up authenticator app authentication for a card?
  - id: suspendCard
    intent: Suspend a card
    question: How do I freeze a card temporarily?
  phrasing_ops: 8
  slug: toqio-security-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Transaction API from Toqio — 9 operation(s) for transaction.
  name: Toqio Transaction API
  phrasing_intents:
  - id: fetchTransactions
    intent: List a customer's transactions
    question: What transactions has a customer made?
  - id: saveTransfer
    intent: Transfer money between accounts
    question: How do I send money from one of my accounts to a beneficiary?
  - id: getBankPaymentSchemes
    intent: List payment schemes for a transfer
    question: Which bank payment schemes can I use for a transfer?
  - id: getBankStatementFooter
    intent: Get a bank statement footer
    question: What text appears at the bottom of a customer's bank statement?
  - id: getDynamicButtonConfiguration
    intent: Get the dynamic button for a transaction
    question: What dynamic button is shown on a transaction?
  - id: getQuoteForCurrencyPair
    intent: Get a foreign exchange quote
    question: How many US dollars will I get for 100 euros?
  - id: getTransactionStatus
    intent: Check a transaction's status
    question: Has a transaction gone through yet?
  - id: syncTransactions
    intent: Sync a customer's transactions (deprecated)
    question: Is there an older endpoint that syncs a customer's transactions?
  phrasing_ops: 10
  slug: toqio-transaction-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Transactions information API from Toqio — 6 operation(s) for transactions information.
  name: Toqio Transactions information API
  phrasing_intents:
  - id: cancelTransferUsingDELETE
    intent: Cancel a pending transfer
    question: How do I cancel a transfer that hasn't settled yet?
  - id: getTransactionUsingGET
    intent: Get one transaction's details
    question: What accounts, amounts and status does a single transaction have?
  - id: getTransactionsUsingGET
    intent: List a customer's transactions
    question: What transactions has a customer made this month?
  - id: executeFourEyesPaymentUsingPOST
    intent: Approve a four-eyes pending payment
    question: How do I approve a payment that's waiting for four-eyes approval?
  - id: generateStatementUsingGET
    intent: Generate a PDF statement for a transaction
    question: Can I get a payment statement for a card transaction as a PDF?
  - id: getBankPaymentSchemesUsingGET
    intent: List payment schemes available for a transfer
    question: What SEPA or SWIFT payment schemes can I use to send this amount to a beneficiary?
  - id: getQuoteForCurrencyPairUsingPUT
    intent: Get a foreign exchange quote
    question: What exchange rate and fees do I get for converting currency?
  phrasing_ops: 7
  slug: toqio-transactions-information-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The User API from Toqio — 2 operation(s) for user.
  name: Toqio User API
  phrasing_intents:
  - id: getUserUsingGET
    intent: Get a user under a client
    question: How do I look up one user's details in a client?
  - id: inviteUser
    intent: Invite a new user to a client
    question: How do I add a new user to a client?
  phrasing_ops: 2
  slug: toqio-user-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The User credentials API from Toqio — 5 operation(s) for user credentials.
  name: Toqio User credentials API
  phrasing_intents:
  - id: customerKey
    intent: Generate a customer key for credential encryption
    question: How do I generate a key to encrypt a customer's credentials?
  - id: setCredentialsSecurityCode
    intent: Set a user's security code
    question: How does a user set their own security code?
  - id: setUserPassword
    intent: Set a user's password
    question: How does a user set their own password?
  - id: userCredentialSecurityQuestion
    intent: Set a user's security question answers
    question: How does a user set their security question answers?
  - id: userCredentialsUsername
    intent: Set a user's username
    question: How does a user set their own username?
  phrasing_ops: 5
  slug: toqio-user-credentials-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The User status API from Toqio — 1 operation(s) for user status.
  name: Toqio User status API
  phrasing_intents:
  - id: updateUserStatus
    intent: Set a user's compliance status
    question: How do I mark a user as compliant or non-compliant with a provider?
  phrasing_ops: 1
  slug: toqio-user-status-api
- baseURL: https://api.toq.io/wallet/api
  baseurl_source: declared
  description: The Webhook API from Toqio — 2 operation(s) for webhook.
  name: Toqio Webhook API
  phrasing_intents:
  - id: webhook_3
    intent: Handle a webhook notification for a customer
    question: How do I send a webhook notification to a customer?
  - id: webhook_4
    intent: Send a webhook to a customer's endpoint
    question: How do I send a webhook to a customer's own webhook endpoint?
  phrasing_ops: 2
  slug: toqio-webhook-api
artifact_total: 106
asyncapis:
- description: ''
  name: Toqio Webhooks
  slug: toqio-webhooks
collections:
- collection_type: open
  name: Accounts Account API
  slug: open-toqio-account-api
- collection_type: open
  name: Accounts Account Account information API
  slug: open-toqio-account-information-api
- collection_type: open
  name: Accounts Account API Endpoints API
  slug: open-toqio-api-endpoints-api
- collection_type: open
  name: Accounts Account Beneficiary actions API
  slug: open-toqio-beneficiary-actions-api
- collection_type: open
  name: Accounts Account Beneficiary API
  slug: open-toqio-beneficiary-api
- collection_type: open
  name: Accounts Account Card actions API
  slug: open-toqio-card-actions-api
- collection_type: open
  name: Accounts Account Card Details API
  slug: open-toqio-card-details-api
- collection_type: open
  name: Accounts Account Card Lifecycle API
  slug: open-toqio-card-lifecycle-api
- collection_type: open
  name: Accounts Account Card Limits API
  slug: open-toqio-card-limits-api
- collection_type: open
  name: Accounts Account Client accounts information API
  slug: open-toqio-client-accounts-information-api
- collection_type: open
  name: Accounts Account Client actions API
  slug: open-toqio-client-actions-api
- collection_type: open
  name: Accounts Account Client information API
  slug: open-toqio-client-information-api
- collection_type: open
  name: Accounts Account Compliance API
  slug: open-toqio-compliance-api
- collection_type: open
  name: Accounts Account compliance-controller API
  slug: open-toqio-compliance-controller-api
- collection_type: open
  name: Accounts Account Create transaction API
  slug: open-toqio-create-transaction-api
- collection_type: open
  name: Accounts Account Credit Cards API
  slug: open-toqio-credit-cards-api
- collection_type: open
  name: Accounts Account Custom Faculties API
  slug: open-toqio-custom-faculties-api
- collection_type: open
  name: Accounts Account Custom Ledger App Texts API
  slug: open-toqio-custom-ledger-app-texts-api
- collection_type: open
  name: Accounts Account Custom Notifications API
  slug: open-toqio-custom-notifications-api
- collection_type: open
  name: Accounts Account Customer API
  slug: open-toqio-customer-api
- collection_type: open
  name: Accounts Account Delete Account API
  slug: open-toqio-delete-account-api
- collection_type: open
  name: Accounts Account Direct debit API
  slug: open-toqio-direct-debit-api
- collection_type: open
  name: Accounts Account Dynamic Account Button Configuration API
  slug: open-toqio-dynamic-account-button-configuration-api
- collection_type: open
  name: Accounts Account Email Configuration API
  slug: open-toqio-email-configuration-api
- collection_type: open
  name: Accounts Account Fees API
  slug: open-toqio-fees-api
- collection_type: open
  name: Accounts Account Get Customer account information API
  slug: open-toqio-get-customer-account-information-api
- collection_type: open
  name: Accounts Account JWT validation API
  slug: open-toqio-jwt-validation-api
- collection_type: open
  name: Accounts Account Lending API
  slug: open-toqio-lending-api
- collection_type: open
  name: Accounts Account Lending - Lender API
  slug: open-toqio-lending-lender-api
- collection_type: open
  name: Accounts Account Lending - Loan API
  slug: open-toqio-lending-loan-api
- collection_type: open
  name: Accounts Account Lending - Loan - Offer API
  slug: open-toqio-lending-loan-offer-api
- collection_type: open
  name: Accounts Account Lending - Loan - Request API
  slug: open-toqio-lending-loan-request-api
- collection_type: open
  name: Accounts Account Manage requests API
  slug: open-toqio-manage-requests-api
- collection_type: open
  name: Accounts Account MeaWallet API
  slug: open-toqio-meawallet-api
- collection_type: open
  name: Accounts Account Merchant API
  slug: open-toqio-merchant-api
- collection_type: open
  name: Accounts Account Onboarding API
  slug: open-toqio-onboarding-api
- collection_type: open
  name: Accounts Account onboarding-controller API
  slug: open-toqio-onboarding-controller-api
- collection_type: open
  name: Accounts Account OTP API
  slug: open-toqio-otp-api
- collection_type: open
  name: Accounts Account pre-signed-url-controller API
  slug: open-toqio-pre-signed-url-controller-api
- collection_type: open
  name: Accounts Account Products API
  slug: open-toqio-products-api
- collection_type: open
  name: Accounts Account Provider API
  slug: open-toqio-provider-api
- collection_type: open
  name: Accounts Account Receive request payment API
  slug: open-toqio-receive-request-payment-api
- collection_type: open
  name: Accounts Account Security API
  slug: open-toqio-security-api
- collection_type: open
  name: Accounts Account Transaction API
  slug: open-toqio-transaction-api
- collection_type: open
  name: Accounts Account Transactions information API
  slug: open-toqio-transactions-information-api
- collection_type: open
  name: Accounts Account User API
  slug: open-toqio-user-api
- collection_type: open
  name: Accounts Account User credentials API
  slug: open-toqio-user-credentials-api
- collection_type: open
  name: Accounts Account User status API
  slug: open-toqio-user-status-api
- collection_type: open
  name: Accounts Account Webhook API
  slug: open-toqio-webhook-api
common:
- group: other
  href: https://artifacts.apis.io/toqio/capabilities/toqio-capability-edges.yml
  title: Toqio Business Capability Map
  type: CapabilityMap
  url: capabilities/toqio-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/toqio/overlays/toqio-accounts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/toqio-accounts-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://toqio.co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.toq.io/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://platform.toq.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://platform.toq.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://platform.toq.io/docs/getting-started
- group: company
  title: ''
  type: Blog
  url: https://toqio.co/insights
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TOQIO
- group: commercial
  title: ''
  type: TermsOfService
  url: https://toqio.co/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://toqio.co/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.toq.io
- group: operate
  title: ''
  type: Deprecation
  url: https://integrate.toq.io/reference/interface-contract-evolution
- group: auth
  title: ''
  type: Compliance
  url: https://integrate.toq.io/reference/third-party-risk-management-dora-compliance
- group: auth
  href: https://artifacts.apis.io/toqio/security/toqio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toqio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/toqio/scopes/toqio-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/toqio-scopes.yml
- group: auth
  href: https://artifacts.apis.io/toqio/authentication/toqio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/toqio-authentication.yml
- group: build
  href: https://artifacts.apis.io/toqio/packages/toqio-packages.yml
  title: ''
  type: Packages
  url: packages/toqio-packages.yml
- group: build
  href: https://artifacts.apis.io/toqio/packages/toqio-packages.yml
  title: ''
  type: SDKs
  url: packages/toqio-packages.yml
- group: agent
  href: https://artifacts.apis.io/toqio/mcp/toqio-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/toqio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/toqio/llms/toqio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toqio-llms.txt
- group: design
  href: https://artifacts.apis.io/toqio/conformance/toqio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/toqio-conformance.yml
- group: design
  href: https://artifacts.apis.io/toqio/errors/toqio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/toqio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/toqio/lifecycle/toqio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/toqio-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/toqio/sandbox/toqio-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/toqio-sandbox.yml
- group: design
  href: https://artifacts.apis.io/toqio/conventions/toqio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/toqio-conventions.yml
- group: design
  href: https://artifacts.apis.io/toqio/components/toqio-components.yml
  title: ''
  type: Components
  url: components/toqio-components.yml
- group: design
  href: https://artifacts.apis.io/toqio/data-model/toqio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/toqio-data-model.yml
- group: design
  href: https://artifacts.apis.io/toqio/asyncapi/toqio-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/toqio-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/toqio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/toqio/terms/toqio-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/toqio-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/toqio/privacy/toqio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/toqio-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/toqio/deprecation/toqio-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/toqio-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/toqio/compliance/toqio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/toqio-compliance.yml
- group: other
  href: https://artifacts.apis.io/toqio/eligibility/toqio-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/toqio-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/toqio/ai-preferences/toqio-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/toqio-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/toqio/data-license/toqio-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/toqio-data-license.yml
created: '2026-07-17'
description: Toqio is an embedded finance platform that lets corporates and financial institutions design, launch, and scale financial products — accounts, payments, cards, lending, and expense management — for their SME customers without building infrastructure. The platform pairs a no-code/low-code Design Studio with a REST API (OAuth 2.0 client credentials) covering accounts, transactions, beneficiaries, cards, fees, compliance/KYB, revenue collection, and notifications, plus an Integration Hub through which banks and BaaS providers plug their services into the Toqio marketplace.
image: https://toqio.co/hubfs/Home-featured.png
layout: provider
modified: '2026-07-21'
name: Toqio
nav: Providers
network: true
overview: 'Toqio publishes 17 API contracts, indexed on the [APIs.io](https://apis.io/) network as 49 APIs, including Account API, Account information API, API Endpoints API, and 46 more. Tagged areas include Embedded Finance, Fintech, Banking as a Service, Payments, and Cards.


  The Toqio catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Toqio''s developer surface includes documentation, API reference, getting-started guide, engineering blog, authentication, sandbox, and 31 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 95
  extends:
  - spectral:oas
  name: Toqio API Rules
  rule_count: 54
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 13
  slug: toqio-rules
scopes:
- name: Toqio Scopes
  scope_count: 3
  slug: toqio-scopes
  summary_line: 3 scopes · clientCredentials/password
score:
  band: developing
  composite: 53.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.72
      facet: regulatory
      mean: 19.5
      score: 37.6
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 50.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.61
  coverage:
    artifact_dirs: 38
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 31.8
    contract_quality: 53.4
    developer_ergonomics: 66.9
    discoverability: 78.6
    operational_transparency: 27.4
  previous_composite: 53.6
  provenance:
    conformance: first-party
    contracts:
      callable: 56.3
      derived: 0
      marker_coverage: 0.0
      total: 49
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/toqio/toqio-2026-08-17T082408.png
security:
- kind: authentication
  name: Toqio Authentication
  slug: toqio-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Toqio Domain Security
  slug: toqio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Issue and manage a card
  slug: toqio-issue-and-manage-card
  url: https://artifacts.apis.io/toqio/skills/toqio-issue-and-manage-card.md
- name: Make a payment to a beneficiary
  slug: toqio-make-payment
  url: https://artifacts.apis.io/toqio/skills/toqio-make-payment.md
- name: Onboard a client and open their first account
  slug: toqio-onboard-client-and-account
  url: https://artifacts.apis.io/toqio/skills/toqio-onboard-client-and-account.md
slug: toqio
tags:
- Embedded Finance
- Fintech
- Banking as a Service
- Payments
- Cards
- Corporate Banking
- Lending
- Compliance
- Small Business
website: https://toqio.co
---
