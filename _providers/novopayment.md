---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 131
  human_in_the_loop: 1
  name: NovoPayment Agentic Access
  operation_count: 169
  slug: novopayment-agentic-access
  summary_line: 169 operations · 131 acting · 1 human-in-the-loop
api_count: 16
apis:
- baseURL: https://sandbox-api.novopayment.com/accounts/v1
  baseurl_source: declared
  description: The Accounts API from NovoPayment — 12 operation(s) for accounts.
  name: NovoPayment Accounts API
  phrasing_intents:
  - id: AccountCreation
    intent: Create a customer account with or without a card
    question: How do I open a new account for a customer who wasn't onboarded with virtual account opening?
  - id: AccountList
    intent: List a customer's accounts
    question: Which accounts belong to a particular customer?
  - id: AccountInformation
    intent: Get a customer account's details
    question: What are the details of a specific account for a customer?
  - id: AccountBalance
    intent: Get a customer account's balance
    question: What is the current balance of a customer's account?
  - id: BlockAccount
    intent: Block a customer account
    question: How do I temporarily or permanently block a customer's account?
  - id: UnblockAccount
    intent: Unblock a customer account
    question: How do I unblock an account that was blocked?
  - id: AccountTransactions
    intent: List a customer's account transactions
    question: Can I see all transactions, including debit card ones, for a customer account?
  - id: CreateAccountToAccountTransaction
    intent: Transfer funds between two customer accounts
    question: How do I move money from one of my customer's accounts to another?
  phrasing_ops: 14
  slug: novopayment-accounts-api
- baseURL: https://sandbox-api.novopayment.com/aliasdirectory/v1
  baseurl_source: declared
  description: Alias Administrator
  name: NovoPayment Alias Admin API
  phrasing_intents:
  - id: createAlias
    intent: Create an alias for a user
    question: How do I add a phone number or email as an alias so someone can send money to it?
  - id: findAlias
    intent: Search the alias directory
    question: Is a phone number or email already registered as an alias?
  - id: GetAliasByAliasId
    intent: Get an alias by its ID
    question: What details are stored for an alias when I have its alias ID?
  - id: UpdateAlias
    intent: Update an alias
    question: How do I change the phone number on an existing alias?
  - id: DeleteAliasByAliasId
    intent: Delete an alias
    question: How do I remove an alias from the directory?
  phrasing_ops: 5
  slug: novopayment-alias-admin-api
- baseURL: https://sandbox-api.novopayment.com/api/v1.3
  baseurl_source: declared
  description: The Balances API from NovoPayment — 6 operation(s) for balances.
  name: NovoPayment Balances API
  phrasing_intents:
  - id: AccountBalanceByCardId
    intent: Get a card's balance
    question: How much money is available and blocked on a card?
  - id: CashIn
    intent: Credit money into a card account
    question: How do I credit an ATM deposit or transfer into a cardholder's account?
  - id: CashInReverse
    intent: Reverse a cash-in transaction
    question: How do I undo a cash-in that was processed by mistake?
  - id: CashOut
    intent: Debit money from a card account
    question: How do I record an ATM withdrawal or transfer out of a cardholder's account?
  - id: CashOutReverse
    intent: Reverse a cash-out transaction
    question: How do I undo a cash-out that was processed by mistake?
  - id: SendMoney
    intent: Send money to another cardholder
    question: How do I send funds from one cardholder to another at the same bank?
  phrasing_ops: 6
  slug: novopayment-balances-api
- baseURL: https://sandbox-api.novopayment.com/accounts/v1
  baseurl_source: declared
  description: The Card Batch API from NovoPayment — 3 operation(s) for card batch.
  name: NovoPayment Card Batch API
  phrasing_intents:
  - id: postCardsAnonymousBatches
    intent: Create a batch of anonymous cards
    question: How do I issue a batch of anonymous cards?
  - id: CardBatchList
    intent: List anonymous card batches
    question: Which batches of anonymous cards have I issued?
  - id: putCardsAnonymousBatchesByBatchIdStatus
    intent: Approve or cancel an anonymous card batch
    question: How do I approve a batch of anonymous cards?
  - id: CardBatchInfo
    intent: Get an anonymous card batch
    question: What are the details of one anonymous card batch?
  phrasing_ops: 4
  slug: novopayment-card-batch-api
- baseURL: https://sandbox-api.novopayment.com/customers/v1
  baseurl_source: declared
  description: The Commercial API from NovoPayment — 1 operation(s) for commercial.
  name: NovoPayment Commercial API
  phrasing_intents:
  - id: CreateCommercialCustomers
    intent: Create a commercial customer
    question: How do I create a commercial customer with a legal name and industry type?
  phrasing_ops: 1
  slug: novopayment-commercial-api
