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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 69
  human_in_the_loop: 0
  name: Worldpay Agentic Access
  operation_count: 97
  slug: worldpay-agentic-access
  summary_line: 97 operations · 69 acting
api_count: 20
apis:
- description: Tokenize and manage payment card data to minimize sensitive data exposure and increase security. Supports creation of tokens from card details, detokenization with masked output, and verified tokens t
  name: Worldpay Tokens API
  slug: worldpay-tokens-api
- description: Send funds directly to customer cards using Standard or Fast Access options, enabling push payments and disbursements to Visa and Mastercard cards.
  name: Worldpay Card Payouts API
  slug: worldpay-card-payouts-api
- description: Send funds to customer bank accounts with search capabilities for tracking. Supports bank transfer payouts with beneficiary account verification integration.
  name: Worldpay Account Payouts API
  slug: worldpay-account-payouts-api
- description: Standalone risk assessment API for advanced fraud prevention. Returns risk scores and recommendations that link with the Card Payments API via riskProfile to reduce chargebacks and fraudulent transact
  name: Worldpay FraudSight API
  slug: worldpay-fraudsight-api-2
- description: Identity verification for regulatory compliance supporting 3D Secure authentication. Enables Strong Customer Authentication (SCA) required under PSD2 regulations in Europe.
  name: Worldpay 3DS API
  slug: worldpay-3ds-api
- description: Accept alternative payment methods including eWallets, bank transfers, direct debits, local card schemes, and Buy Now Pay Later (BNPL) options across multiple geographies.
  name: Worldpay APMs API
  slug: worldpay-apms-api
- description: Manage currency conversion and foreign exchange for international transactions. Available to Account Payouts and Multi-Currency Pricing (MCP) customers.
  name: Worldpay FX API
  slug: worldpay-fx-api
- description: Low-code secure payment integration using hosted payment pages. Minimal PCI scope integration option allowing merchants to embed a secure payment form without handling raw card data.
  name: Worldpay Hosted Payment Pages API
  slug: worldpay-hosted-payment-pages-api
- baseURL: https://access.worldpay.com
  baseurl_source: declared
  description: Configure webhooks to receive real-time status updates for payment events. Requires HTTPS endpoints with SHA-256 or stronger TLS certificates.
  name: Worldpay Events API
  slug: worldpay-events-api
- description: Validate beneficiary bank account details before initiating payouts to reduce failed transfers and fraud. Supports SSL/TLS client certificate authentication as an alternative method.
  name: Worldpay Beneficiary Account Verifications API
  slug: worldpay-beneficiary-account-verifications-api
- description: Divide funds from a single payment among the merchant and multiple parties or sellers. Enables marketplace and platform payment splitting scenarios.
  name: Worldpay Split Payments API
  slug: worldpay-split-payments-api
- description: Retrieve account statements with date range filters for financial reconciliation and reporting. Access settlement and transaction statement data programmatically.
  name: Worldpay Statements API
  slug: worldpay-statements-api
- baseURL: https://access.worldpay.com
  baseurl_source: declared
  description: If 3DS is enabled additional actions are required
  name: Worldpay 3DS actions API
  phrasing_intents:
  - id: supply3dsDeviceData
    intent: Gather device data for 3D Secure
    question: How do I collect device data for a 3D Secure authentication?
  - id: complete3dsChallenge
    intent: Complete a 3D Secure challenge
    question: How do I finish the 3D Secure challenge after the user answers?
  phrasing_ops: 2
  slug: worldpay-3ds-actions-api
- baseURL: https://access.worldpay.com
  baseurl_source: declared
  description: The AchVerifications API from Worldpay — 1 operation(s) for achverifications.
  name: Worldpay AchVerifications API
  phrasing_intents:
  - id: ACH
    intent: Verify an ACH account
    question: How do I check whether a customer's bank account is valid before charging it?
  phrasing_ops: 1
  slug: worldpay-achverifications-api
- baseURL: https://access.worldpay.com
  baseurl_source: declared
  description: The ApmPayments API from Worldpay — 1 operation(s) for apmpayments.
  name: Worldpay ApmPayments API
  phrasing_intents:
  - id: payment
    intent: Pay with an alternative payment method
    question: How do I take a card payment through an alternative payment method?
  phrasing_ops: 1
  slug: worldpay-apmpayments-api
- baseURL: https://access.worldpay.com
  baseurl_source: declared
  description: Create and maintain balance accounts.
  name: Worldpay Balance accounts API
  phrasing_intents:
  - id: createBalanceAccount
    intent: Create a balance account for a party
    question: How do I open a balance account for a party so I can pay out into it?
  - id: getBalanceAccount
    intent: View a balance account
    question: What currency and payout schedule does a balance account have?
  - id: updateBalanceAccount
    intent: Update a balance account's payout schedule
    question: How do I change the payout day on an existing balance account?
  phrasing_ops: 3
  slug: worldpay-balance-accounts-api
- baseURL: https://access.worldpay.com
  baseurl_source: declared
  description: Make up to 500 payouts in one batch using our Account Payouts endpoint.
  name: Worldpay Batch payout API
  phrasing_intents:
  - id: PostBatchPayout
    intent: Send a batch payout to customer accounts
    question: How do I pay out funds to several customer bank accounts in one batch?
  phrasing_ops: 1
  slug: worldpay-batch-payout-api
- baseURL: https://access.worldpay.com
  baseurl_source: declared
  description: Create and maintain beneficial owners.
  name: Worldpay Beneficial owners API
  phrasing_intents:
  - id: createBeneficialOwner
    intent: Add a beneficial owner to a party
    question: How do I add a beneficial owner to a party?
  - id: getBeneficialOwner
    intent: View a beneficial owner
    question: What personal details are on file for a beneficial owner?
  - id: updateBeneficialOwner
    intent: Update a beneficial owner
    question: Can I change the email on a beneficial owner?
  - id: deleteBeneficialOwner
    intent: Remove a beneficial owner
    question: How do I remove a beneficial owner from a party?
  phrasing_ops: 4
  slug: worldpay-beneficial-owners-api
