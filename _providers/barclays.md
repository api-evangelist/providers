---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    operation_distinctiveness: false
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
  score: 44.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 60
  human_in_the_loop: 2
  name: Barclays Agentic Access
  operation_count: 182
  slug: barclays-agentic-access
  summary_line: 182 operations · 60 acting · 2 human-in-the-loop
api_count: 52
apis:
- description: Barclays Smartpay Web Payment API enables businesses to accept payments on their website with real-time processing, secure encryption, and fraud prevention.
  name: Barclays Smartpay Web Payment API
  slug: barclaycard-smartpay-web-payment-api
- description: Barclaycard Smartpay Connect (v1.33.0) integrates card payment terminals and point-of-sale systems with Barclaycard acquiring. Listed in the Barclays API Exchange catalogue with no machine-readable co
  name: Barclaycard Smartpay Connect API
  slug: barclaycard-smartpay-connect-api
- description: 'Corporate, bank and PSP clients initiate payments in real time (v2.7). Listed in the Barclays API Exchange catalogue with no machine-readable contract published — its OpenAPI design export returns an '
  name: Barclays Corporate Payment Initiation API
  slug: corporate-payment-initiation-api
- description: Corporate, bank and PSP clients retrieve account balance and transaction reporting (v1.3). Listed in the Barclays API Exchange catalogue with no machine-readable contract published — its OpenAPI desig
  name: Barclays Balances and Transactions Reporting API
  slug: balances-and-transactions-reporting-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Create Account Access Consents
  name: Barclays Account Access Consents API
  phrasing_intents:
  - id: GetAccountAccessConsentsConsentId
    intent: Check an account access consent
    question: Has the customer's consent to share their account data been revoked?
  - id: DeleteAccountAccessConsentsConsentId
    intent: Revoke an account access consent
    question: How does an AISP tell the bank the customer revoked consent?
  - id: CreateAccountAccessConsents
    intent: Request an account access consent
    question: How does an AISP ask a customer to share their account data?
  phrasing_ops: 3
  slug: barclays-account-access-consents-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Get Accounts
  name: Barclays Accounts API
  phrasing_intents:
  - id: GetAccountsAccountId
    intent: Get one account by ID
    question: How do I look up a single account by its account ID?
  - id: GetAccounts
    intent: List the user's accounts
    question: Which accounts does the user have access to?
  - id: get_accounts__account-id_
    intent: Get an account's basic details
    question: What basic information is returned for a single account?
  - id: get_accounts__account-id__transactions
    intent: List an account's transactions
    question: How do I pull the transaction history for an account?
  - id: get_accounts__account-id__balances
    intent: Get an account's balances
    question: What balances does an account hold?
  - id: get_accounts__account-id__transactions__transactionId_
    intent: Get one transaction's details
    question: How do I look up a single transaction by its ID?
  phrasing_ops: 6
  slug: barclays-accounts-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Apply Product External API
  name: Barclays Apply Product External API OAS API
  phrasing_intents:
  - id: postRequestForPrequalDecision
    intent: Check a customer's pre-qualification for a card
    question: Can I check whether a customer qualifies for a card before they apply?
  - id: postApiForApplicationVerification
    intent: Submit card application verification
    question: How do I submit the verification challenge for a card application?
  - id: postApiForPrescreenOffersCapture
    intent: Record that prescreen offers were shown to a customer
    question: How do I log that a customer saw the prescreen offers?
  - id: postApiForPrescreenOffer
    intent: Get prescreen offers for a customer
    question: Which card offers am I eligible for as a customer?
  - id: postApiForInstantCreditCardDetail
    intent: Get encrypted card details for an account
    question: How do I get the card details for an account that was approved for instant credit?
  - id: postApiForAppConsent
    intent: Record consent for a card application
    question: What do I send when a customer consents to a downsell product?
  - id: applyPostOperation
    intent: Apply for a credit card
    question: How do I submit a customer's application for a credit card?
  - id: getApiForApplicationStatus
    intent: Check the status of a card application
    question: Has a card application been approved yet?
  phrasing_ops: 9
  slug: barclays-applyproductexternalapi-oas-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: The Atms API from Barclays — 1 operation(s) for atms.
  name: Barclays Atms API
  phrasing_intents:
  - id: getAtms
    intent: Find Barclays ATMs
    question: Where is the nearest Barclays ATM?
  - id: headatms
    intent: Check the ATM list
    question: How many Barclays ATMs are there?
  phrasing_ops: 2
  slug: barclays-atms-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Get Balances
  name: Barclays Balances API
  phrasing_intents:
  - id: GetBalances
    intent: Get balances for all accounts
    question: How do I get the balance for every account a customer consented to?
  - id: GetAccountsAccountIdBalances
    intent: Get the balance of one account
    question: What is the current balance of a single account?
  phrasing_ops: 2
  slug: barclays-balances-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Get Beneficiaries
  name: Barclays Beneficiaries API
  phrasing_intents:
  - id: GetAccountsAccountIdBeneficiaries
    intent: List beneficiaries on one account
    question: Who are the beneficiaries on a specific Barclays account?
  - id: GetBeneficiaries
    intent: List beneficiaries across all accounts
    question: Which beneficiaries has the PSU consented to across all their accounts?
  phrasing_ops: 2
  slug: barclays-beneficiaries-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: The Branches API from Barclays — 1 operation(s) for branches.
  name: Barclays Branches API
  phrasing_intents:
  - id: getBranches
    intent: List Barclays branches
    question: Which Barclays branches are open in the UK?
  - id: headbranches
    intent: Check branch objects without fetching them
    question: Can I get just the headers of the branch objects?
  phrasing_ops: 2
  slug: barclays-branches-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: The Business Current Accounts API from Barclays — 1 operation(s) for business current accounts.
  name: Barclays Business Current Accounts API
  phrasing_intents:
  - id: get_business-current-accounts
    intent: List business current accounts
    question: What Barclays business current accounts are available?
  - id: head_business-current-accounts
    intent: Check business current accounts metadata
    question: Has the business current accounts list changed since a date?
  phrasing_ops: 2
  slug: barclays-business-current-accounts-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: The card account details inquiry external API is Barclays US’s credit cards acquisitions solution which will orchestrate the Internal API calls providing account information, such as account peek/summ
  name: Barclays Card Account Details Inquiry External API
  phrasing_intents:
  - id: retrieveCardDetailsV2
    intent: Get a card's details by account and last four digits
    question: How do I get the full card details for an account when I only have the last four digits?
  - id: getMultiCardsAccountSummaryV2
    intent: Summarize a customer's card accounts
    question: What card accounts does a customer hold across their accounts?
  - id: accountLookupBySSNV2
    intent: Find card accounts by a customer's SSN
    question: How do I find a customer's card accounts using their full Social Security number?
  phrasing_ops: 3
  slug: barclays-card-account-details-inquiry-external-api-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: API for locking and unlocking cards and retrieving card lock/unlock status based on account ID with fraud verification.
  name: Barclays Card Controls API
  phrasing_intents:
  - id: unlockCard
    intent: Unlock a card for an account
    question: How do I unlock a card for a customer account?
  - id: lockCard
    intent: Lock a card for an account
    question: How do I lock a card for a customer account?
  - id: getCardControlStatus
    intent: Check the lock status of all cards on an account
    question: Which cards on an account are currently locked?
  phrasing_ops: 3
  slug: barclays-card-controls-api-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: API for activating cards and retrieving activation status based on account ID with eligibility and fraud verification.
  name: Barclays Cards Activation API
  phrasing_intents:
  - id: getCardActivationStatus
    intent: Check activation status of all cards
    question: Are all the cards on an account activated yet?
  - id: activateCard
    intent: Activate cards on an account
    question: How do I activate a card for a customer?
  phrasing_ops: 2
  slug: barclays-cards-activation-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: The Commercial Credit Cards API from Barclays — 1 operation(s) for commercial credit cards.
  name: Barclays Commercial Credit Cards API
  phrasing_intents:
  - id: get_commercial-credit-cards
    intent: List commercial credit cards
    question: What commercial credit cards does Barclays offer?
  - id: head_commercial-credit-cards
    intent: Check commercial credit cards metadata
    question: When were the commercial credit cards last updated?
  phrasing_ops: 2
  slug: barclays-commercial-credit-cards-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: The Consents API from Barclays — 10 operation(s) for consents.
  name: Barclays Consents API
  phrasing_intents:
  - id: get_consents__consentId__authorisations__authorisationId_
    intent: Check the SCA status of an authorisation
    question: Has the SCA authorisation for an account information consent been completed?
  - id: get_consents__consentId__status
    intent: Check the status of an account information consent
    question: Is an account information consent still active?
  - id: get_consents__consentId__authorisations
    intent: List authorisation sub-resources of a consent
    question: Which authorisation sub-resources were created for a consent?
  - id: post_consents
    intent: Create an account information consent
    question: How do I get a TPP access to a customer's accounts?
  - id: get_consents__consentId_
    intent: Get an account information consent
    question: What accounts and access does an account information consent cover?
  - id: delete_consents__consentId_
    intent: Revoke an account information consent
    question: How do I revoke a customer's consent to share their account data?
  - id: get_consents_confirmation-of-funds__consentId__authorisations
    intent: List authorisations under a confirmation of funds consent
    question: Which authorisations were created for a confirmation of funds consent?
  - id: get_consents_confirmation-of-funds__consentId__authorisations__authorisationId_
    intent: Get the SCA authorisation status for a funds consent
    question: Has the Strong Customer Authentication authorisation for a funds consent been completed?
  phrasing_ops: 12
  slug: barclays-consents-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Provisions credit cards to digital wallets with eligibility verification and fraud assessment
  name: Barclays Digital Wallet Provision API
  phrasing_intents:
  - id: provisionWallet
    intent: Provision a card to a digital wallet
    question: How do I add a customer's card to Apple Pay or Google Pay?
  phrasing_ops: 1
  slug: barclays-digital-wallet-provision-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Get Direct Debits
  name: Barclays Direct Debits API
  phrasing_intents:
  - id: GetAccountsAccountIdDirectDebits
    intent: List direct debits on an account
    question: Which direct debits are set up on a specific account?
  - id: GetDirectDebits
    intent: List direct debits across accounts
    question: What direct debits does a customer have across all their accounts?
  phrasing_ops: 2
  slug: barclays-direct-debits-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Domestic Payments
  name: Barclays Domestic Payments API
  phrasing_intents:
  - id: GetDomesticPaymentConsentsConsentId
    intent: Check a domestic payment consent
    question: Has the payer given consent for a domestic payment yet?
  - id: CreateDomesticPayments
    intent: Send a domestic payment
    question: How do I send a one-off bank transfer to a UK recipient?
  - id: CreateDomesticPaymentConsents
    intent: Request consent for a domestic payment
    question: How do I get the payer's consent before sending a domestic payment?
  - id: GetDomesticPaymentConsentsConsentIdFundsConfirmation
    intent: Check funds before a domestic payment
    question: Can I check that a payer has enough funds before sending a domestic bank payment in the UK?
  - id: GetDomesticPaymentsDomesticPaymentId
    intent: Get a domestic payment
    question: Has a domestic payment I sent been credited?
  phrasing_ops: 5
  slug: barclays-domestic-payments-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Domestic Scheduled Payments
  name: Barclays Domestic Scheduled Payments API
  phrasing_intents:
  - id: CreateDomesticScheduledPaymentConsents
    intent: Consent to a scheduled payment
    question: How do I get a customer's consent to a scheduled payment?
  - id: GetDomesticScheduledPaymentConsentsConsentId
    intent: Get a scheduled payment consent
    question: What is the status of a scheduled payment consent?
  - id: CreateDomesticScheduledPayments
    intent: Schedule a payment
    question: How do I schedule a payment for a future date?
  - id: GetDomesticScheduledPaymentsDomesticScheduledPaymentId
    intent: Get a scheduled payment
    question: Has my scheduled payment gone through?
  phrasing_ops: 4
  slug: barclays-domestic-scheduled-payments-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Domestic Standing Orders
  name: Barclays Domestic Standing Orders API
  phrasing_intents:
  - id: GetDomesticStandingOrderConsentsConsentId
    intent: Get a standing order consent
    question: Has the payer given consent for a standing order?
  - id: CreateDomesticStandingOrders
    intent: Create a standing order
    question: How do I set up a recurring payment to a payee?
  - id: CreateDomesticStandingOrderConsents
    intent: Request consent for a standing order
    question: How do I get payer consent for a standing order?
  - id: GetDomesticStandingOrdersDomesticStandingOrderId
    intent: Get a standing order
    question: What are the details of a standing order?
  phrasing_ops: 4
  slug: barclays-domestic-standing-orders-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Domestic VRP Consents
  name: Barclays Domestic VRP Consents API
  phrasing_intents:
  - id: domesticVrpConsentsFundsConfirmation
    intent: Confirm funds for a VRP consent
    question: How do I confirm funds are available for a recurring payment consent?
  - id: domesticVrpConsentsPost
    intent: Create a domestic VRP consent
    question: How do I set up a recurring payment from one of my own accounts to another?
  - id: domesticVrpConsentsGet
    intent: Get a domestic VRP consent
    question: What are the details of a domestic VRP consent?
  - id: domesticVrpConsentsPut
    intent: Replace a domestic VRP consent
    question: How do I update a domestic VRP consent by sending the whole consent body?
  - id: domesticVrpConsentsDelete
    intent: Delete a domestic VRP consent
    question: How do I cancel a recurring payment consent?
  - id: domesticVrpConsentsPatch
    intent: Patch a domestic VRP consent
    question: How do I update a domestic VRP consent with a partial change?
  phrasing_ops: 6
  slug: barclays-domestic-vrp-consents-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Domestic VRP
  name: Barclays Domestic VRPs API
  phrasing_intents:
  - id: domesticVrpPost
    intent: Create a domestic variable recurring payment
    question: How do I set up a recurring sweep from one of my accounts to another?
  - id: domesticVrpGet
    intent: Get a domestic VRP
    question: What is the status of a domestic VRP?
  - id: domesticVrpPaymentDetailsGet
    intent: Get a domestic VRP's payment details
    question: What are the payment details of a domestic VRP?
  phrasing_ops: 3
  slug: barclays-domestic-vrps-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Event Subscriptions
  name: Barclays Event Subscriptions API
  phrasing_intents:
  - id: ChangeEventSubscriptionsEventSubscriptionId
    intent: Update an event subscription
    question: How do I change the details of an existing event subscription?
  - id: DeleteEventSubscriptionsEventSubscriptionId
    intent: Delete an event subscription
    question: How do I remove an event subscription?
  - id: GetEventSubscriptions
    intent: List event subscriptions
    question: Which event subscriptions exist for my application?
  - id: CreateEventSubscriptions
    intent: Create an event subscription
    question: How do I subscribe to event notifications?
  phrasing_ops: 4
  slug: barclays-event-subscriptions-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Events
  name: Barclays Events API
  phrasing_intents:
  - id: CreateEvents
    intent: Request notification events from the ASPSP
    question: How do I ask the ASPSP for events it has to send me?
  phrasing_ops: 1
  slug: barclays-events-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Endpoint for getting FCA Business Current Accounts Service Metrics data
  name: Barclays FCSSRVMBCA API
  phrasing_intents:
  - id: get__fca-service-metrics_bca
    intent: List FCA service metrics
    question: What FCA service metrics are available for the UK?
  - id: head__fca-service-metrics_bca
    intent: Check FCA service metrics headers
    question: When were the FCA service metrics last updated?
  phrasing_ops: 2
  slug: barclays-fcssrvmbca-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Endpoint for getting FCA Personal Current Accounts Service Metrics data
  name: Barclays FCSSRVMPCA API
  phrasing_intents:
  - id: get__fca-service-metrics_pca
    intent: List FCA service metrics
    question: What FCA service metrics are available for PCA?
  - id: head__fca-service-metrics_pca
    intent: Check the PCA service metrics
    question: When were the PCA service metrics last updated?
  phrasing_ops: 2
  slug: barclays-fcssrvmpca-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: File Payments
  name: Barclays File Payments API
  phrasing_intents:
  - id: GetFilePaymentConsentsConsentId
    intent: Get a file payment consent
    question: Has the payer given consent for a file payment?
  - id: GetFilePaymentsFilePaymentId
    intent: Get a file payment
    question: Has a file payment I initiated been processed yet?
  - id: GetFilePaymentsFilePaymentIdReportFile
    intent: Download a file payment report
    question: Can I download the report for a file payment?
  - id: GetFilePaymentConsentsConsentIdFile
    intent: Download a file payment consent
    question: Can I download the file payment consent document?
  - id: CreateFilePaymentConsentsConsentIdFile
    intent: Submit a file payment consent document
    question: How do I submit the file payment consent document?
  - id: CreateFilePaymentConsents
    intent: Create a file payment consent
    question: How do I create a file payment consent?
  - id: CreateFilePayments
    intent: Submit a file payment
    question: How do I submit a file payment?
  phrasing_ops: 7
  slug: barclays-file-payments-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: The Funds Confirmation Consents API from Barclays — 2 operation(s) for funds confirmation consents.
  name: Barclays Funds Confirmation Consents API
  phrasing_intents:
  - id: CreateFundsConfirmationConsents
    intent: Request a funds confirmation consent
    question: How do I ask a bank to confirm a customer has enough funds?
  - id: GetFundsConfirmationConsentsConsentId
    intent: Check a funds confirmation consent
    question: Has a funds confirmation consent been granted?
  - id: DeleteFundsConfirmationConsentsConsentId
    intent: Revoke a funds confirmation consent
    question: How do I cancel a funds confirmation consent?
  phrasing_ops: 3
  slug: barclays-funds-confirmation-consents-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: The Funds Confirmations API from Barclays — 1 operation(s) for funds confirmations.
  name: Barclays Funds Confirmations API
  phrasing_intents:
  - id: post_funds-confirmations
    intent: Confirm funds are available on an account
    question: Is a specific amount available on a cardholder's account right now?
  phrasing_ops: 1
  slug: barclays-funds-confirmations-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Authorization transactions operations
  name: Barclays Get Authorizations API
  phrasing_intents:
  - id: getAuthorizationsExt
    intent: List pending authorizations on an account
    question: Which transactions are authorized but not yet posted to my account?
  phrasing_ops: 1
  slug: barclays-getauthorizations-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: International Payments
  name: Barclays International Payments API
  phrasing_intents:
  - id: GetInternationalPaymentConsentsConsentId
    intent: Check an international payment consent
    question: Has the payer confirmed the international payment consent I sent?
  - id: CreateInternationalPayments
    intent: Send an international payment
    question: How do I send a cross-border payment to a recipient abroad?
  - id: GetInternationalPaymentsInternationalPaymentId
    intent: Check an international payment
    question: Has my international payment been processed yet?
  - id: CreateInternationalPaymentConsents
    intent: Request an international payment consent
    question: How do I ask a payer to confirm a cross-border payment?
  - id: GetInternationalPaymentConsentsConsentIdFundsConfirmation
    intent: Confirm funds for an international consent
    question: Is there enough money in the payer's account for my international payment?
  phrasing_ops: 5
  slug: barclays-international-payments-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: International Scheduled Payments
  name: Barclays International Scheduled Payments API
  phrasing_intents:
  - id: GetInternationalScheduledPaymentConsentsConsentIdFundsConfirmation
    intent: Check funds for an international scheduled consent
    question: Has enough money been confirmed for an international scheduled payment consent?
  - id: CreateInternationalScheduledPaymentConsents
    intent: Consent to an international scheduled payment
    question: How do I consent to a scheduled international transfer?
  - id: GetInternationalScheduledPaymentConsentsConsentId
    intent: Get an international scheduled payment consent
    question: What is the status of an international scheduled payment consent?
  - id: CreateInternationalScheduledPayments
    intent: Send an international scheduled payment
    question: How do I send a scheduled international transfer?
  - id: GetInternationalScheduledPaymentsInternationalScheduledPaymentId
    intent: Get an international scheduled payment
    question: How do I check the status of one international scheduled payment?
  phrasing_ops: 5
  slug: barclays-international-scheduled-payments-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: International Standing Orders
  name: Barclays International Standing Orders API
  phrasing_intents:
  - id: CreateInternationalStandingOrders
    intent: Create an international standing order
    question: How do I set up a recurring international payment?
  - id: GetInternationalStandingOrdersInternationalStandingOrderPaymentId
    intent: Get an international standing order
    question: Has my international standing order been set up?
  - id: GetInternationalStandingOrderConsentsConsentId
    intent: Get an international standing order consent
    question: Is a standing order consent still valid?
  - id: CreateInternationalStandingOrderConsents
    intent: Create a standing order consent for international transfers
    question: How do I set up a recurring international transfer with a consent?
  phrasing_ops: 4
  slug: barclays-international-standing-orders-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Key Exchange Fetch Operation APIs
  name: Barclays Key Exchange Fetch JSON Web Keys API
  phrasing_intents:
  - id: getJSONWebKeys
    intent: Get the public keys for cryptography
    question: Where do I get the public keys to verify signed requests?
  phrasing_ops: 1
  slug: barclays-key-exchange-fetch-json-web-keys-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Get Offers
  name: Barclays Offers API
  phrasing_intents:
  - id: GetAccountsAccountIdOffers
    intent: Get offers for one account
    question: What offers are available on a specific account?
  - id: GetOffers
    intent: Get offers across accounts
    question: Which offers are available across all the accounts a user consented to?
  phrasing_ops: 2
  slug: barclays-offers-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Get Parties
  name: Barclays Parties API
  phrasing_intents:
  - id: GetParty
    intent: Get the party that gave consent
    question: Which party granted the AISP permission to view the user's accounts?
  - id: GetAccountsAccountIdParties
    intent: List parties for an account
    question: Who are the account holders or operators of a specific account?
  - id: GetAccountsAccountIdParty
    intent: Get the party for one account
    question: Which party gave permission to view a single account?
  phrasing_ops: 3
  slug: barclays-parties-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Payment Details
  name: Barclays Payment Details API
  phrasing_intents:
  - id: GetInternationalPaymentsInternationalPaymentIdPaymentDetails
    intent: Get details of an international payment
    question: What are the details of an international payment I sent?
  - id: GetDomesticScheduledPaymentsDomesticScheduledPaymentIdPaymentDetails
    intent: Get details of a scheduled domestic payment
    question: What are the details of a scheduled domestic payment?
  - id: GetDomesticPaymentsDomesticPaymentIdPaymentDetails
    intent: Get details of a domestic payment
    question: What are the details of a domestic immediate payment I sent?
  - id: GetFilePaymentsFilePaymentIdPaymentDetails
    intent: Get details of a file payment
    question: What are the details of a file payment?
  - id: GetInternationalScheduledPaymentsInternationalScheduledPaymentIdPaymentDetails
    intent: Get details of an international scheduled payment
    question: What are the details of an international scheduled payment I set up?
  - id: GetInternationalStandingOrdersInternationalStandingOrderPaymentIdPaymentDetails
    intent: Get details of an international standing order payment
    question: What are the details of an international standing order payment?
  - id: GetDomesticStandingOrdersDomesticStandingOrderIdPaymentDetails
    intent: Get details of a domestic standing order payment
    question: What are the details of a domestic standing order payment?
  phrasing_ops: 7
  slug: barclays-payment-details-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: OAS3 External AutoPay APIs
  name: Barclays Payment Product External API Auto Pay API
  phrasing_intents:
  - id: updateSubscriptionV2
    intent: Update or cancel an AutoPay subscription
    question: How do I change the amount or pay option on an AutoPay subscription?
  - id: getSubscriptionV2
    intent: View the active AutoPay subscription
    question: What is the most recent active AutoPay subscription?
  - id: addSubscriptionV2
    intent: Set up an AutoPay subscription
    question: How do I set up automatic payments for my card?
  - id: getSubscriptionOptionsV2
    intent: Get AutoPay setup options
    question: When can I choose an AutoPay date relative to my due date?
  phrasing_ops: 4
  slug: barclays-paymentproductexternalapi-autopay-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: OAS3 External Account APIs
  name: Barclays Payment Product External API External Account API
  phrasing_intents:
  - id: getExternalAccountV2
    intent: Get one external bank account
    question: How do I look up a single external bank account by its internal bank account ID?
  - id: getAllExternalAccountsV2
    intent: List all external bank accounts
    question: Which external bank accounts are configured for a partner account?
  phrasing_ops: 2
  slug: barclays-paymentproductexternalapi-externalaccount-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: OAS3 External Onetime Payment APIs
  name: Barclays Payment Product External API One Time Payment API
  phrasing_intents:
  - id: updatePaymentV2
    intent: Modify a scheduled one-time payment
    question: Can I change the amount or date of a one-time payment I scheduled?
  - id: getPaymentOptionsV2
    intent: Get one-time payment options for an account
    question: What amount and date options are available for a one-time payment?
  - id: getPaymentSummaryV2
    intent: Summarize one-time payments for an account
    question: What one-time payments have gone through on my account?
  - id: schedulePaymentV2
    intent: Schedule a one-time payment
    question: How do I schedule a one-time payment from a partner account?
  - id: modifyAutoPayPayment
    intent: Modify a scheduled autopay payment
    question: Can I change the amount or date of a scheduled autopay payment?
  phrasing_ops: 5
  slug: barclays-paymentproductexternalapi-onetimepayment-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: The Payments API from Barclays — 15 operation(s) for payments.
  name: Barclays Payments API
  phrasing_intents:
  - id: get_payments_cross-border-credit-transfers__paymentId__authorisations__authorisationId_
    intent: Check a cross-border payment's authorisation status
    question: Has the payer authorised my cross-border credit transfer yet?
  - id: post_payments_cross-border-credit-transfers
    intent: Send a cross-border payment
    question: How do I send a payment to a recipient outside the euro zone?
  - id: get_payments_sepa-credit-transfers__paymentId__authorisations
    intent: List authorisations for a SEPA payment
    question: Which authorisation IDs exist for a SEPA credit transfer?
  - id: get_payments_cross-border-credit-transfers__paymentId__status
    intent: Check a cross-border payment's transaction status
    question: Has my cross-border payment been credited to the recipient?
  - id: get_payments_instant-sepa-credit-transfers__paymentId_
    intent: Get an instant SEPA payment
    question: What are the details of an instant SEPA credit transfer?
  - id: post_payments_instant-sepa-credit-transfers
    intent: Send an instant SEPA payment
    question: Can I make a SEPA payment that settles in minutes?
  - id: get_payments_instant-sepa-credit-transfers__paymentId__authorisations__authorisationId_
    intent: Check an instant SEPA payment's authorisation status
    question: Has the payer authorised my instant SEPA credit transfer?
  - id: get_payments_sepa-credit-transfers__paymentId_
    intent: Get a SEPA credit transfer
    question: What are the details of a SEPA credit transfer?
  phrasing_ops: 17
  slug: barclays-payments-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: The Personal Current Accounts API from Barclays — 1 operation(s) for personal current accounts.
  name: Barclays Personal Current Accounts API
  phrasing_intents:
  - id: get_personal-current-accounts
    intent: List personal current accounts
    question: What personal current accounts does Barclays offer?
  - id: head_personal-current-accounts
    intent: Check personal current accounts metadata
    question: Has the personal current accounts list changed since a date?
  phrasing_ops: 2
  slug: barclays-personal-current-accounts-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Posted transactions operations
  name: Barclays Posted Transaction API
  phrasing_intents:
  - id: getTransactionsV2
    intent: List posted transactions
    question: How do I see the transactions posted to an account?
  phrasing_ops: 1
  slug: barclays-postedtransactionapi-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Get Products
  name: Barclays Products API
  phrasing_intents:
  - id: GetAccountsAccountIdProduct
    intent: Get the product type of an account
    question: What type of product is a particular account?
  - id: GetProducts
    intent: List account products the user consented to
    question: Which account products has the user consented to share?
  phrasing_ops: 2
  slug: barclays-products-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: The Register API from Barclays — 1 operation(s) for register.
  name: Barclays Register API
  phrasing_intents:
  - id: post_register
    intent: Register an OAuth client for PSD2 APIs
    question: How do I register a TPP client with Barclays for the PSD2 APIs?
  phrasing_ops: 1
  slug: barclays-register-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: The Rewards-Balance API from Barclays — 1 operation(s) for rewards-balance.
  name: Barclays Rewards Balance API
  phrasing_intents:
  - id: getRewardsBalanceV3
    intent: Get a cardholder's rewards balance
    question: How many rewards points does a cardholder have?
  phrasing_ops: 1
  slug: barclays-rewards-balance-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: The Rewards-Redemption API from Barclays — 1 operation(s) for rewards-redemption.
  name: Barclays Rewards Redemption API
  phrasing_intents:
  - id: postRewardsRedemption
    intent: Redeem rewards as a statement credit or ACH
    question: How do I turn my rewards into a statement credit?
  phrasing_ops: 1
  slug: barclays-rewards-redemption-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: The Rewards-Redemption-Capabilities API from Barclays — 1 operation(s) for rewards-redemption-capabilities.
  name: Barclays Rewards Redemption Capabilities API
  phrasing_intents:
  - id: getRedemptionCapabilities
    intent: Get redemption capabilities for a card
    question: Which external redemption options are available for a card?
  phrasing_ops: 1
  slug: barclays-rewards-redemption-capabilities-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: The Rewards-Redemption-Eligibility API from Barclays — 1 operation(s) for rewards-redemption-eligibility.
  name: Barclays Rewards Redemption Eligibility API
  phrasing_intents:
  - id: getRedemptionEligibility
    intent: Check redemption options for a card
    question: Which redemption options are available on my card?
  phrasing_ops: 1
  slug: barclays-rewards-redemption-eligibility-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: The Rewards-Redemption-History API from Barclays — 1 operation(s) for rewards-redemption-history.
  name: Barclays Rewards Redemption History API
  phrasing_intents:
  - id: getRedemptionHistory
    intent: Get a cardholder's rewards redemption history
    question: What rewards has a cardholder redeemed recently?
  phrasing_ops: 1
  slug: barclays-rewards-redemption-history-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Rewards Earn History Details
  name: Barclays Rewards Earn History API
  phrasing_intents:
  - id: getRewardsEarnHistoryDetails
    intent: Get reward earned history for a card
    question: How many reward points have been posted to a card account over past cycles?
  phrasing_ops: 1
  slug: barclays-rewardsearnhistory-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Get Scheduled Payments
  name: Barclays Scheduled Payments API
  phrasing_intents:
  - id: GetAccountsAccountIdScheduledPayments
    intent: List scheduled payments for an account
    question: Which payments are scheduled on a particular account?
  - id: GetScheduledPayments
    intent: List scheduled payments across accounts
    question: What payments are scheduled across all accounts the PSU consented to?
  phrasing_ops: 2
  slug: barclays-scheduled-payments-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Transaction search options operations
  name: Barclays Search Options API
  phrasing_intents:
  - id: getSearchOptionsV2
    intent: Get transaction search options for an account
    question: What search options are available for transactions on an account?
  phrasing_ops: 1
  slug: barclays-searchoptionsapi-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Get Standing Orders
  name: Barclays Standing Orders API
  phrasing_intents:
  - id: GetStandingOrders
    intent: List standing orders across all accounts
    question: Which standing orders has the user set up across all their accounts?
  - id: GetAccountsAccountIdStandingOrders
    intent: Get standing orders for one account
    question: What standing orders are set up on a single account?
  phrasing_ops: 2
  slug: barclays-standing-orders-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Statement cycle dates operations
  name: Barclays Statement Cycle Dates API
  phrasing_intents:
  - id: getCycleDatesV2
    intent: Get statement cycle dates
    question: When does the statement cycle start and end for an account?
  phrasing_ops: 1
  slug: barclays-statementcycledatesapi-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Get Statements
  name: Barclays Statements API
  phrasing_intents:
  - id: GetAccountsAccountIdStatements
    intent: List statements for an account
    question: Which statements have been issued for one of my customer's accounts?
  - id: GetAccountsAccountIdStatementsStatementIdTransactions
    intent: List transactions on a statement
    question: What transactions are on a specific statement?
  - id: GetAccountsAccountIdStatementsStatementIdFile
    intent: Download a statement file
    question: Can I download a statement as a PDF or other file?
  - id: GetStatements
    intent: List statements across accounts
    question: Which statements have been issued across all my customer's accounts?
  - id: GetAccountsAccountIdStatementsStatementId
    intent: Get a statement's information
    question: What are the details of one statement?
  phrasing_ops: 5
  slug: barclays-statements-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Returns list of statements
  name: Barclays Statements List API
  phrasing_intents:
  - id: listStatements
    intent: List statements for an account
    question: Can I pull all statements for one account?
  phrasing_ops: 1
  slug: barclays-statements-list-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: The tier-update-xapi API from Barclays — 1 operation(s) for tier-update-xapi.
  name: Barclays Tier Update Xapi API
  phrasing_intents:
  - id: updateTierUsingPOST
    intent: Update a cardholder's loyalty tier
    question: How do I change a cardholder's loyalty tier?
  phrasing_ops: 1
  slug: barclays-tier-update-xapi-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: Get Transactions
  name: Barclays Transactions API
  phrasing_intents:
  - id: GetTransactions
    intent: List all transactions across accounts
    question: How do I pull all transactions for a PSU across every account they consented to?
  - id: GetAccountsAccountIdTransactions
    intent: List transactions for one account
    question: How do I get the transaction history for a single account?
  phrasing_ops: 2
  slug: barclays-transactions-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: The Unsecured Sme Loans API from Barclays — 1 operation(s) for unsecured sme loans.
  name: Barclays Unsecured Sme Loans API
  phrasing_intents:
  - id: get_unsecured-sme-loans
    intent: List unsecured SME loans
    question: What unsecured SME lending products does Barclays offer?
  - id: head_unsecured-sme-loans
    intent: Check unsecured SME loans headers
    question: Has the unsecured SME loans list changed since a date?
  phrasing_ops: 2
  slug: barclays-unsecured-sme-loans-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: User identity context API
  name: Barclays User Identity Context API
  phrasing_intents:
  - id: request-auth
    intent: Get a login context URL for a customer
    question: How do I get a context URL for a customer to log in?
  phrasing_ops: 1
  slug: barclays-user-identity-context-api