- baseURL: https://sandbox-api.novopayment.com/pushprovisioning/v1
  baseurl_source: declared
  description: The Credentials API from NovoPayment — 9 operation(s) for credentials.
  name: NovoPayment Credentials API
  phrasing_intents:
  - id: EnrollData
    intent: Enroll a cardholder's credentials for provisioning
    question: How do I send a cardholder's data so their cards can be provisioned into Apple Pay and Google Pay?
  - id: addPaymentCredentials
    intent: Add a cardholder's credentials to VISA
    question: How do I send a cardholder's data to VISA for payment credentials?
  - id: removeConsumerInformation
    intent: Delete a cardholder's data from VISA
    question: How do I delete a cardholder's data and all their cards from VISA?
  - id: updateConsumerInformation
    intent: Update a cardholder's data in VISA
    question: How do I update a cardholder's details in VISA?
  - id: removePaymentInstruments
    intent: Remove cards from the issuer's credential store
    question: How do I take cards out of my issuer credential store?
  - id: updatePaymentInstruments
    intent: Update card details in the credential store
    question: How do I update card details stored in the credential store?
  - id: queryData
    intent: Look up a cardholder's credentials
    question: What cards are provisioned for a cardholder?
  - id: GetRequestStatus
    intent: Check the status of a provisioning request
    question: Has my cardholder provisioning request finished processing?
  phrasing_ops: 9
  slug: novopayment-credentials-api
- baseURL: https://sandbox-api.novopayment.com/api/v1.3
  baseurl_source: declared
  description: The Customer API from NovoPayment — 1 operation(s) for customer.
  name: NovoPayment Customer API
  phrasing_intents:
  - id: CardCardholdersUpdate
    intent: Update a cardholder's personal details
    question: How do I correct a cardholder's name or address on file?
  phrasing_ops: 1
  slug: novopayment-customer-api
- baseURL: https://sandbox-api.novopayment.com/customers/v1
  baseurl_source: declared
  description: The Customers API from NovoPayment — 11 operation(s) for customers.
  name: NovoPayment Customers API
  phrasing_intents:
  - id: postCustomersByCustomerIdInfo
    intent: Record a customer's KYC and compliance data
    question: How do I record the biometric and sanctions list checks for a customer?
  - id: CustomerEmploymentInformationUpdate
    intent: Record a customer's employment information
    question: How do I record the position and status of a customer who works for my company?
  - id: CustomerGeneralInformation
    intent: Get a customer's general information
    question: What general information is stored for a customer?
  - id: CustomerList
    intent: List customers registered in the system
    question: Which customers are registered in the system?
  - id: GetACustomerDocument
    intent: Get one of a customer's support documents
    question: How do I fetch a specific support document a customer uploaded?
  - id: UpdateCustomerIdentityDocuments
    intent: Update a customer's identity document
    question: How do I change the expiry date on a customer's ID document?
  - id: GetCustomerActionLogs
    intent: Get a customer's action logs
    question: What actions has a customer taken in the application?
  - id: GetCustomerRiskIndicators
    intent: Get a customer's AML risk indicators
    question: What risk score does the AML system give a customer?
  phrasing_ops: 12
  slug: novopayment-customers-api
- baseURL: https://sandbox-api.novopayment.com/api/v1/mpqr
  baseurl_source: declared
  description: The Decoderqr API from NovoPayment — 1 operation(s) for decoderqr.
  name: NovoPayment Decoderqr API
  phrasing_intents:
  - id: DecoderQRCode
    intent: Decode a merchant QR code
    question: How does a wallet app read a merchant's QR code to pay?
  phrasing_ops: 1
  slug: novopayment-decoderqr-api
- baseURL: https://sandbox-api.novopayment.com/onboarding/v1
  baseurl_source: declared
  description: The Device API from NovoPayment — 2 operation(s) for device.
  name: NovoPayment Device API
  phrasing_intents:
  - id: DeviceRegistration
    intent: Register or update a device
    question: How do I register a new device for onboarding?
  - id: TokenUpdate
    intent: Register or update a device push token
    question: How do I register a push token so my app can get device notifications?
  phrasing_ops: 2
  slug: novopayment-device-api
- baseURL: https://sandbox-api.novopayment.com/onboarding/v1
  baseurl_source: declared
  description: The Documents API from NovoPayment — 2 operation(s) for documents.
  name: NovoPayment Documents API
  phrasing_intents:
  - id: GetCustomersSupportDocuments
    intent: List documents required for account verification
    question: Which documents does the account verification need?
  - id: UploadSupportDocument
    intent: Register a document for verification
    question: How do I submit a document for account verification?
  - id: CustomerDocumentUpload
    intent: Upload a customer's verification documents
    question: How do I upload documents for a specific customer's account validation?
  phrasing_ops: 3
  slug: novopayment-documents-api
- baseURL: https://sandbox-api.novopayment.com/onboarding/v1
  baseurl_source: declared
  description: The Expectedactivity API from NovoPayment — 1 operation(s) for expectedactivity.
  name: NovoPayment Expectedactivity API
  phrasing_intents:
  - id: ExpectedAccountActivity
    intent: Save expected account activity answers
    question: How do I record a customer's answers to expected account activity questions?
  phrasing_ops: 1
  slug: novopayment-expectedactivity-api
- baseURL: https://sandbox-api.novopayment.com/aliasdirectory/v1
  baseurl_source: declared
  description: Favorites management
  name: NovoPayment Favorites API
  phrasing_intents:
  - id: DeleteFavorite
    intent: Delete an alias favorite
    question: How do I remove a saved favorite from an alias?
  - id: GetFavorite
    intent: Get an alias's favorites
    question: What favorites are saved on an alias?
  - id: CreateFavorite
    intent: Save a favorite alias
    question: How do I save a favorite alias for quick payments?
  phrasing_ops: 3
  slug: novopayment-favorites-api
