---
access_model:
  confidence: high
  label: Free self-service sandbox; production access by reviewed go-live request and separate agreement
  onboarding: unknown
  pricing: unknown
  public: true
  source:
  - https://developer.db.com/faq
  - plans/deutsche-bank-plans-pricing.yml
  trial: true
  try_now: true
agent_readiness:
  band: agent-native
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.6
  scored_at: '2026-12-26'
api_count: 34
apis:
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: The alias API contains endpoints to add, update or delete aliases for means of payment.
  name: Deutsche Bank Alias API
  phrasing_intents:
  - id: aliasBankAccountGet
    intent: Look up a bank account alias
    question: Which bank account does a given bank account alias point to?
  - id: aliasBankAccountDelete
    intent: Delete a bank account alias
    question: How do I remove a bank account alias?
  - id: aliasBankAccountAddressPatch
    intent: Update the address on a bank account alias
    question: Can I change the address attached to a bank account alias?
  - id: aliasBankAccountCreatePost
    intent: Create a bank account alias
    question: How do I create a bank account alias for a SEPA customer?
  - id: aliasBankAccountGetPost
    intent: Find the bank account alias for an IBAN
    question: Which bank account alias matches a given IBAN?
  - id: aliasCreditCardCreatePost
    intent: Create a credit card alias
    question: Can I create my own card number alias for a credit card?
  - id: aliasCreditCardGet
    intent: Look up a credit card alias
    question: Which credit card does a given credit card alias point to?
  - id: aliasCreditCardDelete
    intent: Delete a credit card alias
    question: How do I remove a credit card alias?
  phrasing_ops: 11
  slug: deutsche-bank-alias-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: The Apple Pay™ API contains endpoints to initiate a payment session to perform credit card payment transactions based on Apple Pay™ payment information.
  name: Deutsche Bank Apple Pay API
  phrasing_intents:
  - id: applepayPaymentSessionPost
    intent: Start an Apple Pay payment session
    question: How do I begin an Apple Pay payment session for a checkout event?
  - id: applepayPost
    intent: Start an Apple Pay payment session
    question: How do I initialize an Apple Pay payment for a basket?
  phrasing_ops: 2
  slug: deutsche-bank-apple-pay-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: The Authorization API from Deutsche Bank — 3 operation(s) for authorization.
  name: Deutsche Bank Authorization API
  phrasing_intents:
  - id: getToken
    intent: Get an access token
    question: How do I get an access token for the Deutsche Bank API?
  - id: getBusinessTransactionsEntitlements
    intent: Check business transaction entitlements
    question: Which business transactions is a OneID entitled to in a context?
  - id: getBranchCustomerNumberPrivileges
    intent: Check branch customer number privileges
    question: What privileges does a branch customer number have?
  phrasing_ops: 3
  slug: deutsche-bank-authorization-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: The merchant's system has to implement this endpoint to receive callback requests.
  name: Deutsche Bank Callback API
  phrasing_intents:
  - id: notifyShopPost
    intent: Notify the shop of a transaction result
    question: How does the shop confirm a transaction was successful?
  phrasing_ops: 1
  slug: deutsche-bank-callback-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: Use these endpoints to cancel existing SEPA Credit Transfers.
  name: Deutsche Bank Cancel SEPA Credit Transfers API
  phrasing_intents:
  - id: deleteByPaymentId
    intent: Cancel a SEPA credit transfer
    question: How do I cancel a single SEPA credit transfer I sent?
  - id: deleteBulkByPaymentId
    intent: Cancel a bulk SEPA credit transfer
    question: Can I cancel a whole batch of SEPA credit transfers at once?
  phrasing_ops: 2
  slug: deutsche-bank-cancel-sepa-credit-transfers-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: Use these endpoints to cancel existing SEPA Instant Credit Transfers.
  name: Deutsche Bank Cancel SEPA Instant Credit Transfers API
  phrasing_intents:
  - id: deleteSepaInstantCreditTransferByPaymentId
    intent: Cancel a single SEPA Instant Credit Transfer
    question: Can I cancel a SEPA Instant Credit Transfer that hasn't settled yet?
  - id: deleteSepaInstantCreditTransferBulkByPaymentId
    intent: Cancel a bulk SEPA Instant Credit Transfer
    question: Can I cancel a whole bulk SEPA Instant Credit Transfer?
  phrasing_ops: 2
  slug: deutsche-bank-cancel-sepa-instant-credit-transfers-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: The Cash account opening status API from Deutsche Bank — 1 operation(s) for cash account opening status.
  name: Deutsche Bank Cash account opening status API
  phrasing_intents:
  - id: cashAccountOpeningStatus
    intent: Check a cash account opening request
    question: Has my customer's cash account opening request been approved?
  phrasing_ops: 1
  slug: deutsche-bank-cash-account-opening-status-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: Lets you easily open cash accounts with Deutsche Bank, Postbank or norisbank on your customer's behalf.
  name: Deutsche Bank Cash Account Openings API
  phrasing_intents:
  - id: cashAccountOpenings
    intent: Open a cash account on behalf of a customer
    question: How do I open a cash account for a customer through the bank?
  phrasing_ops: 1
  slug: deutsche-bank-cash-account-openings-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: Gives you an overview of all savings and current accounts of your customers. With this api, you can retrieve details such as IBAN, BIC or account type which you can then use for further inquiries on t
  name: Deutsche Bank Cash Accounts API
  phrasing_intents:
  - id: getCashAccounts
    intent: List a customer's cash accounts
    question: What savings and current accounts does a customer hold?
  - id: getBrand
    intent: Get the brand of an account
    question: Which brand is a given IBAN issued under?
  phrasing_ops: 2
  slug: deutsche-bank-cash-accounts-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: Use these endpoints to create SEPA Credit Transfers. Both single and bulk payments are supported.
  name: Deutsche Bank Create SEPA Credit Transfers API
  phrasing_intents:
  - id: postRoot
    intent: Send a SEPA credit transfer
    question: How do I send a single SEPA credit transfer from my account?
  - id: postBulk
    intent: Send bulk SEPA credit transfers
    question: Can I send several SEPA transfers in one request?
  phrasing_ops: 2
  slug: deutsche-bank-create-sepa-credit-transfers-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: Use these endpoints to create SEPA Instant Credit Transfers. Both single and bulk payments are supported.
  name: Deutsche Bank Create SEPA Instant Credit Transfers API
  phrasing_intents:
  - id: performPaymentInstant
    intent: Send a SEPA Instant Credit Transfer
    question: How do I send a single SEPA Instant payment from my account?
  - id: postSepaInstantCreditTransferBulk
    intent: Send a bulk SEPA Instant payment
    question: Can I send many SEPA Instant payments in one request?
  phrasing_ops: 2
  slug: deutsche-bank-create-sepa-instant-credit-transfers-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: The Employee Share Plan Securities Account Opening API from Deutsche Bank — 2 operation(s) for employee share plan securities account opening.
  name: Deutsche Bank Employee Share Plan Securities Account Opening API
  phrasing_intents:
  - id: espSecuritiesAccountOpening
    intent: Open an employee share plan securities account
    question: How do I open an ESP securities account on a customer's behalf?
  - id: espSecuritiesAccountOpeningStatus
    intent: Check an ESP securities account opening status
    question: Has the ESP securities account opening been processed yet?
  phrasing_ops: 2
  slug: deutsche-bank-employee-share-plan-securities-account-opening-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: The eScore API contains endpoints to minimize non-payment risk.
  name: Deutsche Bank E Score API
  phrasing_intents:
  - id: escoreAddressVerificationPost
    intent: Verify a customer's address
    question: How do I check a customer's billing address against the address verification database?
  - id: escoreCreditAssessmentPost
    intent: Assess a customer's creditworthiness
    question: What negative features are on file for a customer, like collection proceedings?
  - id: escoreRppPost
    intent: Check a bank account for return debit notes
    question: Can I check a customer's bank account for known return debit notes?
  - id: escoreScoringPost
    intent: Score a customer with address, credit and scoring
    question: Can I get a combined score that includes address verification and credit assessment?
  phrasing_ops: 4
  slug: deutsche-bank-escore-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: The ForgeRock Auth Tree API from Deutsche Bank — 1 operation(s) for forgerock auth tree.
  name: Deutsche Bank ForgeRock Auth Tree API
  phrasing_intents:
  - id: authenticateTreeStep
    intent: Start or continue an authentication tree
    question: How do I kick off an authentication flow in ForgeRock AM?
  phrasing_ops: 1
  slug: deutsche-bank-forgerock-auth-tree-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: The ForgeRock OAuth API from Deutsche Bank — 2 operation(s) for forgerock oauth.
  name: Deutsche Bank ForgeRock OAuth API
  phrasing_intents:
  - id: authorize
    intent: Start the OAuth login flow
    question: How do I send a user to the login page for a realm?
  - id: exchangeToken
    intent: Exchange an authorization code for tokens
    question: How do I turn an authorization code into access and ID tokens?
  phrasing_ops: 2
  slug: deutsche-bank-forgerock-oauth-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: The ForgeRock Session API from Deutsche Bank — 1 operation(s) for forgerock session.
  name: Deutsche Bank ForgeRock Session API
  phrasing_intents:
  - id: logout
    intent: Log out the current session
    question: How do I log out the user from the current session?
  phrasing_ops: 1
  slug: deutsche-bank-forgerock-session-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: The Forms API contains endpoints to initialize a form service interaction. It allows the merchant to redirect the customer to a customizable frontend page where the customer may enter sensitive paymen
  name: Deutsche Bank Forms API
  phrasing_intents:
  - id: formAliasBankAccountPost
    intent: Create a bank account alias form
    question: How do I collect a customer's bank account and save it as an alias?
  - id: formAliasCreditCardPost
    intent: Create a credit card alias form
    question: How do I let a customer save a credit card for later use?
  - id: formAliasKlarnaPost
    intent: Create a Klarna payment alias form
    question: How do I collect a customer's Klarna payment details and save them as an alias?
  - id: formCheckoutPost
    intent: Redirect to a checkout page
    question: How do I send a customer to a checkout page where they choose a payment method?
  - id: formCreditCardPost
    intent: Collect credit card details for a transaction
    question: How do I collect a customer's credit card details for a payment?
  - id: formDirectDebitPost
    intent: Collect bank account details for a direct debit
    question: How do I collect a customer's bank account for a direct debit?
  - id: formGiropayInitPost
    intent: Start a giropay transaction
    question: How do I start a giropay payment for a customer?
  - id: formKlarnaInitPost
    intent: Start a Klarna transaction
    question: How do I start a Klarna pre-authorization or authorization?
  phrasing_ops: 17
  slug: deutsche-bank-forms-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: Use these endpoints to retrieve the details of SEPA Credit Transfers, both for single and bulk payments.
  name: Deutsche Bank Get details for SEPA Credit Transfers API
  phrasing_intents:
  - id: getByPaymentId
    intent: Get a SEPA credit transfer
    question: What are the details of a SEPA credit transfer I sent?
  - id: getBulkByPaymentId
    intent: Get a bulk SEPA credit transfer
    question: Can I retrieve the details of a bulk SEPA credit transfer?
  phrasing_ops: 2
  slug: deutsche-bank-get-details-for-sepa-credit-transfers-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: Use these endpoints to retrieve the details of SEPA Instant Credit Transfers, both for single and bulk payments.
  name: Deutsche Bank Get details for SEPA Instant Credit Transfers API
  phrasing_intents:
  - id: getSepaInstantCreditTransferByPaymentId
    intent: Get a SEPA instant credit transfer
    question: What are the details of a SEPA instant credit transfer I sent?
  - id: getSepaInstantCreditTransferBulkByPaymentId
    intent: Get a bulk SEPA instant credit transfer
    question: How do I check the details of a bulk SEPA instant credit transfer?
  phrasing_ops: 2
  slug: deutsche-bank-get-details-for-sepa-instant-credit-transfers-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: Use these endpoints to retrieve the processing status of SEPA Credit Transfers, both for single and bulk payments.
  name: Deutsche Bank Get status for SEPA Credit Transfers API
  phrasing_intents:
  - id: getByPaymentIdStatus
    intent: Check the status of a SEPA credit transfer
    question: Has my SEPA credit transfer been credited yet?
  - id: getBulkByPaymentIdStatus
    intent: Check the status of a bulk SEPA credit transfer
    question: What is the status of a bulk SEPA credit transfer?
  phrasing_ops: 2
  slug: deutsche-bank-get-status-for-sepa-credit-transfers-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: Use these endpoints to retrieve the processing status of SEPA Instant Credit Transfers, both for single and bulk payments.
  name: Deutsche Bank Get status for SEPA Instant Credit Transfers API
  phrasing_intents:
  - id: getPaymentStatus
    intent: Check a SEPA Instant Credit Transfer
    question: Has my SEPA Instant Credit Transfer been credited yet?
  - id: getSepaInstantCreditTransferBulkByPaymentIdStatus
    intent: Check a bulk SEPA Instant Credit Transfer
    question: What is the status of a bulk SEPA Instant Credit Transfer?
  phrasing_ops: 2
  slug: deutsche-bank-get-status-for-sepa-instant-credit-transfers-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: Use these endpoints to check the Verification of Payee (VoP) details for your SEPA Credit Transfers, whether you're making a single payment or a bulk transfer.
  name: Deutsche Bank Get VoP details for SEPA Credit Transfers API
  phrasing_intents:
  - id: getByPaymentIdVopDetails
    intent: Get VoP details for a single SEPA payment
    question: How do I verify the beneficiary name against the IBAN for one SEPA credit transfer?
  - id: getBulkByPaymentIdVopDetails
    intent: Get VoP details for a bulk SEPA payment
    question: How do I verify the payee details for a bulk SEPA credit transfer?
  phrasing_ops: 2
  slug: deutsche-bank-get-vop-details-for-sepa-credit-transfers-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: Use these endpoints to check the Verification of Payee (VoP) details for your SEPA Instant Credit Transfers, whether you're making a single payment or a bulk transfer.
  name: Deutsche Bank Get VoP details for SEPA Instant Credit Transfers API
  phrasing_intents:
  - id: getSepaInstantCreditTransferByPaymentIdVopDetails
    intent: Get payee verification for a single SEPA instant payment
    question: How do I confirm the beneficiary name matches the IBAN on a single SEPA instant payment?
  - id: getSepaInstantCreditTransferBulkByPaymentIdVopDetails
    intent: Get payee verification for a bulk SEPA instant payment
    question: How do I confirm the beneficiary name matches the IBAN on a bulk SEPA instant payment?
  phrasing_ops: 2
  slug: deutsche-bank-get-vop-details-for-sepa-instant-credit-transfers-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: The Google Pay™ API contains endpoints to perform credit card payment transactions based on Google Pay™ payment information.
  name: Deutsche Bank Google Pay API
  phrasing_intents:
  - id: googlepayPost
    intent: Pay with Google Pay
    question: How do I charge a customer's Google Pay card?
  phrasing_ops: 1
  slug: deutsche-bank-google-pay-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: The Headless 3-D Secure API contains endpoints to conduct headless 3-D Secure transactions.
  name: Deutsche Bank Headless 3-D Secure API
  phrasing_intents:
  - id: headless3DSecureFinalPost
    intent: Finalize a headless 3-D Secure transaction
    question: How do I finish a 3-D Secure transaction after the payer authentication response?
  - id: headless3DSecureInitializePost
    intent: Start a headless 3-D Secure transaction
    question: How do I begin a headless 3-D Secure transaction for a card payment?
  - id: headless3DSecureMethodCompletedPost
    intent: Report completion of the 3-D Secure method
    question: How do I tell the issuer the 3-D Secure method was completed?
  phrasing_ops: 3
  slug: deutsche-bank-headless-3-d-secure-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: The iFrame API contains an endpoint to initialize an iFrame interaction. It allows the merchant to embed specific elements of a frontend page into their own web page. Entry of sensitive data is done i
  name: Deutsche Bank I Frame API
  phrasing_intents:
  - id: iFrameInitializePost
    intent: Prepare an iFrame for card entry
    question: How do I start a card entry iFrame for a payment?
  phrasing_ops: 1
  slug: deutsche-bank-iframe-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: Information related operations.
  name: Deutsche Bank Info API
  phrasing_intents:
  - id: infoBanksPSD2Get
    intent: Find PSD2-capable banks
    question: Which banks support PSD2 and match a bank code?
  - id: infoPsd2AccountInfoGet
    intent: Get PSD2 account details from an event
    question: What bank account details were stored in a PSD2 event?
  phrasing_ops: 2
  slug: deutsche-bank-info-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: Investment Order Subscription Api
  name: Deutsche Bank Investments Order Subscription API
  phrasing_intents:
  - id: investmentsOrdersGet
    intent: List investment order subscriptions
    question: Which investment order subscriptions have I set up?
  - id: investmentsOrdersPost
    intent: Subscribe to investment order events
    question: How do I get notified when investment orders are created?
  - id: investmentsOrdersSubscriptionIdDelete
    intent: Delete an investment order subscription
    question: How do I stop investment order notifications?
  - id: investmentsOrdersSubscriptionIdPatch
    intent: Update an investment order subscription
    question: Can I change the details of an existing investment order subscription?
  - id: investmentSubscriptionActivation
    intent: Activate an investment order subscription
    question: How do I activate a previously registered investment order notification URL?
  phrasing_ops: 5
  slug: deutsche-bank-investments-order-subscription-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: The Loan Offers API from Deutsche Bank — 5 operation(s) for loan offers.
  name: Deutsche Bank Loan Offers API
  phrasing_intents:
  - id: postOffers
    intent: Request a loan offer for a customer
    question: How do I request a loan offer for a customer?
  - id: getOfferStatus
    intent: Check the status of a loan offer
    question: Has the bank approved the loan offer I requested?
  - id: uploadDocumentUsingDocumentInfo
    intent: Upload a document for a loan offer
    question: How do I upload a salary certificate for a loan offer?
  - id: notifyDocumentsUpload
    intent: Commit documents and start processing a loan offer
    question: How do I tell the bank processing has finished on my loan documents?
  - id: generateTransactionId
    intent: Generate a transaction ID for loan documents
    question: How do I get a fresh transaction ID before uploading loan documents?
  phrasing_ops: 5
  slug: deutsche-bank-loan-offers-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: The Managed Mandate API contains endpoints to work with managed mandates.
  name: Deutsche Bank Managed Mandate API
  phrasing_intents:
  - id: managedmandateDiscardPost
    intent: Manage a direct debit mandate
    question: How do I accept or reject a direct debit mandate?
  phrasing_ops: 1
  slug: deutsche-bank-managed-mandate-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: Change an existing order or preview a change of an existing order
  name: Deutsche Bank Order Change API
  phrasing_intents:
  - id: orderChange
    intent: Change an accepted securities order
    question: Can I change the limit price of an order that has already been accepted?
  - id: changeSecurityOrderPreview
    intent: Preview a change to an accepted securities order
    question: Can I see the estimated costs of an order change before actually submitting it?
  phrasing_ops: 2
  slug: deutsche-bank-order-change-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: Delete an existing order
  name: Deutsche Bank Order Delete API
  phrasing_intents:
  - id: orderDelete
    intent: Cancel an accepted investment order
    question: Can I cancel an order that has already been executed?
  phrasing_ops: 1
  slug: deutsche-bank-order-delete-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: Retrieve details on existing orders
  name: Deutsche Bank Order Details API
  phrasing_intents:
  - id: orderBookList
    intent: List open investment orders
    question: What orders are currently open in my securities account?
  - id: orderDetails
    intent: Get an investment order's details
    question: What is the status of a specific order I placed?
  phrasing_ops: 2
  slug: deutsche-bank-order-details-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: Create an order or preview an order creation
  name: Deutsche Bank Order Entry API
  phrasing_intents:
  - id: orderEntry
    intent: Place an investment order
    question: How do I submit a buy or sell order for a stock or fund?
  - id: bulkOrderEntry
    intent: Place a block order for many customers
    question: Can I buy or sell a security for a group of customers in one block order?
  - id: orderEntryPreview
    intent: Preview an investment order before placing it
    question: Can I see estimated costs before actually placing an order?
  - id: costInformation
    intent: Get estimated costs for a security
    question: What will the transaction costs be for a given market value and order type?
  phrasing_ops: 4
  slug: deutsche-bank-order-entry-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: Produce a PDF with the estimated expenses for an order execution or modification.
  name: Deutsche Bank Order Expense Report API
  phrasing_intents:
  - id: estimatedExpenseReport
    intent: Get an estimated expense report for an order
    question: Can I get a PDF of the estimated expenses for an order I'm about to place?
  phrasing_ops: 1
  slug: deutsche-bank-order-expense-report-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: The Password Encryption API from Deutsche Bank — 1 operation(s) for password encryption.
  name: Deutsche Bank Password Encryption API
  phrasing_intents:
  - id: getPasswordEncryptionJwk
    intent: Get the public key for password encryption
    question: Which public key does the password encryption endpoint use?
  phrasing_ops: 1
  slug: deutsche-bank-password-encryption-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: The Payment API contains endpoints to add or modify payment transactions. When using the API, the merchant is only integrated to the API at the backend. All use cases are triggered via an API call. It
  name: Deutsche Bank Payment API
  phrasing_intents:
  - id: paymentCreditCardPost
    intent: Charge a card for a payment event
    question: How do I charge a card for a payment event?
  - id: paymentDirectDebitPost
    intent: Debit a customer's bank account for a payment event
    question: How do I debit a customer's bank account for a payment event?
  - id: paymentEventGet
    intent: Get a payment event and its transactions
    question: What transactions are in a payment event?
  - id: paymentKlarnaPost
    intent: Pay with Klarna for a payment event
    question: How do I take a Klarna payment for a payment event?
  - id: paymentTxActionPost
    intent: Capture, reverse or refund a transaction
    question: How do I capture a transaction?
  - id: paymentTxGet
    intent: Get a single transaction
    question: What are the details of one transaction?
  phrasing_ops: 6
  slug: deutsche-bank-payment-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: The Payment Link API contains endpoints to prepare payments your customers can carry out later by using the provided link.
  name: Deutsche Bank Payment Link API
  phrasing_intents:
  - id: paymentlinkCheckoutPost
    intent: Create a payment link for a customer to pay later
    question: How do I give a customer a link to pay me later?
  - id: paymentlinkEventGet
    intent: Get a payment link
    question: Is a payment link still active?
  - id: paymentlinkManagementDeactivatePost
    intent: Deactivate a payment link
    question: Can I stop a payment link from being used?
  - id: paymentlinkManagementUpdatePost
    intent: Change a payment link's expiry
    question: Can I extend the expiry of a payment link?
  phrasing_ops: 4
  slug: deutsche-bank-payment-link-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: The Processing Orders API from Deutsche Bank — 2 operation(s) for processing orders.
  name: Deutsche Bank Processing Orders API
  phrasing_intents:
  - id: createProcessingOrders
    intent: Create a document processing order
    question: How do I start a manual document processing order?
  - id: uploadDocument
    intent: Upload a document image for later use
    question: Can I upload a scanned document image in advance to attach to an order later?
  phrasing_ops: 2
  slug: deutsche-bank-processing-orders-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: Verifies if the provided IBAN is reachable for an SEPA Instant Credit Transfer
  name: Deutsche Bank Reachability Status API
  phrasing_intents:
  - id: getReachabilityStatus
    intent: Check if an IBAN is reachable for instant payments
    question: Is this IBAN reachable for a SEPA Instant Credit Transfer?
  phrasing_ops: 1
  slug: deutsche-bank-reachability-status-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: The Risk Management API contains endpoints to add and remove risk list entries and to calculate a risk score.
  name: Deutsche Bank Risk Management API
  phrasing_intents:
  - id: riskmanagementEntryPost
    intent: Add or remove a risk list entry
    question: How do I add a customer's email to the negative list?
  - id: riskmanagementScoringPost
    intent: Score a transaction for risk
    question: What is the risk score for a transaction with a given basket and amount?
  phrasing_ops: 2
  slug: deutsche-bank-risk-management-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: Use these endpoints for Second Factory Retry of existing SEPA Instant Credit Transfers.
  name: Deutsche Bank Second Factor Retry API
  phrasing_intents:
  - id: patchSepaInstantCreditTransferByPaymentId
    intent: Retry the second factor for a SEPA Instant Credit Transfer
    question: How do I retry the second factor for a SEPA Instant Credit Transfer that failed?
  - id: patchSepaInstantCreditTransferBulkByPaymentId
    intent: Retry second factor auth for a SEPA Instant payment
    question: The second factor failed on my SEPA Instant transfer, can I retry it without starting over?
  - id: patchByPaymentId
    intent: Retry the second factor for a SEPA Credit Transfer
    question: How do I retry the second factor for a SEPA Credit Transfer that failed?
  - id: patchBulkByPaymentId
    intent: Retry the second factor for a bulk SEPA Credit Transfer
    question: Can I retry the second factor on a bulk SEPA Credit Transfer?
  phrasing_ops: 4
  slug: deutsche-bank-second-factor-retry-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: Get static data on Securities
  name: Deutsche Bank Security Statics API
  phrasing_intents:
  - id: securityMarketPlaces
    intent: Find market places for a security
    question: On which exchanges can a German security be traded?
  phrasing_ops: 1
  slug: deutsche-bank-security-statics-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: Get price information for a given security
  name: Deutsche Bank Support API
  phrasing_intents:
  - id: orderQuotes
    intent: Get price quotes for a security
    question: What is the current price of a stock or fund?
  phrasing_ops: 1
  slug: deutsche-bank-support-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: Swaggers/OpenAPI repository
  name: Deutsche Bank Swaggers API
  phrasing_intents:
  - id: rootGet
    intent: List known Swagger definitions
    question: Which Swagger definitions are known to the swagger service?
  - id: swaggeridSwaggerGet
    intent: Get a Swagger definition
    question: How do I fetch a Swagger definition by its ID?
  phrasing_ops: 2
  slug: deutsche-bank-swaggers-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: Tenants
  name: Deutsche Bank Tenants API
  phrasing_intents:
  - id: getAllTenants
    intent: List all tenant definitions
    question: Which tenant definitions exist in the API?
  - id: getDefaultTenant
    intent: Get the default tenant definition
    question: What is the default tenant definition?
  - id: getTenantById
    intent: Get a tenant definition
    question: How do I look up one tenant definition by ID?
  phrasing_ops: 3
  slug: deutsche-bank-tenants-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: Provides an easy and accurate way to prove recent income and rent payments to describe the financial situation of a customer.
  name: Deutsche Bank Transaction Analysis API
  phrasing_intents:
  - id: getTransactionAnalysisIncome
    intent: Get an income certificate from transaction history
    question: Can I get a bank-verified income certificate from my transaction history?
  - id: getTransactionAnalysisRent
    intent: Get a rent certificate from transaction history
    question: Can I get a bank-verified rent certificate from my transaction history?
  phrasing_ops: 2
  slug: deutsche-bank-transaction-analysis-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: The Transaction Authorization API from Deutsche Bank — 4 operation(s) for transaction authorization.
  name: Deutsche Bank Transaction Authorization API
  phrasing_intents:
  - id: getChallengeMethodsV2
    intent: List 2FA challenge methods
    question: Which challenge methods can I use for two-factor authorization?
  - id: createChallengeV2
    intent: Start a 2FA challenge
    question: How do I start a challenge for a transaction?
  - id: verifyPushTANChallengeV2
    intent: Check a PushTAN challenge
    question: Has the customer approved the PushTAN challenge?
  - id: verifyChallengeV2
    intent: Reply to a challenge and get a proof token
    question: How do I submit a TAN to complete a challenge?
  - id: switchMethodV2
    intent: Switch a challenge to another method
    question: Can I change the challenge method after starting one?
  phrasing_ops: 5
  slug: deutsche-bank-transaction-authorization-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: Transactions Subscription Api
  name: Deutsche Bank Transaction Subscription API
  phrasing_intents:
  - id: transactionsGet
    intent: List transaction event subscriptions
    question: Which accounts have transaction event subscriptions set up?
  - id: transactionsPost
    intent: Subscribe to transaction events
    question: How do I get notified when transactions arrive on an account?
  - id: transactionsSubscriptionIdDelete
    intent: Delete a transaction event subscription
    question: How do I stop transaction event notifications for one subscription?
  - id: transactionsSubscriptionIdPatch
    intent: Update a transaction event subscription
    question: Can I change the details of an existing transaction event subscription?
  - id: subscriptionActivation
    intent: Activate a transaction event subscription
    question: How do I activate a transaction event subscription after registering a notification URL?
  phrasing_ops: 5
  slug: deutsche-bank-transaction-subscription-api
