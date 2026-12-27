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
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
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
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 126
  human_in_the_loop: 11
  name: Checkout.com Agentic Access
  operation_count: 219
  slug: checkout-com-agentic-access
  summary_line: 219 operations · 126 acting · 11 human-in-the-loop
api_count: 1
apis:
- description: Process card and alternative payment methods with full lifecycle support including authorization, capture, void, refund.
  name: Checkout.com Payments API
  slug: checkoutcom-payments-api
- description: Send payouts to cards, bank accounts and wallets.
  name: Checkout.com Payouts API
  slug: checkoutcom-payouts-api
- description: Hosted Flow component and payment sessions for SCA-ready payment workflows.
  name: Checkout.com Payment Sessions & Flow API
  slug: checkoutcom-payment-sessions-flow-api
- description: Generate shareable payment links and hosted payment pages.
  name: Checkout.com Payment Links & Hosted Payments API
  slug: checkoutcom-payment-links-hosted-payments-api
- description: Issue physical and virtual cards with spending controls.
  name: Checkout.com Issuing API
  slug: checkoutcom-issuing-api
- description: Tokenize and store payment credentials as instruments.
  name: Checkout.com Tokenization & Instruments API
  slug: checkoutcom-tokenization-instruments-api
- description: Manage chargebacks, disputes, AML screening and identity verification.
  name: Checkout.com Disputes & Risk API
  slug: checkoutcom-disputes-risk-api
- description: Foreign exchange rate services for multi-currency processing.
  name: Checkout.com Forex API
  slug: checkoutcom-forex-api
- description: Provision and process payments through Apple Pay and Google Pay.
  name: Checkout.com Apple Pay & Google Pay API
  slug: checkoutcom-apple-pay-google-pay-api
- description: Provision and manage network tokens for higher authorization rates.
  name: Checkout.com Network Tokens API
  slug: checkoutcom-network-tokens-api
- description: Move funds between balances and entities on the platform.
  name: Checkout.com Transfers & Balances API
  slug: checkoutcom-transfers-balances-api