- baseURL: https://access.worldpay.com
  baseurl_source: declared
  description: The CardVerifications API from Worldpay — 2 operation(s) for cardverifications.
  name: Worldpay CardVerifications API
  phrasing_intents:
  - id: cardVerify
    intent: Verify a card and cardholder name
    question: Can I check a card is valid before charging it?
  - id: getCardVerificationByResourceId
    intent: Look up a previous card verification
    question: Can I check the result of a card verification I ran earlier?
  phrasing_ops: 2
  slug: worldpay-cardverifications-api
- baseURL: https://access.worldpay.com
  baseurl_source: declared
  description: The Exemptions API from Worldpay — 1 operation(s) for exemptions.
  name: Worldpay Exemptions API
  phrasing_intents:
  - id: assessment
    intent: Assess whether a transaction can be exempted from SCA
    question: Can I check whether a card transaction qualifies for a Strong Customer Authentication exemption?
  phrasing_ops: 1
  slug: worldpay-exemptions-api
- baseURL: https://access.worldpay.com
  baseurl_source: declared
  description: The Fraudsight API from Worldpay — 1 operation(s) for fraudsight.
  name: Worldpay Fraudsight API
  phrasing_intents:
  - id: assessment
    intent: Get a fraud risk assessment
    question: How do I check whether a transaction is likely fraudulent?
  phrasing_ops: 1
  slug: worldpay-fraudsight-api
- baseURL: https://access.worldpay.com
  baseurl_source: declared
  description: Search for payout details by filtering parameters.
  name: Worldpay Get payouts API
  phrasing_intents:
  - id: GetByQuery
    intent: List payouts
    question: How do I list payouts made to a specific bank account?
  phrasing_ops: 1
  slug: worldpay-get-payouts-api
- baseURL: https://access.worldpay.com
  baseurl_source: declared
  description: Search for payout details by using a Payout Request ID.
  name: Worldpay Get payouts by Payout Request ID API
  phrasing_intents:
  - id: GetByPayoutRequestId
    intent: Get a payout by its request ID
    question: How do I look up a payout when I only have its payout request ID?
  phrasing_ops: 1
  slug: worldpay-get-payouts-by-payout-request-id-api
- baseURL: https://access.worldpay.com
  baseurl_source: declared
  description: Enable identity verification check on a party.
  name: Worldpay Identity verification API
  phrasing_intents:
  - id: performIdentityVerification
    intent: Run an identity verification check on a party
    question: How do I verify the identity of a party?
  - id: getIdentityVerificationStatus
    intent: Check a party's identity verification status
    question: Has this party passed identity verification?
  phrasing_ops: 2
  slug: worldpay-identity-verification-api
- baseURL: https://access.worldpay.com
  baseurl_source: declared
  description: The MoneyTransfers API from Worldpay — 2 operation(s) for moneytransfers.
  name: Worldpay MoneyTransfers API
  phrasing_intents:
  - id: pushToCard
    intent: Push funds to an eligible card
    question: How do I push money to a card that is eligible for a money transfer?
  - id: query
    intent: Query a money transfer
    question: Has a money transfer with a given reference been processed?
  phrasing_ops: 2
  slug: worldpay-moneytransfers-api
- baseURL: https://access.worldpay.com
  baseurl_source: declared
  description: A network token representing a payment instrument.
  name: Worldpay Network token API
  phrasing_intents:
  - id: provisionNetworkToken
    intent: Provision a network token for a card
    question: How do I tokenize a card so I can charge it later?
  - id: getNetworkToken
    intent: Get a network token from its reference
    question: How do I retrieve the actual network token from its reference?
  - id: deleteSecurityNetworkToken
    intent: Delete a network token
    question: How do I delete a network token I no longer need?
  - id: getNetworkTokenCryptogram
    intent: Provision a short-lived cryptogram for a network token
    question: How do I get a cryptogram for a network token to use in a transaction?
  phrasing_ops: 4
  slug: worldpay-network-token-api
- baseURL: https://access.worldpay.com
  baseurl_source: declared
  description: The Operational API from Worldpay — 1 operation(s) for operational.
  name: Worldpay Operational API
  phrasing_intents:
  - id: status
    intent: Check whether the APM service is up
    question: Is the APM payments service up right now?
  phrasing_ops: 1
  slug: worldpay-operational-api
- baseURL: https://access.worldpay.com
  baseurl_source: declared
  description: Create and maintain parties.
  name: Worldpay Parties API
  phrasing_intents:
  - id: createAccount
    intent: Create a party
    question: How do I create a new party?
  - id: browseParties
    intent: List parties
    question: Which parties have I created?
  - id: partyQuery
    intent: Get a party
    question: What information is stored for a party?
  - id: updateParty
    intent: Update a party
    question: Can I change a party's details?
  - id: deactivateParty
    intent: Deactivate a party
    question: How do I deactivate a party?
  - id: reactivateParty
    intent: Reactivate a party
    question: Can I bring a deactivated party back?
  phrasing_ops: 6
  slug: worldpay-parties-api
- baseURL: https://access.worldpay.com
  baseurl_source: declared
  description: Take a payment
  name: Worldpay Payment API
  phrasing_intents:
  - id: payment
    intent: Pay with a card
    question: How do I take a card payment through Worldpay?
  phrasing_ops: 1
  slug: worldpay-payment-api