- baseURL: https://api.db.com/gw/dbapi
  baseurl_source: declared
  description: Provides all transactions information from your customers' savings and current accounts for the last 13 months.
  name: Deutsche Bank Transactions API
  phrasing_intents:
  - id: getCashAccountTransactions
    intent: Read cash account transactions
    question: How do I get the transaction history for my current account?
  - id: getCashAccountTransactionById
    intent: Read a single cash transaction
    question: How do I look up one transaction by its id?
  phrasing_ops: 2
  slug: deutsche-bank-transactions-api
artifact_total: 64
asyncapis:
- description: ''
  name: Deutsche Bank Webhooks
  slug: deutsche-bank-webhooks
common:
- group: other
  href: https://artifacts.apis.io/deutsche-bank/capabilities/deutsche-bank-capability-edges.yml
  title: Deutsche Bank Business Capability Map
  type: CapabilityMap
  url: capabilities/deutsche-bank-capability-edges.yml
- group: start
  title: Deutsche Bank Developer Portal
  type: DeveloperPortal
  url: https://developer.db.com/
- group: docs
  title: API Documentation
  type: Documentation
  url: https://developer.db.com/apidocumentation
- group: docs
  title: API Explorer
  type: APIReference
  url: https://developer.db.com/apiexplorer
- group: start
  title: Getting Started Guide
  type: GettingStarted
  url: https://developer.db.com/apidocumentation/apigettingstartedguide/introduction