- baseURL: https://telesto.api.barclays/open-banking/v3.1
  baseurl_source: declared
  description: User sso context API
  name: Barclays User SSO Context API
  phrasing_intents:
  - id: request-sso
    intent: Get a single sign-on context for a customer
    question: How does a customer get a single sign-on context for mobile or online banking?
  phrasing_ops: 1
  slug: barclays-user-sso-context-api
artifact_total: 171
asyncapis:
- description: ''
  name: Barclays Webhooks
  slug: barclays-webhooks
common:
- group: build
  href: https://artifacts.apis.io/barclays/integrations/barclays-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/barclays-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/barclays/agentic-access/barclays-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/barclays-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/barclays/rules/barclays-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/barclays-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/barclays/rules/barclays-rules.yml
  title: ''
  type: Spectral
  url: rules/barclays-rules.yml
- group: design
  href: https://artifacts.apis.io/barclays/rules/barclays-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/barclays-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/barclays/vocabulary/barclays-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/barclays-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/barclays/lifecycle/barclays-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/barclays-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/barclays/well-known/barclays-www-barclays-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/barclays-www-barclays-com-security.txt
- group: auth
  href: https://artifacts.apis.io/barclays/well-known/barclays-www-barclays-co-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/barclays-www-barclays-co-uk-security.txt
