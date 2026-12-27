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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 64.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 82
  human_in_the_loop: 8
  name: Moov Agentic Access
  operation_count: 189
  slug: moov-agentic-access
  summary_line: 189 operations · 82 acting · 8 human-in-the-loop
api_count: 3
apis:
- description: 'Moov.js is a client-side JavaScript SDK designed to streamline interactions with the Moov API while keeping personally identifiable information out of developer infrastructure. All PII is transmitted '
  name: Moov.js
  slug: moov-js
- description: Moov Drops are pre-built, drop-in web UI components for complicated payment and account management flows. These components securely collect payment and account information from users without developer
  name: Moov Drops
  slug: moov-drops
- description: 'Moov provides official server-side client libraries for interacting with the Moov API across multiple programming languages, including Go, TypeScript, Python, Java, PHP, Ruby, and C#/.NET. These SDKs '
  name: Moov Backend SDKs
  slug: moov-backend-sdks
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: Create and manage Moov accounts representing individual or business legal entities. Accounts are the foundation for all money movement operations.
  name: Moov Accounts API
  phrasing_intents:
  - id: createAccount
    intent: Create a business or individual account
    question: How do I create a new business or individual account for a customer?
  - id: listAccounts
    intent: List accounts I am connected to
    question: Which accounts am I connected to?
  - id: getAccount
    intent: Get an account's details
    question: What are the details of a specific account?
  - id: updateAccount
    intent: Update an account's profile or settings
    question: Can I edit an unverified account's profile?
  - id: disconnectAccount
    intent: Disconnect an account
    question: How do I sever my connection to an account?
  - id: listConnectedAccountsForAccount
    intent: List accounts connected to a given account
    question: Which accounts are connected to a specific account?
  - id: connectAccount
    intent: Share access to an account with another account
    question: How do I share scopes from one account with another?
  - id: getAccountCountries
    intent: List an account's countries of operation
    question: In which countries does an account operate?
  phrasing_ops: 11
  slug: moov-accounts-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: OAuth2 access token creation and revocation for API authentication.
  name: Moov Authentication API
  phrasing_intents:
  - id: revokeAccessToken
    intent: Revoke an access or refresh token
    question: How do I invalidate a refresh token I no longer need?
  - id: createAccessToken
    intent: Request an access token
    question: How do I get an access token for my client credentials?
  phrasing_ops: 2
  slug: moov-authentication-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: Link and manage bank accounts as funding sources for ACH and RTP transfers. Includes micro-deposit and instant verification flows.
  name: Moov Bank Accounts API
  phrasing_intents:
  - id: linkBankAccount
    intent: Link a bank account to an account
    question: How do I add a bank account to a customer's account?
  - id: listBankAccounts
    intent: List bank accounts linked to an account
    question: Which bank accounts are linked to my Moov account?
  - id: getBankAccount
    intent: Get a bank account's details
    question: What routing number and account type does a linked bank account have?
  - id: disableBankAccount
    intent: Disable a bank account
    question: How do I stop a customer from using a linked bank account?
  - id: initiateMicroDeposits
    intent: Start micro-deposit verification
    question: How do I verify a bank account with two small deposits?
  - id: completeMicroDeposits
    intent: Complete micro-deposit validation
    question: How do I finish bank account verification with the micro-deposit amounts?
  - id: getBankAccountVerification
    intent: Check a bank account's verification status
    question: Has my bank account verification finished yet?
  - id: initiateBankAccountVerification
    intent: Start instant verification of a bank account
    question: How do I verify a bank account instantly with a real-time credit?
  phrasing_ops: 9
  slug: moov-bank-accounts-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: Request and manage capabilities that enable specific financial operations on an account, such as send-funds or collect-funds.
  name: Moov Capabilities API
  phrasing_intents:
  - id: listCapabilities
    intent: List an account's requested capabilities
    question: Which capabilities has my account requested?
  - id: requestCapabilities
    intent: Request new capabilities for an account
    question: How do I enable a new capability on an account?
  - id: getCapability
    intent: Get one capability on an account
    question: Is a specific capability on my account?
  - id: disableCapability
    intent: Disable a capability on an account
    question: How do I turn off a capability on an account?
  phrasing_ops: 4
  slug: moov-capabilities-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: Link and manage debit and credit cards as payment sources on Moov accounts.
  name: Moov Cards API
  phrasing_intents:
  - id: linkCard
    intent: Link a card to an account
    question: How do I link a card to my account?
  - id: listCards
    intent: List cards linked to an account
    question: Which cards are linked to my account?
  - id: getCard
    intent: Get a linked card
    question: What are the details of one card on my account?
  - id: updateCard
    intent: Update a linked card
    question: Can I change the billing address on a linked card?
  - id: disableCard
    intent: Disable a card
    question: How do I disable a card on my account?
  phrasing_ops: 5
  slug: moov-cards-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: Manage card payment disputes including evidence submission, acceptance, and lifecycle tracking for chargeback resolution.
  name: Moov Disputes API
  phrasing_intents:
  - id: listDisputes
    intent: List chargeback disputes
    question: Which chargeback disputes has my account received?
  - id: getDispute
    intent: Get a chargeback dispute
    question: What are the details of one chargeback dispute?
  - id: acceptDispute
    intent: Accept liability for a dispute
    question: How do I concede a chargeback and stop fighting it?
  - id: listDisputeEvidence
    intent: List evidence items for a dispute
    question: What evidence has been uploaded for a chargeback?
  - id: uploadDisputeEvidenceFile
    intent: Upload a file as dispute evidence
    question: How do I upload a receipt as evidence in a chargeback?
  - id: uploadDisputeEvidenceText
    intent: Add text as dispute evidence
    question: Can I attach a written explanation as evidence in a chargeback?
  - id: submitDisputeEvidence
    intent: Submit dispute evidence to the card network
    question: How do I send the evidence I uploaded to the card network?
  - id: getDisputeEvidence
    intent: Get one evidence item on a dispute
    question: What is the content of a single evidence item on a chargeback?
  phrasing_ops: 11
  slug: moov-disputes-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: Create and manage shareable payment links that allow customers to pay via card or bank account without custom code.
  name: Moov Payment Links API
  phrasing_intents:
  - id: createPaymentLink
    intent: Create a payment link
    question: How do I let a customer pay me through a hosted payment page?
  - id: listPaymentLinks
    intent: List payment links
    question: Which payment links have I created on my account?
  - id: getPaymentLink
    intent: Get a payment link
    question: What amount and expiry does a payment link have?
  - id: updatePaymentLink
    intent: Update a payment link
    question: Can I change the amount or expiry of an existing payment link?
  - id: disablePaymentLink
    intent: Disable a payment link
    question: How do I stop a payment link from being used?
  - id: getPaymentLinkQRCode
    intent: Get a payment link's QR code
    question: Can I get a QR code for a payment link to share?
  phrasing_ops: 6
  slug: moov-payment-links-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: Retrieve the available payment methods on an account, including bank accounts, cards, and wallets, which can be used as transfer sources or destinations.
  name: Moov Payment Methods API
  phrasing_intents:
  - id: listPaymentMethods
    intent: List an account's payment methods
    question: Which cards and bank accounts are linked to my Moov account?
  - id: getPaymentMethod
    intent: Get a payment method
    question: How do I look up one payment method on an account?
  phrasing_ops: 2
  slug: moov-payment-methods-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: Create and retrieve refunds for completed card transfers, including full and partial refund support.
  name: Moov Refunds API
  phrasing_intents:
  - id: createRefund
    intent: Refund part of a transfer
    question: How do I refund money back to a customer after a wire transfer?
  - id: listRefunds
    intent: List refunds on a transfer
    question: Which refunds have been issued on a wire transfer?
  - id: getRefund
    intent: Retrieve a refund on a transfer
    question: What is the status of a refund I already issued?
  - id: createReversal
    intent: Reverse a card transfer
    question: How do I cancel a card transfer instead of refunding it?
  phrasing_ops: 4
  slug: moov-refunds-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: Manage business representatives associated with a Moov account for KYB compliance and ownership verification.
  name: Moov Representatives API
  phrasing_intents:
  - id: createRepresentative
    intent: Add a representative to a business account
    question: How do I add a business owner or officer to an account?
  - id: listRepresentatives
    intent: List a business account's representatives
    question: Who are the people representing a business account?
  - id: deleteRepresentative
    intent: Remove a representative
    question: How do I remove a person from a business account?
  - id: getRepresentative
    intent: Get one representative
    question: How do I look up a single representative by ID?
  - id: updateRepresentative
    intent: Update a representative's details
    question: Can I change a representative's phone number or email?
  phrasing_ops: 5
  slug: moov-representatives-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: Configure automatic daily transfers from a Moov wallet to an external bank account on a set schedule using ACH or RTP rails.
  name: Moov Sweeps API
  phrasing_intents:
  - id: createSweepConfig
    intent: Create a sweep config
    question: How do I automatically move funds from one wallet to another?
  - id: listSweepConfigs
    intent: List automatic sweep configs
    question: What automatic sweeps are set up on an account?
  - id: getSweepConfig
    intent: Get one sweep config
    question: Can I look up a single sweep config by its ID?
  - id: updateSweepConfig
    intent: Update a sweep config
    question: Can I change the status of an automatic sweep?
  - id: listSweeps
    intent: List sweeps on a wallet
    question: What sweeps have run on a wallet?
  - id: getSweep
    intent: Get a sweep
    question: What happened in one sweep?
  phrasing_ops: 6
  slug: moov-sweeps-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: Initiate and manage money movement between Moov accounts. Supports ACH, RTP, and card rails with full lifecycle tracking.
  name: Moov Transfers API
  phrasing_intents:
  - id: createTransferOptions
    intent: Generate options for a transfer
    question: What payment methods can I send to a destination?
  - id: createTransfer
    intent: Move money between accounts
    question: How do I send money from one of my accounts to another?
  - id: listTransfers
    intent: List transfers on an account
    question: Which transfers have been made on my account?
  - id: batchGetTransfers
    intent: Fetch several transfers by ID
    question: Can I look up a batch of transfers by their IDs in one request?
  - id: getTransfer
    intent: Get one transfer's details
    question: What are the full details of a single transfer?
  - id: updateTransfer
    intent: Update a transfer's metadata
    question: Can I add a note to a transfer for my own records?
  - id: createCancellation
    intent: Cancel a transfer
    question: How do I cancel a card or ACH transfer before it settles?
  - id: listCancellations
    intent: List cancellations of a transfer
    question: Has a transfer been canceled, and when?
  phrasing_ops: 16
  slug: moov-transfers-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: Create and manage Moov digital wallets that hold funds within the platform. Supports wallet transactions and balance adjustments.
  name: Moov Wallets API
  phrasing_intents:
  - id: createWallet
    intent: Create a wallet on an account
    question: How do I create a separate wallet on my account for future transfers?
  - id: listWallets
    intent: List wallets on an account
    question: Which wallets exist on my Moov account?
  - id: getWallet
    intent: Get a wallet's balance and details
    question: What is the available balance in a specific wallet?
  - id: updateWallet
    intent: Update a wallet's name, status or metadata
    question: Can I rename an existing wallet or change its status?
  - id: listWalletTransactions
    intent: List transactions on a wallet
    question: What transactions have moved through a particular wallet?
  - id: getWalletTransaction
    intent: Get one wallet transaction
    question: Can I look up a single transaction in a wallet by its ID?
  - id: listAdjustments
    intent: List balance adjustments on an account
    question: Which balance adjustments have been made on my account?
  - id: getAdjustment
    intent: Get one balance adjustment
    question: Can I look up a single balance adjustment by its ID?
  phrasing_ops: 8
  slug: moov-wallets-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: Virtual spending cards, authorizations, and card transactions.
  name: Moov Card Issuing API
  phrasing_intents:
  - id: requestCard
    intent: Request a virtual card
    question: How do I issue a virtual card for a user?
  - id: listIssuedCards
    intent: List issued cards
    question: Which cards have been issued to my account?
  - id: getIssuedCard
    intent: Get an issued card
    question: What are the details of one issued card?
  - id: updateIssuedCard
    intent: Update an issued card
    question: Can I freeze or reactivate an issued card?
  - id: getFullIssuedCard
    intent: Get a card's PAN, CVV and expiry
    question: Can I retrieve the full card number and CVV for a card?
  - id: listAuthorizations
    intent: List card authorizations
    question: What authorizations have been made on my account?
  - id: getAuthorization
    intent: Get a card authorization
    question: What was the outcome of a specific card authorization?
  - id: listAuthorizationEvents
    intent: List events for a card authorization
    question: What happened during a card authorization?
  phrasing_ops: 10
  slug: moov-card-issuing-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: Financial institution lookup by routing number.
  name: Moov Institutions API
  phrasing_intents:
  - id: searchInstitutions
    intent: Search financial institutions by name or routing number
    question: How do I find a bank's routing number and payment rails from its name?
  - id: listInstitutions
    intent: 'Deprecated: List institutions by name or routing number'
    question: Can I still search institutions by routing number using the older deprecated endpoint?
  phrasing_ops: 2
  slug: moov-institutions-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: Underwriting details used to enable card acquiring and higher-risk activity.
  name: Moov Underwriting API
  phrasing_intents:
  - id: getUnderwriting
    intent: Get an account's underwriting profile
    question: What underwriting profile is on file for a merchant account?
  - id: saveUnderwriting
    intent: Save underwriting details for an account
    question: Can I save underwriting details like pending litigation or money transfer?
  - id: upsertUnderwriting
    intent: Create or update underwriting for an account
    question: How do I set the underwriting profile on a merchant account?
  phrasing_ops: 3
  slug: moov-underwriting-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: The Account Terminal Applications API from Moov — 3 operation(s) for account terminal applications.
  name: Moov Account Terminal Applications API
  phrasing_intents:
  - id: linkAccountTerminalApplication
    intent: Link a terminal application to an account
    question: How do I connect a terminal application to my account?
  - id: listAccountTerminalApplications
    intent: List terminal applications linked to an account
    question: Which terminal applications are linked to my account?
  - id: getAccountTerminalApplication
    intent: Check whether a terminal app is linked to an account
    question: Is a particular terminal application linked to my account?
  - id: getTerminalConfiguration
    intent: Get the configuration of a terminal application
    question: What settings are configured for a terminal application on my account?
  phrasing_ops: 4
  slug: moov-account-terminal-applications-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: The Adjustments API from Moov — 2 operation(s) for adjustments.
  name: Moov Adjustments API
  phrasing_intents:
  - id: listAdjustments
    intent: List adjustments on an account
    question: Which adjustments have been made to a customer's account?
  - id: getAdjustment
    intent: Get one adjustment on an account
    question: How do I look up a single adjustment on an account?
  phrasing_ops: 2
  slug: moov-adjustments-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: The Apple pay API from Moov — 3 operation(s) for apple pay.
  name: Moov Apple pay API
  phrasing_intents:
  - id: registerApplePayMerchantDomains
    intent: Register domains with Apple Pay
    question: How do I add new domains so Apple Pay works on my site?
  - id: updateApplePayMerchantDomains
    intent: Add or remove Apple Pay domains
    question: Can I remove a domain from Apple Pay?
  - id: getApplePayMerchantDomains
    intent: List domains registered with Apple Pay
    question: Which domains have I registered for Apple Pay?
  - id: createApplePaySession
    intent: Create an Apple Pay payment session
    question: How do I start an Apple Pay payment session?
  - id: linkApplePayToken
    intent: Link an Apple Pay token to a cardholder
    question: How do I save a customer's Apple Pay card?
  phrasing_ops: 5
  slug: moov-apple-pay-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: The Avatars API from Moov — 1 operation(s) for avatars.
  name: Moov Avatars API
  phrasing_intents:
  - id: getAvatar
    intent: Get an account avatar image
    question: Can I fetch the avatar image for an account?
  phrasing_ops: 1
  slug: moov-avatars-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: The Branding API from Moov — 1 operation(s) for branding.
  name: Moov Branding API
  phrasing_intents:
  - id: createBrand
    intent: Create branding colors for an account
    question: Can I set branding colors on an account that has none yet?
  - id: upsertBrand
    intent: Create or replace an account's branding colors
    question: How do I set the light and dark mode colors for an account's branding?
  - id: getBrand
    intent: Get an account's branding colors
    question: What colors are set for my account's branding?
  phrasing_ops: 3
  slug: moov-branding-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: The End to End Encryption API from Moov — 2 operation(s) for end to end encryption.
  name: Moov End to End Encryption API
  phrasing_intents:
  - id: testEndToEndToken
    intent: Test an end-to-end JWE token
    question: How do I check that a JWE token I built is acceptable for end-to-end encryption?
  - id: generateEndToEndKey
    intent: Generate an end-to-end public key
    question: How do I get a public key to encrypt authentication data for end-to-end encryption?
  phrasing_ops: 2
  slug: moov-end-to-end-encryption-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: The Enriched address API from Moov — 1 operation(s) for enriched address.
  name: Moov Enriched address API
  phrasing_intents:
  - id: getEnrichmentAddress
    intent: Suggest enriched addresses for a partial address
    question: Can I get corrected address suggestions for a partial street address?
  phrasing_ops: 1
  slug: moov-enriched-address-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: The Enriched profile API from Moov — 1 operation(s) for enriched profile.
  name: Moov Enriched profile API
  phrasing_intents:
  - id: getEnrichmentProfile
    intent: Look up a company's profile from its email
    question: Can I get a company's profile data from its email address?
  phrasing_ops: 1
  slug: moov-enriched-profile-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: The Fee plans API from Moov — 9 operation(s) for fee plans.
  name: Moov Fee plans API
  phrasing_intents:
  - id: listFeePlanAgreements
    intent: List an account's fee plan agreements
    question: Which fee plan agreements apply to my merchant account?
  - id: createFeePlanAgreements
    intent: Subscribe an account to a fee plan
    question: How do I apply a new fee plan to a merchant account?
  - id: listFeePlans
    intent: List fee plans available to an account
    question: What fee plans can I choose from for a connected account?
  - id: listFeeRevenue
    intent: List a partner's merchant fee revenue
    question: How much revenue have I earned from merchant fees?
  - id: retrieveFees
    intent: List fees assessed to an account
    question: What fees have been assessed to an account?
  - id: listFeesFetch
    intent: Fetch fees by ID
    question: Can I fetch several fees by their IDs in one call?
  - id: listPartnerPricingAgreements
    intent: List partner pricing agreements
    question: Which partner pricing agreements exist for an account?
  - id: listResiduals
    intent: List an account's residuals
    question: What residuals have been calculated for an account?
  phrasing_ops: 10
  slug: moov-fee-plans-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: The Files API from Moov — 2 operation(s) for files.
  name: Moov Files API
  phrasing_intents:
  - id: uploadFile
    intent: Upload a file to an account
    question: How do I upload a document to a Moov account?
  - id: listFiles
    intent: List files on an account
    question: Which files are uploaded to my Moov account?
  - id: getFileDetails
    intent: Get a file's details
    question: What are the details of a file on my account?
  phrasing_ops: 3
  slug: moov-files-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: The Images API from Moov — 4 operation(s) for images.
  name: Moov Images API
  phrasing_intents:
  - id: listImageMetadata
    intent: List image metadata for an account
    question: Which images have been uploaded to my account?
  - id: uploadImage
    intent: Upload an image to an account
    question: How do I upload a PNG or JPEG image to my account?
  - id: getImageMetadata
    intent: Get metadata for one image
    question: What metadata is stored on a specific image?
  - id: updateImage
    intent: Replace an image and its metadata
    question: How do I replace an existing image with a new file?
  - id: deleteImage
    intent: Disable an image
    question: How do I disable an image so it can't be assigned to products?
  - id: updateImageMetadata
    intent: Replace an image's metadata
    question: Can I change the alt text on an image without re-uploading it?
  - id: getPublicImage
    intent: Get an image by its public ID
    question: How do I fetch an image when I only have its public ID?
  phrasing_ops: 7
  slug: moov-images-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: The Industries API from Moov — 1 operation(s) for industries.
  name: Moov Industries API
  phrasing_intents:
  - id: listIndustries
    intent: List industries for merchant profile enrichment
    question: Which industries can I use to enrich a merchant profile?
  phrasing_ops: 1
  slug: moov-industries-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: The Issuing transactions API from Moov — 5 operation(s) for issuing transactions.
  name: Moov Issuing transactions API
  phrasing_intents:
  - id: listIssuedCardAuthorizations
    intent: List authorizations on issued cards
    question: Which pending authorizations have been placed on my issued cards?
  - id: getIssuedCardAuthorization
    intent: Get one issued card authorization
    question: What are the details of a single authorization on an issued card?
  - id: listIssuedCardAuthorizationEvents
    intent: List events affecting an issued card authorization
    question: What events changed an authorization on an issued card?
  - id: listIssuedCardTransactions
    intent: List issued card transactions
    question: Which transactions have been charged to my issued cards?
  - id: getIssuedCardTransaction
    intent: Get one issued card transaction
    question: What are the details of a single transaction on an issued card?
  phrasing_ops: 5
  slug: moov-issuing-transactions-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: The Onboarding API from Moov — 2 operation(s) for onboarding.
  name: Moov Onboarding API
  phrasing_intents:
  - id: createOnboardingInvite
    intent: Invite an organization to onboard
    question: How do I invite a new organization to create an account with me?
  - id: listOnboardingInvites
    intent: List onboarding invites
    question: Which organization onboarding invites have I sent out?
  - id: getOnboardingInvite
    intent: Get an onboarding invite
    question: What are the details of a specific onboarding invite?
  - id: revokeOnboardingInvite
    intent: Revoke an onboarding invite
    question: How do I make an organization onboarding link unusable?
  phrasing_ops: 4
  slug: moov-onboarding-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: The Ping API from Moov — 1 operation(s) for ping.
  name: Moov Ping API
  phrasing_intents:
  - id: ping
    intent: Check that my access token works
    question: How do I test that my access token is valid?
  phrasing_ops: 1
  slug: moov-ping-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: The Products API from Moov — 2 operation(s) for products.
  name: Moov Products API
  phrasing_intents:
  - id: listProducts
    intent: List active products in an account
    question: Which products are active in my account?
  - id: createProduct
    intent: Create a product in an account
    question: How do I add a new product to an account?
  - id: getProduct
    intent: Get a product by ID
    question: How do I look up one product by its ID?
  - id: updateProduct
    intent: Update a product and its options
    question: Can I change a product's base price and option groups?
  - id: disableProduct
    intent: Disable a product
    question: How do I stop a product from being sold without deleting it?
  phrasing_ops: 5
  slug: moov-products-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: The Receipts API from Moov — 1 operation(s) for receipts.
  name: Moov Receipts API
  phrasing_intents:
  - id: createReceipts
    intent: Create receipts for a transfer
    question: How do I generate receipts for a transfer?
  - id: listReceipts
    intent: List receipts for a transfer
    question: Can I see the receipts issued for a transfer?
  phrasing_ops: 2
  slug: moov-receipts-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: The Scheduling API from Moov — 3 operation(s) for scheduling.
  name: Moov Scheduling API
  phrasing_intents:
  - id: createSchedule
    intent: Create a scheduled transfer
    question: How do I set up recurring transfers on my account?
  - id: listSchedules
    intent: List scheduled transfers
    question: Which recurring transfers are scheduled on my account?
  - id: updateSchedule
    intent: Update a scheduled transfer
    question: Can I change the amount or frequency of a scheduled transfer?
  - id: getSchedules
    intent: Get a scheduled transfer
    question: What are the details of one scheduled transfer?
  - id: cancelSchedule
    intent: Cancel a scheduled transfer
    question: How do I stop a recurring transfer I scheduled?
  - id: getScheduledOccurrence
    intent: Get a scheduled transfer occurrence
    question: What happened with a specific scheduled transfer occurrence?
  phrasing_ops: 6
  slug: moov-scheduling-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: The Statements API from Moov — 2 operation(s) for statements.
  name: Moov Statements API
  phrasing_intents:
  - id: listStatements
    intent: List an account's statements
    question: What statements have been issued for my account?
  - id: getStatement
    intent: Get a statement
    question: Can I fetch a statement by its ID?
  phrasing_ops: 2
  slug: moov-statements-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: The Support API from Moov — 3 operation(s) for support.
  name: Moov Support API
  phrasing_intents:
  - id: createTicket
    intent: Open a support ticket
    question: How do I open a support ticket for my account?
  - id: listTickets
    intent: List support tickets
    question: What support tickets have been opened under my account?
  - id: getTicket
    intent: Get a support ticket
    question: What is the status of a specific support ticket?
  - id: updateTicket
    intent: Update a support ticket
    question: How do I change the status of a support ticket?
  - id: listTicketMessages
    intent: List messages on a support ticket
    question: What messages have been exchanged on a support ticket?
  phrasing_ops: 5
  slug: moov-support-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: The Terminal Applications API from Moov — 3 operation(s) for terminal applications.
  name: Moov Terminal Applications API
  phrasing_intents:
  - id: createTerminalApplication
    intent: Register a terminal application
    question: How do I register a new mobile app for card terminals?
  - id: listTerminalApplications
    intent: List terminal applications
    question: Which terminal applications are registered on my account?
  - id: getTerminalApplication
    intent: Get a terminal application
    question: What details are stored for one terminal application?
  - id: deleteTerminalApplication
    intent: Delete a terminal application
    question: How do I remove a mobile app from my account?
  - id: createTerminalApplicationVersion
    intent: Register a terminal app version
    question: How do I register a new version of a terminal application?
  phrasing_ops: 5
  slug: moov-terminal-applications-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: The Wallet transactions API from Moov — 2 operation(s) for wallet transactions.
  name: Moov Wallet transactions API
  phrasing_intents:
  - id: listWalletTransactions
    intent: List transactions in a wallet
    question: What transactions have moved in and out of a wallet?
  - id: getWalletTransaction
    intent: Get a wallet transaction
    question: How do I see the details of one transaction in a wallet?
  phrasing_ops: 2
  slug: moov-wallet-transactions-api