- baseURL: https://sandbox-api.novopayment.com/api/v1/mpqr
  baseurl_source: declared
  description: The Generateqr API from NovoPayment — 1 operation(s) for generateqr.
  name: NovoPayment Generateqr API
  phrasing_intents:
  - id: GenerateQRCode
    intent: Register a merchant for QR code payments
    question: How do I register a merchant so customers can pay by scanning a QR code?
  phrasing_ops: 1
  slug: novopayment-generateqr-api
- baseURL: https://sandbox-api.novopayment.com/onboarding/v1
  baseurl_source: declared
  description: The Income API from NovoPayment — 1 operation(s) for income.
  name: NovoPayment Income API
  phrasing_intents:
  - id: IncomeSource
    intent: Record a customer's income sources
    question: How do I record a customer's main and additional income sources?
  phrasing_ops: 1
  slug: novopayment-income-api
- baseURL: https://sandbox-api.novopayment.com/customers/v1
  baseurl_source: declared
  description: The Individuals API from NovoPayment — 1 operation(s) for individuals.
  name: NovoPayment Individuals API
  phrasing_intents:
  - id: CreateIndividualCustomer
    intent: Onboard a retail banking customer
    question: How do I add a new consumer bank account holder to NovoPayment?
  phrasing_ops: 1
  slug: novopayment-individuals-api
- baseURL: https://sandbox-api.novopayment.com/api/v1.3
  baseurl_source: declared
  description: The Issuance API from NovoPayment — 6 operation(s) for issuance.
  name: NovoPayment Issuance API
  phrasing_intents:
  - id: CardAndAccountBundled
    intent: Issue a card with a new account
    question: How do I issue a card and its account to a new customer in one step?
  - id: CardInformation
    intent: Get a card's details
    question: What cardholder, type and status does a card have?
  - id: CardActiveStatus
    intent: Activate a card
    question: How do I confirm a cardholder activated their card?
  - id: VirtualToPhysicalCard
    intent: Convert a virtual card to a physical card
    question: How do I turn a virtual card into a physical card?
  - id: CardReplacement
    intent: Replace a lost or stolen card
    question: How do I replace a lost or stolen card with a new PAN?
  - id: CardCardholdersAssociation
    intent: Link a card to its holder
    question: How do I assign a card to its cardholder?
  phrasing_ops: 6
  slug: novopayment-issuance-api
- baseURL: https://cert-api.novopayment.com
  baseurl_source: declared
  description: The Life Cycle Management API from NovoPayment — 5 operation(s) for life cycle management.
  name: NovoPayment Life Cycle Management API
  phrasing_intents:
  - id: PanLifecycle
    intent: Update a card's PAN and expiry
    question: How do I tell the I-TSP a card was replaced with a new PAN?
  - id: TokenLifecycle
    intent: Activate, suspend or delete a token
    question: How do I suspend a token so it can't be used?
  - id: TokenInquiryPan
    intent: List tokens for a card
    question: Which tokens are linked to a card?
  - id: TokenInquiry
    intent: Get details of a token
    question: What are the details of a specific token?
  - id: UpdateCardMetadata
    intent: Update a card's metadata
    question: Can I change a card's metadata after it is provisioned?
  phrasing_ops: 5
  slug: novopayment-life-cycle-management-api
- baseURL: https://sandbox-api.novopayment.com/customers/v1
  baseurl_source: declared
  description: The Merchant API from NovoPayment — 1 operation(s) for merchant.
  name: NovoPayment Merchant API
  phrasing_intents:
  - id: CreateMerchantCustomers
    intent: Create a merchant customer
    question: How do I onboard a new merchant customer?
  phrasing_ops: 1
  slug: novopayment-merchant-api
- baseURL: https://sandbox-api.novopayment.com/api/v1.3
  baseurl_source: declared
  description: The Movements API from NovoPayment — 3 operation(s) for movements.
  name: NovoPayment Movements API
  phrasing_intents:
  - id: CardMovementsQuery
    intent: List a card's transactions
    question: How do I see a cardholder's transaction history for a month?
  - id: TransactionDetail
    intent: Get one card transaction
    question: What details are available for a single card transaction?
  - id: TransactionSummary
    intent: Summarize a card's transactions
    question: How much has a cardholder spent and earned in a date range?
  phrasing_ops: 3
  slug: novopayment-movements-api
- baseURL: https://sandbox-api.novopayment.com/api/v1/mpqr
  baseurl_source: declared
  description: The Notifications API from NovoPayment — 1 operation(s) for notifications.
  name: NovoPayment Notifications API
  phrasing_intents:
  - id: notificationsPayment
    intent: Notify the status of a merchant-presented QR payment
    question: How does the acquirer report whether a customer's QR payment was accepted?
  phrasing_ops: 1
  slug: novopayment-notifications-api