- group: auth
  href: https://artifacts.apis.io/barclays/well-known/barclays-www-barclaycard-co-uk-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/barclays-www-barclaycard-co-uk-security.txt
- group: other
  href: https://artifacts.apis.io/barclays/hosts/barclays-hosts.yml
  title: ''
  type: Hosts
  url: hosts/barclays-hosts.yml
- group: other
  href: https://artifacts.apis.io/barclays/vendors/barclays-vendors.yml
  title: ''
  type: Vendors
  url: vendors/barclays-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/barclays/finops/barclays-finops.yml
  title: ''
  type: FinOps
  url: finops/barclays-finops.yml
- group: other
  href: https://artifacts.apis.io/barclays/capabilities/barclays-capability-edges.yml
  title: Barclays Business Capability Map
  type: CapabilityMap
  url: capabilities/barclays-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/barclays/overlays/barclays-bank-ireland-confirmation-of-funds-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/barclays-bank-ireland-confirmation-of-funds-overlay.yaml
- group: other
  href: https://artifacts.apis.io/barclays/overlays/barclays-account-and-transactions-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/barclays-account-and-transactions-overlay.yaml
- group: other
  href: https://artifacts.apis.io/barclays/overlays/barclays-bank-ireland-account-information-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/barclays-bank-ireland-account-information-overlay.yaml