- baseURL: https://access.worldpay.com
  baseurl_source: declared
  description: The Payment lifecycle API from Worldpay — 6 operation(s) for payment lifecycle.
  name: Worldpay Payment lifecycle API
  phrasing_intents:
  - id: query
    intent: Check the state of an APM payment
    question: What is the current state of an APM payment and what action can I take on it?
  - id: confirmPaymentV2
    intent: Confirm an APM payment
    question: How do I confirm an APM payment for a smart button?
  - id: reverse
    intent: Reverse an APM payment
    question: How do I reverse the funds taken from a sale?
  - id: partialReverseV2
    intent: Partially reverse an APM payment
    question: Can I reverse only part of the funds taken from a sale?
  - id: settle
    intent: Settle an APM payment
    question: How do I settle an APM payment?
  - id: settleV2
    intent: Partially settle an APM payment
    question: Can I settle only part of the authorized funds on an APM payment?
  phrasing_ops: 6
  slug: worldpay-payment-lifecycle-api
- baseURL: https://access.worldpay.com
  baseurl_source: declared
  description: The Payment Pages API from Worldpay — 1 operation(s) for payment pages.
  name: Worldpay Payment Pages API
  phrasing_intents:
  - id: create
    intent: Create a hosted payment page
    question: How do I send a customer a link to pay a specific amount?
  phrasing_ops: 1
  slug: worldpay-payment-pages-api
- baseURL: https://access.worldpay.com
  baseurl_source: declared
  description: Create and maintain payout instruments.
  name: Worldpay Payout instruments API
  phrasing_intents:
  - id: createPayoutInstruments
    intent: Add a payout instrument to a party
    question: How do I add a bank account so I can pay out to a beneficiary?
  - id: getPayoutInstrument
    intent: View a payout instrument
    question: What account details are on a payout instrument?
  - id: updatePayoutInstruments
    intent: Update a payout instrument
    question: Can I change the account number on an existing payout instrument?
  phrasing_ops: 3
  slug: worldpay-payout-instruments-api
- baseURL: https://access.worldpay.com
  baseurl_source: declared
  description: The Payouts API from Worldpay — 4 operation(s) for payouts.
  name: Worldpay Payouts API
  phrasing_intents:
  - id: getPayoutsDetails
    intent: Get a payout's status and details
    question: Has my payout to a card been paid out yet?
  - id: queryPayouts
    intent: Find a payout by transaction reference
    question: Can I find a payout using my own transaction reference?
  - id: basicDisbursement
    intent: Pay funds to a card (standard)
    question: How do I pay money to a customer's card?
  - id: fastAccess
    intent: Pay funds to a card (Fast Access)
    question: Can I pay a customer's card faster with Fast Access?
  phrasing_ops: 4
  slug: worldpay-payouts-api
- baseURL: https://access.worldpay.com
  baseurl_source: declared
  description: The Query a payment API from Worldpay — 2 operation(s) for query a payment.
  name: Worldpay Query a payment API
  phrasing_intents:
  - id: eventQuery
    intent: Check a payment's status with its action link
    question: How do I check the status of a payment using the action link from my authorization?
  - id: eventRecovery
    intent: Recover a payment's status when the action link is lost
    question: What should I do if my authorization request timed out and I lost the payment action link?
  phrasing_ops: 2
  slug: worldpay-query-a-payment-api
- baseURL: https://access.worldpay.com
  baseurl_source: declared
  description: Make a single payout to an account using our Account Payouts endpoint.
  name: Worldpay Single payout API
  phrasing_intents:
  - id: PostPayout
    intent: Make a single payout to a customer
    question: How do I send money to a customer's bank account?
  phrasing_ops: 1
  slug: worldpay-single-payout-api
- baseURL: https://access.worldpay.com
  baseurl_source: declared
  description: The SplitPayments API from Worldpay — 3 operation(s) for splitpayments.
  name: Worldpay SplitPayments API
  phrasing_intents:
  - id: splitPayments
    intent: Split a payment between sellers
    question: How do I split a single payment between myself and my sellers?
  - id: fullCaptureFulfillments
    intent: Settle or refund a whole split payment
    question: How do I settle all line items of a split payment at once?
  - id: singItemCaptureFulfillments
    intent: Settle or refund one split payment line item
    question: Can I settle just one line item of a split payment?
  phrasing_ops: 3
  slug: worldpay-splitpayments-api
- baseURL: https://access.worldpay.com
  baseurl_source: declared
  description: A token representing a payment instrument.
  name: Worldpay Token API
  phrasing_intents:
  - id: createSecurityToken
    intent: Tokenize a card
    question: How do I tokenize a card so I never store the PAN?
  - id: getSecurityToken
    intent: Get a token's details
    question: What card details are stored in a token?
  - id: updateSecurityToken
    intent: Update a token
    question: Can I change the cardholder name on a token?
  - id: deleteSecurityToken
    intent: Delete a token
    question: How do I delete a token I no longer need?
  phrasing_ops: 4
  slug: worldpay-token-api
- baseURL: https://access.worldpay.com
  baseurl_source: declared
  description: The Update API from Worldpay — 3 operation(s) for update.
  name: Worldpay Update API
  phrasing_intents:
  - id: updatePayment
    intent: Report the outcome of a payment
    question: How do I tell FraudSight whether a payment went through?
  - id: updateFraud
    intent: Report a confirmed fraud case
    question: How do I flag a transaction as confirmed fraud?
  - id: updateChargeback
    intent: Report a chargeback
    question: How do I report a cardholder chargeback?
  phrasing_ops: 3
  slug: worldpay-update-api
- baseURL: https://access.worldpay.com
  baseurl_source: declared
  description: The Verifications API from Worldpay — 3 operation(s) for verifications.
  name: Worldpay Verifications API
  phrasing_intents:
  - id: deviceDataInitialize
    intent: Collect device data for 3D Secure
    question: How do I fingerprint a shopper's device before 3D Secure authentication?
  - id: authenticate
    intent: Authenticate a shopper with 3D Secure
    question: How do I challenge a cardholder to prove they are the cardholder?
  - id: verify
    intent: Verify a 3D Secure challenge response
    question: How do I confirm the outcome of a challenged 3D Secure authentication?
  phrasing_ops: 3
  slug: worldpay-verifications-api
