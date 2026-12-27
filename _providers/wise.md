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
  - security
  - sandbox
  trial: false
  try_now: true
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
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 141
  human_in_the_loop: 5
  name: Wise Agentic Access
  operation_count: 238
  slug: wise-agentic-access
  summary_line: 238 operations · 141 acting · 5 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: Activity represents a snapshot of a performed action for a profile.
  name: Wise Activity API
  phrasing_intents:
  - id: activityList
    intent: List a profile's activities
    question: What has happened on my Wise profile recently?
  phrasing_ops: 1
  slug: wise-activity-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Manage physical addresses associated with user profiles. Address requirements vary by country — use the address requirements endpoints to dynamically discover which fields are needed before creating a
  name: Wise Address API
  phrasing_intents:
  - id: addressCreate
    intent: Add or update an address on a profile
    question: How do I add a recipient address to my profile?
  - id: addressList
    intent: List addresses on a profile
    question: Which addresses are on my Wise profile?
  - id: addressGet
    intent: Get an address by ID
    question: What are the details of a specific address?
  - id: addressRequirementsGet
    intent: Get the address fields I must fill in
    question: What fields does each country require for a shipping address?
  - id: addressRequirementsPost
    intent: Discover required fields for an address
    question: How do I find out which extra fields are required once I pick a country?
  phrasing_ops: 5
  slug: wise-address-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: 'Create and manage balance accounts within a multi-currency account. Each profile can hold multiple balance accounts in different currencies. A `STANDARD` balance is limited to one per currency, while '
  name: Wise Balance API
  phrasing_intents:
  - id: balanceCreate
    intent: Open a new savings or standard balance
    question: How do I open a savings jar for a profile?
  - id: balanceList
    intent: List a profile's multi-currency balances
    question: What balances does my Wise profile hold in each currency?
  - id: balanceGet
    intent: Get a balance account by ID
    question: What are the details of one balance account on a profile?
  - id: balanceDelete
    intent: Close a balance account
    question: How do I close a balance account that has a zero balance?
  - id: balanceMovement
    intent: Move or convert money between balances
    question: How do I move money from my standard balance into a savings jar?
  - id: balanceCapacity
    intent: Get a profile's deposit limit
    question: What is the maximum amount I can deposit into a profile before a hold kicks in?
  - id: excessMoneyAccount
    intent: Set a recipient for excess funds
    question: Where do excess funds go when a balance breaches its hold limit?
  - id: totalFunds
    intent: Get total funds across all balances
    question: What is my account worth in total, including overdraft?
  phrasing_ops: 12
  slug: wise-balance-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: Balance statements contain transactional activities on a Wise Multi-Currency Account, including deposits, withdrawals, conversions, card transactions, and fees. Statements can be retrieved in multiple
  name: Wise Balance Statement API
  phrasing_intents:
  - id: balanceStatementGet
    intent: Download a balance statement
    question: Can I download a statement for a single balance account?
  phrasing_ops: 1
  slug: wise-balance-statement-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: 'Bank account details allow users to receive money into their Wise Multi-Currency Account. Each currency balance can have local bank details (for domestic payments) and international bank details (for '
  name: Wise Bank Account Details API
  phrasing_intents:
  - id: bankAccountDetailsOrderCreate
    intent: Request bank account details for a currency
    question: How do I get local bank account details for a currency balance?
  - id: bankAccountDetailsOrdersListV1
    intent: List bank account detail orders (v1)
    question: Which bank account detail orders have been requested for my profile?
  - id: bankAccountDetailsBankDetailsCreate
    intent: Create bank account details (v3)
    question: Can I create local and international bank details for a balance?
  - id: bankAccountDetailsGet
    intent: Get a profile's bank account details
    question: What bank account details are available for my profile?
  - id: bankAccountDetailsOrdersList
    intent: List bank account detail orders
    question: Which bank account detail orders are still pending for a currency?
  - id: bankAccountDetailsReturnsCreate
    intent: Return a payment received to bank details
    question: How do I refund a payment that came in through my bank account details?
  phrasing_ops: 6
  slug: wise-bank-account-details-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: A batch group is a named collection of up to 1000 transfers that can be managed as a single unit. Batch groups are primarily used for funding multiple transfers with a single payment. **Workflow:** 1.
  name: Wise Batch Group API
  phrasing_intents:
  - id: batchGroupCreate
    intent: Create a batch group for transfers
    question: How do I group many transfers together so they can be funded at once?
  - id: batchGroupGet
    intent: Get a batch group
    question: What transfers are in a batch group I already created?
  - id: batchGroupUpdate
    intent: Complete or cancel a batch group
    question: How do I close a batch group so its transfers can be funded?
  - id: batchGroupTransferCreate
    intent: Add a transfer to a batch group
    question: How do I add a single transfer to a batch group using a quote?
  - id: batchGroupFund
    intent: Fund a batch group from a multi-currency balance
    question: How do I pay out all transfers in a batch group from my profile balance?
  - id: batchGroupPaymentInitiationCreate
    intent: Fund a batch group by direct debit
    question: Can I pay a batch group by direct debit from a linked bank account?
  - id: batchGroupPaymentInitiationGet
    intent: Check a direct debit payment initiation
    question: Has the direct debit payment initiation for my batch group been processed?
  phrasing_ops: 7
  slug: wise-batch-group-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: Bulk settlement allows partners to settle multiple transfers in a single bank transfer at the end of a settlement period. This model splits transfer creation/funding from final settlement, allowing Wi
  name: Wise Bulk Settlement API
  phrasing_intents:
  - id: bulkSettlementJournalCreate
    intent: Send a settlement journal
    question: How do I send a batch of transfers to settle?
  phrasing_ops: 1
  slug: wise-bulk-settlement-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: Manage your customers' cards programmatically. These APIs allow you to list cards, retrieve card details, control card status, and manage spending permissions. **Key capabilities:** - List and retriev
  name: Wise Card API
  phrasing_intents:
  - id: cardList
    intent: List cards in a spend profile
    question: Which cards are issued under a particular spend profile?
  - id: cardGet
    intent: Get a card's details
    question: What are the details of one card in a profile?
  - id: cardStatusUpdate
    intent: Activate, freeze or block a card
    question: How do I activate a card that was issued inactive?
  - id: cardPinCountReset
    intent: Reset a card's PIN try count
    question: My card was blocked after too many wrong PIN entries; how do I reset the PIN tries?
  - id: cardPermissionsGet
    intent: Get a card's spending permissions
    question: What spending limits and limits are configured on a card?
  - id: cardPermissionsUpdate
    intent: Enable or disable one card permission (deprecated)
    question: Can I disable a single spending permission on a card with the older v3 endpoint?
  - id: cardPermissionsBulkUpdate
    intent: Set several card spending permissions at once
    question: Can I change multiple spending permissions on a card in one request?
  - id: cardPhoneNumberUpdate
    intent: Update a card's phone number
    question: How do I change the phone number on a card?
  phrasing_ops: 8
  slug: wise-card-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: These APIs are designed to allow you to print and encrypt your card directly from a kiosk machine. The card information will be sent to our card manufacturer to configure and print the card on-site on
  name: Wise Card Kiosk Collection API
  phrasing_intents:
  - id: cardKioskCollectionProduce
    intent: Produce a card at a kiosk
    question: How do I send a card to a kiosk for production?
  - id: cardKioskCollectionProductionGet
    intent: Check a card's kiosk production status
    question: Has the card I issued in a kiosk machine been produced yet?
  phrasing_ops: 2
  slug: wise-card-kiosk-collection-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: With this set of APIs, you will be able to create cards for your customers. You can also retrieve and view the status of your current card orders, as well as the list of available card programs for th
  name: Wise Card Order API
  phrasing_intents:
  - id: cardOrderCreate
    intent: Order a card for a profile
    question: How do I order a physical card for a business profile?
  - id: cardOrderList
    intent: List card orders for a profile
    question: Which cards have I ordered for a business profile?
  - id: cardOrderGet
    intent: Get a card order
    question: What is the status of a card order I placed?
  - id: cardOrderProgramsGet
    intent: List card programs available to a profile
    question: Which card programs can I order for a profile?
  - id: cardOrderRequirementsGet
    intent: Check requirements for a card order
    question: What still needs to be done before a card order can be completed?
  - id: cardOrderStatusUpdate
    intent: Cancel or complete a card order
    question: How do I cancel a card order that is still in progress?
  - id: cardOrderValidateAddress
    intent: Validate a card address
    question: Is this address valid for a card order?
  - id: cardOrderPresetPin
    intent: Set a PIN on a card order
    question: Can I set a PIN on a card while placing the order?
  phrasing_ops: 8
  slug: wise-card-order-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: Wise is a PCI DSS compliant provider and stores all card data securely. The scope for PCI compliance depends on your use case and will impact how you integrate. For all sensitive card details endpoint
  name: Wise Card Sensitive Details API
  phrasing_intents:
  - id: cardEncryptionKeyGet
    intent: Get the card data encryption key
    question: Where do I get the RSA public key to encrypt sensitive card data?
  - id: cardSensitiveDetailsGet
    intent: Get a card's PAN, CVV and expiry
    question: How do I retrieve the card number, expiry and CVV for a card?
  - id: cardPinGet
    intent: Get a card's PIN
    question: How do I retrieve a cardholder's PIN?
  phrasing_ops: 3
  slug: wise-card-sensitive-details-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: 'Retrieve information on transactions made on your users'' cards. Transaction types {% #card-transaction-type .title-3 .m-t-5 %} The possible `type` values are: - `ACCOUNT_CREDIT` - Receiving money on t'
  name: Wise Card Transaction API
  phrasing_intents:
  - id: cardTransactionGetV3
    intent: Get a deprecated card transaction by ID (V3)
    question: Can I still fetch a card transaction by ID using the older V3 endpoint?
  - id: cardTransactionGet
    intent: Get a recent card transaction by ID
    question: Can I fetch a card transaction by ID with the current V4 endpoint?
  - id: cardTransactionList
    intent: List a card's transactions
    question: How do I list all transactions on a card within a date range?
  phrasing_ops: 3
  slug: wise-card-transaction-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: 'Partner Cases are part of the Partner Support API, allowing partners to open, retrieve and respond to support and operations queries. The endpoints described here allow partners to directly integrate '
  name: Wise Case API
  phrasing_intents:
  - id: caseCreate
    intent: Open a partner support case
    question: How do I open a support case with Wise as a partner?
  - id: caseGet
    intent: Get a partner case
    question: What details are recorded on a partner case?
  - id: caseCommentsGet
    intent: List comments on a partner case
    question: What comments have been left on a partner case?
  - id: caseCommentCreate
    intent: Comment on a partner case
    question: How do I add a comment to a partner case?
  phrasing_ops: 4
  slug: wise-case-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: Allow a customer to take ownership of an account [created on their behalf](/api-reference/user/usercreate). Generate a short-lived `claim_account_code` and use it when [redirecting the customer to Wis
  name: Wise Claim Account API
  phrasing_intents:
  - id: claimAccountCreate
    intent: Generate a code to claim an account
    question: How does a customer claim an account I set up for them?
  phrasing_ops: 1
  slug: wise-claim-account-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: 'The comparison API can be used to request price and speed information about various money transfer providers. This includes not only Wise but other providers in the market. Price Estimation {% #compar'
  name: Wise Comparison API
  phrasing_intents:
  - id: comparisonGetV3
    intent: Compare Wise against other transfer providers
    question: How do I compare Wise against other money transfer providers for a route?
  - id: comparisonGet
    intent: Compare Wise vs other transfer providers (v4)
    question: Which money transfer providers beat Wise on price and speed for a given send amount?
  phrasing_ops: 2
  slug: wise-comparison-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: Find discoverable Wise profiles and add them to your recipient list using an identifier — such as a Wisetag, email, or phone number — without needing bank details. Creating a transfer with a contact {
  name: Wise Contact API
  phrasing_intents:
  - id: contactCreate
    intent: Add a recipient by identifier
    question: How do I add a Wise contact without bank details?
  phrasing_ops: 1
  slug: wise-contact-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Retrieve the list of currencies supported for transfers, including currency codes and display names.
  name: Wise Currencies API
  phrasing_intents:
  - id: currenciesGet
    intent: List currencies allowed for transfers
    question: Which currencies can I create transfers in?
  phrasing_ops: 1
  slug: wise-currencies-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: Get the estimated delivery time for a transfer, showing when funds are expected to arrive in the recipient's bank account.
  name: Wise Delivery Estimate API
  phrasing_intents:
  - id: deliveryEstimateGet
    intent: Get a transfer's delivery estimate
    question: When will a transfer I sent arrive in the beneficiary's account?
  phrasing_ops: 1
  slug: wise-delivery-estimate-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: These APIs provide encrypted cardholder information needed to implement push provisioning (Apple Pay, Google Pay) in your own mobile app.
  name: Wise Digital Wallet API
  phrasing_intents:
  - id: pushProvisioningPaymentTokensList
    intent: List payment tokens on a card
    question: Which payment tokens are linked to a card?
  - id: digitalWalletActivatePaymentToken
    intent: Activate a manually added payment token
    question: How do I activate a card that was added manually to a wallet?
  - id: pushProvisioningGooglePayGet
    intent: Get Google Pay push provisioning data
    question: How do I push a card to Google Pay?
  - id: pushProvisioningApplePayGet
    intent: Get Apple Pay push provisioning data
    question: How do I push a card to Apple Pay?
  phrasing_ops: 4
  slug: wise-digital-wallet-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: Register and retrieve external bank accounts used to fund batch transfers via ACH (USD) or EFT (CAD) direct debit.
  name: Wise Direct Debit Account API
  phrasing_intents:
  - id: directDebitAccountCreate
    intent: Register a bank account for direct debit
    question: How do I register a US bank account for ACH direct debit payments?
  - id: directDebitAccountGet
    intent: List direct debit accounts
    question: Which US bank accounts can fund ACH direct debit payments?
  phrasing_ops: 2
  slug: wise-direct-debit-account-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: 'Raise and manage card transaction disputes, including submission via Dynamic Flow or direct API, file uploads, and dispute lifecycle tracking. For implementation details, see: - [Disputes via Dynamic '
  name: Wise Disputes API
  phrasing_intents:
  - id: disputeDynamicFlowStep
    intent: Get the multi-step dispute form for a transaction
    question: How do I start a card dispute for a transaction through the dynamic flow?
  - id: disputeReasonsGet
    intent: List reasons for disputing a card transaction
    question: What dispute reasons can I submit for a card transaction?
  - id: disputeSubmit
    intent: Submit a card dispute for a transaction
    question: How do I submit a chargeback for a card transaction?
  - id: disputeFileUpload
    intent: Upload a file for a dispute (v4)
    question: How do I upload a receipt to support a card dispute?
  - id: disputeList
    intent: List card disputes
    question: Which card disputes have I filed?
  - id: disputeGet
    intent: Get a card dispute
    question: What is the status of a specific card dispute?
  - id: disputeWithdraw
    intent: Withdraw a card dispute
    question: How do I close a card dispute I no longer want?
  - id: disputeFileUploadV3
    intent: Upload a file for a dispute (v3, deprecated)
    question: Is the older v3 dispute file upload still available?
  phrasing_ops: 8
  slug: wise-disputes-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: Wise leverages [FaceTec's](https://www.facetec.com/) facial biometric technology for authentication. Use this endpoint to retrieve the public key needed for exporting 3D FaceMaps.
  name: Wise Facetec API
  phrasing_intents:
  - id: facetecPublicKeyGet
    intent: Get the FaceTec public key
    question: Where do I get the public key for FaceTec enrolment?
  phrasing_ops: 1
  slug: wise-facetec-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: Wise uses the [JOSE framework](https://jose.readthedocs.io/en/latest/) to accept and respond with signed and encrypted payloads. These endpoints allow you to manage keys and test your signing and encr
  name: Wise Jose API
  phrasing_intents:
  - id: joseResponsePublicKeysGet
    intent: Get a JOSE public key for signing or encryption
    question: How do I get the public key Wise uses to sign its responses?
  - id: joseRequestPublicKeysCreate
    intent: Add a client public key for signing or encryption
    question: How do I upload my own public key so Wise can sign or encrypt requests?
  - id: josePlaygroundJws
    intent: Test signed requests and responses
    question: Can I send a signed request to the JOSE playground and get a signed response back?
  - id: josePlaygroundJweGet
    intent: Test encrypted GET responses
    question: Can I send a GET request to the JOSE playground and get an encrypted response?
  - id: josePlaygroundJwePost
    intent: Test encrypted POST requests and responses
    question: Can I send an encrypted POST request to the JOSE playground?
  - id: josePlaygroundJweDirectEncryption
    intent: Test direct encryption with the original key
    question: Can I send an encrypted request and get a response encrypted with the original content key?
  - id: josePlaygroundJwsJwe
    intent: Test signed and encrypted requests and responses
    question: Can I send a request that is both signed and encrypted and get a signed, encrypted response?
  phrasing_ops: 7
  slug: wise-jose-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: 'KYC Review API provides endpoints to view, update and submit information related to the KYC flow. There are two ways to collect KYC requirements from your customers: - **Hosted KYC** — redirect your c'
  name: Wise Kyc Review API
  phrasing_intents:
  - id: kycReviewCreate
    intent: Start a KYC review for a customer action
    question: How do I open a KYC review when a customer starts a transfer?
  - id: kycReviewList
    intent: List a profile's KYC reviews
    question: Which KYC reviews are open for a customer profile?
  - id: kycReviewGetV1
    intent: Get a KYC review (deprecated V1)
    question: Is there an older V1 endpoint for fetching a KYC review by ID?
  - id: kycReviewRedirectUrlUpdate
    intent: Set the redirect URL for a KYC review
    question: How do I send a customer to a hosted KYC flow and bring them back?
  - id: kycReviewGet
    intent: Get a KYC review
    question: What is the status of a specific KYC review?
  - id: kycReviewRequirementSubmit
    intent: Submit proof for a KYC review requirement
    question: How do I upload missing ID proof for a pending KYC review?
  phrasing_ops: 6
  slug: wise-kyc-review-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: The Wise multi-currency account (MCA) enables users to hold, convert, and fund transfers (single or batches) with balances in up to 56 currencies. Of the 50+ currency balances supported, 10+ come with
  name: Wise Multi Currency Account API
  phrasing_intents:
  - id: mcaAvailableCurrenciesGet
    intent: List currencies available for balance accounts
    question: Which currencies can I hold in a multi-currency account?
  - id: mcaPayinCurrenciesGet
    intent: List currencies that accept bank account details
    question: Which currencies let me create bank account details?
  - id: mcaGet
    intent: Get a multi-currency account
    question: What are the details of my multi-currency account?
  - id: mcaEligibilityGet
    intent: Check where a multi-currency account is available
    question: Is a multi-currency account available to customers in a given country?
  phrasing_ops: 4
  slug: wise-multi-currency-account-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: 'Exchange client credentials or authorisation grants for OAuth 2.0 access tokens. All grant types use `POST /oauth/token` with basic authentication (your `client_id` and `client_secret`). Depending on '
  name: Wise OAUTH Token API
  phrasing_intents:
  - id: oauthTokenCreate
    intent: Exchange credentials for an OAuth access token
    question: How do I get an access token for the Wise Platform API?
  phrasing_ops: 1
  slug: wise-oauth-token-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: The payin deposit details API allows you to get the bank details for the account that the customer should send funds to when paying for a Wise transfer via a bank transfer. These details will be provi
  name: Wise Payin Deposit Detail API
  phrasing_intents:
  - id: payinDepositDetailGet
    intent: Get bank details for a pay-in bank transfer
    question: Which bank account should a customer pay into for a pay-in transfer?
  phrasing_ops: 1
  slug: wise-payin-deposit-detail-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: The payin APIs allow you to fund the MCA or transfers with local payment rails, by retrieving or creating the relevant details to send to for funding a payment. These details will be provided in the l
  name: Wise Payins API
  phrasing_intents:
  - id: paynowCreate
    intent: Create PayNow payment details
    question: How do I get a PayNow QR code for a transfer?
  phrasing_ops: 1
  slug: wise-payins-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: A profile represents an identity that can send and receive money through Wise — either a personal profile (an individual) or a business profile (a company). Most API endpoints require a `profileId` pa
  name: Wise Profile API
  phrasing_intents:
  - id: profileCreateV1
    intent: Create a personal or business profile (deprecated)
    question: Is the old V1 endpoint for creating a personal or business profile still available?
  - id: profileUpdateV1
    intent: Update a personal or business profile (deprecated)
    question: Can I still update a personal or business profile with the older V1 endpoint?
  - id: profileList
    intent: List personal and business profiles
    question: Which personal and business profiles belong to my user account?
  - id: profilePersonalCreate
    intent: Create a personal profile
    question: How do I create a personal profile for the user who will send transfers?
  - id: profileBusinessCreate
    intent: Create a business profile (v2)
    question: How do I create a business profile with its authorized representative in one request?
  - id: profileBusinessCreateV3
    intent: Create a business profile with representative (V3)
    question: Can I register a business and its authorized representative in a single V3 call?
  - id: profileGet
    intent: Get a personal or business profile
    question: How do I look up a personal or business profile by its ID?
  - id: profilePersonalUpdate
    intent: Update a personal profile
    question: How do I change the name or address on a personal profile?
  phrasing_ops: 26
  slug: wise-profile-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: The quote resource defines the basic information required for a Wise transfer - the currencies to send between, the amount to send and the profile who is sending the money. The profile _must_ be inclu
  name: Wise Quote API
  phrasing_intents:
  - id: quoteCreateUnauthenticated
    intent: Get a quote without signing in
    question: How much will it cost to send money before I create an account?
  - id: quoteCreate
    intent: Create a quote for a logged-in user
    question: How do I get a quote for a transfer from my Wise account?
  - id: quoteGet
    intent: Get a quote by ID
    question: What are the details of a quote I already created?
  - id: quoteUpdate
    intent: Update a quote with a recipient
    question: Can I change the recipient on a quote after creating it?
  phrasing_ops: 4
  slug: wise-quote-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: Current and historical exchange rates by currency routes.
  name: Wise Rate API
  phrasing_intents:
  - id: rateGet
    intent: Get current exchange rates
    question: What is the current exchange rate between two currencies?
  phrasing_ops: 1
  slug: wise-rate-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: Recipient or beneficiary is the one who will receive the funds. Recipient account endpoints use a mixture of our v1 and v2 APIs. Please ensure you address the right version to get the expected results
  name: Wise Recipient API
  phrasing_intents:
  - id: recipientListV1
    intent: List recipient accounts (v1)
    question: Can I still use the deprecated v1 endpoint to list my recipient accounts?
  - id: recipientCreate
    intent: Create a recipient account
    question: How do I add a new bank account as a recipient?
  - id: recipientList
    intent: List recipient accounts
    question: Which recipient accounts do I have set up?
  - id: recipientGetV1
    intent: Get a recipient account (v1)
    question: Can I still read a recipient account by ID with the v1 endpoint?
  - id: recipientGet
    intent: Get a recipient account
    question: What details are stored on a recipient account?
  - id: recipientDeactivate
    intent: Deactivate a recipient account
    question: How do I deactivate a recipient account?
  - id: recipientAccountRequirementsGet
    intent: Get recipient account requirements for a quote
    question: What bank details does a recipient need to hold a payment for a given quote?
  - id: recipientAccountRequirementsPost
    intent: Re-check recipient requirements after changes
    question: After changing a recipient field, do I need to re-check the requirements?
  phrasing_ops: 11
  slug: wise-recipient-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: Device fingerprints are possession-based SCA challenge factors. They allow you to verify that a user is accessing the API from a recognized device. A profile can have up to 3 device fingerprints regis
  name: Wise Sca Device Fingerprints API
  phrasing_intents:
  - id: ottDeviceFingerprintVerify
    intent: Clear a device fingerprint challenge with an OTT
    question: How do I clear a device fingerprint challenge using a one-time token?
  - id: scaDeviceFingerprintCreate
    intent: Create a device fingerprint for SCA
    question: How do I create a device fingerprint to pass a SCA possession challenge?
  - id: scaDeviceFingerprintVerify
    intent: Verify a device fingerprint for SCA
    question: How do I verify a device fingerprint when calling an SCA-secured endpoint?
  - id: scaDeviceFingerprintDelete
    intent: Delete a device fingerprint
    question: How do I remove a device fingerprint from a profile?
  phrasing_ops: 4
  slug: wise-sca-device-fingerprints-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: Facemaps are inherence-based (biometric) SCA challenge factors that use FaceTec's 3D face recognition technology. Facemaps should be exported from your FaceTec server using their SDK's export API. Use
  name: Wise Sca Facemaps API
  phrasing_intents:
  - id: ottFacemapVerify
    intent: Verify a facemap over a one-time token
    question: How do I clear a FACE_MAP challenge with a one-time token?
  - id: scaFacemapCreate
    intent: Create a facemap for a profile
    question: How do I store a facemap for a profile to resolve SCA challenges?
  - id: scaFacemapDelete
    intent: Delete a facemap from a profile
    question: How do I remove a facemap from a profile?
  - id: scaFacemapVerify
    intent: Verify a facemap for a profile
    question: How do I verify a facemap when calling a SCA-secured endpoint?
  phrasing_ops: 4
  slug: wise-sca-facemaps-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: For phone-based OTP (one-time password) authentication — where an OTP is a single-use 6-digit code sent to verify the identity of a user — Wise supports multiple delivery methods, including SMS, Whats
  name: Wise Sca Otp API
  phrasing_intents:
  - id: userSecurityPhoneNumberCreate
    intent: Add a verified phone number to a user
    question: How do I add a verified phone number to a user's account?
  - id: ottSmsTrigger
    intent: Send an SMS one-time password
    question: How do I send a six-digit SMS code for a challenge?
  - id: ottSmsVerify
    intent: Verify an SMS one-time password
    question: How do I verify the six-digit SMS code a user received?
  - id: ottWhatsappTrigger
    intent: Send a WhatsApp one-time password
    question: How do I send a six-digit WhatsApp code for a challenge?
  - id: ottWhatsappVerify
    intent: Verify a WhatsApp one-time password
    question: How do I verify the six-digit WhatsApp code a user received?
  - id: ottVoiceTrigger
    intent: Call a user with a voice one-time password
    question: How do I call a user and leave a six-digit voice code?
  - id: ottVoiceVerify
    intent: Verify a voice one-time password
    question: How do I verify the six-digit voice code a user heard?
  - id: userSecurityPhoneNumberDelete
    intent: Remove a verified phone number
    question: How do I remove a verified phone number from a user?
  phrasing_ops: 8
  slug: wise-sca-otp-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: One-time tokens are temporary authentication sessions used to track SCA challenges. When an SCA-protected endpoint is called, a one-time token is returned containing the challenges that must be comple
  name: Wise Sca Ott API
  phrasing_intents:
  - id: ottStatusGet
    intent: Get the status of a one-time token
    question: Is my one-time token still valid for identity verification?
  - id: ottStatusGetV1
    intent: Get one-time token status (deprecated v1)
    question: Is the older one-time token status endpoint still supported?
  phrasing_ops: 2
  slug: wise-sca-ott-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: PIN (Personal Identification Number) is a knowledge-based SCA challenge factor. Users create a 4-digit PIN that can be used to verify their identity when accessing SCA-protected endpoints. All PIN cre
  name: Wise Sca Pin API
  phrasing_intents:
  - id: ottPinVerify
    intent: Verify a PIN challenge with a one-time token
    question: How do I clear a PIN challenge that came back on a one-time token?
  - id: scaPinCreate
    intent: Create a PIN for a profile
    question: How do I set up a PIN to resolve a SCA knowledge challenge?
  - id: scaPinDelete
    intent: Delete a profile's PIN
    question: How do I remove a PIN from a profile?
  - id: scaPinVerify
    intent: Verify a PIN for a SCA challenge
    question: How do I verify a PIN when calling an SCA-secured endpoint?
  phrasing_ops: 4
  slug: wise-sca-pin-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: SCA sessions allow you to manually trigger Strong Customer Authentication, returning a one-time token along with a list of associated challenges. These challenges can be cleared using the verify endpo
  name: Wise Sca Sessions API
  phrasing_intents:
  - id: scaSessionCreate
    intent: Trigger Strong Customer Authentication
    question: How do I start a one-time SCA session for a payment?
  phrasing_ops: 1
  slug: wise-sca-sessions-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: Use these endpoints to simulate key actions in the sandbox environment, including transfer state changes, balance top-ups, card transactions, KYC reviews, and incoming payments. {% admonition type="in
  name: Wise Simulation API
  phrasing_intents:
  - id: simulationTransferStateChange
    intent: Simulate a transfer's status change
    question: Can I move a simulated transfer from incoming payment waiting to processing?
  - id: simulationVerification
    intent: Simulate a profile's verification
    question: Can I mark a single profile as verified for testing?
  - id: simulationVerifyProfile
    intent: Verify all my profiles
    question: Can I verify every profile linked to my token at once?
  - id: simulationBalanceTopup
    intent: Simulate a balance top-up
    question: How do I top up a balance so I can fund transfers?
  - id: simulationCardTransactionAuthorisation
    intent: Simulate a card transaction authorisation
    question: Can I simulate a card authorisation hold before capturing?
  - id: simulationCardTransactionClearing
    intent: Simulate a card transaction clearing
    question: Can I clear a card authorisation for a refund?
  - id: simulationCardTransactionReversal
    intent: Simulate a card transaction reversal
    question: Can I reverse a card authorisation partially?
  - id: simulationCardTransactions
    intent: List simulated card transactions
    question: What simulated card transactions have been recorded?
  phrasing_ops: 15
  slug: wise-simulation-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: Control which card transactions are permitted by creating rules based on merchant category code (MCC) or transaction currency. An authorisation rule dictates whether transactions should be declined or
  name: Wise Spend Controls API
  phrasing_intents:
  - id: spendControlsRuleCreate
    intent: Create a spend authorisation rule
    question: How do I block transactions in certain currencies on my card?
  - id: spendControlsRulesList
    intent: List all spend authorisation rules
    question: Which spend authorisation rules exist across my card applications?
  - id: spendControlsRuleApply
    intent: Apply a spend authorisation rule
    question: How do I start evaluating incoming card authorisations against a rule?
  - id: spendControlsRuleUnapply
    intent: Unapply a spend authorisation rule
    question: How do I stop a spend authorisation rule from being evaluated?
  - id: spendControlsAppliedRulesList
    intent: List applied spend authorisation rules
    question: Which spend authorisation rules are currently active?
  - id: spendControlsRuleDelete
    intent: Delete a spend authorisation rule
    question: Can I delete a spend authorisation rule that is still applied?
  phrasing_ops: 6
  slug: wise-spend-controls-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: Manage spending limits applied to profiles and cards. Profile limits are shared across all cards under the same profile, while card limits apply to individual cards. For more details on how profile an
  name: Wise Spend Limits API
  phrasing_intents:
  - id: spendLimitsProfileGet
    intent: Get a profile's daily and monthly spend limits
    question: What daily and monthly spend limits are set on my profile?
  - id: spendLimitsProfileUpdate
    intent: Update a profile's daily and monthly spend limits
    question: How do I change the daily and monthly purchase limits on a profile?
  - id: spendLimitsCardGet
    intent: Get a card's spend limits
    question: What daily and monthly limits are set on a specific card?
  - id: spendLimitsCardUpdate
    intent: Create or update a card's spend limits
    question: How do I cap a card's daily, monthly or lifetime spend?
  - id: spendLimitsCardDelete
    intent: Delete a card's spend limits for one granularity
    question: How do I remove the daily limit from a card?
  - id: spendControlsProfileLimitsGet
    intent: Get a profile's spend limits (deprecated v3)
    question: Is the older v3 endpoint still available for profile spend limits?
  phrasing_ops: 6
  slug: wise-spend-limits-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: A transfer is a payment order to a [recipient account](/api-reference/recipient) based on a [quote](/api-reference/quote). Once created, a transfer usually needs to be funded within fourteen days. Oth
  name: Wise Transfer API
  phrasing_intents:
  - id: transferCreate
    intent: Send money from a quote
    question: How do I send money to a recipient using a quote I already have?
  - id: transferList
    intent: List my transfers
    question: Which of my transfers failed last week?
  - id: transferGet
    intent: Get a transfer's details
    question: What is the current status of a specific transfer?
  - id: transferCancel
    intent: Cancel a pending transfer
    question: Can I cancel a transfer that hasn't been processed yet?
  - id: transferRequirementsValidate
    intent: Check what a transfer needs before sending
    question: What details does a transfer need before I send it?
  - id: transferThirdPartyCreate
    intent: Create a transfer on behalf of a third party
    question: How do I send a transfer on behalf of a third party in Wise?
  - id: transferThirdPartyGetV1
    intent: Get a third party transfer (legacy V1)
    question: Is the older V1 endpoint still available for third party transfers?
  - id: transferThirdPartyGet
    intent: Get a third party transfer
    question: What is the status of a transfer I sent on behalf of a third party?
  phrasing_ops: 15
  slug: wise-transfer-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: A User serves as the primary entity and can possess multiple Profiles to represent different contexts or settings. A User can have one personal Profile and multiple business Profiles. Each [Profile](/
  name: Wise User API
  phrasing_intents:
  - id: userGetByToken
    intent: Get the user behind the current token
    question: Which user is my current access token authenticated as?
  - id: userGetById
    intent: Get a user by ID
    question: How do I fetch a user's details when I know their user ID?
  - id: userCreate
    intent: Create a user with a registration code
    question: How do I create a new user with a registration code?
  - id: userCheckExists
    intent: Check whether a user already exists
    question: Is a given email already used by a user?
  - id: userContactEmailSet
    intent: Set a user's contact email
    question: How do I set a contact email on a user?
  - id: userContactEmailGet
    intent: Get a user's contact email
    question: What contact email is set on a user?
  phrasing_ops: 6
  slug: wise-user-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: '{% admonition type="warning" %} These endpoints are deprecated. Please refer to [PIN](/api-reference/sca-pin), [Facemaps](/api-reference/sca-facemaps), and [Device Fingerprints](/api-reference/sca-dev'
  name: Wise User Security API
  phrasing_intents:
  - id: userSecurityPhoneNumberList
    intent: List a user's verified phone numbers
    question: Which phone numbers are verified on a user's account?
  - id: userSecurityPhoneNumberUpdate
    intent: Update a verified phone number
    question: How do I change a verified phone number on a user's account?
  - id: userSecurityPinCreate
    intent: Create a user PIN
    question: How do I set a PIN for a user to authenticate?
  - id: userSecurityPinDelete
    intent: Delete a user's PIN
    question: How do I remove the PIN from a user's Wise account?
  - id: userSecurityFacemapEnrol
    intent: Enrol a user's face for authentication
    question: How do I enrol a user's face for Strong Customer Authentication?
  - id: userSecurityFacemapDelete
    intent: Remove a user's face enrolment
    question: How do I remove a user's facial enrolment?
  - id: userSecurityDeviceFingerprintCreate
    intent: Register a device fingerprint
    question: How do I register a device fingerprint for a user?
  - id: userSecurityDeviceFingerprintList
    intent: List a user's device fingerprints
    question: Which device fingerprints are registered for a user?
  phrasing_ops: 9
  slug: wise-user-security-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: In certain situations, additional evidence is required to verify customers and ensure we’re compliant with the KYC regulations. Additional Verification APIs support a list of evidences that can be fou
  name: Wise Verification API
  phrasing_intents:
  - id: verificationUploadEvidencesV3
    intent: Upload additional verification evidence (v3)
    question: With the v3 endpoint, how do I upload proof for a personal profile?
  - id: verificationUploadEvidences
    intent: Upload additional verification evidence
    question: How do I upload supporting documents for my business profile?
  - id: verificationUploadDocument
    intent: Upload verification documents for review
    question: How do I upload my passport or bank statement for KYC review?
  - id: verificationGetRequiredEvidences
    intent: List additional verification evidence needed
    question: What additional evidence does a profile need to complete verification?
  phrasing_ops: 4
  slug: wise-verification-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: Manage webhook subscriptions at both the application and profile level. Create, list, retrieve, and delete subscriptions, as well as test your webhook endpoints. For more information on creating and m
  name: Wise Webhook API
  phrasing_intents:
  - id: webhookApplicationSubscriptionCreate
    intent: Subscribe my application to events
    question: How do I get my application notified when a transfer is completed?
  - id: webhookApplicationSubscriptionList
    intent: List my application's webhook subscriptions
    question: Which webhook subscriptions has my application subscribed to?
  - id: webhookApplicationSubscriptionGet
    intent: Get an application webhook subscription
    question: What events and delivery settings does one of my application subscriptions use?
  - id: webhookApplicationSubscriptionDelete
    intent: Delete an application webhook subscription
    question: How do I stop my application from receiving a particular event?
  - id: webhookApplicationSubscriptionTest
    intent: Send test notifications to an application webhook
    question: Can I send a test notification to an application webhook to check it works?
  - id: webhookProfileSubscriptionCreate
    intent: Subscribe a profile to events
    question: How do I get a profile notified when a payment is received?
  - id: webhookProfileSubscriptionList
    intent: List a profile's webhook subscriptions
    question: Which webhooks are set up on a specific profile?
  - id: webhookProfileSubscriptionGet
    intent: Get a profile webhook subscription
    question: What events and delivery settings does one of my profile subscriptions use?
  phrasing_ops: 9
  slug: wise-webhook-api
- baseURL: https://api.wise.com/v2
  baseurl_source: declared
  description: Webhook events are notifications sent by Wise to your server when specific actions occur. Subscribe to events using the [Webhook](/api-reference/webhook) endpoints at the application or profile level.
  name: Wise Webhook Event API
  slug: wise-webhook-event-api
- baseURL: https://api.wise.com
  baseurl_source: declared
  description: To manage certain aspects of the 3D Secure (3DS) authentication, you will need to integrate with the following APIs.
  name: Wise 3 DS API
  phrasing_intents:
  - id: 3dsChallengeResultPost
    intent: Send a 3D Secure challenge result
    question: How do I tell Wise whether the cardholder accepted a 3D Secure challenge?
  phrasing_ops: 1
  slug: wise-3-ds-api
artifact_total: 165
asyncapis:
- description: AsyncAPI 2.6 description of the Wise Platform webhook surface. Wise pushes HTTP `POST` notifications to subscriber-defined HTTPS endpoints when events occur against profiles, transfers, balances, card
  name: Wise Platform Webhooks
  slug: wise-webhooks-asyncapi
- description: ''
  name: Wise Webhooks
  slug: wise-webhooks
collections:
- collection_type: open
  name: Wise Platform 3ds API
  slug: open-wise-3ds-api
- collection_type: open
  name: Wise Platform 3ds activity API
  slug: open-wise-activity-api
- collection_type: open
  name: Wise Platform 3ds address API
  slug: open-wise-address-api
- collection_type: open
  name: Wise Platform 3ds balance API
  slug: open-wise-balance-api
- collection_type: open
  name: Wise Platform 3ds balance-statement API
  slug: open-wise-balance-statement-api
- collection_type: open
  name: Wise Platform 3ds bank-account-details API
  slug: open-wise-bank-account-details-api
- collection_type: open
  name: Wise Platform 3ds batch-group API
  slug: open-wise-batch-group-api
- collection_type: open
  name: Wise Platform 3ds bulk-settlement API
  slug: open-wise-bulk-settlement-api
- collection_type: open
  name: Wise Platform 3ds card API
  slug: open-wise-card-api
- collection_type: open
  name: Wise Platform 3ds card-kiosk-collection API
  slug: open-wise-card-kiosk-collection-api
- collection_type: open
  name: Wise Platform 3ds card-order API
  slug: open-wise-card-order-api
- collection_type: open
  name: Wise Platform 3ds card-sensitive-details API
  slug: open-wise-card-sensitive-details-api
- collection_type: open
  name: Wise Platform 3ds card-transaction API
  slug: open-wise-card-transaction-api
- collection_type: open
  name: Wise Platform 3ds case API
  slug: open-wise-case-api
- collection_type: open
  name: Wise Platform 3ds claim-account API
  slug: open-wise-claim-account-api
- collection_type: open
  name: Wise Platform 3ds comparison API
  slug: open-wise-comparison-api
- collection_type: open
  name: Wise Platform 3ds contact API
  slug: open-wise-contact-api
- collection_type: open
  name: Wise Platform 3ds currencies API
  slug: open-wise-currencies-api
- collection_type: open
  name: Wise Platform 3ds delivery-estimate API
  slug: open-wise-delivery-estimate-api
- collection_type: open
  name: Wise Platform 3ds digital-wallet API
  slug: open-wise-digital-wallet-api
- collection_type: open
  name: Wise Platform 3ds direct-debit-account API
  slug: open-wise-direct-debit-account-api
- collection_type: open
  name: Wise Platform 3ds disputes API
  slug: open-wise-disputes-api
- collection_type: open
  name: Wise Platform 3ds facetec API
  slug: open-wise-facetec-api
- collection_type: open
  name: Wise Platform 3ds jose API
  slug: open-wise-jose-api
- collection_type: open
  name: Wise Platform 3ds multi-currency-account API
  slug: open-wise-multi-currency-account-api
- collection_type: open
  name: Wise Platform 3ds oauth-token API
  slug: open-wise-oauth-token-api
- collection_type: open
  name: Wise Platform 3ds payin-deposit-detail API
  slug: open-wise-payin-deposit-detail-api
- collection_type: open
  name: Wise Platform 3ds payins API
  slug: open-wise-payins-api
- collection_type: open
  name: Wise Platform API
  slug: open-wise-platform
- collection_type: open
  name: Wise Platform 3ds profile API
  slug: open-wise-profile-api
- collection_type: open
  name: Wise Platform 3ds quote API
  slug: open-wise-quote-api
- collection_type: open
  name: Wise Platform 3ds rate API
  slug: open-wise-rate-api
- collection_type: open
  name: Wise Platform 3ds recipient API
  slug: open-wise-recipient-api
- collection_type: open
  name: Wise Platform 3ds sca-device-fingerprints API
  slug: open-wise-sca-device-fingerprints-api
- collection_type: open
  name: Wise Platform 3ds sca-facemaps API
  slug: open-wise-sca-facemaps-api
- collection_type: open
  name: Wise Platform 3ds sca-otp API
  slug: open-wise-sca-otp-api
- collection_type: open
  name: Wise Platform 3ds sca-ott API
  slug: open-wise-sca-ott-api
- collection_type: open
  name: Wise Platform 3ds sca-pin API
  slug: open-wise-sca-pin-api
- collection_type: open
  name: Wise Platform 3ds sca-sessions API
  slug: open-wise-sca-sessions-api
- collection_type: open
  name: Wise Platform 3ds simulation API
  slug: open-wise-simulation-api
- collection_type: open
  name: Wise Platform 3ds spend-controls API
  slug: open-wise-spend-controls-api
- collection_type: open
  name: Wise Platform 3ds spend-limits API
  slug: open-wise-spend-limits-api
- collection_type: open
  name: Wise Platform 3ds transfer API
  slug: open-wise-transfer-api
- collection_type: open
  name: Wise Platform 3ds user API
  slug: open-wise-user-api
- collection_type: open
  name: Wise Platform 3ds user-security API
  slug: open-wise-user-security-api
- collection_type: open
  name: Wise Platform 3ds verification API
  slug: open-wise-verification-api
- collection_type: open
  name: Wise Platform 3ds webhook API
  slug: open-wise-webhook-api
common:
- group: design
  href: https://artifacts.apis.io/wise/rules/wise-rules.yml
  title: ''
  type: Spectral
  url: rules/wise-rules.yml
- group: design
  href: https://artifacts.apis.io/wise/rules/wise-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/wise-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/wise/json-ld/wise-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wise-context.jsonld
- group: design
  href: https://artifacts.apis.io/wise/vocabulary/wise-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wise-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wise/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wise/asyncapi/wise-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/wise-webhooks.yml
- group: design
  href: https://artifacts.apis.io/wise/asyncapi/wise-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/wise-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/wise/conventions/wise-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/wise-conventions.yml
- group: auth
  href: https://artifacts.apis.io/wise/security/wise-trust-center.yml
  title: ''
  type: Compliance
  url: security/wise-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://bugcrowd.com/engagements/wise
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.wise.com/guides/developer/global-versioning.md
- group: design
  href: https://artifacts.apis.io/wise/lifecycle/wise-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wise-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wise/errors/wise-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wise-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wise/conformance/wise-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wise-conformance.yml
- group: other
  href: https://artifacts.apis.io/wise/overlays/wise-3-ds-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wise-3-ds-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/wise/llms/wise-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wise-llms.txt
- group: other
  href: https://artifacts.apis.io/wise/a2a/wise-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/wise-a2a.yml
- group: auth
  href: https://artifacts.apis.io/wise/well-known/wise-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/wise-security.txt
- group: agent
  href: https://artifacts.apis.io/wise/well-known/wise-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wise-well-known.yml
- group: other
  href: https://artifacts.apis.io/wise/hosts/wise-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wise-hosts.yml
- group: build
  href: https://artifacts.apis.io/wise/integrations/wise-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/wise-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/wise/vendors/wise-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wise-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wise.com/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://wise.com/help/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.wise.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wise.com/gb/legal/privacy-notices
- group: commercial
  title: ''
  type: Pricing
  url: https://wise.com/us/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://wise.com/us/press
- group: start
  title: ''
  type: Login
  url: https://wise.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://docs.wise.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.wise.com/guides/developer
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.wise-sandbox.com`
- group: company
  title: ''
  type: Blog
  url: https://wise.com/us/blog/
- group: other
  href: https://artifacts.apis.io/wise/capabilities/wise-capability-edges.yml
  title: Wise Business Capability Map
  type: CapabilityMap
  url: capabilities/wise-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wise/agentic-access/wise-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wise-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wise/security/wise-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/wise-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/wise/security/wise-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wise-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wise/authentication/wise-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wise-authentication.yml
- group: auth
  href: https://artifacts.apis.io/wise/security/wise-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/wise-trust-center.yml
- group: start
  href: https://artifacts.apis.io/wise/sandbox/wise-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/wise-sandbox.yml
- group: design
  href: https://artifacts.apis.io/wise/conventions/wise-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wise-conventions.yml
- group: operate
  href: https://artifacts.apis.io/wise/changelog/wise-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wise-changelog.yml
- group: design
  href: https://artifacts.apis.io/wise/data-model/wise-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wise-data-model.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/transferwise
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wiseaccount
- group: company
  title: ''
  type: Website
  url: https://wise.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.wise.com/
- group: commercial
  href: https://artifacts.apis.io/wise/plans/wise-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wise-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wise/rate-limits/wise-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wise-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wise/finops/wise-finops.yml
  title: ''
  type: FinOps
  url: finops/wise-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.wise.com/llms.txt
- group: other
  href: https://artifacts.apis.io/wise/compliance/wise-compliance.yml
  title: ''
  type: Attestations
  url: compliance/wise-compliance.yml
created: '2026-05-08'
description: Wise (formerly TransferWise) provides cross-border payments and multi-currency accounts for personal and business customers. The Wise Platform API exposes profiles, balances, transfers, recipients, quotes, multi-currency accounts, cards, statements, and webhooks.
finops:
- has_sources: true
  method: generated
  name: Wise Finops
  primary_unit: ''
  service_category: Payments
  slug: wise-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wise.png
json_schemas:
- name: account-requirements-response
  property_count: 0
  slug: wise-account-requirements-response
- name: Activity
  property_count: 10
  slug: wise-activity
- name: AddressRequest
  property_count: 2
  slug: wise-address-request
- name: AddressRequirementsRequest
  property_count: 2
  slug: wise-address-requirements-request
- name: AddressRequirementsResponse
  property_count: 0
  slug: wise-address-requirements-response
- name: Address
  property_count: 3
  slug: wise-address
- name: authorization-code-grant
  property_count: 4
  slug: wise-authorization-code-grant
- name: Balance
  property_count: 13
  slug: wise-balance
- name: BalanceType
  property_count: 0
  slug: wise-balance-type
- name: Bank Account Details
  property_count: 8
  slug: wise-bank-account-details
- name: Batch Group
  property_count: 7
  slug: wise-batch-group
- name: Business Profile
  property_count: 21
  slug: wise-business-profile
- name: Card Limits
  property_count: 4
  slug: wise-card-limits
- name: Card Order
  property_count: 15
  slug: wise-card-order
- name: Card
  property_count: 13
  slug: wise-card
- name: Card Transaction
  property_count: 22
  slug: wise-card-transaction
- name: Card Transaction (V3)
  property_count: 17
  slug: wise-card-transaction-v3
- name: case
  property_count: 6
  slug: wise-case
- name: ChallengeResultRequest
  property_count: 2
  slug: wise-challenge-result-request
- name: client-credentials-grant
  property_count: 1
  slug: wise-client-credentials-grant
- name: Comparison
  property_count: 9
  slug: wise-comparison
- name: Comparison (V3)
  property_count: 9
  slug: wise-comparison-v3
- name: confirmations
  property_count: 4
  slug: wise-confirmations
- name: Direct Debit Account
  property_count: 4
  slug: wise-direct-debit-account
- name: director
  property_count: 5
  slug: wise-director
- name: DisputeReason
  property_count: 6
  slug: wise-dispute-reason
- name: Dispute
  property_count: 11
  slug: wise-dispute
- name: HoldLimitBreach
  property_count: 8
  slug: wise-hold-limit-breach
- name: KYC Review
  property_count: 9
  slug: wise-kyc-review
- name: One-Time Token
  property_count: 3
  slug: wise-one-time-token
- name: Originator Transfer
  property_count: 20
  slug: wise-originator-transfer
- name: ott-response
  property_count: 1
  slug: wise-ott-response
- name: PaymentInitiation
  property_count: 10
  slug: wise-payment-initiation
- name: Payment
  property_count: 7
  slug: wise-payment
- name: Permission
  property_count: 3
  slug: wise-permission
- name: Phone Number
  property_count: 5
  slug: wise-phone-number
- name: ProductionStatus
  property_count: 5
  slug: wise-production-status
- name: Profile Limits
  property_count: 2
  slug: wise-profile-limits
- name: Profile
  property_count: 0
  slug: wise-profile
- name: Quote
  property_count: 22
  slug: wise-quote
- name: recipient-create-request
  property_count: 6
  slug: wise-recipient-create-request
- name: Recipient Account
  property_count: 18
  slug: wise-recipient
- name: Recipient Account (v1)
  property_count: 12
  slug: wise-recipient-v1
- name: refresh-token-grant
  property_count: 2
  slug: wise-refresh-token-grant
- name: registration-code-grant
  property_count: 4
  slug: wise-registration-code-grant
- name: Authorisation Rule
  property_count: 5
  slug: wise-rule
- name: Subscription Request
  property_count: 3
  slug: wise-subscription-request
- name: Subscription
  property_count: 7
  slug: wise-subscription
- name: Test Notification
  property_count: 2
  slug: wise-test-notification
- name: token-response
  property_count: 9
  slug: wise-token-response
- name: Transfer Requirement
  property_count: 2
  slug: wise-transfer-requirement
- name: Standard Transfer
  property_count: 20
  slug: wise-transfer
- name: ubo
  property_count: 7
  slug: wise-ubo
- name: User
  property_count: 5
  slug: wise-user
jsonld:
- class_count: 63
  name: Wise Context
  property_count: 234
  slug: wise-context
layout: provider
modified: '2026-10-06'
name: Wise
nav: Providers
network: true
overview: 'Wise publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 48 APIs, including Activity API, Address API, Balance API, and 45 more. Tagged areas include Payments, Foreign Exchange, Cross-Border, Banking, and Multi-Currency.


  The Wise catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Wise''s developer surface includes support, pricing, API reference, getting-started guide, engineering blog, authentication, sandbox, and 45 more developer resources.'
plans:
- name: Wise Plans Pricing
  plan_count: 3
  slug: wise-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 3
  name: Wise Rate Limits
  slug: wise-rate-limits
rules:
- authorship: generated
  effective_rule_count: 35
  extends:
  - spectral:asyncapi
  name: Wise — asyncapi rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 7
  slug: wise-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Wise API Rules
  rule_count: 64
  severity_counts:
    error: 40
    hint: 0
    info: 5
    warn: 19
  slug: wise-rules
score:
  band: strong
  composite: 66.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 20.4
      score: 28.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 63.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.01
  coverage:
    artifact_dirs: 43
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 35.6
    contract_quality: 74.3
    developer_ergonomics: 57.6
    discoverability: 85.7
    operational_transparency: 64.3
  previous_composite: 66.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 48
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 28.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/wise/wise-2026-06-20T201536.png
security:
- kind: authentication
  name: Wise Authentication
  slug: wise-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Wise Domain Security
  slug: wise-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Wise Vulnerability Disclosure
  slug: wise-vulnerability-disclosure
  summary_line: Bugcrowd · security.txt · contact published
- kind: trust-center
  name: Wise Trust Center
  slug: wise-trust-center
  summary_line: SOC 1 Type 2, SOC 2 Type 2, PCI DSS, ISO 27001, GDPR
skill_count: 3
skills:
- name: wise-balance-management
  slug: wise-balance-management
  url: https://artifacts.apis.io/wise/skills/wise-balance-management.md
- name: wise-card-order-create
  slug: wise-card-order-create
  url: https://artifacts.apis.io/wise/skills/wise-card-order-create.md
- name: wise-transfer-create-and-fund
  slug: wise-transfer-create-and-fund
  url: https://artifacts.apis.io/wise/skills/wise-transfer-create-and-fund.md
slug: wise
tags:
- Payments
- Foreign Exchange
- Cross-Border
- Banking
- Multi-Currency
- Cross-Border Payments
- Fintech
website: https://wise.com/
---