- group: other
  href: https://artifacts.apis.io/barclays/overlays/barclays-bank-ireland-payment-initiation-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/barclays-bank-ireland-payment-initiation-overlay.yaml
- group: other
  href: https://artifacts.apis.io/barclays/overlays/barclays-confirmation-of-funds-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/barclays-confirmation-of-funds-overlay.yaml
- group: other
  href: https://artifacts.apis.io/barclays/overlays/barclays-dynamic-client-registration-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/barclays-dynamic-client-registration-overlay.yaml
- group: other
  href: https://artifacts.apis.io/barclays/overlays/barclays-event-notification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/barclays-event-notification-overlay.yaml
- group: other
  href: https://artifacts.apis.io/barclays/overlays/barclays-payment-initiation-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/barclays-payment-initiation-overlay.yaml
- group: other
  href: https://artifacts.apis.io/barclays/overlays/barclays-atm-locator-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/barclays-atm-locator-overlay.yaml
- group: other
  href: https://artifacts.apis.io/barclays/overlays/barclays-branch-locator-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/barclays-branch-locator-overlay.yaml
- group: other
  href: https://artifacts.apis.io/barclays/overlays/barclays-fca-service-metrics-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/barclays-fca-service-metrics-overlay.yaml
- group: other
  href: https://artifacts.apis.io/barclays/overlays/barclays-product-details-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/barclays-product-details-overlay.yaml