- baseURL: https://access.worldpay.com
  baseurl_source: declared
  description: The VerifiedTokens API from Worldpay — 2 operation(s) for verifiedtokens.
  name: Worldpay VerifiedTokens API
  phrasing_intents:
  - id: cardonfile
    intent: Create a card-on-file verified token
    question: How do I store a card so the customer can pay with it again later?
  - id: onetime
    intent: Create a one-time verified token
    question: Can I create a verified token for a single one-click purchase?
  phrasing_ops: 2
  slug: worldpay-verifiedtokens-api
- baseURL: https://try.access.worldpay.com
  baseurl_source: declared
  description: The Accounts API from Worldpay, for accounts.
  name: Worldpay Accounts API
  phrasing_intents:
  - id: ReceiveTransferRequest
    intent: Transfer funds between accounts
    question: How do I move money from one of my accounts to another?
  - id: ReceiveTransferRequestForAccount
    intent: Get one account's details
    question: What are the details of a single account number?
  - id: ReceiveTransferRequest
    intent: List my accounts
    question: Which accounts do I have access to?
  - id: GetStatements
    intent: Query account statement items
    question: What transactions happened on an account between two dates?
  phrasing_ops: 4
  slug: worldpay-accounts-api
- baseURL: https://try.access.worldpay.com
  baseurl_source: declared
  description: The Card Payments API from Worldpay, for card payments.
  name: Worldpay Card Payments API
  phrasing_intents:
  - id: authorize
    intent: Take a card payment
    question: How do I take an online card payment from a shopper?
  - id: recurring
    intent: Take a repeat card payment
    question: How do I charge a customer's card again for a repeat payment without them present?
  phrasing_ops: 2
  slug: worldpay-card-payments-api
- baseURL: https://try.access.worldpay.com
  baseurl_source: declared
  description: The Foreign Exchange API from Worldpay, for foreign exchange.
  name: Worldpay Foreign Exchange API
  phrasing_intents:
  - id: getFXrates
    intent: Get a currency exchange rate
    question: What is the exchange rate for a particular payment method?
  - id: postFXquote
    intent: Lock an FX rate for a currency pair
    question: How do I lock a fixed exchange rate for a payment?
  - id: getFXquote
    intent: Retrieve an FX quote
    question: Can I look up an FX quote I already created?
  - id: postContract
    intent: Lock a forward foreign exchange rate
    question: How do I lock a FX rate for a future payout in a different currency?
  - id: putContract
    intent: Activate or cancel a forward FX contract
    question: How do I activate a locked FX contract?
  - id: addMarkup
    intent: Add a markup to an FX rate
    question: How do I add a margin to my FX rates?
  - id: getMarkup
    intent: Get a Multi-Currency Pricing markup
    question: What markup is applied to my FX rates as an MCP customer?
  phrasing_ops: 7
  slug: worldpay-foreign-exchange-api
- baseURL: https://try.access.worldpay.com
  baseurl_source: declared
  description: The Manage Payments API from Worldpay, for manage payments.
  name: Worldpay Manage Payments API
  phrasing_intents:
  - id: settle
    intent: Settle a payment for its full amount
    question: How do I collect all the funds from a customer's authorized payment?
  - id: partialSettlement
    intent: Settle a payment for a partial amount
    question: Can I collect only part of a customer's authorized funds?
  - id: refund
    intent: Refund a settled payment in full
    question: How do I refund the full amount of a settled payment?
  - id: partialRefund
    intent: Refund part of a settled payment
    question: Can I refund only part of a settled payment?
  - id: cancel
    intent: Cancel a full authorization
    question: Can I cancel an authorized payment that I'm not going to settle?
  - id: partialCancel
    intent: Cancel part of an authorization
    question: Can I cancel only part of an authorized amount?
  - id: increaseAuthorize
    intent: Increase an estimated authorization
    question: Can I raise the amount of an estimated authorization?
  - id: reversal
    intent: Reverse a sale
    question: How do I reverse a sale that was submitted too soon?
  phrasing_ops: 15
  slug: worldpay-manage-payments-api
- baseURL: https://try.access.worldpay.com
  baseurl_source: declared
  description: The Payment Queries API from Worldpay, for payment queries.
  name: Worldpay Payment Queries API
  phrasing_intents:
  - id: queryByDateRange
    intent: Query payments in a date range
    question: How do I find all payments made between two dates?
  - id: retrieveByPaymentId
    intent: Retrieve a payment by ID
    question: How do I look up one payment by its payment ID?
  - id: queryArchivedPayments
    intent: Find a payment in the historical archive
    question: How do I find a payment that was processed before 25 June 2024?
  phrasing_ops: 3
  slug: worldpay-payment-queries-api
artifact_total: 210
asyncapis:
- description: ''
  name: Worldpay Webhooks
  slug: worldpay-webhooks
collections:
- collection_type: open
  name: 3DS 3DS actions API
  slug: open-worldpay-3ds-actions-api
- collection_type: open
  name: 3DS 3DS actions Accounts API
  slug: open-worldpay-accounts-api
- collection_type: open
  name: 3DS 3DS actions AchVerifications API
  slug: open-worldpay-achverifications-api
- collection_type: open
  name: 3DS 3DS actions ApmPayments API
  slug: open-worldpay-apmpayments-api
- collection_type: open
  name: 3DS 3DS actions Balance accounts API
  slug: open-worldpay-balance-accounts-api
- collection_type: open
  name: 3DS 3DS actions Batch payout API
  slug: open-worldpay-batch-payout-api
- collection_type: open
  name: 3DS 3DS actions Beneficial owners API
  slug: open-worldpay-beneficial-owners-api
- collection_type: open
  name: 3DS 3DS actions CardPayments API
  slug: open-worldpay-cardpayments-api
- collection_type: open
  name: 3DS 3DS actions CardVerifications API
  slug: open-worldpay-cardverifications-api
- collection_type: open
  name: 3DS 3DS actions Exemptions API
  slug: open-worldpay-exemptions-api
- collection_type: open
  name: 3DS 3DS actions ForeignExchange API
  slug: open-worldpay-foreignexchange-api