- baseURL: https://api.moov.io
  baseurl_source: declared
  description: The Webhooks API from Moov — 5 operation(s) for webhooks.
  name: Moov Webhooks API
  phrasing_intents:
  - id: listEventTypes
    intent: List webhook event types
    question: Which events can I subscribe a webhook to?
  - id: listWebhooks
    intent: List webhooks
    question: Which webhooks are configured on my account?
  - id: createWebhook
    intent: Create a webhook
    question: How do I get payment events pushed to my server?
  - id: getWebhook
    intent: Get a webhook
    question: What URL and event types does a specific webhook use?
  - id: updateWebhook
    intent: Update a webhook
    question: How do I change the URL a webhook posts to?
  - id: disableWebhook
    intent: Disable a webhook
    question: How do I stop a webhook from receiving events?
  - id: pingWebhook
    intent: Ping a webhook
    question: How do I test that my webhook URL is reachable?
  - id: getWebhookSecret
    intent: Get a webhook's signing secret
    question: Where do I find the secret key to verify webhook payloads?
  phrasing_ops: 8
  slug: moov-webhooks-api
artifact_total: 171
asyncapis:
- description: Moov delivers real-time event notifications to your application via webhooks when state changes occur on your platform. When an event occurs, Moov sends an HTTP POST request with a JSON payload to you
  name: Moov Webhooks
  slug: moov-webhooks-asyncapi