- group: other
  href: https://artifacts.apis.io/barclays/overlays/barclays-accounts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/barclays-accounts-overlay.yaml
- group: other
  href: https://artifacts.apis.io/barclays/overlays/barclays-authentication-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/barclays-authentication-overlay.yaml
- group: other
  href: https://artifacts.apis.io/barclays/overlays/barclays-card-application-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/barclays-card-application-overlay.yaml
- group: other
  href: https://artifacts.apis.io/barclays/overlays/barclays-cryptography-key-exchange-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/barclays-cryptography-key-exchange-overlay.yaml
- group: other
  href: https://artifacts.apis.io/barclays/overlays/barclays-digital-wallet-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/barclays-digital-wallet-overlay.yaml
- group: other
  href: https://artifacts.apis.io/barclays/overlays/barclays-payments-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/barclays-payments-overlay.yaml
- group: other
  href: https://artifacts.apis.io/barclays/overlays/barclays-rewards-loyalty-sync-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/barclays-rewards-loyalty-sync-overlay.yaml
- group: other
  href: https://artifacts.apis.io/barclays/overlays/barclays-benefits-redemption-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/barclays-benefits-redemption-overlay.yaml
- group: other
  href: https://artifacts.apis.io/barclays/overlays/barclays-transactions-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/barclays-transactions-overlay.yaml