- group: start
  title: Registration
  type: SignUp
  url: https://developer.db.com/registration
- group: operate
  title: Contact
  type: Support
  url: https://developer.db.com/contact
- group: operate
  title: FAQ
  type: HelpCenter
  url: https://developer.db.com/faq
- group: company
  title: Developer Portal Blog
  type: Blog
  url: https://developer.db.com/blog
- group: operate
  title: Release Notes
  type: ChangeLog
  url: https://developer.db.com/releasenotes
- group: operate
  href: https://artifacts.apis.io/deutsche-bank/changelog/deutsche-bank-changelog.yml
  title: Release Notes (structured)
  type: ChangeLog
  url: changelog/deutsche-bank-changelog.yml
- group: commercial
  title: Terms and Conditions
  type: TermsOfService
  url: https://developer.db.com/termsandconditions
- group: commercial
  title: Privacy Notice
  type: PrivacyPolicy
  url: https://developer.db.com/privacynotice
- group: company
  title: Partner Network
  type: Partners
  url: https://developer.db.com/partnernetwork
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/deutschebank
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/deutsche-bank
- group: company
  title: Deutsche Bank
  type: Website
  url: https://www.db.com/
- group: auth
  href: https://artifacts.apis.io/deutsche-bank/authentication/deutsche-bank-authentication.yml
  title: ''
  type: Authentication
  url: authentication/deutsche-bank-authentication.yml