collections:
- collection_type: open
  name: Moov Accounts API
  slug: open-moov-accounts-api
- collection_type: open
  name: Moov API
  slug: open-moov-api
- collection_type: open
  name: Moov Accounts Authentication API
  slug: open-moov-authentication-api
- collection_type: open
  name: Moov Accounts Bank Accounts API
  slug: open-moov-bank-accounts-api
- collection_type: open
  name: Moov Accounts Capabilities API
  slug: open-moov-capabilities-api
- collection_type: open
  name: Moov Accounts Card Issuing API
  slug: open-moov-card-issuing-api
- collection_type: open
  name: Moov Accounts Cards API
  slug: open-moov-cards-api
- collection_type: open
  name: Moov Accounts Disputes API
  slug: open-moov-disputes-api
- collection_type: open
  name: Moov Accounts Institutions API
  slug: open-moov-institutions-api
- collection_type: open
  name: Moov API
  slug: open-moov-io
- collection_type: open
  name: Moov Accounts Payment Links API
  slug: open-moov-payment-links-api
- collection_type: open
  name: Moov Accounts Payment Methods API
  slug: open-moov-payment-methods-api
- collection_type: open
  name: Moov Accounts Refunds API
  slug: open-moov-refunds-api
- collection_type: open
  name: Moov Accounts Representatives API
  slug: open-moov-representatives-api