- group: other
  href: https://artifacts.apis.io/barclays/overlays/barclays-variable-recurring-payment-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/barclays-variable-recurring-payment-overlay.yaml
- group: other
  href: https://artifacts.apis.io/barclays/overlays/barclays-card-control-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/barclays-card-control-overlay.yaml
- group: other
  href: https://artifacts.apis.io/barclays/overlays/barclays-account-management-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/barclays-account-management-overlay.yaml
- group: other
  href: https://artifacts.apis.io/barclays/overlays/barclays-statements-retriever-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/barclays-statements-retriever-overlay.yaml
- group: other
  href: https://artifacts.apis.io/barclays/overlays/barclays-rewards-earn-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/barclays-rewards-earn-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.barclays.co.uk/
- group: auth
  href: https://artifacts.apis.io/barclays/scopes/barclays-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/barclays-scopes.yml
- group: auth
  href: https://artifacts.apis.io/barclays/authentication/barclays-authentication.yml
  title: ''
  type: Authentication
  url: authentication/barclays-authentication.yml
- group: auth
  href: https://artifacts.apis.io/barclays/security/barclays-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/barclays-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/barclays/security/barclays-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/barclays-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://home.barclays/insights/barclays-insights/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Barclays
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/barclays-bank
- group: start
  title: Barclays API Exchange
  type: Portal
  url: https://developer.barclays.com/
- group: docs
  title: API Catalogue
  type: Documentation
  url: https://developer.barclays.com/catalogue
- group: operate
  title: Help Guides
  type: Support
  url: https://developer.barclays.com/support/help-guides
- group: start
  title: Login
  type: Login
  url: https://developer.barclays.com/login
- group: start
  title: Registration
  type: Signup
  url: https://drm.developer.barclays.com/s/registration
- group: other
  title: Knowledge Base
  type: Knowledgebase
  url: https://developer.barclays.com/support/knowledge-base
- group: commercial
  title: Terms of Use
  type: TermsOfService
  url: https://developer.barclays.com/terms-of-use
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://developer.barclays.com/privacy-policy
- group: design
  href: https://artifacts.apis.io/barclays/rules/barclays-spectral-rules.yml
  title: ''
  type: SpectralRules
  url: rules/barclays-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/barclays/vocabulary/barclays-vocabulary.yaml
  title: ''
  type: Vocabulary
  url: vocabulary/barclays-vocabulary.yaml
- group: design
  href: https://artifacts.apis.io/barclays/json-ld/barclays-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/barclays-context.jsonld
- group: design
  href: https://artifacts.apis.io/barclays/conventions/barclays-conventions.yml
  title: ''
  type: Conventions
  url: conventions/barclays-conventions.yml
- group: design
  href: https://artifacts.apis.io/barclays/conventions/barclays-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/barclays-conventions.yml
- group: design
  href: https://artifacts.apis.io/barclays/errors/barclays-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/barclays-problem-types.yml
- group: design
  href: https://artifacts.apis.io/barclays/lifecycle/barclays-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/barclays-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/barclays/changelog/barclays-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/barclays-changelog.yml