- baseURL: https://sandbox-api.novopayment.com/accounts/v1
  baseurl_source: declared
  description: The Novopayment Account Cards API from NovoPayment — 14 operation(s) for novopayment account cards.
  name: NovoPayment Novopayment Account Cards API
  phrasing_intents:
  - id: CardToAccountAssociation
    intent: Link an unnamed card to an account
    question: How do I link a card to a customer's account?
  - id: CardToAccountDisassociation
    intent: Unlink a card from an account
    question: How do I reverse a card-to-account link?
  - id: CardActivation
    intent: Activate a card
    question: How do I activate a card with an activation code?
  - id: CardEmbossing
    intent: Issue a physical card from a virtual card
    question: How do I turn a virtual card into a physical one?
  - id: BlockCard
    intent: Block a card temporarily
    question: How do I temporarily block a card?
  - id: CardCreation
    intent: Issue a virtual card
    question: How do I issue a virtual card for a customer?
  - id: CardDetail
    intent: Get a card's details
    question: What are the details of a specific card?
  - id: CardPINAssignment
    intent: Set a card's PIN
    question: How do I set the PIN on a new card?
  phrasing_ops: 15
  slug: novopayment-novopayment-account-cards-api
- baseURL: https://sandbox-api.novopayment.com/onboarding/v1
  baseurl_source: declared
  description: The Occupation API from NovoPayment — 2 operation(s) for occupation.
  name: NovoPayment Occupation API
  phrasing_intents:
  - id: Occupation
    intent: Record a customer's occupation
    question: How do I save a customer's occupation type and employer?
  - id: OtherTypeOfOccupation
    intent: Record an occupation not student, independent or dependent
    question: How do I record a self-employed occupation?
  phrasing_ops: 2
  slug: novopayment-occupation-api
- baseURL: https://sandbox-api.novopayment.com/api/v1/mpqr
  baseurl_source: declared
  description: The Onboarding API from NovoPayment — 1 operation(s) for onboarding.
  name: NovoPayment Onboarding API
  phrasing_intents:
  - id: CreateMerchant
    intent: Onboard a merchant to the MPQR ecosystem
    question: How does an acquirer register a merchant for the MPQR payment system?
  phrasing_ops: 1
  slug: novopayment-onboarding-api
- baseURL: https://sandbox-api.novopayment.com/onboarding/v1
  baseurl_source: declared
  description: The Payment API from NovoPayment — 1 operation(s) for payment.
  name: NovoPayment Payment API
  phrasing_intents:
  - id: MembershipPayment
    intent: Pay a membership subscription
    question: How do I pay a recurring membership fee with a card?
  phrasing_ops: 1
  slug: novopayment-payment-api
- baseURL: https://sandbox-api.novopayment.com/aliasdirectory/v1
  baseurl_source: declared
  description: Payment Instruments, cards management
  name: NovoPayment Payment Instruments API
  phrasing_intents:
  - id: createPayment
    intent: Add a payment instrument to an alias
    question: How do I store a card or bank account against a user's phone number or email?
  - id: SetPrimaryPaymentInstrument
    intent: Make a payment instrument the primary one
    question: How do I choose which card a user receives money on?
  - id: UpdatePaymentInstrumentStatus
    intent: Change a payment instrument's status
    question: How do I mark a card as pending validation?
  - id: DeletePaymentInstrument
    intent: Remove a payment instrument from an alias
    question: How do I remove a card from a user's alias?
  phrasing_ops: 4
  slug: novopayment-payment-instruments-api
- baseURL: https://sandbox-api.novopayment.com/paymentauthorizer/v1
  baseurl_source: declared
  description: The Paymentreverse API from NovoPayment — 1 operation(s) for paymentreverse.
  name: NovoPayment Paymentreverse API
  phrasing_intents:
  - id: postPaymentreverse
    intent: Reverse a failed payment
    question: Can I reverse a payment that failed within three hours?
  phrasing_ops: 1
  slug: novopayment-paymentreverse-api
- baseURL: https://sandbox-api.novopayment.com/paymentauthorizer/v1
  baseurl_source: declared
  description: The Payments API from NovoPayment — 3 operation(s) for payments.
  name: NovoPayment Payments API
  phrasing_intents:
  - id: postPayments
    intent: Authorize a card payment
    question: How do I authorize a card payment from a tokenized card?
  - id: PaymentDetail
    intent: Get a payment's details
    question: What are the details of a completed e-Commerce transaction?
  - id: patchPaymentsByTransactionId
    intent: Refund a payment
    question: How do I refund a payment back to the card?
  phrasing_ops: 3
  slug: novopayment-payments-api
- baseURL: https://sandbox-api.novopayment.com/onboarding/v1
  baseurl_source: declared
  description: The Personal API from NovoPayment — 8 operation(s) for personal.
  name: NovoPayment Personal API
  phrasing_intents:
  - id: DocIdVerification
    intent: Check if an identity document is already registered
    question: Is the identity document number I'm about to submit already registered?
  - id: GetBiometricApplicantId
    intent: Start biometric registration for a customer
    question: How do I generate a biometric applicant ID for a new customer?
  - id: ResidenceAddress
    intent: Save a customer's home address
    question: How do I save a customer's home address?
  - id: PersonalInformation
    intent: Save a customer's gender, civil status and education level
    question: How do I record a customer's gender and civil status?
  - id: OTPRequestViaSMSOrEmail
    intent: Request an SMS or email OTP
    question: How do I send a one-time password to a customer's phone or email?
  - id: OTPVerification
    intent: Verify an SMS or email OTP
    question: How do I verify the code a customer received by SMS or email?
  - id: CellPhoneOTPVerification
    intent: Verify a phone number with an SMS code
    question: How do I confirm a new cell phone number with the SMS code?
  - id: OTPEmailVerification
    intent: Verify an email address with a code
    question: How do I confirm an email address a customer wants to update?
  phrasing_ops: 8
  slug: novopayment-personal-api