- collection_type: open
  name: 3DS 3DS actions Fraudsight API
  slug: open-worldpay-fraudsight-api
- collection_type: open
  name: 3DS 3DS actions Get payouts API
  slug: open-worldpay-get-payouts-api
- collection_type: open
  name: 3DS 3DS actions Get payouts by Payout Request ID API
  slug: open-worldpay-get-payouts-by-payout-request-id-api
- collection_type: open
  name: 3DS 3DS actions Identity verification API
  slug: open-worldpay-identity-verification-api
- collection_type: open
  name: 3DS 3DS actions Manage payments API
  slug: open-worldpay-manage-payments-api
- collection_type: open
  name: 3DS 3DS actions MoneyTransfers API
  slug: open-worldpay-moneytransfers-api
- collection_type: open
  name: 3DS 3DS actions Network token API
  slug: open-worldpay-network-token-api
- collection_type: open
  name: 3DS 3DS actions Operational API
  slug: open-worldpay-operational-api
- collection_type: open
  name: 3DS 3DS actions Parties API
  slug: open-worldpay-parties-api
- collection_type: open
  name: 3DS 3DS actions Payment API
  slug: open-worldpay-payment-api
- collection_type: open
  name: 3DS 3DS actions Payment lifecycle API
  slug: open-worldpay-payment-lifecycle-api
- collection_type: open
  name: 3DS 3DS actions Payment Pages API
  slug: open-worldpay-payment-pages-api
- collection_type: open
  name: 3DS 3DS actions PaymentQueries API
  slug: open-worldpay-paymentqueries-api
- collection_type: open
  name: 3DS 3DS actions Payout instruments API
  slug: open-worldpay-payout-instruments-api
- collection_type: open
  name: 3DS 3DS actions Payouts API
  slug: open-worldpay-payouts-api
- collection_type: open
  name: 3DS 3DS actions Query a payment API
  slug: open-worldpay-query-a-payment-api
- collection_type: open
  name: 3DS 3DS actions Single payout API
  slug: open-worldpay-single-payout-api
- collection_type: open
  name: 3DS 3DS actions SplitPayments API
  slug: open-worldpay-splitpayments-api
- collection_type: open
  name: 3DS 3DS actions Token API
  slug: open-worldpay-token-api
- collection_type: open
  name: 3DS 3DS actions Update API
  slug: open-worldpay-update-api
- collection_type: open
  name: 3DS 3DS actions Verifications API
  slug: open-worldpay-verifications-api
- collection_type: open
  name: 3DS 3DS actions VerifiedTokens API
  slug: open-worldpay-verifiedtokens-api
common:
- group: design
  href: https://artifacts.apis.io/worldpay/rules/worldpay-rules.yml
  title: ''
  type: Spectral
  url: rules/worldpay-rules.yml
- group: design
  href: https://artifacts.apis.io/worldpay/json-ld/worldpay-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/worldpay-context.jsonld
- group: design
  href: https://artifacts.apis.io/worldpay/vocabulary/worldpay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/worldpay-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/worldpay/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/worldpay/asyncapi/worldpay-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/worldpay-webhooks.yml
- group: design
  href: https://artifacts.apis.io/worldpay/data-model/worldpay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/worldpay-data-model.yml
- group: design
  href: https://artifacts.apis.io/worldpay/conventions/worldpay-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/worldpay-conventions.yml
- group: design
  href: https://artifacts.apis.io/worldpay/conventions/worldpay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/worldpay-conventions.yml
- group: auth
  href: https://artifacts.apis.io/worldpay/security/worldpay-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/worldpay-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/worldpay/errors/worldpay-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/worldpay-problem-types.yml
- group: design
  href: https://artifacts.apis.io/worldpay/conformance/worldpay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/worldpay-conformance.yml
- group: other
  href: https://artifacts.apis.io/worldpay/overlays/worldpay-3ds-actions-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/worldpay-3ds-actions-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/worldpay/llms/worldpay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/worldpay-llms.txt
- group: other
  href: https://artifacts.apis.io/worldpay/a2a/worldpay-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/worldpay-a2a.yml
- group: agent
  href: https://artifacts.apis.io/worldpay/well-known/worldpay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/worldpay-well-known.yml
- group: other
  href: https://artifacts.apis.io/worldpay/hosts/worldpay-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/worldpay-hosts.yml
- group: build
  href: https://artifacts.apis.io/worldpay/integrations/worldpay-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/worldpay-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/worldpay/vendors/worldpay-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/worldpay-vendors.yml
- group: build
  href: https://artifacts.apis.io/worldpay/packages/worldpay-packages.yml
  title: ''
  type: Packages
  url: packages/worldpay-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.worldpay.com/policies/en
- group: company
  title: ''
  type: Newsroom
  url: https://www.worldpay.com/en-AE/news
- group: auth
  href: https://artifacts.apis.io/worldpay/security/worldpay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/worldpay-vulnerability-disclosure.yml
- group: company
  title: ''
  type: Blog
  url: https://www.worldpay.com/en/insights
- group: commercial
  title: ''
  type: Pricing
  url: https://go.worldpay.com/pricing
- group: company
  title: ''
  type: Website
  url: https://www.worldpay.com/
- group: other
  href: https://artifacts.apis.io/worldpay/capabilities/worldpay-capability-edges.yml
  title: Worldpay Business Capability Map
  type: X-CapabilityMap
  url: capabilities/worldpay-capability-edges.yml
- group: operate
  title: ''
  type: Support
  url: https://docs.worldpay.com/support
- group: agent
  title: ''
  type: MCPServer
  url: https://docs.worldpay.com/access/products/ai/mcp
- group: build
  title: ''
  type: SDKs
  url: https://docs.worldpay.com/access/products/sdks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.worldpay.com/terms-of-use
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.worldpay.com/access/products/get-started
- group: agent
  href: https://artifacts.apis.io/worldpay/agentic-access/worldpay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/worldpay-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/worldpay/security/worldpay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/worldpay-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/worldpay/authentication/worldpay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/worldpay-authentication.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.worldpay.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.worldpay.com/