- description: Transaction reporting, reconciliation, and financial action exports.
  name: Checkout.com Reporting & Financial Actions API
  slug: checkoutcom-reporting-financial-actions-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: The Customers API from Checkout.com — 2 operation(s) for customers.
  name: Checkout.com Customers API
  phrasing_intents:
  - id: createCustomer
    intent: Create a customer object
    question: How do I store a customer's details so I can reuse them in future payments?
  - id: getCustomerDetails
    intent: Get a customer's details and instruments
    question: What payment instruments are linked to a customer?
  - id: updateCustomerDetails
    intent: Update a customer's details and instruments
    question: How do I change a customer's email or phone number?
  - id: deleteCustomer
    intent: Delete a customer and their instruments
    question: How do I remove a customer and all of their linked payment instruments?
  phrasing_ops: 4
  slug: checkout-com-customers-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: The Instruments API from Checkout.com — 2 operation(s) for instruments.
  name: Checkout.com Instruments API
  phrasing_intents:
  - id: createAnInstrument
    intent: Create a payment instrument
    question: Can I store a card or bank account to make future payments?
  - id: getInstrumentDetails
    intent: Get a saved card or bank account
    question: How do I see the details of a card I saved?
  - id: updateInstrument
    intent: Update a saved card or bank account
    question: Can I change the details of a card I already saved?
  - id: deleteInstrument
    intent: Delete a saved card or bank account
    question: How do I remove a card from a customer's saved instruments?
  - id: getBankAccountFields
    intent: See the bank account fields needed for a currency
    question: What bank account fields are required to create a bank account instrument in the Netherlands?
  phrasing_ops: 5
  slug: checkout-com-instruments-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: The Payments API from Checkout.com — 5 operation(s) for payments.
  name: Checkout.com Payments API
  phrasing_intents:
  - id: requestAPaymentOrPayout
    intent: Send a payment or payout
    question: How do I send a customer a payment or payout?
  - id: getPaymentsList
    intent: Find a payment by reference
    question: How do I find a payment using the order reference I sent?
  - id: getPaymentDetails
    intent: Get a payment's details
    question: What are the details of a specific payment?
  - id: getPaymentActions
    intent: List a payment's actions
    question: What actions have been taken on a payment?
  - id: incrementPaymentAuthorization
    intent: Increase a payment's authorization
    question: How do I authorize more money on a payment?
  - id: cancelAPayment
    intent: Cancel a scheduled retry
    question: How do I cancel a scheduled retry on a payment?
  - id: captureAPayment
    intent: Capture a payment
    question: How do I capture a payment?
  - id: refundAPayment
    intent: Refund a payment
    question: How do I refund a customer's payment?
  phrasing_ops: 11
  slug: checkout-com-payments-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: The Tokens API from Checkout.com — 2 operation(s) for tokens.
  name: Checkout.com Tokens API
  phrasing_intents:
  - id: requestAToken
    intent: Tokenize a card for payments
    question: How do I turn a card number into a token I can charge later?
  - id: getTokenMetadata
    intent: Check a token's status
    question: Is a token still usable or has it expired?
  phrasing_ops: 2
  slug: checkout-com-tokens-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: The Workflows API from Checkout.com — 2 operation(s) for workflows.
  name: Checkout.com Workflows API
  phrasing_intents:
  - id: getAllWorkflows
    intent: List workflows
    question: What workflows are set up in my Checkout.com account?
  - id: addWorkflow
    intent: Create a workflow
    question: How do I create a new workflow that runs when a payment fails?
  - id: getWorkflow
    intent: Get a workflow
    question: What conditions and actions does a particular workflow have?
  - id: removeWorkflow
    intent: Delete a workflow
    question: How do I delete a workflow so it stops running?
  - id: patchWorkflow
    intent: Update a workflow
    question: Can I rename an existing workflow or change its conditions?
  - id: addWorkflowAction
    intent: Add an action to a workflow
    question: How do I add a new action to an existing workflow?
  - id: updateWorkflowAction
    intent: Update a workflow action
    question: Can I change the settings of an action already in a workflow?
  - id: removeWorkflowAction
    intent: Remove an action from a workflow
    question: How do I remove an action from a workflow?
  phrasing_ops: 21
  slug: checkout-com-workflows-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: Create an access token to begin using our APIs.
  name: Checkout.com Access API
  phrasing_intents:
  - id: requestAnAccessToken
    intent: Request an access token
    question: How do I get an access token for the Checkout.com API?
  phrasing_ops: 1
  slug: checkout-com-access-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: Verify your users' addresses by checking their address documents.
  name: Checkout.com Address Document Verification API
  phrasing_intents:
  - id: create_address_document_verification
    intent: Start an address document verification
    question: How do I verify an applicant's address with a utility bill or bank statement?
  - id: retrieve_address_document_verification
    intent: Get an address document verification
    question: What is the status of an address verification?
  - id: anonymize_address_document_verification
    intent: Remove personal data from an address verification
    question: How do I delete the personal data from an address verification?
  - id: create_address_document_verification_attempt
    intent: Upload an address document for verification
    question: How do I upload a utility bill as proof of address?
  - id: list_attempts_address_document_verification
    intent: List attempts of an address document verification
    question: Which attempts were made on an address document verification?
  - id: get_address_document_verification_attempt
    intent: Get one attempt on an address verification
    question: What did a single address document attempt contain?
  - id: get_address_document_verification_attempt_assets
    intent: Download the document from an address attempt
    question: How do I download the address document image from an attempt?
  - id: pdf_address_document_verification
    intent: Download an address verification report as PDF
    question: How do I get the PDF report for an approved or declined address verification?
  phrasing_ops: 8
  slug: checkout-com-address-document-verification-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: '<span style="font-size: 12px; font-weight: 500; color: rgb(0, 0, 0); background-color: rgb(255, 176, 97); border-radius: 4px; padding: 2px 6px">Beta</span> Enable AI platforms to create scoped, single'
  name: Checkout.com Agentic Commerce Protocol API
  phrasing_intents:
  - id: delegatePayment
    intent: Create a delegated payment token
    question: How do I let a platform pay on a shopper's behalf with a spending limit?
  phrasing_ops: 1
  slug: checkout-com-agentic-commerce-protocol-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: The AML Screening API from Checkout.com — 2 operation(s) for aml screening.
  name: Checkout.com AML Screening API
  phrasing_intents:
  - id: create_aml_verification
    intent: Screen an applicant for sanctions
    question: How do I screen a customer against sanctions lists?
  - id: retrieve_aml_screening
    intent: Get an AML screening result
    question: What did the sanctions screening find for a customer?
  phrasing_ops: 2
  slug: checkout-com-aml-screening-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: Manage your Apple Pay certificates in order to process payments via Apple Pay.
  name: Checkout.com Apple Pay API
  phrasing_intents:
  - id: uploadApplePayCertificate
    intent: Upload an Apple Pay certificate
    question: How do I upload my Apple Pay payment processing certificate?
  - id: ApplePayEnrollMerchant
    intent: Enroll a domain in Apple Pay
    question: How do I enroll my domain in Apple Pay?
  - id: generateApplePaySigningRequest
    intent: Generate an Apple Pay certificate signing request
    question: How do I generate a certificate signing request for Apple Pay?
  phrasing_ops: 3
  slug: checkout-com-apple-pay-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: The Applicants API from Checkout.com — 3 operation(s) for applicants.
  name: Checkout.com Applicants API
  phrasing_intents:
  - id: create_applicant
    intent: Create an applicant profile
    question: How do I create a profile for a new applicant?
  - id: retrieve_applicant
    intent: Get an applicant profile
    question: What details are stored on an applicant profile?
  - id: update_applicant
    intent: Update an applicant profile
    question: Can I change the details on an existing applicant profile?
  - id: anonymize_applicant
    intent: Anonymize an applicant's personal data
    question: Can I remove the personal data from an applicant profile?
  phrasing_ops: 4
  slug: checkout-com-applicants-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: Send Bacs Direct Debit pre-notifications to payers ahead of collecting funds.
  name: Checkout.com Bacs Direct Debit API
  phrasing_intents:
  - id: sendBacsNotification
    intent: Send a BACS pre-notification
    question: How do I give a payer advance notice before collecting a BACS direct debit?
  phrasing_ops: 1
  slug: checkout-com-bacs-direct-debit-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: View the balances for sub-accounts in an entity, and retrieve the bank details used to top them up.
  name: Checkout.com Balances API
  phrasing_intents:
  - id: getEntityBalances
    intent: Get balances for all sub-accounts
    question: What balances does each sub-account of my entity hold?
  - id: getTopUpInstructions
    intent: Get bank details to top up a sub-account
    question: How do I top up a sub-account with a bank transfer?
  phrasing_ops: 2
  slug: checkout-com-balances-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: View and manage the business details of your SaaS seller sub-entities.
  name: Checkout.com Business details API
  phrasing_intents:
  - id: getSubEntitysBusinessDetails
    intent: Get a sub-entity's business details
    question: What company details are on file for one of my sub-entities?
  - id: putSubEntitysBusinessDetails
    intent: Submit a change to a sub-entity's business details
    question: How do I update the company details of a sub-entity?
  phrasing_ops: 2
  slug: checkout-com-business-details-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: The Card metadata API from Checkout.com — 1 operation(s) for card metadata.
  name: Checkout.com Card metadata API
  phrasing_intents:
  - id: requestCardMetadata
    intent: Get card metadata for a BIN or PAN
    question: Can I look up card metadata from a BIN or Primary Account Number?
  phrasing_ops: 1
  slug: checkout-com-card-metadata-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: Simulate transactions using a card on the sandbox environment.
  name: Checkout.com Card testing API
  slug: checkout-com-card-testing-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: Create a cardholder-specific access token for secure data access with our Card Issuing SDK for [Android](https://www.checkout.com/docs/developer-resources/sdks/card-issuing-android-sdk) or [iOS](https
  name: Checkout.com Cardholder access tokens API
  phrasing_intents:
  - id: requestCardholderAccessToken
    intent: Request an access token for a cardholder
    question: How do I get an access token for a cardholder's issuing card?
  phrasing_ops: 1
  slug: checkout-com-cardholder-access-tokens-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: Create new cardholders to issue cards to, and manage your existing cardholders.
  name: Checkout.com Cardholders API
  phrasing_intents:
  - id: createCardholder
    intent: Create a cardholder
    question: How do I create a cardholder to issue a card to later?
  - id: getCardholder
    intent: Get a cardholder's details
    question: What are the details of a cardholder I created?
  - id: updateCardholder
    intent: Update a cardholder's details
    question: Can I change a cardholder's name or email?
  - id: getCardholderCards
    intent: List a cardholder's issued cards
    question: Which cards have been issued to a cardholder?
  phrasing_ops: 4
  slug: checkout-com-cardholders-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: Issue new cards to your cardholders, and manage cards you've already issued.
  name: Checkout.com Cards API
  phrasing_intents:
  - id: createCard
    intent: Issue a new card to a cardholder
    question: How do I issue a new physical or virtual card to a cardholder?
  - id: getCard
    intent: Get an issued card's details
    question: What are the details of a card I issued previously?
  - id: updateCard
    intent: Update an issued card
    question: Can I suspend or reactivate a card after issuing it?
  - id: enrollCard
    intent: Enroll a card in 3D Secure
    question: How do I add 3D Secure to a card for stronger authentication?
  - id: updateCardEnrollmentDetails
    intent: Update a card's 3DS enrollment details
    question: Can I change the 3DS enrollment details of a card?
  - id: getCardEnrollmentDetails
    intent: Get a card's 3D Secure enrollment details
    question: Is a card enrolled in 3D Secure, and what details are stored?
  - id: activateCard
    intent: Activate a suspended or inactive card
    question: How do I reactivate a suspended card so it accepts authorizations?
  - id: getCardCredentials
    intent: Get an issued card's credentials
    question: Where do I get the card number, expiry and CVV for a card I issued?
  phrasing_ops: 11
  slug: checkout-com-cards-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: The Compliance requests API from Checkout.com — 1 operation(s) for compliance requests.
  name: Checkout.com Compliance requests API
  phrasing_intents:
  - id: ComplianceRequests_GetComplianceRequest
    intent: Get a compliance request
    question: What does a compliance request for a payment ask for?
  - id: ComplianceRequests_SubmitComplianceRequestResponse
    intent: Respond to a compliance request
    question: How do I answer a compliance request for a payment?
  phrasing_ops: 2
  slug: checkout-com-compliance-requests-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: Group multiple spending controls together and specify how to apply the combined outcome.
  name: Checkout.com Control groups API
  phrasing_intents:
  - id: createControlGroup
    intent: Create a control group on a target
    question: How do I cap spending on a card with a control group?
  - id: getControlGroupByTarget
    intent: List control groups on a target
    question: Which spending controls are applied to a card or control profile?
  - id: getControlGroup
    intent: Get a control group's details
    question: What controls are inside a control group I created?
  - id: deleteControlGroup
    intent: Remove a control group
    question: How do I remove a spending control group from a card?
  phrasing_ops: 4
  slug: checkout-com-control-groups-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: Creates a control profile and applies it to the specified target.
  name: Checkout.com Control profiles API
  phrasing_intents:
  - id: createControlProfile
    intent: Create an issuing control profile
    question: How do I create a new control profile for issuing cards?
  - id: getControlProfilesByTarget
    intent: List issuing control profiles
    question: Which control profiles exist for my issuing client?
  - id: getControlProfile
    intent: Get an issuing control profile
    question: What are the details of one issuing control profile?
  - id: updateControlProfile
    intent: Rename an issuing control profile
    question: Can I rename an existing issuing control profile?
  - id: deleteControlProfile
    intent: Remove an issuing control profile
    question: How do I delete an issuing control profile?
  - id: addTargetToControlProfile
    intent: Add a target to an issuing control profile
    question: How do I add a card to an existing issuing control profile?
  - id: removeTargetFromControlProfile
    intent: Remove a target from an issuing control profile
    question: How do I take a card off an issuing control profile?
  phrasing_ops: 7
  slug: checkout-com-control-profiles-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: Set spending controls to limit how much can be spent over a given period of time.
  name: Checkout.com Controls API
  phrasing_intents:
  - id: createControl
    intent: Apply a spending control to a card
    question: How do I cap how much a card can spend in a day?
  - id: getControlByTarget
    intent: List spending controls on a card
    question: Which spending controls are applied to a card?
  - id: getControl
    intent: Get a spending control
    question: What are the limits of a specific control?
  - id: updateControl
    intent: Update a spending control
    question: Can I raise the limit on an existing control?
  - id: deleteControl
    intent: Remove a spending control
    question: How do I remove a spending control from a card?
  phrasing_ops: 5
  slug: checkout-com-controls-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: The Digital cards API from Checkout.com — 1 operation(s) for digital cards.
  name: Checkout.com Digital cards API
  phrasing_intents:
  - id: getDigitalCard
    intent: Get a digital card's details
    question: What are the details of a digital card?
  phrasing_ops: 1
  slug: checkout-com-digital-cards-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: Keep track of and act on your open disputes (also known as chargebacks) to submit the best possible response.
  name: Checkout.com Disputes API
  phrasing_intents:
  - id: getDisputes
    intent: List chargeback disputes
    question: Which chargeback disputes have been opened against my business?
  - id: getDisputeDetails
    intent: Get a dispute's details
    question: What are the full details of a specific chargeback?
  - id: acceptDispute
    intent: Accept a chargeback
    question: Can I close a chargeback by accepting it?
  - id: provideDisputeEvidence
    intent: Add evidence to a dispute
    question: How do I upload proof of delivery for a chargeback?
  - id: getDisputeEvidence
    intent: List evidence submitted to a dispute
    question: What evidence has been submitted in response to a chargeback?
  - id: submitDisputeEvidence
    intent: Submit dispute evidence to the scheme
    question: Can I send the evidence I uploaded to the card scheme?
  - id: submitDisputeArbitrationEvidence
    intent: Submit arbitration evidence to the scheme
    question: How do I escalate a dispute to arbitration?
  - id: getDisputeSubmittedArbitrationEvidence
    intent: Get the arbitration evidence PDF
    question: Where can I download the PDF of the evidence I submitted to arbitration?
  phrasing_ops: 12
  slug: checkout-com-disputes-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: The Face Authentication API from Checkout.com — 6 operation(s) for face authentication.
  name: Checkout.com Face Authentication API
  phrasing_intents:
  - id: create_face_authentication
    intent: Start a face authentication for an applicant
    question: How do I start a face authentication for an applicant I've already verified?
  - id: retrieve_face_authentication
    intent: Get a face authentication
    question: What is the current status of a face authentication?
  - id: anonymize_face_authentication
    intent: Remove personal data from a face authentication
    question: How do I anonymize a face authentication so personal data is removed?
  - id: create_fav_attempt
    intent: Create an attempt for a face authentication
    question: How do I send an applicant a link to complete a face authentication?
  - id: list_fav_attempts
    intent: Get face authentication attempts
    question: What did the user try to do in a facial biometric authentication?
  - id: get_fav_attempt
    intent: Get one attempt for a face authentication
    question: What happened in a specific face authentication attempt?
  - id: get_face_authentication_attempt_assets
    intent: Get face images and videos from an attempt
    question: Where can I download the face images and videos captured in an attempt?
  phrasing_ops: 7
  slug: checkout-com-face-authentication-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: Returns all the processed financial actions associated with your given filter. The results are ordered by processing date in descending order (latest first).
  name: Checkout.com Financial actions API
  phrasing_intents:
  - id: getFinancialActions
    intent: List financial actions on a payment
    question: What financial actions have been taken on a payment?
  phrasing_ops: 1
  slug: checkout-com-financial-actions-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: A [Flow](https://www.checkout.com/docs/payments/accept-payments/accept-a-payment-on-your-website) payment session contains the information required to display relevant payment methods and handle the p
  name: Checkout.com Flow API
  phrasing_intents:
  - id: CreatePaymentSession
    intent: Request a payment session for Flow
    question: How do I start a payment session with Flow?
  - id: SubmitPaymentSession
    intent: Submit a payment attempt for a session
    question: How do I submit a payment after the shopper finishes Flow?
  - id: CreateAndSubmitPaymentSession
    intent: Create and submit a payment session in one call
    question: Can I create a payment session and submit the payment in a single request?
  phrasing_ops: 3
  slug: checkout-com-flow-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: Use the Forex API to access Checkout.com's foreign exchange (FX) services.
  name: Checkout.com Forex API
  phrasing_intents:
  - id: getFxRates
    intent: Get indicative FX rates for a product
    question: What is the indicative FX rate for a card payout from the US to the UK?
  phrasing_ops: 1
  slug: checkout-com-forex-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: The Forward API from Checkout.com — 4 operation(s) for forward.
  name: Checkout.com Forward API
  phrasing_intents:
  - id: forwardRequest
    intent: Forward a payment request to a third-party processor
    question: How do I send stored payment credentials to a third-party payment processor?
  - id: getForwardRequest
    intent: Get a forwarded request
    question: What happened to a forwarded request I sent earlier?
  - id: createSecret
    intent: Create a secret
    question: How do I store a plaintext secret?
  - id: listSecrets
    intent: List secrets
    question: Which secrets have I stored?
  - id: updateSecret
    intent: Update a secret
    question: How do I rotate a stored secret?
  - id: deleteSecret
    intent: Delete a secret
    question: How do I permanently delete a secret?
  phrasing_ops: 6
  slug: checkout-com-forward-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: Manage your domain enrollments to process payments via Google Pay.
  name: Checkout.com Google Pay API
  phrasing_intents:
  - id: GooglePayEnrollMerchant
    intent: Enroll an entity in Google Pay
    question: How do I enroll my merchant account in Google Pay?
  - id: GooglePayRegisterDomain
    intent: Register a web domain for Google Pay
    question: How do I add a website domain to Google Pay?
  - id: GooglePayGetRegisteredDomains
    intent: List Google Pay registered domains
    question: Which web domains are registered for my Google Pay entity?
  - id: GooglePayGetEnrollmentState
    intent: Check Google Pay enrollment state
    question: Is my entity enrolled in Google Pay yet?
  phrasing_ops: 4
  slug: checkout-com-google-pay-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: Create a Hosted Payments Page to accept and process payment details.
  name: Checkout.com Hosted Payments Page API
  phrasing_intents:
  - id: createAHostedPaymentsSession
    intent: Create a hosted payments page
    question: How do I send a customer to a hosted checkout page?
  - id: getHostedPaymentsPageDetails
    intent: Get a hosted payments page
    question: What status is a hosted payments page in?
  phrasing_ops: 2
  slug: checkout-com-hosted-payments-page-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: The ID Document Verification API from Checkout.com — 7 operation(s) for id document verification.
  name: Checkout.com ID Document Verification API
  phrasing_intents:
  - id: create_id_document_verification
    intent: Start an ID document verification for an applicant
    question: How do I verify an applicant's ID document?
  - id: retrieve_id_document_verification
    intent: Get an ID document verification
    question: What are the details of an ID document verification?
  - id: anonymize_id_document_verification
    intent: Remove personal data from an ID verification
    question: Can I wipe the personal data from an ID document verification?
  - id: create_id_document_verification_attempt
    intent: Upload a document for an ID verification
    question: How do I upload the front of an applicant's ID for verification?
  - id: list_attempts_id_document_verification
    intent: List attempts on an ID verification
    question: What attempts have been made on an ID document verification?
  - id: get_id_document_verification_attempt
    intent: Get one attempt on an ID verification
    question: What did an applicant submit in a single attempt at ID verification?
  - id: get_id_document_verification_attempt_assets
    intent: Download the images from an ID verification attempt
    question: Can I download the front and back images an applicant uploaded for ID verification?
  - id: pdf_id_document_verification
    intent: Download the PDF report for an ID verification
    question: Can I download the PDF report for an ID document verification?
  phrasing_ops: 8
  slug: checkout-com-id-document-verification-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: The Identity Verification API from Checkout.com — 8 operation(s) for identity verification.
  name: Checkout.com Identity Verification API
  phrasing_intents:
  - id: create_and_start_identity_verification
    intent: Create and start an IDV attempt
    question: How do I kick off an identity verification attempt for an applicant?
  - id: create_identity_verification
    intent: Create an identity verification
    question: How do I create an identity verification for an applicant?
  - id: retrieve_identity_verification
    intent: Get an identity verification
    question: What are the details of an identity verification?
  - id: anonymize_identity_verification
    intent: Anonymize an identity verification
    question: How do I remove personal data from an identity verification?
  - id: create_attempt
    intent: Start a new attempt on an IDV
    question: How do I start a new attempt on an existing identity verification?
  - id: list_attempts
    intent: List attempts on an identity verification
    question: What attempts have been made on an identity verification?
  - id: get_attempt
    intent: Get one attempt on an IDV
    question: What happened in a specific attempt on an identity verification?
  - id: get_identity_verification_attempt_assets
    intent: Get assets from an IDV attempt
    question: Where can I see the face images and documents captured in an IDV attempt?
  phrasing_ops: 9
  slug: checkout-com-identity-verification-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: '<span style="font-size: 12px; font-weight: 500; color: rgb(0, 0, 0); background-color: rgb(255, 176, 97); border-radius: 4px; padding: 2px 6px">Beta</span> Manage stock levels for each product variant'
  name: Checkout.com Inventory API
  phrasing_intents:
  - id: getInventoryLevels
    intent: Get a variant's stock levels
    question: How many units of a variant are on hand and sellable right now?
  - id: setInventoryLevels
    intent: Set a variant's stock levels
    question: How do I correct the physical stock count for a variant?
  - id: getInventoryProduct
    intent: Get a variant's product knowledge
    question: What title, description and price does a variant have?
  - id: setInventoryProduct
    intent: Set a variant's product knowledge
    question: How do I add a product image and price to a variant?
  - id: deleteInventoryProduct
    intent: Delete a variant's product knowledge
    question: How do I remove the product knowledge from a variant?
  - id: adjustInventory
    intent: Adjust a variant's stock
    question: How do I record that a batch of stock was damaged?
  - id: createInventoryIngestion
    intent: Submit a batch of stock and product changes
    question: How do I bulk update stock levels and product knowledge in one request?
  - id: getInventoryIngestion
    intent: Check a batch ingestion job
    question: Has my batch ingestion finished processing?
  phrasing_ops: 15
  slug: checkout-com-inventory-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: The Issuing disputes API from Checkout.com — 6 operation(s) for issuing disputes.
  name: Checkout.com Issuing disputes API
  phrasing_intents:
  - id: createDispute
    intent: Open a chargeback dispute on an issuing transaction
    question: How do I dispute a cardholder chargeback on an issuing transaction?
  - id: getDispute
    intent: Get an issuing chargeback dispute
    question: What is the status of a chargeback dispute I opened?
  - id: amendDispute
    intent: Amend an issuing dispute blocked by the DR team
    question: My dispute was blocked by the dispute resolution team — can I fix it?
  - id: cancelDispute
    intent: Cancel an issuing chargeback dispute
    question: Can I drop a chargeback dispute before it's processed?
  - id: escalateDispute
    intent: Escalate an issuing dispute to arbitration
    question: How do I escalate a card issuing dispute to pre-arbitration or arbitration?
  - id: submitDispute
    intent: Resubmit an issuing dispute after a rejection
    question: Can I resubmit a chargeback dispute that was rejected?
  phrasing_ops: 6
  slug: checkout-com-issuing-disputes-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: Provision network tokens and cryptograms.
  name: Checkout.com Network Tokens API
  phrasing_intents:
  - id: provisionNetworkToken
    intent: Provision a network token
    question: How do I turn a card into a network token?
  - id: getNetworkToken
    intent: Get a network token's details
    question: What card details are stored on a network token?
  - id: provisionCryptogram
    intent: Request a token cryptogram
    question: How do I get a cryptogram for a network token?
  - id: deleteNetworkToken
    intent: Permanently delete a network token
    question: How do I permanently delete a network token?
  phrasing_ops: 4
  slug: checkout-com-network-tokens-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: The Onboarding API from Checkout.com — 4 operation(s) for onboarding.
  name: Checkout.com Onboarding API
  phrasing_intents:
  - id: onboardEntity
    intent: Onboard a new entity
    question: How do I onboard a new business entity so it can accept payments?
  - id: getEntityDetails
    intent: Get an entity's details
    question: What are the full details of a particular entity?
  - id: updateEntityDetails
    intent: Update an entity's details
    question: Can I update the details of an existing entity?
  - id: listEntityRequirements
    intent: List pending requirements for an entity
    question: What requirements does an entity still need to resolve?
  - id: getEntityRequirement
    intent: Get one requirement for an entity
    question: What does a specific requirement ask for?
  - id: resolveEntityRequirement
    intent: Submit a response to a requirement
    question: How do I submit proof to clear a requirement?
  phrasing_ops: 6
  slug: checkout-com-onboarding-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: Endpoints for driving entity state in sandbox environments. These endpoints are sandbox-only and return 404 in production. Use them to simulate status transitions and requirements-due scenarios when t
  name: Checkout.com Onboarding Simulator API
  phrasing_intents:
  - id: postSimulateEntitiesByEntityIdRequirementsDue
    intent: Mark onboarding requirements as due
    question: How do I mark a specific requirement as due on an entity?
  - id: postSimulateEntitiesByEntityIdScenariosByScenarioId
    intent: Run a pre-defined onboarding scenario
    question: How do I trigger a pre-defined onboarding scenario?
  - id: postSimulateEntitiesByEntityIdStatus
    intent: Force an entity into a status
    question: How do I force an entity into a specific status?
  - id: getSimulateRequirementsDue
    intent: List requirements that can be set as due
    question: Which requirement fields can I mark as due on an entity?
  - id: getSimulateScenarios
    intent: List pre-defined onboarding scenarios
    question: What scenarios are available for an entity?
  phrasing_ops: 5
  slug: checkout-com-onboarding-simulator-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: The Out-of-band authentication simulator API from Checkout.com — 1 operation(s) for out-of-band authentication simulator.
  name: Checkout.com Out-of-band authentication simulator API
  phrasing_intents:
  - id: simulateOobAuthentication
    intent: Simulate an out-of-band authentication request
    question: How do I test a cardholder's out-of-band authentication flow?
  phrasing_ops: 1
  slug: checkout-com-out-of-band-authentication-simulator-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: The Payment Context API from Checkout.com — 2 operation(s) for payment context.
  name: Checkout.com Payment Context API
  phrasing_intents:
  - id: requestAPaymentContext
    intent: Request a payment context
    question: How do I request a payment context for a customer's payment?
  - id: getPaymentContext
    intent: Get a payment context
    question: What are the details of a payment context?
  phrasing_ops: 2
  slug: checkout-com-payment-context-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: Manage bank account payment instruments for your sub-entities.
  name: Checkout.com Payment instruments API
  phrasing_intents:
  - id: getPlatformsPaymentInstrument
    intent: Get a sub-entity's payout payment instrument
    question: What bank account is set up as the payout instrument for a sub-entity?
  - id: updatePlatformsPaymentInstrument
    intent: Set a sub-entity's payout instrument as default
    question: How do I make a bank account the default payout destination for a sub-entity?
  - id: addPlatformsPaymentInstrument
    intent: Add a bank account as a payout instrument
    question: How do I add a new bank account so a sub-entity can be paid out to it?
  - id: queryPlatformsPaymentInstruments
    intent: List a sub-entity's payout instruments
    question: Which bank accounts are ready to receive payouts for a sub-entity?
  phrasing_ops: 4
  slug: checkout-com-payment-instruments-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: Create a Payment Link to accept and process payment details.
  name: Checkout.com Payment Links API
  phrasing_intents:
  - id: createAPaymentLinkSession
    intent: Create a payment link
    question: How do I create a link a customer can pay through?
  - id: getPaymentLinkDetails
    intent: Get a payment link's status
    question: Has a payment link been paid yet?
  phrasing_ops: 2
  slug: checkout-com-payment-links-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: The Payment Methods API from Checkout.com — 1 operation(s) for payment methods.
  name: Checkout.com Payment Methods API
  phrasing_intents:
  - id: getPaymentMethods
    intent: List payment methods for a processing channel
    question: Which card and digital wallet payment methods can I accept on a processing channel?
  phrasing_ops: 1
  slug: checkout-com-payment-methods-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: The Payment Setup API enables you to simplify the management of complex payment flows that cover multiple payment methods. For more information, see [Accept a payment using the Payment Setup API](http
  name: Checkout.com Payment Setups API
  phrasing_intents:
  - id: createAPaymentSetup
    intent: Create a payment setup
    question: How do I create a payment setup for a customer's basket?
  - id: updateAPaymentSetup
    intent: Update a payment setup
    question: Can I change the amount on a payment setup after it's created?
  - id: getAPaymentSetup
    intent: Get a payment setup
    question: What payment methods are available on a payment setup?
  - id: confirmAPaymentSetup
    intent: Confirm a payment setup
    question: How do I confirm a payment setup with a specific payment method?
  phrasing_ops: 4
  slug: checkout-com-payment-setups-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: View and manage payout schedules for your sub-entities.
  name: Checkout.com Payout schedules API
  phrasing_intents:
  - id: getSubEntitysPayoutSchedule
    intent: Get a sub-entity's payout schedule
    question: When do my sub-entities get paid out?
  - id: putSubEntitysPayoutSchedule
    intent: Update a sub-entity's payout schedule
    question: Can I change when a sub-entity gets paid out?
  phrasing_ops: 2
  slug: checkout-com-payout-schedules-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: Manage all your sub-entities (also known as sub-merchants) through one integration, globally.
  name: Checkout.com Platforms API
  phrasing_intents:
  - id: onboardEntity
    intent: Onboard a sub-entity
    question: How do I onboard a new sub-entity so it can start using Checkout services?
  - id: getSubEntityMembers
    intent: List a sub-entity's invited members
    question: Who has been invited to a sub-entity through hosted onboarding?
  - id: reinviteSubEntityMembers
    intent: Re-send a hosted onboarding invitation
    question: How do I resend the onboarding invitation to a user of a sub-entity?
  - id: getEntityDetails
    intent: Get a sub-entity's details
    question: What are the full details of a sub-entity?
  - id: updateEntityDetails
    intent: Update a sub-entity's details
    question: How do I update the details of a sub-entity?
  - id: listEntityRequirements
    intent: List a sub-entity's pending requirements
    question: What requirements does a sub-entity still need to resolve?
  - id: getEntityRequirement
    intent: Get one requirement of a sub-entity
    question: What does a specific requirement ask for, and what does its JSON schema look like?
  - id: resolveEntityRequirement
    intent: Submit a response to a requirement
    question: How do I submit a document to resolve a pending requirement?
  phrasing_ops: 14
  slug: checkout-com-platforms-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: Retrieve your reconciliation reports programmatically with the [Reports API](https://www.checkout.com/docs/reporting/reports-api).
  name: Checkout.com Reports API
  phrasing_intents:
  - id: getReports
    intent: List reports
    question: Which reports have been generated for my account?
  - id: getReportDetails
    intent: Get a report's details
    question: What are the details of a specific report?
  - id: getReportFile
    intent: Download a report file
    question: How do I download a file from a report?
  phrasing_ops: 3
  slug: checkout-com-reports-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: View and manage reserve rules for your sub-entities.
  name: Checkout.com Reserve rules API
  phrasing_intents:
  - id: getReserveRule
    intent: Get a reserve rule
    question: What does a specific reserve rule cover?
  - id: updateReserveRule
    intent: Update a reserve rule
    question: Can I change a reserve rule that has already been active?
  - id: addReserveRule
    intent: Add a reserve rule
    question: How do I start a rolling reserve for a sub-entity?
  - id: queryReserveRules
    intent: List reserve rules
    question: Which reserve rules apply to a sub-entity?
  phrasing_ops: 4
  slug: checkout-com-reserve-rules-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: Retrieve updated card details
  name: Checkout.com Standalone Account Updater API
  phrasing_intents:
  - id: RetrieveUpdatedCardDetails
    intent: Get updated card credentials
    question: How do I get the new card details for a cardholder's account?
  phrasing_ops: 1
  slug: checkout-com-standalone-account-updater-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: Use Standalone Sessions to authenticate transactions with 3D Secure (3DS) and comply with Strong Customer Authentication (SCA) requirements.
  name: Checkout.com Standalone API
  phrasing_intents:
  - id: createSession
    intent: Request a cardholder authentication session
    question: How do I authenticate a cardholder before charging them?
  - id: getSession
    intent: Get a session's details
    question: What is the status of a cardholder authentication session?
  - id: updateSession
    intent: Collect environment data for a session
    question: How do I send the browser and device data collected for a session?
  - id: completeSession
    intent: Post a session's callback response
    question: How do I send the callback response from the cardholder's browser back to the session?
  - id: updateSessionThreeDsMethodCompletion
    intent: Set the 3D Secure method completion
    question: How do I tell the issuer whether the 3D Secure method URL was loaded?
  phrasing_ops: 5
  slug: checkout-com-standalone-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: The Transactions API from Checkout.com — 2 operation(s) for transactions.
  name: Checkout.com Transactions API
  phrasing_intents:
  - id: getTransactions
    intent: List issuing card transactions
    question: What transactions have been made on my issuing card?
  - id: getTransactionById
    intent: Get an issuing card transaction
    question: How do I look up one issuing card transaction by ID?
  phrasing_ops: 2
  slug: checkout-com-transactions-api
- baseURL: https://api.checkout.com
  baseurl_source: declared
  description: Transfer funds while managing the entities to transfer money to recoup funds from a seller, return money from a refund or to make up the difference when running a promotion.
  name: Checkout.com Transfers API
  phrasing_intents:
  - id: createTransfer
    intent: Move funds from a source to a destination
    question: How do I send money from one of my accounts to another?
  - id: getTransferDetails
    intent: Get a transfer's details
    question: What are the details of a specific transfer?
  phrasing_ops: 2
  slug: checkout-com-transfers-api
artifact_total: 82
collections:
- collection_type: open
  name: Checkout.com Customers API
  slug: open-checkout-com-customers-api
- collection_type: open
  name: Checkout.com Customers Instruments API
  slug: open-checkout-com-instruments-api
- collection_type: open
  name: Checkout.com Customers Payments API
  slug: open-checkout-com-payments-api
- collection_type: open
  name: Checkout.com Customers Tokens API
  slug: open-checkout-com-tokens-api
- collection_type: open
  name: Checkout.com Customers Workflows API
  slug: open-checkout-com-workflows-api
- collection_type: open
  name: Checkout.com API
  slug: open-checkout-com
common:
- group: other
  href: https://artifacts.apis.io/checkout-com/capabilities/checkout-com-capability-edges.yml
  title: Checkout.com Business Capability Map
  type: CapabilityMap
  url: capabilities/checkout-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/checkout-com/agentic-access/checkout-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/checkout-com-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/checkout-com/security/checkout-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/checkout-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/checkout-com/security/checkout-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/checkout-com-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/checkout-com/authentication/checkout-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/checkout-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/checkout-com/scopes/checkout-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/checkout-com-scopes.yml
- group: start
  href: https://artifacts.apis.io/checkout-com/sandbox/checkout-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/checkout-com-sandbox.yml
- group: design
  href: https://artifacts.apis.io/checkout-com/conventions/checkout-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/checkout-com-conventions.yml
- group: build
  href: https://artifacts.apis.io/checkout-com/errors/checkout-com-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/checkout-com-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/checkout-com/components/checkout-com-components.yml
  title: ''
  type: Components
  url: components/checkout-com-components.yml
- group: design
  href: https://artifacts.apis.io/checkout-com/data-model/checkout-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/checkout-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/checkout-com/security/checkout-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/checkout-com-trust-center.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/checkout
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/checkout
- group: company
  title: ''
  type: Website
  url: https://www.checkout.com/
- group: commercial
  href: https://artifacts.apis.io/checkout-com/plans/checkout-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/checkout-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/checkout-com/rate-limits/checkout-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/checkout-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/checkout-com/finops/checkout-com-finops.yml
  title: ''
  type: FinOps
  url: finops/checkout-com-finops.yml
- group: build
  title: ''
  type: Integrations
  url: https://www.checkout.com/partners
- group: company
  title: ''
  type: Blog
  url: https://www.checkout.com/blog/rss.xml
- group: docs
  title: MCP Documentation
  type: MCPDocumentation
  url: https://www.checkout.com/docs/developer-resources/checkout-com-mcp-server
- group: other
  href: https://artifacts.apis.io/checkout-com/compliance/checkout-com-compliance.yml
  title: ''
  type: Attestations
  url: compliance/checkout-com-compliance.yml
created: '2026-05-08'
description: Checkout.com is a global payment processor offering card acquiring, alternative payments, fraud, and connected accounts via a single API. Direct integrations with Visa, Mastercard, and APMs.
finops:
- has_sources: true
  method: generated
  name: Checkout.com Finops
  primary_unit: ''
  service_category: Fintech
  slug: checkout-com-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/checkout-com.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.checkout.com over HTTP.
  name: Checkout.com MCP Server
  slug: checkout-com
modified: '2026-09-06'
name: Checkout.com
nav: Providers
network: true
overview: 'Checkout.com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 65 APIs, including Customers API, Instruments API, Payments API, and 62 more. Tagged areas include Fintech, Payments, Cards, Acquiring, and Cross-Border.


  The Checkout.com catalog on APIs.io includes 1 Spectral governance ruleset.


  Checkout.com''s developer surface includes authentication, sandbox, engineering blog, and 19 more developer resources.'
plans:
- name: Checkout.com Plans Pricing
  plan_count: 1
  slug: checkout-com-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: Checkout.com Rate Limits
  slug: checkout-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Checkout.com API Rules
  rule_count: 66
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 24
  slug: checkout-com-rules
scopes:
- name: Checkout.com Scopes
  scope_count: 3
  slug: checkout-com-scopes
  summary_line: 3 scopes · clientCredentials
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 19.5
      score: 31.0
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 36.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.62
  coverage:
    artifact_dirs: 25
    catalog_earned: 40.5
    catalog_earned_first_party: 0.0
    catalog_gap: 74.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 66.8
    developer_ergonomics: 30.2
    discoverability: 66.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 53
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 31.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/checkout-com/checkout-com-2026-06-20T174248.png
security:
- kind: authentication
  name: Checkout.com Authentication
  slug: checkout-com-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Checkout.com Domain Security
  slug: checkout-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Checkout.com Vulnerability Disclosure
  slug: checkout-com-vulnerability-disclosure
  summary_line: Bugcrowd
- kind: trust-center
  name: Checkout.com Trust Center
  slug: checkout-com-trust-center
  summary_line: PCI DSS, SOC 2, ISO 27001, GDPR
slug: checkout-com
tags:
- Fintech
- Payments
- Cards
- Acquiring
- Cross-Border
- Agentic Commerce
- Payment Processing
website: https://www.checkout.com/
---