- baseURL: https://sandbox-api.novopayment.com/realtimepayments/v1
  baseurl_source: declared
  description: Query Status Transaction
  name: NovoPayment Query API
  phrasing_intents:
  - id: query
    intent: Look up a transaction by reference
    question: How do I find a transaction using its reference number?
  phrasing_ops: 1
  slug: novopayment-query-api
- baseURL: https://sandbox-api.novopayment.com/customers/v1
  baseurl_source: declared
  description: The Recipients API from NovoPayment — 1 operation(s) for recipients.
  name: NovoPayment Recipients API
  phrasing_intents:
  - id: ApproveOrDeclineARecipient
    intent: Approve or decline a recipient
    question: How do I approve a recipient waiting for a decision?
  phrasing_ops: 1
  slug: novopayment-recipients-api
- baseURL: https://sandbox-api.novopayment.com/onboarding/v1
  baseurl_source: declared
  description: The Regulatoryassessment API from NovoPayment — 1 operation(s) for regulatoryassessment.
  name: NovoPayment Regulatoryassessment API
  phrasing_intents:
  - id: RegulatoryQuestions
    intent: Save answers to a regulatory questionnaire
    question: How do I answer the regulatory questions for onboarding?
  phrasing_ops: 1
  slug: novopayment-regulatoryassessment-api
- baseURL: https://sandbox-api.novopayment.com/realtimepayments/v1
  baseurl_source: declared
  description: Rtp reverse
  name: NovoPayment Reverse API
  phrasing_intents:
  - id: adjustment
    intent: Reverse a pull transfer adjustment
    question: Can I reverse a debit or credit adjustment on a pull transfer?
  - id: reverse
    intent: Reverse a pull transfer
    question: How do I reverse a pull transfer transaction?
  phrasing_ops: 2
  slug: novopayment-reverse-api
- baseURL: https://sandbox-api.novopayment.com/realtimepayments/v1
  baseurl_source: declared
  description: Rtp Send Money operations
  name: NovoPayment Rtp Send API
  phrasing_intents:
  - id: sendmoney
    intent: Send money to a card
    question: How do I send funds to a Visa or Mastercard card in a few minutes?
  - id: pull
    intent: Pull funds from a sender's card
    question: Can I withdraw funds from a sender's card before sending them on?
  - id: push
    intent: Push funds to a recipient's account
    question: How do I add funds to a recipient's account?
  phrasing_ops: 3
  slug: novopayment-rtp-send-api
- baseURL: https://sandbox-api.novopayment.com/api/v1/mpqr
  baseurl_source: declared
  description: The Sendpayment API from NovoPayment — 1 operation(s) for sendpayment.
  name: NovoPayment Sendpayment API
  phrasing_intents:
  - id: sendPayment
    intent: Send a payment to a merchant's QR
    question: How do I send a payment to a merchant's QR code?
  phrasing_ops: 1
  slug: novopayment-sendpayment-api
- baseURL: https://sandbox-api.novopayment.com/onboarding/v1
  baseurl_source: declared
  description: The Session API from NovoPayment — 2 operation(s) for session.
  name: NovoPayment Session API
  phrasing_intents:
  - id: OnboardingSession
    intent: Start an account registration session
    question: How do I start a new account registration session?
  - id: SessionSummary
    intent: Resume a registration session
    question: Can I continue an account registration I started earlier?
  phrasing_ops: 2
  slug: novopayment-session-api
- baseURL: https://sandbox-api.novopayment.com/api/v1.3
  baseurl_source: declared
  description: The Settings API from NovoPayment — 4 operation(s) for settings.
  name: NovoPayment Settings API
  phrasing_intents:
  - id: CustomizeOperationLimits
    intent: Set daily, weekly or monthly limits on a card
    question: How do I cap the daily spending amount on a card?
  - id: AssociateTransactionalRules
    intent: Associate transaction rules with a card
    question: How do I block e-commerce transactions on a card?
  - id: ListTransactionRules
    intent: List a card's transaction rules
    question: What transaction rules are currently applied to my card?
  - id: EnableDisableTransactionalRules
    intent: Activate or deactivate a card's transaction rules
    question: How do I temporarily turn off ATM transactions on a card?
  - id: CustomerConfigurationUpdate
    intent: Update a customer's configuration setting
    question: How do I change a customer's configuration setting?
  - id: GetCustomerConfigurationParameters
    intent: Get a customer's configuration settings
    question: What configuration settings are applied to a customer?
  phrasing_ops: 6
  slug: novopayment-settings-api