- group: start
  title: ''
  type: Signup
  url: https://docs.worldpay.com/access/products/card-payments/v5/get-started
- group: auth
  title: ''
  type: Authentication
  url: https://docs.worldpay.com/access/products/reference/api-principles
- group: operate
  title: ''
  type: Status
  url: https://status.access.worldpay.com/
- group: operate
  title: ''
  type: Status
  url: https://status.worldpay.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.worldpay.com/access/products/releases
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Worldpay
- group: commercial
  href: https://artifacts.apis.io/worldpay/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/worldpay/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/worldpay/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: commercial
  href: https://artifacts.apis.io/worldpay/terms/worldpay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/worldpay-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/worldpay/data-license/worldpay-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/worldpay-data-license.yml
coverage:
  checked: '2026-12-24'
  detail: OpenAPI specifications are behind authentication on docs.worldpay.com.
  evidence:
  - status: 200
    url: https://docs.worldpay.com/access/products/3ds/openapi
  reason: auth-required
  state: gated
created: '2026-06-13'
description: Worldpay is a global payment processing platform (part of FIS) offering REST APIs for payment acceptance, transaction management, tokenization, recurring billing, fraud prevention, and global acquiring services. It supports card payments, digital wallets, alternative payment methods, payouts, foreign exchange, and hosted payment pages across more than 146 countries.
finops:
- has_sources: true
  method: derived
  name: Finops
  primary_unit: transaction
  service_category: ''
  slug: finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/worldpay.png
json_schemas:
- name: authenticationFailed
  property_count: 7
  slug: worldpay-3-ds-authenticate-200-response-authentication-failed
- name: authenticated (Cartes Bancaires)
  property_count: 7
  slug: worldpay-3-ds-authenticate-200-response-cartes-bancaires
- name: authenticated
  property_count: 7
  slug: worldpay-3-ds-authenticate-200-response
- name: challenged
  property_count: 5
  slug: worldpay-3-ds-authenticate-challenged-200-response
- name: 3DS_authenticate
  property_count: 6
  slug: worldpay-3-ds-authenticate
- name: 3DS_verify
  property_count: 3
  slug: worldpay-3-ds-verify
- name: AccountByEntityResponse
  property_count: 3
  slug: worldpay-account-by-entity-response
- name: Matched name inquiry and declined CVC (not verified result)
  property_count: 5
  slug: worldpay-account-name-inquiry-response-with-outcome-not-verified
- name: Card unsupported for name inquiry and not verified result
  property_count: 5
  slug: worldpay-account-name-inquiry-response-with-outcome-not-verified-with-refusal-code
- name: Matched name inquiry including risk factors (verified result)
  property_count: 3
  slug: worldpay-account-name-inquiry-response-with-risk-factors
- name: AccountResponse
  property_count: 2
  slug: worldpay-account-response
- name: ApmPaymentRequestV2
  property_count: 4
  slug: worldpay-apm-payment-request-v2
- name: ApmPaymentResourceNoActions
  property_count: 5
  slug: worldpay-apm-payment-resource-no-actions
- name: ApmPaymentResourceNoActionsSettlement
  property_count: 5
  slug: worldpay-apm-payment-resource-no-actions-settlement
- name: ApmPaymentResourceQuery
  property_count: 4
  slug: worldpay-apm-payment-resource-query
- name: ApmPaymentResourceWithRedirectV2
  property_count: 8
  slug: worldpay-apm-payment-resource-with-redirect-v2
- name: BalanceAccount
  property_count: 11
  slug: worldpay-balance-account
- name: BankAccount
  property_count: 16
  slug: worldpay-bank-account
- name: BeneficialOwners
  property_count: 15
  slug: worldpay-beneficial-owners
- name: BrowsePartiesPage
  property_count: 2
  slug: worldpay-browse-parties-page
- name: Card
  property_count: 9
  slug: worldpay-card
- name: ChallengeResponse201
  property_count: 2
  slug: worldpay-challenge-response201
- name: ChallengeResponse202
  property_count: 0
  slug: worldpay-challenge-response202
- name: Company
  property_count: 26
  slug: worldpay-company
- name: customerInitiatedTransaction
  property_count: 13
  slug: worldpay-customer-initiated-transaction
- name: DeactivateParty
  property_count: 4
  slug: worldpay-deactivate-party
- name: DeviceDataRequest
  property_count: 1
  slug: worldpay-device-data-request
- name: DeviceDataResponse201
  property_count: 2
  slug: worldpay-device-data-response201
- name: DeviceDataResponse202
  property_count: 2
  slug: worldpay-device-data-response202
- name: exemptions_assessment_200_response
  property_count: 4
  slug: worldpay-exemptions-assessment-200-response
- name: exemptions_assessment
  property_count: 7
  slug: worldpay-exemptions-assessment
- name: ExternalGetMarkupResponse
  property_count: 5
  slug: worldpay-external-get-markup-response
- name: ExternalPostContractResponse
  property_count: 7
  slug: worldpay-external-post-contract-response
- name: ExternalPostQuoteResponse
  property_count: 3
  slug: worldpay-external-post-quote-response
- name: ExternalStatementResponseV2
  property_count: 7
  slug: worldpay-external-statement-response-v2
- name: fraudsight_assess_200_response
  property_count: 6
  slug: worldpay-fraudsight-assess-200-response
- name: fraudsight_assess
  property_count: 8
  slug: worldpay-fraudsight-assess
- name: fraudsight_updateChargeback
  property_count: 8
  slug: worldpay-fraudsight-update-chargeback
- name: fraudsight_updateFraud
  property_count: 8
  slug: worldpay-fraudsight-update-fraud
- name: fraudsight_updatePayment
  property_count: 9
  slug: worldpay-fraudsight-update-payment