- collection_type: open
  name: Moov Accounts Sweeps API
  slug: open-moov-sweeps-api
- collection_type: open
  name: Moov Accounts Transfers API
  slug: open-moov-transfers-api
- collection_type: open
  name: Moov Accounts Underwriting API
  slug: open-moov-underwriting-api
- collection_type: open
  name: Moov Accounts Wallets API
  slug: open-moov-wallets-api
common:
- group: design
  href: https://artifacts.apis.io/moov/rules/moov-rules.yml
  title: ''
  type: Spectral
  url: rules/moov-rules.yml
- group: design
  href: https://artifacts.apis.io/moov/rules/moov-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/moov-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/moov/rules/moov-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/moov-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/moov/vocabulary/moov-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/moov-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/moov/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/moov/asyncapi/moov-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/moov-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/moov/data-model/moov-data-model.yml
  title: ''
  type: DataModel
  url: data-model/moov-data-model.yml
- group: operate
  href: https://artifacts.apis.io/moov/changelog/moov-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/moov-changelog.yml
- group: design
  href: https://artifacts.apis.io/moov/conventions/moov-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/moov-conventions.yml
- group: design
  href: https://artifacts.apis.io/moov/conventions/moov-conventions.yml
  title: ''
  type: Conventions
  url: conventions/moov-conventions.yml