- group: design
  href: https://artifacts.apis.io/barclays/conformance/barclays-conformance.yml
  title: ''
  type: Conformance
  url: conformance/barclays-conformance.yml
- group: auth
  href: https://artifacts.apis.io/barclays/conformance/barclays-conformance.yml
  title: ''
  type: Compliance
  url: conformance/barclays-conformance.yml
- group: auth
  href: https://artifacts.apis.io/barclays/security/barclays-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/barclays-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/barclays/well-known/barclays-barclays-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/barclays-barclays-com-security.txt
- group: agent
  href: https://artifacts.apis.io/barclays/well-known/barclays-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/barclays-well-known.yml
- group: design
  href: https://artifacts.apis.io/barclays/asyncapi/barclays-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/barclays-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/barclays/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/barclays/data-model/barclays-data-model.yml
  title: ''
  type: DataModel
  url: data-model/barclays-data-model.yml
- group: start
  href: https://artifacts.apis.io/barclays/sandbox/barclays-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/barclays-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/barclays/plans/barclays-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/barclays-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/barclays/rate-limits/barclays-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/barclays-rate-limits.yml
- group: start
  title: Help Guides — three steps to live
  type: GettingStarted
  url: https://developer.barclays.com/support/help-guides
- group: commercial
  href: https://artifacts.apis.io/barclays/terms/barclays-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/barclays-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/barclays/privacy/barclays-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/barclays-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/barclays/eligibility/barclays-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/barclays-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/barclays/data-license/barclays-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/barclays-data-license.yml
created: '2025-02-21'
description: 'Barclays is a British multinational bank providing retail and commercial banking, investment banking, wealth management and credit cards. Its developer surface is the Barclays API Exchange (developer.barclays.com), which publishes 30 API versions across three distinct families: UK Open Banking (OBIE Read/Write v3.1 and v4.0), Barclays Bank Ireland (Berlin Group NextGenPSD2), and Barclaycard US card servicing. 26 of them ship a first-party OpenAPI 3.1 contract covering 184 operations, served anonymously from the portal registry. Nothing is callable without registration, access approval, an OAuth 2.0 token and — on the UK Open Banking surface — an Open Banking-issued mTLS transport certificate.'
examples:
- key_count: 3
  name: Account Example
  slug: account-example
- key_count: 3
  name: Transaction Example
  slug: transaction-example
features:
- description: PSD2 and UK Open Banking compliant account balance and transaction access.
  name: Open Banking Account Information
- description: Secure third-party payment initiation from customer accounts.
  name: Payment Initiation
- description: Real-time verification of available funds for payment authorization.
  name: Confirmation of Funds
- description: Location services for Barclays ATMs and branches worldwide.
  name: ATM and Branch Locator
- description: Real-time webhook notifications for account and transaction events.
  name: Event Notifications
- description: Automated TPP registration for Open Banking API access.
  name: Dynamic Client Registration
- description: Loyalty program integration and pay-with-points capabilities.
  name: Rewards and Loyalty
- description: Mobile payment and digital wallet integration.
  name: Digital Wallet
- description: Credit card application submission and status tracking.
  name: Card Applications
- description: Mandated service performance metrics for regulatory reporting.
  name: FCA Compliance Metrics
finops:
- has_sources: true
  method: derived
  name: Barclays Finops
  primary_unit: ''
  service_category: ''
  slug: barclays-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/barclays.png
json_schemas:
- name: Account
  property_count: 7
  slug: account
- name: AccountLookupRequestDataV2
  property_count: 1
  slug: barclays-account-lookup-request-data-v2
- name: ActivateCardRequestData
  property_count: 1
  slug: barclays-activate-card-request-data
- name: AddSubscriptionReqData
  property_count: 1
  slug: barclays-add-subscription-req-data
- name: ApplicationConsentRequest
  property_count: 1
  slug: barclays-application-consent-request
- name: ApplicationVerificationRequest
  property_count: 1
  slug: barclays-application-verification-request
- name: business_account_response
  property_count: 2
  slug: barclays-business-account-response
- name: commercial_credit_cards_response
  property_count: 2
  slug: barclays-commercial-credit-cards-response
- name: create_cof_consent_request
  property_count: 5
  slug: barclays-create-cof-consent-request
- name: create_cof_consent_response
  property_count: 3
  slug: barclays-create-cof-consent-response
- name: create_cof_request
  property_count: 4
  slug: barclays-create-cof-request
- name: create_cof_response
  property_count: 1
  slug: barclays-create-cof-response
- name: create_consent_request
  property_count: 5
  slug: barclays-create-consent-request
- name: create_consent_response
  property_count: 3
  slug: barclays-create-consent-response
- name: DCRRequestType
  property_count: 20
  slug: barclays-dcrrequest-type
- name: DCRResponseType
  property_count: 24
  slug: barclays-dcrresponse-type
- name: get_account_balance_details_response
  property_count: 2
  slug: barclays-get-account-balance-details-response
- name: get_account_details_response
  property_count: 7
  slug: barclays-get-account-details-response
- name: get_account_transaction_details_response
  property_count: 4
  slug: barclays-get-account-transaction-details-response
- name: get_account_transactions_response
  property_count: 2
  slug: barclays-get-account-transactions-response
- name: get_cof_consent_details_response
  property_count: 6
  slug: barclays-get-cof-consent-details-response
- name: get_consent_details_response
  property_count: 6
  slug: barclays-get-consent-details-response
- name: get__fca-service-metrics_bcaResponseMessage_200_schema_
  property_count: 2
  slug: barclays-get-fca-service-metrics-bca-response-message-200-schema
- name: get__fca-service-metrics_pcaResponseMessage_200_schema_
  property_count: 2
  slug: barclays-get-fca-service-metrics-pca-response-message-200-schema
- name: get_payment-auth-status_response
  property_count: 1
  slug: barclays-get-payment-auth-status-response
- name: get_payment-details_response
  property_count: 11
  slug: barclays-get-payment-details-response
- name: initiate_payment_request
  property_count: 10
  slug: barclays-initiate-payment-request
- name: initiate_payment_response
  property_count: 4
  slug: barclays-initiate-payment-response
- name: InstantCreditByAccountRequest
  property_count: 1
  slug: barclays-instant-credit-by-account-request
- name: JWKSKeySetBody
  property_count: 1
  slug: barclays-jwkskey-set-body
- name: LockCardRequestData
  property_count: 1
  slug: barclays-lock-card-request-data
- name: LoyaltyTierRequestData
  property_count: 1
  slug: barclays-loyalty-tier-request-data
- name: LoyaltyTierResponseData
  property_count: 1
  slug: barclays-loyalty-tier-response-data
- name: ModifyPaymentRequestData
  property_count: 1
  slug: barclays-modify-payment-request-data
- name: ModifySubscriptionReqData
  property_count: 1
  slug: barclays-modify-subscription-req-data
- name: OBDomesticVRPConsentRequest
  property_count: 2
  slug: barclays-obdomestic-vrpconsent-request
- name: OBDomesticVRPRequest
  property_count: 2
  slug: barclays-obdomestic-vrprequest
- name: OBEventPolling1
  property_count: 4
  slug: barclays-obevent-polling1