- name: FulfillmentsRequest
  property_count: 4
  slug: worldpay-fulfillments-request
- name: FulfillmentsResponse
  property_count: 1
  slug: worldpay-fulfillments-response
- name: IdentityVerificationResponse
  property_count: 9
  slug: worldpay-identity-verification-response
- name: IdentityVerification
  property_count: 1
  slug: worldpay-identity-verification
- name: ItemFulfillmentsRequest
  property_count: 4
  slug: worldpay-item-fulfillments-request
- name: ItemFulfillmentsResponse
  property_count: 1
  slug: worldpay-item-fulfillments-response
- name: merchantInitiatedTransaction
  property_count: 10
  slug: worldpay-merchant-initiated-transaction
- name: moneyTransfers_pushToCard_201_response
  property_count: 3
  slug: worldpay-money-transfers-push-to-card-201-response
- name: moneyTransfers_pushToCard
  property_count: 3
  slug: worldpay-money-transfers-push-to-card
- name: moneyTransfers_query_200_response
  property_count: 3
  slug: worldpay-money-transfers-query-200-response
- name: paymentInstrument
  property_count: 10
  slug: worldpay-payment-instrument-card-details
- name: PaymentRequest
  property_count: 5
  slug: worldpay-payment-request
- name: payments_authorize_201_refusal_mit
  property_count: 10
  slug: worldpay-payments-authorize-201-refusal-mit
- name: payments_authorize_201_refusal
  property_count: 11
  slug: worldpay-payments-authorize-201-refusal
- name: payments_authorize_201_response
  property_count: 11
  slug: worldpay-payments-authorize-201-response
- name: payments_events_200_response
  property_count: 1
  slug: worldpay-payments-events-200-response
- name: payments_events_recovery_200_response
  property_count: 1
  slug: worldpay-payments-events-recovery-200-response
- name: payments_increaseAuthorize_response
  property_count: 5
  slug: worldpay-payments-increase-authorize-response
- name: payments_partialRefund
  property_count: 4
  slug: worldpay-payments-partial-refund
- name: payments_partialSettle
  property_count: 8
  slug: worldpay-payments-partial-settle
- name: payments_refund
  property_count: 2
  slug: worldpay-payments-refund
- name: PaymentsResponse201
  property_count: 2
  slug: worldpay-payments-response201
- name: PaymentsResponse202
  property_count: 2
  slug: worldpay-payments-response202
- name: payments_sentForSettlement_201_response
  property_count: 10
  slug: worldpay-payments-sent-for-settlement-201-response
- name: payments_settle
  property_count: 7
  slug: worldpay-payments-settle
- name: payouts_basicDisbursement_201_response
  property_count: 3
  slug: worldpay-payouts-basic-disbursement-201-response
- name: payouts_basicDisbursement
  property_count: 3
  slug: worldpay-payouts-basic-disbursement
- name: payouts_fastAccess_201_response
  property_count: 4
  slug: worldpay-payouts-fast-access-201-response
- name: payouts_fastAccess
  property_count: 3
  slug: worldpay-payouts-fast-access
- name: payouts_payouts_200_response
  property_count: 3
  slug: worldpay-payouts-payouts-200-response
- name: payouts_query_200_response
  property_count: 3
  slug: worldpay-payouts-query-200-response
- name: Person
  property_count: 25
  slug: worldpay-person
- name: postCreateContractItems
  property_count: 6
  slug: worldpay-post-create-contract-items
- name: postCreateQuoteItems
  property_count: 4
  slug: worldpay-post-create-quote-items
- name: pq_querybydaterange_200_response
  property_count: 2
  slug: worldpay-pq-querybydaterange-200-response
- name: pq_querybypaymentid_200_response
  property_count: 15
  slug: worldpay-pq-querybypaymentid-200-response
- name: pq_queryhistoricalpayments_200_response
  property_count: 2
  slug: worldpay-pq-queryhistoricalpayments-200-response
- name: putMarkupRequestItems
  property_count: 3
  slug: worldpay-put-markup-request-items
- name: QueryEventsResponse
  property_count: 2
  slug: worldpay-query-events-response
- name: ReactivateParty
  property_count: 2
  slug: worldpay-reactivate-party
- name: response200
  property_count: 9
  slug: worldpay-response200
- name: riskFactors
  property_count: 0
  slug: worldpay-risk-factors
- name: SoleTrader
  property_count: 25
  slug: worldpay-sole-trader
- name: SplitRequest
  property_count: 6
  slug: worldpay-split-request
- name: SplitResponse
  property_count: 2
  slug: worldpay-split-response
- name: SuccessfulCreateTransactionResponse
  property_count: 2
  slug: worldpay-successful-create-transaction-response
- name: token_creation
  property_count: 6
  slug: worldpay-token-creation
- name: tokens_network_cryptograms_200_response
  property_count: 2
  slug: worldpay-tokens-network-cryptograms-200-response
- name: tokens_network_cryptograms
  property_count: 1
  slug: worldpay-tokens-network-cryptograms
- name: tokens_network_provision_200_response
  property_count: 5
  slug: worldpay-tokens-network-provision-200-response
- name: tokens_network_provision
  property_count: 2
  slug: worldpay-tokens-network-provision
- name: tokens_network_query_200_response
  property_count: 4
  slug: worldpay-tokens-network-query-200-response
- name: tokens_token_200_response
  property_count: 8
  slug: worldpay-tokens-token-200-response
- name: tokens_token_201_response
  property_count: 8
  slug: worldpay-tokens-token-201-response
- name: tokens_token
  property_count: 12
  slug: worldpay-tokens-token
- name: Transaction
  property_count: 19
  slug: worldpay-transaction
- name: TransferRequest
  property_count: 5
  slug: worldpay-transfer-request
- name: TransferResponse
  property_count: 0
  slug: worldpay-transfer-response
- name: UpdateBalanceAccountRequest
  property_count: 11
  slug: worldpay-update-balance-account-request