- group: start
  href: https://artifacts.apis.io/moov/sandbox/moov-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/moov-sandbox.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.moov.io/
- group: auth
  href: https://artifacts.apis.io/moov/scopes/moov-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/moov-scopes.yml
- group: design
  href: https://artifacts.apis.io/moov/lifecycle/moov-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/moov-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/moov/errors/moov-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/moov-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/moov/errors/moov-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/moov-problem-types.yml
- group: design
  href: https://artifacts.apis.io/moov/conformance/moov-conformance.yml
  title: ''
  type: Conformance
  url: conformance/moov-conformance.yml
- group: other
  href: https://artifacts.apis.io/moov/overlays/moov-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/moov-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/moov/llms/moov-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moov-llms.txt
- group: agent
  href: https://artifacts.apis.io/moov/mcp/moov-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/moov-mcp.yml
- group: agent
  href: https://artifacts.apis.io/moov/well-known/moov-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/moov-well-known.yml
- group: other
  href: https://artifacts.apis.io/moov/hosts/moov-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moov-hosts.yml
- group: build
  href: https://artifacts.apis.io/moov/integrations/moov-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/moov-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/moov/vendors/moov-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moov-vendors.yml
- group: build
  href: https://artifacts.apis.io/moov/packages/moov-packages.yml
  title: ''
  type: SDKs
  url: packages/moov-packages.yml