- group: auth
  href: https://artifacts.apis.io/deutsche-bank/scopes/deutsche-bank-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/deutsche-bank-scopes.yml
- group: design
  href: https://artifacts.apis.io/deutsche-bank/conventions/deutsche-bank-conventions.yml
  title: ''
  type: Conventions
  url: conventions/deutsche-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/deutsche-bank/conventions/deutsche-bank-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/deutsche-bank-conventions.yml
- group: design
  href: https://artifacts.apis.io/deutsche-bank/errors/deutsche-bank-problem-types.yml
  title: Problem types
  type: ErrorCatalog
  url: errors/deutsche-bank-problem-types.yml
- group: design
  href: https://artifacts.apis.io/deutsche-bank/errors/deutsche-bank-error-codes.yml
  title: 190 numeric error codes
  type: ErrorCodes
  url: errors/deutsche-bank-error-codes.yml
- group: design
  href: https://artifacts.apis.io/deutsche-bank/conformance/deutsche-bank-conformance.yml
  title: ''
  type: Conformance
  url: conformance/deutsche-bank-conformance.yml
- group: auth
  href: https://artifacts.apis.io/deutsche-bank/conformance/deutsche-bank-conformance.yml
  title: PSD2, SEPA, VoP and OAuth/OIDC conformance
  type: Compliance
  url: conformance/deutsche-bank-conformance.yml