- baseURL: https://sandbox-api.novopayment.com/realtimepayments/v1
  baseurl_source: declared
  description: Transaction Summary
  name: NovoPayment Summary API
  phrasing_intents:
  - id: summary
    intent: Preview a cross-currency transaction
    question: How much will a cross-border transfer cost before I send it?
  phrasing_ops: 1
  slug: novopayment-summary-api
- baseURL: https://sandbox-api.novopayment.com/api/v1.3
  baseurl_source: declared
  description: The Support API from NovoPayment — 4 operation(s) for support.
  name: NovoPayment Support API
  phrasing_intents:
  - id: BlockCard
    intent: Block a card from transactions
    question: How do I stop all transactions on a card that was lost or stolen?
  - id: CardPINAssignment
    intent: Set a PIN on a new card
    question: How do I set the initial PIN on a newly issued card?
  - id: CardPINUpdate
    intent: Change a card's PIN
    question: How do I change the PIN on a card that already has one?
  - id: CardQRCode
    intent: Get a card's QR code for onboarding
    question: Can I generate a QR code so a cardholder can scan and add their card details?
  - id: UnblockCard
    intent: Remove a block from a card
    question: How do I lift a block on a card I previously blocked?
  phrasing_ops: 5
  slug: novopayment-support-api
- baseURL: https://sandbox-api.novopayment.com/onboarding/v1
  baseurl_source: declared
  description: The Terms API from NovoPayment — 1 operation(s) for terms.
  name: NovoPayment Terms API
  phrasing_intents:
  - id: GetTermsAndConditions
    intent: Get the onboarding terms and conditions
    question: Where can I read the terms and conditions before accepting?
  - id: AcceptTermsAndConditions
    intent: Accept the onboarding terms and age declaration
    question: How do I accept the terms and conditions and declare I am of legal age?
  phrasing_ops: 2
  slug: novopayment-terms-api
- baseURL: https://sandbox-api.novopayment.com/oauth2/v1
  baseurl_source: declared
  description: The Token API from NovoPayment — 1 operation(s) for token.
  name: NovoPayment Token API
  phrasing_intents:
  - id: postToken
    intent: Get an access token from the authorization server
    question: How do I get an access token for the Novopayment API?
  phrasing_ops: 1
  slug: novopayment-token-api
- baseURL: https://cert-api.novopayment.com
  baseurl_source: declared
  description: The Tokenization Process API from NovoPayment — 11 operation(s) for tokenization process.
  name: NovoPayment Tokenization Process API
  phrasing_intents:
  - id: CheckEligibility
    intent: Check a card's eligibility for token enrollment
    question: Is a card eligible for the card enrollment flow when the issuer has the PAN?
  - id: ApproveProvision
    intent: Approve a card enrollment provision
    question: How do I approve a card enrollment when the issuer has the PAN?
  - id: Notification
    intent: Receive token lifecycle notifications
    question: How does the issuer get notified of token status changes?
  - id: CardholderVerificationMethods
    intent: Get cardholder OTP verification methods
    question: Which verification methods can a cardholder use for an OTP?
  - id: SendPasscode
    intent: Send a one-time passcode to a cardholder
    question: How do I send an OTP to a cardholder?
  - id: DeviceTokenBinding
    intent: Approve binding a token to a device
    question: How do I bind a card-on-file token to a device?
  - id: CardInfo
    intent: Get card and customer information
    question: How do I get card and customer details for a list of card IDs?
  - id: SendVerifyCode
    intent: Send a verification code to a cardholder
    question: How do I send a one-time verification code to a cardholder?
  phrasing_ops: 11
  slug: novopayment-tokenization-process-api
- baseURL: https://sandbox-api.novopayment.com/api/v1/mpqr
  baseurl_source: declared
  description: The Transaction API from NovoPayment — 1 operation(s) for transaction.
  name: NovoPayment Transaction API
  phrasing_intents:
  - id: makePayment
    intent: Pay a merchant-presented QR
    question: How does a cardholder pay a merchant's QR code?
  phrasing_ops: 1
  slug: novopayment-transaction-api
- baseURL: https://sandbox-api.novopayment.com/operations/v1
  baseurl_source: declared
  description: The Try it out! API from NovoPayment — 6 operation(s) for try it out!.
  name: NovoPayment Try it out! API
  phrasing_intents:
  - id: ApproveIncomingInternationalTransfer
    intent: Approve an incoming international transfer
    question: How do I approve an incoming international wire transfer?
  - id: ApproveInternalTransfer
    intent: Approve an internal transfer
    question: How do I approve an internal transfer?
  - id: ApproveOutgoingInternationalTransaction
    intent: Approve an outgoing international wire
    question: How do I approve an outgoing international wire transaction?
  - id: DeclineIncomingInternationalTransfer
    intent: Decline an incoming international transfer
    question: How do I decline an incoming international wire transfer?
  - id: DeclineInternalTransfer
    intent: Decline an internal transfer
    question: How do I decline an internal transfer?
  - id: DeclineOutgoingInternationalTransaction
    intent: Decline an outgoing international wire
    question: How do I decline an outgoing international wire transaction?
  phrasing_ops: 6
  slug: novopayment-try-it-out-api