- group: build
  href: https://artifacts.apis.io/moov/packages/moov-packages.yml
  title: ''
  type: Packages
  url: packages/moov-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://moov.io/news
- group: commercial
  title: ''
  type: Pricing
  url: https://moov.io/pricing/
- group: other
  href: https://artifacts.apis.io/moov/capabilities/moov-capability-edges.yml
  title: Moov Business Capability Map
  type: CapabilityMap
  url: capabilities/moov-capability-edges.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://moov.io/platform/roadmap
- group: operate
  title: ''
  type: Support
  url: https://support.moov.io
- group: design
  title: ''
  type: Webhooks
  url: https://docs.moov.io/guides/webhooks/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.moov.io
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.moov.io/changelog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://moov.io/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://moov.io/legal/website-terms-of-use
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.moov.io/guides/quick-start
- group: agent
  href: https://artifacts.apis.io/moov/agentic-access/moov-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/moov-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/moov/security/moov-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/moov-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/moov/security/moov-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moov-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/moov/authentication/moov-authentication.yml
  title: ''
  type: Authentication
  url: authentication/moov-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/moovfinancial
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/moov-io
- group: start
  title: ''
  type: Portal
  url: https://docs.moov.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.moov.io/
- group: company
  title: ''
  type: Website
  url: https://moov.io/
- group: company
  title: ''
  type: Blog
  url: https://moov.io/blog/