- group: design
  href: https://artifacts.apis.io/deutsche-bank/lifecycle/deutsche-bank-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/deutsche-bank-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/deutsche-bank/sandbox/deutsche-bank-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/deutsche-bank-sandbox.yml
- group: design
  href: https://artifacts.apis.io/deutsche-bank/asyncapi/deutsche-bank-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/deutsche-bank-webhooks.yml
- group: design
  href: https://artifacts.apis.io/deutsche-bank/data-model/deutsche-bank-data-model.yml
  title: ''
  type: DataModel
  url: data-model/deutsche-bank-data-model.yml
- group: build
  href: https://artifacts.apis.io/deutsche-bank/packages/deutsche-bank-packages.yml
  title: ''
  type: Packages
  url: packages/deutsche-bank-packages.yml
- group: design
  href: https://artifacts.apis.io/deutsche-bank/components/deutsche-bank-components.yml
  title: ''
  type: Components
  url: components/deutsche-bank-components.yml
- group: commercial
  href: https://artifacts.apis.io/deutsche-bank/plans/deutsche-bank-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deutsche-bank-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/deutsche-bank/rate-limits/deutsche-bank-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/deutsche-bank-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/deutsche-bank/mcp/deutsche-bank-mcp.yml
  title: Derived candidate tool surface (no server ships)
  type: MCPServer
  url: mcp/deutsche-bank-mcp.yml