- name: OBEventSubscriptionResponse1
  property_count: 3
  slug: barclays-obevent-subscription-response1
- name: OBEventSubscription1
  property_count: 1
  slug: barclays-obevent-subscription1
- name: OBFundsConfirmationConsent1
  property_count: 1
  slug: barclays-obfunds-confirmation-consent1
- name: OBReadConsent1
  property_count: 2
  slug: barclays-obread-consent1
- name: OBVRPFundsConfirmationRequest
  property_count: 1
  slug: barclays-obvrpfunds-confirmation-request
- name: OBWriteDomesticConsent4
  property_count: 2
  slug: barclays-obwrite-domestic-consent4
- name: OBWriteDomesticScheduledConsent4
  property_count: 2
  slug: barclays-obwrite-domestic-scheduled-consent4
- name: OBWriteDomesticScheduled2
  property_count: 2
  slug: barclays-obwrite-domestic-scheduled2
- name: OBWriteDomesticStandingOrderConsent5
  property_count: 2
  slug: barclays-obwrite-domestic-standing-order-consent5
- name: OBWriteDomesticStandingOrder3
  property_count: 2
  slug: barclays-obwrite-domestic-standing-order3
- name: OBWriteDomestic2
  property_count: 2
  slug: barclays-obwrite-domestic2
- name: OBWriteFileConsent3
  property_count: 1
  slug: barclays-obwrite-file-consent3
- name: OBWriteFileConsent4
  property_count: 1
  slug: barclays-obwrite-file-consent4
- name: OBWriteFile2
  property_count: 1
  slug: barclays-obwrite-file2
- name: OBWriteInternationalConsent5
  property_count: 2
  slug: barclays-obwrite-international-consent5
- name: OBWriteInternationalScheduledConsent5
  property_count: 2
  slug: barclays-obwrite-international-scheduled-consent5
- name: OBWriteInternationalScheduled3
  property_count: 2
  slug: barclays-obwrite-international-scheduled3
- name: OBWriteInternationalStandingOrderConsent6
  property_count: 2
  slug: barclays-obwrite-international-standing-order-consent6
- name: OBWriteInternationalStandingOrder4
  property_count: 2
  slug: barclays-obwrite-international-standing-order4
- name: OBWriteInternational3
  property_count: 2
  slug: barclays-obwrite-international3
- name: personal_account_response
  property_count: 2
  slug: barclays-personal-account-response
- name: PrequalRequest
  property_count: 1
  slug: barclays-prequal-request
- name: PrescreenOffersCaptureRequest
  property_count: 1
  slug: barclays-prescreen-offers-capture-request
- name: PrescreenOffersRequest
  property_count: 1
  slug: barclays-prescreen-offers-request
- name: RedemptionRequestDataV3
  property_count: 1
  slug: barclays-redemption-request-data-v3
- name: RetrieveCardDetailsRequestData
  property_count: 1
  slug: barclays-retrieve-card-details-request-data
- name: SchedulePaymentRequestData
  property_count: 1
  slug: barclays-schedule-payment-request-data
- name: sme_lending_response
  property_count: 2
  slug: barclays-sme-lending-response
- name: UnlockCardRequestData
  property_count: 1
  slug: barclays-unlock-card-request-data
- name: UserIdentityContextRequest
  property_count: 1
  slug: barclays-user-identity-context-request
- name: UserSSOContextRequest
  property_count: 1
  slug: barclays-user-ssocontext-request
- name: WalletProvisionRequestData
  property_count: 1
  slug: barclays-wallet-provision-request-data
- name: PaymentRequest
  property_count: 5
  slug: payment
- name: Transaction
  property_count: 9
  slug: transaction
json_structures:
- name: Barclays Json Structure
  property_count: 0
  slug: barclays-json-structure
jsonld:
- class_count: 2
  name: Barclays Context
  property_count: 17
  slug: barclays-context
layout: provider
modified: '2026-09-04'
name: Barclays
nav: Providers
network: true
overview: 'Barclays publishes 52 API contracts, indexed on the [APIs.io](https://apis.io/) network as 64 APIs, including Account Access Consents API, Accounts API, Apply Product External API OAS API, and 61 more. Tagged areas include Banking, Credit Cards, FAPI, Finance, and Open Banking.


  The Barclays catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Barclays'' developer surface includes authentication, engineering blog, developer portal, documentation, support, signup flow, changelog, and 73 more developer resources.'
plans:
- name: Barclays Plans Pricing
  plan_count: 0
  slug: barclays-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 0
  name: Barclays Rate Limits
  slug: barclays-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Barclays — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: barclays-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Barclays API Rules
  rule_count: 59
  severity_counts:
    error: 40
    hint: 0
    info: 5
    warn: 14
  slug: barclays-rules
- authorship: unmarked
  effective_rule_count: 7
  extends: []
  name: Barclays API Rules
  rule_count: 7
  severity_counts:
    error: 5
    hint: 0
    info: 1
    warn: 1
  slug: barclays-spectral-rules
scopes:
- name: Barclays Scopes
  scope_count: 19
  slug: barclays-scopes
  summary_line: 19 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.56
      facet: regulatory
      mean: 20.4
      score: 50.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.03
  coverage:
    artifact_dirs: 45
    catalog_earned: 61.0
    catalog_earned_first_party: 0.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 31.8
    contract_quality: 65.1
    developer_ergonomics: 64.5
    discoverability: 62.5
    operational_transparency: 42.9
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 58.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 60
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: berlin-group-nextgenpsd2
    - jurisdiction: EU
      standard: psd2
    - jurisdiction: UK
      standard: uk-open-banking
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 50.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/barclays/barclays-2026-06-20T173004.png
security:
- kind: authentication
  name: Barclays Authentication
  slug: barclays-authentication
  summary_line: oauth2 · 2 schemes
- kind: domain-security
  name: Barclays Domain Security
  slug: barclays-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Barclays Vulnerability Disclosure
  slug: barclays-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: barclays-account-information-access
  slug: barclays-account-information-access
  url: https://artifacts.apis.io/barclays/skills/barclays-account-information-access.md
- name: barclays-domestic-payment
  slug: barclays-domestic-payment
  url: https://artifacts.apis.io/barclays/skills/barclays-domestic-payment.md
- name: barclays-open-data-lookup
  slug: barclays-open-data-lookup
  url: https://artifacts.apis.io/barclays/skills/barclays-open-data-lookup.md
slug: barclays
tags:
- Banking
- Credit Cards
- FAPI
- Finance
- Open Banking
- Open Data
- PSD2
- Payments
- UK Banking
- Variable Recurring Payments
use_cases:
- description: Aggregate Barclays account data in budgeting and financial planning apps.
  name: Personal Finance Management
- description: Initiate payments directly from customer bank accounts via PSD2.
  name: Open Banking Payments
- description: Accept Barclays-branded payments via Smartpay Web Payment API.
  name: E-Commerce Checkout
- description: Embed ATM and branch location search in apps and websites.
  name: Branch and ATM Finder
- description: Integrate Barclays Rewards with merchant loyalty programs.
  name: Loyalty Integration
- description: Enable online credit card applications through partner platforms.
  name: Credit Card Origination
website: https://www.barclays.co.uk/
---