- baseURL: https://sandbox-api.novopayment.com/pushprovisioning/v1
  baseurl_source: declared
  description: The Universal API from NovoPayment — 1 operation(s) for universal.
  name: NovoPayment Universal API
  phrasing_intents:
  - id: EncryptCard
    intent: Get encrypted card data for digital wallets
    question: How do I encrypt a card's details so it can be provisioned to Apple Pay or Google Pay?
  phrasing_ops: 1
  slug: novopayment-universal-api
- baseURL: https://sandbox-api.novopayment.com/profiles/v1
  baseurl_source: declared
  description: The User API from NovoPayment — 1 operation(s) for user.
  name: NovoPayment User API
  phrasing_intents:
  - id: PasswordRecovery
    intent: Recover a forgotten password
    question: How do I reset a customer's password after they forgot it?
  phrasing_ops: 1
  slug: novopayment-user-api
- baseURL: https://sandbox-api.novopayment.com/onboarding/v1
  baseurl_source: declared
  description: The Usercreation API from NovoPayment — 1 operation(s) for usercreation.
  name: NovoPayment Usercreation API
  phrasing_intents:
  - id: UserCreation
    intent: Create a user with credentials and auto-approve
    question: How do I create a new user with a username and password?
  phrasing_ops: 1
  slug: novopayment-usercreation-api
- description: Listed in the NovoPayment developer hub API catalog; the reference page returns HTTP 403 "Access denied" with a Go to Login button to anonymous visitors, so no contract or base URL is publicly readabl
  name: NovoPayment Inquiry API
  slug: inquiry-api
- description: Listed in the NovoPayment developer hub API catalog; the reference page returns HTTP 403 "Access denied" with a Go to Login button to anonymous visitors, so no contract or base URL is publicly readabl
  name: NovoPayment Security API
  slug: security-api
- description: Listed in the NovoPayment developer hub API catalog; the reference page returns HTTP 403 "Access denied" with a Go to Login button to anonymous visitors, so no contract or base URL is publicly readabl
  name: NovoPayment Alias Remote API
  slug: alias-remote-api
- description: Listed in the NovoPayment developer hub API catalog; the reference page returns HTTP 403 "Access denied" with a Go to Login button to anonymous visitors, so no contract or base URL is publicly readabl
  name: NovoPayment Card File eCommerce Tokenization API
  slug: card-file-ecommerce-tokenization-api
- baseURL: https://sandbox-api.novopayment.com/accounts/v1
  baseurl_source: declared
  description: Exchange Rates
  name: NovoPayment Exchange API
  phrasing_intents:
  - id: Exchangerate
    intent: Convert currencies with FX rates
    question: How do I convert US dollars to euros with today's FX rate?
  phrasing_ops: 1
  slug: novopayment-exchange-api
artifact_total: 66
asyncapis:
- description: ''
  name: Novopayment Webhooks
  slug: novopayment-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/novopayment/agentic-access/novopayment-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/novopayment-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/novopayment/rules/novopayment-rules.yml
  title: ''
  type: Spectral
  url: rules/novopayment-rules.yml
- group: design
  href: https://artifacts.apis.io/novopayment/json-ld/novopayment-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/novopayment-context.jsonld
- group: design
  href: https://artifacts.apis.io/novopayment/vocabulary/novopayment-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/novopayment-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/novopayment/lifecycle/novopayment-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/novopayment-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/novopayment/errors/novopayment-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/novopayment-problem-types.yml
- group: other
  href: https://artifacts.apis.io/novopayment/overlays/novopayment-accounts-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/novopayment-accounts-api-overlay.yaml
- group: build
  href: https://artifacts.apis.io/novopayment/integrations/novopayment-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/novopayment-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/novopayment/capabilities/novopayment-capability-edges.yml
  title: NovoPayment Business Capability Map
  type: CapabilityMap
  url: capabilities/novopayment-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/novopayment/authentication/novopayment-authentication.yml
  title: ''
  type: Authentication
  url: authentication/novopayment-authentication.yml
- group: auth
  href: https://artifacts.apis.io/novopayment/security/novopayment-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/novopayment-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/novopayment
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/novopayment_2/
- group: other
  title: ''
  type: X
  url: https://x.com/novopayment
- group: company
  title: ''
  type: Website
  url: https://novopayment.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.novopayment.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.novopayment.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://developer.novopayment.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.novopayment.com/guides/quick-start
- group: start
  title: ''
  type: SignUp
  url: https://developer.novopayment.com/user/register
- group: start
  title: ''
  type: Login
  url: https://developer.novopayment.com/user
- group: operate
  title: ''
  type: Support
  url: https://novopayment.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.novopayment.com/terms-and-conditions-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developer.novopayment.com/privacy-policy
- group: build
  href: https://artifacts.apis.io/novopayment/packages/novopayment-packages.yml
  title: ''
  type: Packages
  url: packages/novopayment-packages.yml
- group: build
  href: https://artifacts.apis.io/novopayment/packages/novopayment-packages.yml
  title: ''
  type: SDKs
  url: packages/novopayment-packages.yml
- group: agent
  href: https://artifacts.apis.io/novopayment/mcp/novopayment-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/novopayment-mcp.yml
- group: design
  href: https://artifacts.apis.io/novopayment/conformance/novopayment-conformance.yml
  title: ''
  type: Conformance
  url: conformance/novopayment-conformance.yml