- name: verifications_ach_201_response
  property_count: 3
  slug: worldpay-verifications-ach-201-response
- name: verifications_ach
  property_count: 3
  slug: worldpay-verifications-ach
- name: verifiedTokens_cardOnFile_request
  property_count: 7
  slug: worldpay-verified-tokens-card-on-file-request
- name: verifiedTokens_cardOnFile_response
  property_count: 1
  slug: worldpay-verified-tokens-card-on-file-response
- name: verifiedTokens_oneTime_200_response
  property_count: 1
  slug: worldpay-verified-tokens-one-time-200-response
- name: verifiedTokens_oneTime_201_response
  property_count: 1
  slug: worldpay-verified-tokens-one-time-201-response
- name: verifiedTokens_oneTime_206_response
  property_count: 1
  slug: worldpay-verified-tokens-one-time-206-response
- name: Wallet
  property_count: 7
  slug: worldpay-wallet
- name: WP.FXT.SinglePayoutApi.Domain.PayoutBatch.V2.Models.BatchIdentifier
  property_count: 2
  slug: worldpay-wp-fxt-single-payout-api-domain-payout-batch-v2-models-batch-identifier
- name: WP.FXT.SinglePayoutApi.Domain.PayoutBatch.V2.Models.PayoutBatchRequest
  property_count: 3
  slug: worldpay-wp-fxt-single-payout-api-domain-payout-batch-v2-models-payout-batch-request
- name: WP.FXT.SinglePayoutApi.Domain.PayoutBatch.V2.Models.PayoutBatchUniqueIdAndUbrV3
  property_count: 2
  slug: worldpay-wp-fxt-single-payout-api-domain-payout-batch-v2-models-payout-batch-unique-id-and-ubr-v3
- name: WP.FXT.SinglePayoutApi.Domain.PayoutItemSearch.V3.Models.GetOriginalItemResponse
  property_count: 2
  slug: worldpay-wp-fxt-single-payout-api-domain-payout-item-search-v3-models-get-original-item-response
- name: WP.FXT.SinglePayoutApi.Domain.PayoutItemSearch.V3.Models.OriginalItem
  property_count: 22
  slug: worldpay-wp-fxt-single-payout-api-domain-payout-item-search-v3-models-original-item
- name: WP.FXT.SinglePayoutApi.Domain.Payout.V3.Models.IndividualPayout
  property_count: 4
  slug: worldpay-wp-fxt-single-payout-api-domain-payout-v3-models-individual-payout
- name: WP.FXT.SinglePayoutApi.Domain.Payout.V3.Models.SuccessResponseV3
  property_count: 3
  slug: worldpay-wp-fxt-single-payout-api-domain-payout-v3-models-success-response-v3
jsonld:
- class_count: 120
  name: Worldpay Context
  property_count: 135
  slug: worldpay-context
layout: provider
mcp_servers:
- description: ''
  name: Worldpay MCP Server
  slug: mcp
modified: '2026-10-06'
name: Worldpay
nav: Providers
network: true
overview: 'Worldpay publishes 20 API contracts, indexed on the [APIs.io](https://apis.io/) network as 45 APIs, including Events API, 3DS actions API, AchVerifications API, and 42 more. Tagged areas include Payments, Payment Processing, Payment Gateway, Tokenization, and Fraud Prevention.


  The Worldpay catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Worldpay''s developer surface includes engineering blog, pricing, support, getting-started guide, authentication, documentation, signup flow, and 40 more developer resources.'
plans:
- name: Plans
  plan_count: 6
  slug: plans
- name: Worldpay Plans Pricing
  plan_count: 0
  slug: worldpay-plans-pricing
- name: Worldpay Price Estimates
  plan_count: 0
  slug: worldpay-price-estimates
random_paper: 2
rate_limits:
- limit_count: 1
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Worldpay API Rules
  rule_count: 56
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 18
  slug: worldpay-rules
score:
  band: strong
  composite: 62.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 19.5
      score: 32.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.46
  coverage:
    artifact_dirs: 42
    catalog_earned: 88.8
    catalog_earned_first_party: 20.0
    catalog_gap: 26.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 12.3
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 71.6
    developer_ergonomics: 52.9
    discoverability: 80.4
    operational_transparency: 54.8
  previous_composite: 50.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 97.1
      derived: 0
      marker_coverage: 0.0
      total: 34
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 32.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/worldpay/worldpay-2026-08-17T130436.png
security:
- kind: authentication
  name: Worldpay Authentication
  slug: worldpay-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Worldpay Domain Security
  slug: worldpay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Worldpay Vulnerability Disclosure
  slug: worldpay-vulnerability-disclosure
  summary_line: Hackerone
skill_count: 5
skills:
- name: worldpay-create-and-view-party
  slug: worldpay-create-and-view-party
  url: https://artifacts.apis.io/worldpay/skills/worldpay-create-and-view-party.md
- name: worldpay-manage-payments-refund
  slug: worldpay-manage-payments-refund
  url: https://artifacts.apis.io/worldpay/skills/worldpay-manage-payments-refund.md
- name: worldpay-payout-create-and-retrieve
  slug: worldpay-payout-create-and-retrieve
  url: https://artifacts.apis.io/worldpay/skills/worldpay-payout-create-and-retrieve.md
- name: worldpay-settle-apm-payment
  slug: worldpay-settle-apm-payment
  url: https://artifacts.apis.io/worldpay/skills/worldpay-settle-apm-payment.md
- name: worldpay-transfer-funds-between-accounts
  slug: worldpay-transfer-funds-between-accounts
  url: https://artifacts.apis.io/worldpay/skills/worldpay-transfer-funds-between-accounts.md
slug: worldpay
tags:
- Payments
- Payment Processing
- Payment Gateway
- Tokenization
- Fraud Prevention
- Recurring Billing
- Payouts
- Foreign Exchange
- Financial Services
- Fintech
website: https://www.worldpay.com/
---