- group: agent
  href: https://artifacts.apis.io/deutsche-bank/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/deutsche-bank/llms/deutsche-bank-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deutsche-bank-llms.txt
- group: agent
  href: https://artifacts.apis.io/deutsche-bank/well-known/deutsche-bank-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/deutsche-bank-well-known.yml
- group: auth
  href: https://artifacts.apis.io/deutsche-bank/well-known/deutsche-bank-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/deutsche-bank-security.txt
- group: auth
  href: https://artifacts.apis.io/deutsche-bank/security/deutsche-bank-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/deutsche-bank-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/deutsche-bank/security/deutsche-bank-vulnerability-disclosure.yml
  title: Security disclosure
  type: Security
  url: security/deutsche-bank-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/deutsche-bank/security/deutsche-bank-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deutsche-bank-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/deutsche-bank/finops/deutsche-bank-finops.yml
  title: ''
  type: FinOps
  url: finops/deutsche-bank-finops.yml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-dbapi-addresses-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-dbapi-addresses-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-dbapi-ageCertificate-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-dbapi-ageCertificate-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-dbapi-banking-cashAccountOpenings-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-dbapi-banking-cashAccountOpenings-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-dbapi-cashAccounts-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-dbapi-cashAccounts-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-dbapi-creditCardTransactions-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-dbapi-creditCardTransactions-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-dbapi-creditCards-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-dbapi-creditCards-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-dbapi-customerSolvency-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-dbapi-customerSolvency-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-dbapi-investments-assets-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-dbapi-investments-assets-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-dbapi-investments-earningTransactions-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-dbapi-investments-earningTransactions-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-dbapi-investments-espSecuritiesAccounts-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-dbapi-investments-espSecuritiesAccounts-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-dbapi-investments-orders-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-dbapi-investments-orders-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-dbapi-investments-performances-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-dbapi-investments-performances-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-dbapi-investments-reports-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-dbapi-investments-reports-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-dbapi-investments-securityAccounts-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-dbapi-investments-securityAccounts-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-dbapi-investments-securityTransactions-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-dbapi-investments-securityTransactions-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-dbapi-loanOffers-privatebanking-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-dbapi-loanOffers-privatebanking-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-dbapi-loanOffers-privatebanking-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-dbapi-loanOffers-privatebanking-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-dbapi-partners-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-dbapi-partners-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-dbapi-payments-sepaInstantCreditTransfer-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-dbapi-payments-sepaInstantCreditTransfer-v3-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-dbapi-processingOrders-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-dbapi-processingOrders-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-dbapi-processingOrders-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-dbapi-processingOrders-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-dbapi-sepaCreditTransfer-v3-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-dbapi-sepaCreditTransfer-v3-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-dbapi-sepaDirectDebit-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-dbapi-sepaDirectDebit-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-dbapi-subscriptions-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-dbapi-subscriptions-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-dbapi-swaggers-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-dbapi-swaggers-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-dbapi-transactionAnalysis-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-dbapi-transactionAnalysis-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-dbapi-transactionAuthorization-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-dbapi-transactionAuthorization-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-dbapi-transactions-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-dbapi-transactions-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-dbapi-verifyCustomer-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-dbapi-verifyCustomer-v1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-merchant-solution-callback-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-merchant-solution-callback-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-merchant-solution-callback-v2_1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-merchant-solution-callback-v2_1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-merchant-solution-security-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-merchant-solution-security-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-merchant-solution-security-v2_1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-merchant-solution-security-v2_1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-merchant-solution-services-v2-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-merchant-solution-services-v2-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-merchant-solution-services-v2.1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-merchant-solution-services-v2.1-overlay.yaml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/overlays/deutsche-bank-oneid-fakerock-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/deutsche-bank-oneid-fakerock-v1-overlay.yaml