- group: start
  title: ''
  type: Login
  url: https://dashboard.moov.io/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.moov.io/llms.txt
- group: commercial
  href: https://artifacts.apis.io/moov/plans/moov-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/moov-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/moov/rate-limits/moov-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/moov-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/moov/finops/moov-finops.yml
  title: ''
  type: FinOps
  url: finops/moov-finops.yml
- group: commercial
  href: https://artifacts.apis.io/moov/terms/moov-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/moov-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/moov/privacy/moov-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/moov-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/moov/eligibility/moov-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/moov-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/moov/ai-preferences/moov-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/moov-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/moov/data-license/moov-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/moov-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/moovfinancial/moov-skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.moov.io/.well-known/skills/index.json
created: '2026-03-21'
description: Moov is a financial infrastructure platform that enables developers to embed money movement capabilities directly into their applications. Their developer platform provides a RESTful API, client-side JavaScript SDK, pre-built UI components, and official backend SDKs across multiple languages for building compliant, full-featured financial products.
features:
- 'Card Acceptance: IC+ + 0.60% + $0.15/transaction'
- 'Tap to Pay: IC+ + 0.50% + $0.15'
- 'Instant Payments (RTP): 0.95% (50¢ min, $5 cap)'
- 'ACH transfers: $0.25-$0.40 each'
- 'Moov Wallets: $0.50/active wallet/month'
- 'Virtual Cards: $0.15 per card creation'
- $500/month minimum across all products
- Apple Pay and Google Pay support
- 'International cards: +1.5% surcharge'
- 'REST API: 600 req/min default'
- Webhooks for facilitator/account/transfer events
- OAuth 2.0 + API tokens
- Embedded onboarding for sub-merchants
- KYC/KYB built in
- 1099-K reporting handled
- Custom pricing for high-volume
finops:
- has_sources: true
  method: derived
  name: Moov Finops
  primary_unit: transaction
  service_category: ''
  slug: moov-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/moov.png
json_schemas:
- name: AccessToken
  property_count: 4
  slug: moov-accesstoken
- name: Moov Account
  property_count: 10
  slug: moov-account
- name: AccountConnection
  property_count: 3
  slug: moov-accountconnection
- name: AccountConnectionRequest
  property_count: 1
  slug: moov-accountconnectionrequest
- name: AccountProfile
  property_count: 2
  slug: moov-accountprofile
- name: AccountVerification
  property_count: 1
  slug: moov-accountverification
- name: Address
  property_count: 6
  slug: moov-address
- name: Amount
  property_count: 2
  slug: moov-amount
- name: BankAccount
  property_count: 9
  slug: moov-bankaccount
- name: BankAccountVerification
  property_count: 2
  slug: moov-bankaccountverification
- name: BusinessProfile
  property_count: 9
  slug: moov-businessprofile
- name: Capability
  property_count: 7
  slug: moov-capability
- name: CapabilityRequirement
  property_count: 2
  slug: moov-capabilityrequirement
- name: Card
  property_count: 14
  slug: moov-card
- name: CardExpiration
  property_count: 2
  slug: moov-cardexpiration
- name: CardVerification
  property_count: 3
  slug: moov-cardverification
- name: CompleteVerificationRequest
  property_count: 1
  slug: moov-completeverificationrequest
- name: CreateAccountRequest
  property_count: 5
  slug: moov-createaccountrequest
- name: CreatedTransfer
  property_count: 28
  slug: moov-created-transfer
- name: CreatePaymentLinkRequest
  property_count: 3
  slug: moov-createpaymentlinkrequest
- name: CreateRefundRequest
  property_count: 1
  slug: moov-createrefundrequest
- name: CreateRepresentativeRequest
  property_count: 7
  slug: moov-createrepresentativerequest
- name: CreateSweepConfigRequest
  property_count: 4
  slug: moov-createsweepconfigrequest
- name: CreateTransferRequest
  property_count: 6
  slug: moov-createtransferrequest
- name: Dispute
  property_count: 10
  slug: moov-dispute
- name: DisputeEvidence
  property_count: 5
  slug: moov-disputeevidence
- name: DisputeEvidenceText
  property_count: 2
  slug: moov-disputeevidencetext
- name: Error
  property_count: 2
  slug: moov-error
- name: FinancialInstitutions
  property_count: 1
  slug: moov-financial-institutions
- name: FullIssuedCard
  property_count: 16
  slug: moov-full-issued-card
- name: GovernmentID
  property_count: 2
  slug: moov-governmentid
- name: IndividualProfile
  property_count: 6
  slug: moov-individualprofile
- name: IndustryCodes
  property_count: 3
  slug: moov-industrycodes
- name: InstitutionsSearchResponse
  property_count: 4
  slug: moov-institutions-search-response
- name: IssuedCard
  property_count: 14
  slug: moov-issued-card
- name: LinkBankAccountRequest
  property_count: 3
  slug: moov-linkbankaccountrequest
- name: LinkCardRequest
  property_count: 5
  slug: moov-linkcardrequest
- name: MicroDepositConfirmation
  property_count: 1
  slug: moov-microdepositconfirmation
- name: Name
  property_count: 4
  slug: moov-name
- name: OnboardingInvite
  property_count: 14
  slug: moov-onboarding-invite
- name: PaymentLink
  property_count: 23
  slug: moov-payment-link
- name: PaymentLink
  property_count: 10
  slug: moov-paymentlink
- name: PaymentMethod
  property_count: 5
  slug: moov-paymentmethod
- name: PaymentMethodOption
  property_count: 3
  slug: moov-paymentmethodoption