- group: auth
  href: https://artifacts.apis.io/novopayment/conformance/novopayment-conformance.yml
  title: ''
  type: Compliance
  url: conformance/novopayment-conformance.yml
- group: design
  href: https://artifacts.apis.io/novopayment/errors/novopayment-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/novopayment-error-codes.yml
- group: build
  href: https://artifacts.apis.io/novopayment/errors/novopayment-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/novopayment-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/novopayment/lifecycle/novopayment-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/novopayment-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/novopayment/conventions/novopayment-conventions.yml
  title: ''
  type: Conventions
  url: conventions/novopayment-conventions.yml
- group: design
  href: https://artifacts.apis.io/novopayment/data-model/novopayment-data-model.yml
  title: ''
  type: DataModel
  url: data-model/novopayment-data-model.yml
- group: start
  href: https://artifacts.apis.io/novopayment/sandbox/novopayment-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/novopayment-sandbox.yml
- group: design
  href: https://artifacts.apis.io/novopayment/asyncapi/novopayment-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/novopayment-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/novopayment/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/novopayment/plans/novopayment-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/novopayment-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/novopayment/rate-limits/novopayment-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/novopayment-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/novopayment/finops/novopayment-finops.yml
  title: ''
  type: FinOps
  url: finops/novopayment-finops.yml
- group: commercial
  href: https://artifacts.apis.io/novopayment/terms/novopayment-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/novopayment-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/novopayment/privacy/novopayment-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/novopayment-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/novopayment/eligibility/novopayment-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/novopayment-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/novopayment/ai-preferences/novopayment-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/novopayment-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/novopayment/data-license/novopayment-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/novopayment-data-license.yml
created: '2025-02-17'
description: NovoPayment is a Miami-headquartered banking-as-a-service and embedded-finance platform serving banks, fintechs, retailers and payment companies across the Americas. Its developer hub publishes an OAuth2-secured REST API suite spanning six product families — Card Solutions, Digital Banking, Digital Acquiring, Digital Wallets, Payments and Tokenization — covering card issuing and processing, digital account opening, KYC and compliance checks, customer and profile management, alias directories, real-time P2P payments, merchant-presented QR acceptance, payment authorization, and Visa/Mastercard token service provisioning including push provisioning to Apple Pay, Google Pay and Samsung Pay. Access runs through a self-service sandbox, with UAT and production promoted by request after project review.
finops:
- has_sources: true
  method: derived
  name: NovoPayment Finops
  primary_unit: ''
  service_category: ''
  slug: novopayment-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/novopayment.png
jsonld:
- class_count: 120
  name: Novopayment Context
  property_count: 131
  slug: novopayment-context
layout: provider
modified: '2026-11-11'
name: NovoPayment
nav: Providers
network: true
overview: 'NovoPayment publishes 16 API contracts, indexed on the [APIs.io](https://apis.io/) network as 52 APIs, including Accounts API, Alias Admin API, Balances API, and 49 more. Tagged areas include Payments, Banking as a Service, Embedded Finance, Card Issuing, and Digital Wallet.


  The NovoPayment catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  NovoPayment''s developer surface includes authentication, documentation, API reference, getting-started guide, signup flow, support, sandbox, and 38 more developer resources.'
plans:
- name: NovoPayment Plans Pricing
  plan_count: 0
  slug: novopayment-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 0
  name: NovoPayment Rate Limits
  slug: novopayment-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: NovoPayment API Rules
  rule_count: 57
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 21
  slug: novopayment-rules
scopes:
- name: NovoPayment Scopes
  scope_count: 0
  slug: novopayment-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: strong
  composite: 58.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 19.5
      score: 34.2
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 55.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.06
  coverage:
    artifact_dirs: 40
    catalog_earned: 56.8
    catalog_earned_first_party: 0.0
    catalog_gap: 58.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 68.9
    developer_ergonomics: 69.2
    discoverability: 78.6
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 81.3
      total: 48
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 34.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/novopayment/novopayment-2026-06-20T190444.png
security:
- kind: authentication
  name: NovoPayment Authentication
  slug: novopayment-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: NovoPayment Domain Security
  slug: novopayment-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: novopayment-alias-real-time-payment
  slug: novopayment-alias-real-time-payment
  url: https://artifacts.apis.io/novopayment/skills/novopayment-alias-real-time-payment.md
- name: novopayment-card-issuing-lifecycle
  slug: novopayment-card-issuing-lifecycle
  url: https://artifacts.apis.io/novopayment/skills/novopayment-card-issuing-lifecycle.md
- name: novopayment-digital-account-onboarding
  slug: novopayment-digital-account-onboarding
  url: https://artifacts.apis.io/novopayment/skills/novopayment-digital-account-onboarding.md
- name: novopayment-merchant-payment-acceptance
  slug: novopayment-merchant-payment-acceptance
  url: https://artifacts.apis.io/novopayment/skills/novopayment-merchant-payment-acceptance.md
slug: novopayment
tags:
- Payments
- Banking as a Service
- Embedded Finance
- Card Issuing
- Digital Wallet
- Tokenization
- Real-Time Payments
- Onboarding
- KYC
- Latin America
- Fintech
- Digital Banking
website: https://novopayment.com/
---