- group: commercial
  href: https://artifacts.apis.io/deutsche-bank/terms/deutsche-bank-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/deutsche-bank-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/privacy/deutsche-bank-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/deutsche-bank-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/deutsche-bank/eligibility/deutsche-bank-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/deutsche-bank-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/deutsche-bank/ai-preferences/deutsche-bank-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/deutsche-bank-ai-preferences.yml
created: '2025-02-08'
description: 'Deutsche Bank is a global financial institution headquartered in Frankfurt, providing retail, corporate and investment banking, asset management and wealth management. Its developer programme - dbAPI, published at developer.db.com - goes well beyond the PSD2 regulatory minimum: 36 first-party OpenAPI 3.0.x contracts covering 195 operations across banking, cards, payments, investments, lending, onboarding, reference data and merchant acquiring, all retrievable from Deutsche Bank''s own public swagger catalogue. The same contracts serve three tenants - Deutsche Bank, norisbank and Postbank. Access is OAuth 2.0 / OpenID Connect with 42 published scopes, PSD2 strong customer authentication exposed as its own API, a free self-service simulation gateway with persona-based test users, and a reviewed go-live process for production data.'
finops:
- has_sources: true
  method: derived
  name: Deutsche Bank Finops
  primary_unit: ''
  service_category: ''
  slug: deutsche-bank-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/deutsche-bank.png