- name: Phone
  property_count: 2
  slug: moov-phone
- name: Refund
  property_count: 5
  slug: moov-refund
- name: Representative
  property_count: 11
  slug: moov-representative
- name: RepresentativeResponsibilities
  property_count: 4
  slug: moov-representativeresponsibilities
- name: RequestCard
  property_count: 6
  slug: moov-request-card
- name: RequestCapabilitiesRequest
  property_count: 1
  slug: moov-requestcapabilitiesrequest
- name: RevokeTokenRequest
  property_count: 1
  slug: moov-revoketokenrequest
- name: SsnOrItin
  property_count: 2
  slug: moov-ssnoritin
- name: Sweep
  property_count: 7
  slug: moov-sweep
- name: SweepConfig
  property_count: 8
  slug: moov-sweepconfig
- name: TaxID
  property_count: 1
  slug: moov-taxid
- name: TokenRequest
  property_count: 4
  slug: moov-tokenrequest
- name: TosToken
  property_count: 2
  slug: moov-tostoken
- name: Moov Transfer
  property_count: 13
  slug: moov-transfer
- name: TransferAccountRef
  property_count: 3
  slug: moov-transferaccountref
- name: TransferCancellation
  property_count: 3
  slug: moov-transfercancellation
- name: TransferOptions
  property_count: 2
  slug: moov-transferoptions
- name: TransferOptionsRequest
  property_count: 3
  slug: moov-transferoptionsrequest
- name: TransferParticipant
  property_count: 6
  slug: moov-transferparticipant
- name: Underwriting
  property_count: 14
  slug: moov-underwriting
- name: UpdateIssuedCard
  property_count: 4
  slug: moov-update-issued-card
- name: UpdateUnderwriting
  property_count: 6
  slug: moov-update-underwriting
- name: UpdateAccountRequest
  property_count: 3
  slug: moov-updateaccountrequest
- name: UpdateCardRequest
  property_count: 3
  slug: moov-updatecardrequest
- name: UpdatePaymentLinkRequest
  property_count: 4
  slug: moov-updatepaymentlinkrequest
- name: UpdateRepresentativeRequest
  property_count: 7
  slug: moov-updaterepresentativerequest
- name: UpdateSweepConfigRequest
  property_count: 3
  slug: moov-updatesweepconfigrequest
- name: UpdateTransferRequest
  property_count: 1
  slug: moov-updatetransferrequest
- name: UpdateWalletRequest
  property_count: 1
  slug: moov-updatewalletrequest
- name: UpsertUnderwriting
  property_count: 8
  slug: moov-upsert-underwriting
- name: Wallet
  property_count: 4
  slug: moov-wallet
- name: WalletTransaction
  property_count: 20
  slug: moov-wallet-transaction
- name: WalletTransaction
  property_count: 9
  slug: moov-wallettransaction
json_structures:
- name: Moov Structure
  property_count: 0
  slug: moov-structure
jsonld:
- class_count: 0
  name: Moov Context
  property_count: 16
  slug: moov-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.moov.io over HTTP requiring an API key; 6 tools listed.
  name: Moov MCP Server
  slug: moov
modified: '2026-10-12'
name: Moov
nav: Providers
network: true
overview: 'Moov publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 42 APIs, including Accounts API, Authentication API, Bank Accounts API, and 39 more. Tagged areas include Banking, Embedded Finance, Financial Infrastructure, Money Movement, and Payments.


  The Moov catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Moov''s developer surface includes changelog, sandbox, pricing, support, getting-started guide, authentication, developer portal, and 52 more developer resources.'
plans:
- name: Moov Plans Pricing
  plan_count: 29
  slug: moov-plans-pricing
- name: Moov Price Estimates
  plan_count: 0
  slug: moov-price-estimates
random_paper: 9
rate_limits:
- limit_count: 2
  name: Moov Rate Limits
  slug: moov-rate-limits
rules:
- authorship: generated
  effective_rule_count: 33
  extends:
  - spectral:asyncapi
  name: Moov — asyncapi rules
  rule_count: 6
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 5
  slug: moov-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Moov — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: moov-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Moov API Rules
  rule_count: 16
  severity_counts:
    error: 10
    hint: 0
    info: 3
    warn: 3
  slug: moov-rules
scopes:
- name: Moov Scopes
  scope_count: 27
  slug: moov-scopes
  summary_line: 27 scopes
score:
  band: exemplar
  composite: 75.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.05
      facet: regulatory
      mean: 20.4
      score: 27.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 71.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 75.28
  coverage:
    artifact_dirs: 49
    catalog_earned: 80.8
    catalog_earned_first_party: 20.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 22.0
    contract_quality: 76.9
    developer_ergonomics: 71.5
    discoverability: 73.3
    operational_transparency: 69.0
  previous_composite: 75.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 39
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/moov/moov-2026-08-07T184251.png
security:
- kind: authentication
  name: Moov Authentication
  slug: moov-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Moov Domain Security
  slug: moov-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Moov Trust Center
  slug: moov-trust-center
  summary_line: SOC 2
skill_count: 2
skills:
- name: moov-move-money
  slug: moov-move-money
  url: https://artifacts.apis.io/moov/skills/moov-move-money.md
- name: moov-onboard-and-link-bank
  slug: moov-onboard-and-link-bank
  url: https://artifacts.apis.io/moov/skills/moov-onboard-and-link-bank.md
slug: moov
tags:
- Banking
- Embedded Finance
- Financial Infrastructure
- Money Movement
- Payments
- Transfers
website: https://moov.io/
---