layout: provider
mcp_servers:
- description: Deutsche Bank ships NO Model Context Protocol server. This is a DERIVED candidate tool surface, computed from the read-safe operations in Deutsche Bank's own published OpenAPI contracts so the shape o
  name: Derived candidate tool surface (no server ships)
  slug: derived-candidate-tool-surface-no-server-ships
modified: '2026-09-06'
name: Deutsche Bank
nav: Providers
network: true
overview: 'Deutsche Bank publishes 34 API contracts, indexed on the [APIs.io](https://apis.io/) network as 50 APIs, including Alias API, Apple Pay API, Authorization API, and 47 more. Tagged areas include Banking, Finance, Wealth Management, Open Banking, and PSD2.


  The Deutsche Bank catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Deutsche Bank''s developer surface includes documentation, API reference, getting-started guide, signup flow, support, engineering blog, changelog, and 75 more developer resources.'
plans:
- name: Deutsche Bank Plans Pricing
  plan_count: 0
  slug: deutsche-bank-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: Deutsche Bank Rate Limits
  slug: deutsche-bank-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Deutsche Bank API Rules
  rule_count: 68
  severity_counts:
    error: 43
    hint: 0
    info: 3
    warn: 22
  slug: deutsche-bank-rules
scopes:
- name: Deutsche Bank Scopes
  scope_count: 42
  slug: deutsche-bank-scopes
  summary_line: 42 scopes
score:
  band: developing
  composite: 49.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.21
      facet: regulatory
      mean: 20.4
      score: 41.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.44
  coverage:
    artifact_dirs: 38
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 62.3
    developer_ergonomics: 36.6
    discoverability: 78.6
    operational_transparency: 35.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 49.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 50
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: psd2
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 41.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/deutsche-bank/deutsche-bank-2026-06-20T175943.png
security:
- kind: authentication
  name: Deutsche Bank Authentication
  slug: deutsche-bank-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Deutsche Bank Domain Security
  slug: deutsche-bank-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Deutsche Bank Vulnerability Disclosure
  slug: deutsche-bank-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 4
skills:
- name: deutsche-bank-account-and-transaction-read
  slug: deutsche-bank-account-and-transaction-read
  url: https://artifacts.apis.io/deutsche-bank/skills/deutsche-bank-account-and-transaction-read.md
- name: deutsche-bank-event-subscriptions
  slug: deutsche-bank-event-subscriptions
  url: https://artifacts.apis.io/deutsche-bank/skills/deutsche-bank-event-subscriptions.md
- name: deutsche-bank-securities-order
  slug: deutsche-bank-securities-order
  url: https://artifacts.apis.io/deutsche-bank/skills/deutsche-bank-securities-order.md
- name: deutsche-bank-sepa-credit-transfer
  slug: deutsche-bank-sepa-credit-transfer
  url: https://artifacts.apis.io/deutsche-bank/skills/deutsche-bank-sepa-credit-transfer.md
slug: deutsche-bank
tags:
- Banking
- Finance
- Wealth Management
- Open Banking
- PSD2
- Payments
- SEPA
- Investment
- Credit Cards
- Merchant Solutions
- Germany
- Financial Services
website: https://www.db.com/
---
