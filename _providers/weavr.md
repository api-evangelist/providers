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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: verified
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
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 70.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 175
  human_in_the_loop: 5
  name: Weavr Agentic Access
  operation_count: 238
  slug: weavr-agentic-access
  summary_line: 238 operations · 175 acting · 5 human-in-the-loop
api_count: 5
apis:
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: Acquire a token granting you access to perform sensitive operations on behalf of an identity.
  name: Weavr Access Token API
  phrasing_intents:
  - id: requestAccessToken
    intent: Get a delegated access token for an identity
    question: How do I act on behalf of an identity with delegated access?
  phrasing_ops: 1
  slug: weavr-access-token-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: Acquire and revoke access tokens.
  name: Weavr Access Tokens API
  phrasing_intents:
  - id: requestAccessToken
    intent: Exchange an auth token for an identity access token
    question: How do I get an access token for a specific identity?
  phrasing_ops: 1
  slug: weavr-access-tokens-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: The Accounts API from Weavr — 2 operation(s) for accounts.
  name: Weavr Accounts API
  phrasing_intents:
  - id: accounts_account_id_deposit
    intent: Simulate a deposit into an account by id
    question: How do I add test funds to a managed account in the sandbox?
  - id: accounts_deposit
    intent: Simulate an incoming wire using an IBAN
    question: Can I simulate an incoming wire transfer to an IBAN?
  phrasing_ops: 2
  slug: weavr-accounts-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: The Additional Factors API from Weavr — 2 operation(s) for additional factors.
  name: Weavr Additional Factors API
  phrasing_intents:
  - id: enrolDeviceUsingOtpStepOne
    intent: Start enrolling a device for one-time passwords
    question: How do I register a phone to get SMS codes?
  - id: enrolDeviceUsingOtpStepTwo
    intent: Confirm OTP device enrolment with a code
    question: Where do I enter the code to finish enrolling my phone?
  phrasing_ops: 2
  slug: weavr-additional-factors-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: Manage user authentication factors, including passwords and device-based factors (OTP and push).
  name: Weavr Authentication Factors API
  phrasing_intents:
  - id: passwordCreate
    intent: Create a password for a user
    question: How do I set an initial password for a specific user?
  - id: passwordUpdate
    intent: Change my password
    question: How do I change the password of the logged-in user?
  - id: passwordValidate
    intent: Check a password meets complexity rules
    question: What complexity checks does a password need to pass?
  - id: lostPasswordInitiate
    intent: Start a forgotten password reset
    question: What happens when a user forgets their password?
  - id: lostPasswordResume
    intent: Finish a forgotten password reset
    question: How does a user complete the reset after clicking the email link?
  - id: authFactorsGet
    intent: List my authentication factors
    question: Which authentication factors are enrolled for me?
  - id: enrolDeviceUsingOtpStepOne
    intent: Start enrolling a device for one-time passwords
    question: How do I enrol a phone for SMS one-time passwords?
  - id: enrolDeviceUsingOtpStepTwo
    intent: Confirm OTP device enrolment with a code
    question: Where do I submit the code to finish OTP enrolment?
  phrasing_ops: 10
  slug: weavr-authentication-factors-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: Verify the email of root users who act as authorised signatories of a Corporate or Consumer identity.
  name: Weavr Authorised Signatories API
  phrasing_intents:
  - id: corporateRootUserEmailVerificationCodeSend
    intent: Send an email code to a corporate's root user
    question: How do I start verifying the email of a corporate's root user?
  - id: corporateRootUserEmailVerify
    intent: Verify a corporate root user's email
    question: How does a corporate root user confirm their email with the code?
  - id: consumerRootUserEmailVerificationCodeSend
    intent: Send an email code to a consumer's root user
    question: How do I start verifying a consumer's email address?
  - id: consumerRootUserEmailVerify
    intent: Verify a consumer root user's email
    question: How does a consumer confirm their email with the code they got?
  phrasing_ops: 4
  slug: weavr-authorised-signatories-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: Corporate and Consumer identities can invite authorised users to access their account. Once on-boarded, authorised users can create and manage instruments and transactions on behalf of the identity th
  name: Weavr Authorised Users API
  phrasing_intents:
  - id: userCreate
    intent: Add an authorised user to my identity
    question: How do I add an authorised user to my corporate or consumer identity?
  - id: userDeactivate
    intent: Deactivate an authorised user on my identity
    question: How do I block an authorised user on my identity from logging in?
  - id: userInviteSend
    intent: Invite an authorised user on my identity to set a password
    question: How do I email an authorised user on my identity an invite to set their password?
  phrasing_ops: 3
  slug: weavr-authorised-users-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: 'Buyers can invite authorised users to access their account. Once on-boarded, authorised users can transact on behalf of the identity they are on-boarded with. Authorised users are typically employees '
  name: Weavr Buyer Authorised Users API
  phrasing_intents:
  - id: userCreate
    intent: Add an authorised user to my buyer
    question: How do I add a new team member to my buyer account?
  - id: usersGet
    intent: List my buyer's authorised users
    question: Who are the authorised users on my buyer account?
  - id: userGetById
    intent: Get one buyer user
    question: Can an admin look up a single buyer user by id?
  - id: userUpdate
    intent: Update a buyer user's details or roles
    question: Can I change a buyer user's roles or email address?
  - id: userActivate
    intent: Reactivate a buyer user
    question: How do I reactivate a buyer user who was deactivated?
  - id: userDeactivate
    intent: Deactivate a buyer user
    question: How do I stop a buyer user from logging in?
  - id: userInviteSend
    intent: Send a password-setup invite to a buyer user
    question: How does a new buyer user set up their password?
  - id: userInviteValidate
    intent: Check a buyer user's invite code is still valid
    question: Can I check whether a buyer user's invite has expired before they fill the form?
  phrasing_ops: 11
  slug: weavr-buyer-authorised-users-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: Buyers are identities representing a business Once on-boarded, Buyers can create payment runs and pay their suppliers in your application.
  name: Weavr Buyers API
  phrasing_intents:
  - id: buyerCreate
    intent: Onboard a new buyer business
    question: How do I register a business as a buyer for payment runs?
  - id: buyerGet
    intent: View my buyer's details
    question: Where can I see the business details of my buyer?
  - id: buyerUpdate
    intent: Change a buyer's currencies or admin
    question: Can I add a supported currency to my buyer?
  - id: buyerAdminUserEmailVerificationCodeSend
    intent: Send a code to verify the buyer admin's email
    question: How do I begin verifying a buyer admin's email address?
  - id: buyerAdminUserEmailVerify
    intent: Verify the buyer admin's email
    question: Where does the admin enter the emailed verification code?
  - id: buyerKybStart
    intent: Start KYB due diligence for a buyer
    question: What must a buyer do before creating payment runs?
  - id: buyerKybGet
    intent: Check a buyer's KYB status
    question: Has my buyer passed KYB yet?
  - id: buyerUpdateKyb
    intent: Update buyer details submitted for KYB
    question: Can I correct company details used in buyer due diligence?
  phrasing_ops: 8
  slug: weavr-buyers-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: Retrieve card payment activity, including authorisations, settlements, and related events.
  name: Weavr Card Payments API
  phrasing_intents:
  - id: cardPaymentsGet
    intent: List card payments
    question: Which card payments have been made on my cards?
  - id: cardPaymentGet
    intent: Get one card payment
    question: What happened across the lifecycle of a specific card payment?
  - id: cardPaymentEventsGet
    intent: List card payment events
    question: How do I see the authorisations, settlements and reversals behind a card payment?
  phrasing_ops: 3
  slug: weavr-card-payments-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: The Cards API from Weavr — 7 operation(s) for cards.
  name: Weavr Cards API
  phrasing_intents:
  - id: cards_card_id_expire
    intent: Simulate a card expiring
    question: In the sandbox, how do I make a managed card expire?
  - id: cards_card_id_about_to_expire
    intent: Simulate a card nearing expiry
    question: Can I simulate a card that is about to expire to test renewal flows?
  - id: cards_card_id_purchase
    intent: Simulate a card purchase by card id
    question: How do I test a card purchase in the sandbox using a card id?
  - id: cards_card_id_renew
    intent: Simulate renewing a card
    question: How do I simulate a managed card being renewed?
  - id: cards_card_id_merchant_refund
    intent: Simulate a merchant refund by card id
    question: Can I simulate a merchant refunding a purchase to a test card id?
  - id: cards_purchase
    intent: Simulate a card purchase by card number
    question: Can I simulate a purchase using the card number, CVV and expiry instead of an id?
  - id: cards_merchant_refund
    intent: Simulate a merchant refund by card number
    question: Can I simulate a merchant refund using the card number rather than the card id?
  phrasing_ops: 7
  slug: weavr-cards-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: Issue and verify confirmation challenges used to authorise lists of resources.
  name: Weavr Confirmation Challenges API
  phrasing_intents:
  - id: multipleSCAChallenge
    intent: Send an OTP to approve several transactions
    question: Can I approve a batch of sends with one code?
  - id: multipleSCAVerify
    intent: Verify a batch challenge with an OTP
    question: Where do I submit the code for a batch challenge?
  - id: multipleSCAChallengePush
    intent: Push a notification to approve several transactions
    question: Can a batch of transactions be approved by push?
  phrasing_ops: 3
  slug: weavr-confirmation-challenges-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: The Consumers API from Weavr — 3 operation(s) for consumers.
  name: Weavr Consumers API
  phrasing_intents:
  - id: consumerChargeFee
    intent: Charge a custom fee to a consumer
    question: How do I charge the logged-in consumer a predefined custom fee?
  - id: consumerCreate
    intent: Register a new consumer
    question: How do I onboard an individual as a consumer identity?
  - id: consumers_consumer_id_verify
    intent: Simulate full verification of a consumer
    question: In the sandbox, can I mark a consumer as fully verified?
  phrasing_ops: 3
  slug: weavr-consumers-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: The Corporates API from Weavr — 3 operation(s) for corporates.
  name: Weavr Corporates API
  phrasing_intents:
  - id: corporateChargeFee
    intent: Charge a custom fee to a corporate
    question: How do I charge a corporate a predefined fee?
  - id: corporateCreate
    intent: Register a corporate business customer
    question: How do I onboard a business customer?
  - id: corporates_corporate_id_verify
    intent: Simulate full verification of a corporate
    question: Can I skip KYB in the sandbox for testing?
  phrasing_ops: 3
  slug: weavr-corporates-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: Correspondent bank transfers allow financial institutions to initiate wire transfers on behalf of originators (third parties). These transfers comply with travel rule requirements by capturing and tra
  name: Weavr Correspondent Bank Transfers API
  phrasing_intents:
  - id: correspondentBankTransferCreate
    intent: Send a wire on behalf of an originator
    question: How do I send an outgoing wire for a correspondent banking client?
  - id: correspondentBankTransfersGet
    intent: List correspondent bank transfers
    question: Which correspondent wires have been sent?
  - id: correspondentBankTransferGet
    intent: Look up one correspondent transfer
    question: What is the status of a specific correspondent wire?
  - id: correspondentBankTransferCancel
    intent: Cancel a correspondent bank transfer
    question: Can a correspondent wire be cancelled before it goes out?
  - id: correspondentBankTransferConfirm
    intent: Confirm a correspondent bank transfer
    question: Does a correspondent transfer need confirming before it executes?
  phrasing_ops: 5
  slug: weavr-correspondent-bank-transfers-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: Manage customer profile data and KYC/KYB due diligence flows for corporates and consumers.
  name: Weavr Customer Data & Due Diligence API
  phrasing_intents:
  - id: corporateGet
    intent: View my corporate's details
    question: Where can I see the details of my corporate identity?
  - id: corporateUpdate
    intent: Update my corporate's details
    question: Which corporate details can I still change after KYB?
  - id: corporateKybStart
    intent: Start KYB for my corporate
    question: What does a corporate need before creating instruments?
  - id: corporateKybGet
    intent: Check my corporate's KYB status
    question: Has our business passed KYB verification?
  - id: consumerGet
    intent: View my consumer profile
    question: Where do I see my personal consumer details?
  - id: consumerUpdate
    intent: Update my consumer profile
    question: Can I change my occupation or address as a consumer?
  - id: consumerKycStart
    intent: Start KYC for a consumer
    question: How does a consumer begin identity verification?
  - id: consumerKycGet
    intent: Check my consumer KYC status
    question: Have I passed identity verification as a consumer?
  phrasing_ops: 8
  slug: weavr-customer-data-due-diligence-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: The Factors API from Weavr — 3 operation(s) for factors.
  name: Weavr Factors API
  phrasing_intents:
  - id: factors_credentials_id_challenges_challenge_id_verify_invalid
    intent: Simulate a failed challenge verification
    question: How do I test a challenge being answered wrongly?
  - id: factors_credentials_id_challenges_challenge_id_verify_expired
    intent: Simulate a challenge expiring
    question: Can I simulate a verification challenge timing out?
  - id: factors_credentials_id_challenges_challenge_id_verify_success
    intent: Simulate a successful challenge verification
    question: How do I simulate a user passing a verification challenge?
  phrasing_ops: 3
  slug: weavr-factors-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: The Fees API from Weavr — 4 operation(s) for fees.
  name: Weavr Fees API
  phrasing_intents:
  - id: chargeFee
    intent: Charge a custom fee to the logged-in identity
    question: How do I charge a predefined custom fee to whoever is logged in?
  - id: corporateChargeFee
    intent: Charge a custom fee to a corporate
    question: Can I charge a business customer a custom fee?
  - id: feesGet
    intent: List fees I have been charged
    question: Which fees have been charged to my instruments?
  - id: consumerChargeFee
    intent: Charge a custom fee to a consumer
    question: How do I charge a consumer a predefined fee?
  phrasing_ops: 4
  slug: weavr-fees-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: Incoming wire transfers received from external bank accounts to managed accounts with IBANs.
  name: Weavr Incoming Wire Transfers API
  phrasing_intents:
  - id: incomingWireTransfersGet
    intent: List incoming wire transfers
    question: Which wire transfers have I received?
  - id: incomingWireTransferGet
    intent: Get one incoming wire transfer
    question: What are the details of a specific wire I received?
  phrasing_ops: 2
  slug: weavr-incoming-wire-transfers-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: Institutions supported by Embedded Payment Run.
  name: Weavr Institutions API
  phrasing_intents:
  - id: getInstitutions
    intent: List banks supported for funding payment runs
    question: Which banks can fund a payment run?
  phrasing_ops: 1
  slug: weavr-institutions-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: The Linked Accounts API from Weavr — 11 operation(s) for linked accounts.
  name: Weavr Linked Accounts API
  phrasing_intents:
  - id: linkedAccountCreate
    intent: Add an external bank account as a linked account
    question: How do I link an external bank or PSP account to my identity?
  - id: linkedAccountsGet
    intent: List the linked bank accounts on my identity
    question: Which external bank accounts have I linked to my Weavr identity?
  - id: linkedAccountGet
    intent: Get one linked account by id
    question: What are the details of a specific linked account on my identity?
  - id: linkedAccountUpdate
    intent: Rename or retag a linked account
    question: Can I change the friendly name or tag on a linked account?
  - id: linkedAccountRemove
    intent: Permanently remove a linked account
    question: How do I permanently remove a linked account from my identity?
  - id: linkedAccountBlock
    intent: Temporarily block a linked account
    question: Can I temporarily block a linked bank account without deleting it?
  - id: linkedAccountUnblock
    intent: Unblock a linked account
    question: How do I re-enable a linked account I previously blocked?
  - id: linkedAccountVerificationsGet
    intent: List verifications for a linked account
    question: Has my linked account passed its verification checks?
  phrasing_ops: 14
  slug: weavr-linked-accounts-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: The Manage API from Weavr — 7 operation(s) for manage.
  name: Weavr Manage API
  phrasing_intents:
  - id: bulks
    intent: List bulk processes
    question: Which bulk processes have I submitted?
  - id: bulkId
    intent: Get one bulk process
    question: What is the progress of a specific bulk process?
  - id: bulkIdOperations
    intent: List the operations inside a bulk process
    question: Which individual operations in a bulk job failed?
  - id: bulkIdExecute
    intent: Start executing a bulk process
    question: How do I launch a bulk process I submitted?
  - id: bulkIdPause
    intent: Pause a running bulk process
    question: Can I pause a bulk job that is currently running?
  - id: bulkIdResume
    intent: Resume a paused bulk process
    question: How do I resume a bulk job I paused?
  - id: bulkIdCancel
    intent: Cancel a bulk process
    question: How do I stop a running or paused bulk job for good?
  phrasing_ops: 7
  slug: weavr-manage-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: 'Managed Accounts are a type of financial instrument offered by Weavr. They hold funds for their owner, and can be upgraded to IBANs so as to receive and send funds to instruments outside of the Weavr '
  name: Weavr Managed Accounts API
  phrasing_intents:
  - id: managedAccountGet
    intent: Get a managed account
    question: What are the details and balance of one managed account?
  - id: managedAccountUpdate
    intent: Update a managed account's name or balance alert
    question: Can I set a low balance threshold alert on a managed account?
  - id: managedAccountStatement
    intent: Get a statement for a managed account
    question: How do I pull a statement of transactions for a managed account?
  - id: managedAccountsGet
    intent: List my managed accounts
    question: Which managed accounts do I hold?
  - id: managedAccountCreate
    intent: Open a new managed account
    question: How do I open a new managed account for a consumer or corporate?
  - id: managedAccountsIBANUpgrade
    intent: Assign an IBAN to a managed account
    question: How do I enable a managed account to send and receive wire transfers?
  - id: managedAccountIBANGet
    intent: Get a managed account's IBAN details
    question: What is the IBAN for my managed account?
  - id: managedAccountBlock
    intent: Temporarily block a managed account
    question: Can I freeze a managed account temporarily?
  phrasing_ops: 13
  slug: weavr-managed-accounts-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: Managed Cards are a type of financial instrument offered by Weavr. Cards created in prepaid mode have their own balance, whereas those created in debit mode tap into the balance of their parent Manage
  name: Weavr Managed Cards API
  phrasing_intents:
  - id: managedCardGet
    intent: Look up a managed card's details
    question: What details can I see for a single Weavr managed card?
  - id: managedCardUpdate
    intent: Update a managed card's details
    question: Can I change the name printed on a card after it is issued?
  - id: managedCardRenewalTypeUpdate
    intent: Change how a card renews
    question: Can I stop a card from auto-renewing when it expires?
  - id: managedCardRemove
    intent: Permanently destroy a managed card
    question: Is removing a card reversible, unlike blocking it?
  - id: managedCardBlock
    intent: Temporarily block a managed card
    question: How do I freeze a card without destroying it?
  - id: managedCardUnblock
    intent: Unblock a managed card
    question: Can I unfreeze a card that a user blocked?
  - id: managedCardSpendRulesGet
    intent: View a card's spend rules
    question: What spending limits are set on this card?
  - id: managedCardSpendRulesCreate
    intent: Set spend rules on a card
    question: Can I cap the maximum amount of a single card transaction?
  phrasing_ops: 25
  slug: weavr-managed-cards-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: The Operations API from Weavr — 9 operation(s) for operations.
  name: Weavr Operations API
  phrasing_intents:
  - id: bulksManagedCardSpendRulesUpdate
    intent: Update spend rules on many cards in a bulk job
    question: Can I change spend rules for many managed cards at once?
  - id: bulksTransferCreate
    intent: Create many internal transfers in one bulk job
    question: How do I submit a batch of transfers between my own instruments?
  - id: bulksUserCreate
    intent: Create many authorised users in one bulk job
    question: Can I onboard many authorised users in one request?
  - id: bulksUserInviteSend
    intent: Send invites to many users in one bulk job
    question: Can I send invitations to many authorised users at once?
  - id: bulksManagedCardBlock
    intent: Block many cards in one bulk job
    question: How do I block a whole batch of managed cards at once?
  - id: bulksManagedCardUnblock
    intent: Unblock many cards in one bulk job
    question: How do I unblock a batch of managed cards together?
  - id: bulksManagedCardRemove
    intent: Remove many cards in one bulk job
    question: Can I permanently remove many managed cards at once?
  - id: bulksSendCreate
    intent: Create many sends to other identities in one bulk job
    question: How do I send funds to many other identities in one batch?
  phrasing_ops: 9
  slug: weavr-operations-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: The Outgoing Wire Transfer transaction is used to transfer funds from managed accounts to an external bank account.
  name: Weavr Outgoing Wire Transfers API
  phrasing_intents:
  - id: outgoingWireTransferCreate
    intent: Send money to an external bank by wire
    question: How do I pay an external bank account from a managed account?
  - id: outgoingWireTransfersGet
    intent: List outgoing wire transfers
    question: Which outgoing wire transfers have I sent?
  - id: outgoingWireTransferGet
    intent: Get one outgoing wire transfer
    question: What is the status of a specific outgoing wire transfer?
  - id: outgoingWireTransferUpdateBeneficiaryName
    intent: Correct the payee name on a pending wire
    question: Can I fix the beneficiary name on a wire that failed name verification?
  - id: outgoingWireTransferPaymentConfirmation
    intent: Download a payment confirmation PDF for a wire
    question: Can I get proof of payment for a completed outgoing wire transfer?
  - id: outgoingWireTransferSingleCancel
    intent: Cancel an outgoing wire transfer
    question: How do I cancel a wire transfer I just created?
  - id: outgoingWireTransferConfirm
    intent: Confirm a pending outgoing wire transfer
    question: How do I confirm an outgoing wire transfer that is awaiting confirmation?
  - id: outgoingWireTransferSCAChallenge
    intent: Send a one-time code to approve a wire (legacy)
    question: Can I get an SMS one-time password to approve an outgoing wire with the older endpoint?
  phrasing_ops: 10
  slug: weavr-outgoing-wire-transfers-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: The Passwords API from Weavr — 5 operation(s) for passwords.
  name: Weavr Passwords API
  phrasing_intents:
  - id: passwordCreate
    intent: Create a password for a user
    question: How do I give a specific user their first password?
  - id: passwordUpdate
    intent: Change my password
    question: How do I change the password I'm logged in with?
  - id: passwordValidate
    intent: Check a password meets complexity rules
    question: Will this password pass the complexity checks?
  - id: lostPasswordInitiate
    intent: Start a forgotten password reset
    question: What happens if I forget my password?
  - id: lostPasswordResume
    intent: Finish a forgotten password reset
    question: How do I complete a password reset from the emailed link?
  phrasing_ops: 5
  slug: weavr-passwords-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: A Payment run contains a list of supplier payments. A Payment run can be - created by a user with a `CREATOR` role - confirmed by a user with a `CONTROLLER` role - funded by a user with a `CONTROLLER`
  name: Weavr Payment runs API
  phrasing_intents:
  - id: postPaymentRun
    intent: Create a payment run to pay suppliers
    question: How do I batch several supplier payments together?
  - id: getPaymentRuns
    intent: List payment runs
    question: Which payment runs does my buyer have?
  - id: getPaymentRunsId
    intent: Look up one payment run
    question: What state is a particular payment run in?
  - id: putPaymentRunsId
    intent: Update payments in a pending run
    question: Can I edit payments before a run is confirmed?
  - id: postPaymentRunsIdConfirm
    intent: Confirm a payment run for execution
    question: Who can approve a payment run so it executes?
  - id: getPaymentRunsIdFund
    intent: Get funding instructions for a payment run
    question: How do I fund a payment run from a linked bank account?
  - id: postPaymentRunsIdCancel
    intent: Cancel a whole payment run
    question: In which states can a payment run still be cancelled?
  - id: putCancelPaymentRunPayment
    intent: Cancel individual payments in a run
    question: Can I drop one supplier payment without cancelling the run?
  phrasing_ops: 10
  slug: weavr-payment-runs-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: The Roles API from Weavr — 1 operation(s) for roles.
  name: Weavr Roles API
  phrasing_intents:
  - id: rolesGet
    intent: List the roles I can assign to users
    question: Which user roles are available on my tenant?
  phrasing_ops: 1
  slug: weavr-roles-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: The Send transaction is used to send funds between managed accounts and managed cards belonging to different identities.
  name: Weavr Sends API
  phrasing_intents:
  - id: sendCreate
    intent: Send funds to another identity
    question: How do I move money to a different corporate's account or card?
  - id: sendsGet
    intent: List send transactions
    question: Which sends have I made to other identities?
  - id: sendGet
    intent: Look up one send transaction
    question: What is the status of a particular send?
  - id: sendSingleCancel
    intent: Cancel a send transaction
    question: Can I cancel a send before it executes?
  - id: sendSCAChallenge
    intent: Text a one-time password to verify a send
    question: How does the older per-send OTP challenge work?
  - id: sendSCAVerify
    intent: Verify a send with its one-time password
    question: Where do I enter the OTP to approve one send?
  - id: sendSCAChallengePush
    intent: Push a notification to verify a send
    question: Can I approve a send with a push notification?
  phrasing_ops: 7
  slug: weavr-sends-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: Register and manage the lifecycle of users that can access an identity, including authorised users invited by a Corporate or Consumer root user.
  name: Weavr Setup API
  phrasing_intents:
  - id: userCreate
    intent: Register a new authorised user
    question: How do I add a colleague as a user on our Weavr account?
  - id: usersGet
    intent: List users on my identity
    question: Which users belong to my corporate account?
  - id: userGetById
    intent: Look up one user
    question: Where do I see a single user's profile and roles?
  - id: userUpdate
    intent: Update a user's details
    question: Can I change a user's mobile number or roles?
  - id: userIdentities
    intent: List identities linked to my login
    question: Which identities can my token access?
  - id: userInviteSend
    intent: Invite a user to set up a password
    question: How does a newly created user get access to log in?
  - id: userInviteValidate
    intent: Check whether a user invite is still valid
    question: Can I check an invite code is valid before showing the sign-up form?
  - id: userInviteConsume
    intent: Accept an invite and set a password
    question: How does an invited user set their password?
  phrasing_ops: 13
  slug: weavr-setup-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: Sign users in using passwords, biometrics, or third-party auth providers.
  name: Weavr Sign-in API
  phrasing_intents:
  - id: loginWithPassword
    intent: Sign in with email and password
    question: How does a user log in with their password?
  - id: loginViaBiometrics
    intent: Sign in using biometrics
    question: Can users log in with their fingerprint or face instead of a password?
  - id: logout
    intent: Log out and end my session
    question: How do I end the current session?
  phrasing_ops: 3
  slug: weavr-sign-in-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: Simulators enable you to trigger processes in Sandbox that in Production are triggered from an external action rather than from your application. this way you can test scenarios that otherwise you wou
  name: Weavr Simulator API
  phrasing_intents:
  - id: postFundPaymentRunGroup
    intent: Simulate funding a payment run group
    question: In the sandbox, how do I simulate funding a payment run from a linked account?
  - id: postLinkedAccounts
    intent: Simulate linking a bank account via open banking
    question: How do I create a test linked account for a buyer through open banking?
  - id: postSimulateLinkedAccountFundVerification
    intent: Simulate a test funding check on a linked account
    question: Can I simulate the control check funding transaction for a linked account?
  - id: verifyBuyerKyb
    intent: Simulate KYB approval for a buyer
    question: How do I pass a buyer's KYB due diligence in the sandbox?
  - id: postSimulateConsentStatusChange
    intent: Simulate a change to an open banking consent
    question: Can I simulate an AIS consent expiring or being revoked for a linked account?
  - id: issuePaymentRunChallengeSimulate
    intent: Simulate sending a payment run approval code
    question: How do I simulate issuing the SCA challenge for a payment run?
  - id: verifyPaymentRunChallengeSimulate
    intent: Simulate verifying a payment run approval code
    question: How do I simulate verifying the SCA code for a payment run?
  phrasing_ops: 7
  slug: weavr-simulator-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: The Simulator Linked accounts API from Weavr — 2 operation(s) for simulator linked accounts.
  name: Weavr Simulator Linked accounts API
  phrasing_intents:
  - id: postSimulateConsentExtension
    intent: Simulate extending an AIS consent
    question: Can I test extending an account information consent?
  - id: deleteLinkedAccount
    intent: Simulate deleting a linked account
    question: Can I test what happens when a linked bank account is removed?
  phrasing_ops: 2
  slug: weavr-simulator-linked-accounts-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: Manage spend rules and authorisation forwarding to approve or reject card payments in real time.
  name: Weavr Spend Controls API
  phrasing_intents:
  - id: managedCardSpendRulesGet
    intent: Get a card's spend rules
    question: What spend rules apply to a managed card?
  - id: managedCardSpendRulesCreate
    intent: Set spend rules on a card
    question: How do I set minimum and maximum transaction amounts on a card for the first time?
  - id: managedCardSpendRulesUpdate
    intent: Change existing spend rules on a card
    question: How do I change one spend rule on a card that already has rules?
  - id: managedCardSpendRulesDelete
    intent: Delete all spend rules on a card
    question: How do I clear every spend rule from a managed card?
  phrasing_ops: 4
  slug: weavr-spend-controls-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: The Step up API from Weavr — 2 operation(s) for step up.
  name: Weavr Step up API
  phrasing_intents:
  - id: stepupSCAChallenge
    intent: Send a step-up one-time code to a buyer user
    question: How does a buyer user request an SMS code to step up their token?
  - id: stepupSCAVerify
    intent: Verify a buyer user's step-up code
    question: How does a buyer user complete step-up with the code they received?
  phrasing_ops: 2
  slug: weavr-step-up-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: Issue and verify step-up challenges that elevate an existing user token.
  name: Weavr Step-up Challenges API
  phrasing_intents:
  - id: stepupSCAChallenge
    intent: Send a one-time code to step up my session
    question: How do I step up my access token with an SMS one-time password?
  - id: stepupSCAVerify
    intent: Verify my step-up one-time code
    question: How long do I have to enter the step-up code before it expires?
  - id: stepupSCAChallengePush
    intent: Send a push notification to step up my session
    question: Can I step up my token by approving a push notification on my device?
  phrasing_ops: 3
  slug: weavr-step-up-challenges-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: The Tokens API from Weavr — 2 operation(s) for tokens.
  name: Weavr Tokens API
  phrasing_intents:
  - id: acquireAuthToken
    intent: Get an auth token with email and password
    question: How do I obtain an auth token for a user?
  - id: logout
    intent: Log out and revoke my token
    question: How do I end my session and invalidate the token?
  phrasing_ops: 2
  slug: weavr-tokens-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: Retrieve the consolidated transaction activity across instruments.
  name: Weavr Transaction Activity API
  phrasing_intents:
  - id: transactionsGet
    intent: List all transaction activity across instruments
    question: Can I see every transaction across all my accounts and cards in one view?
  phrasing_ops: 1
  slug: weavr-transaction-activity-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: The Transfers API from Weavr — 3 operation(s) for transfers.
  name: Weavr Transfers API
  phrasing_intents:
  - id: transferCreate
    intent: Move funds between my own accounts and cards
    question: How do I move money from my account to my own card?
  - id: transfersGet
    intent: List transfers between my own instruments
    question: Which internal transfers have I made?
  - id: transferGet
    intent: Look up one transfer
    question: What is the state of a specific internal transfer?
  - id: transferCancel
    intent: Cancel scheduled transfers in bulk
    question: Can I cancel transfers scheduled for the future?
  phrasing_ops: 4
  slug: weavr-transfers-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: Manage a list of trusted payees for Outgoing wire transfers and Sends. Aside from convenience and a reduced chance of making errors when making transactions, this allows for the introduction an SCA ex
  name: Weavr Trusted Payees API
  phrasing_intents:
  - id: beneficiaryBatchCreate
    intent: Add one or more trusted payees
    question: How do I save new trusted payees for future payments?
  - id: beneficiariesGet
    intent: List my trusted payees
    question: Which trusted payees have I saved?
  - id: beneficiaryBatchRemove
    intent: Remove trusted payees
    question: How do I delete payees from my trusted list?
  - id: beneficiaryGet
    intent: Get one trusted payee
    question: What details are saved for a specific trusted payee?
  - id: beneficiaryBatchesGet
    intent: List payee batches
    question: Which batches of payee changes have I submitted?
  - id: beneficiaryBatchGet
    intent: Get one payee batch
    question: What is the status of a payee batch I submitted?
  - id: beneficiaryBatchSCAChallenge
    intent: Send a one-time code to approve a payee batch
    question: How do I get a one-time password to approve changes to my trusted payees?
  - id: beneficiaryBatchSCAVerify
    intent: Approve a payee batch with a one-time code
    question: How do I enter the OTP to approve a payee batch?
  phrasing_ops: 9
  slug: weavr-trusted-payees-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: The User Impersonation API from Weavr — 1 operation(s) for user impersonation.
  name: Weavr User Impersonation API
  phrasing_intents:
  - id: impersonateIdentityLogin
    intent: Get a login token impersonating an identity
    question: How do I get a token that acts as a given identity for secure operations?
  phrasing_ops: 1
  slug: weavr-user-impersonation-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: Notification of the Authentication Factors that are used for the `Identity`.
  name: Weavr Authentication Factors Webhooks API
  slug: weavr-authentication-factors-webhooks-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: The Bulk Operations API from Weavr — 0 operation(s) for bulk operations.
  name: Weavr Bulk Operations API
  slug: weavr-bulk-operations-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: Buyers are identities representing companies. Once on-boarded, Buyers can create and manage their own instruments via your application.
  name: Weavr Buyers Webhooks API
  slug: weavr-buyers-webhooks-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: Notification that the status of a Linked Account has been updated.
  name: Weavr Linked Accounts Webhooks API
  slug: weavr-linked-accounts-webhooks-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: The Login API from Weavr — 0 operation(s) for login.
  name: Weavr Login API
  slug: weavr-login-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: The Manual Transactions API from Weavr — 0 operation(s) for manual transactions.
  name: Weavr Manual Transactions API
  slug: weavr-manual-transactions-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: Notification that the Payment Run and payment statuses have been updated.
  name: Weavr Payment runs Webhooks API
  slug: weavr-payment-runs-webhooks-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: Notification that a step-up has been completed or declined.
  name: Weavr Stepup Webhooks API
  slug: weavr-stepup-webhooks-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: Tokens webhooks
  name: Weavr Tokens Webhooks API
  slug: weavr-tokens-webhooks-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: Notification that the status of a transaction has been updated.
  name: Weavr Transactions Webhooks API
  slug: weavr-transactions-webhooks-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: The Ibans API from Weavr — 0 operation(s) for ibans.
  name: Weavr Ibans API
  slug: weavr-ibans-api
- baseURL: https://api.weavr.io/multi
  baseurl_source: declared
  description: The Wire Transfers API from Weavr — 2 operation(s) for wire transfers.
  name: Weavr Wire Transfers API
  phrasing_intents:
  - id: wiretransfers_outgoing_outgoing_wire_transfer_id_accept
    intent: Simulate an outgoing wire completing
    question: In the sandbox, how do I make a submitted outgoing wire complete?
  - id: wiretransfers_outgoing_outgoing_wire_transfer_id_reject
    intent: Simulate an outgoing wire being rejected
    question: Can I simulate an outgoing wire transfer being rejected?
  phrasing_ops: 2
  slug: weavr-wire-transfers-api
arazzos:
- description: Simulate a deposit into a managed account, then move funds with an internal transfer and an external send. Uses the Simulator API for the deposit so a fork runs end-to-end in the Weavr sandbox.
  name: Fund a managed account and move money
  slug: weavr-fund-account-and-transfer
- description: Create a corporate identity, authenticate, open a managed account and issue a virtual card on the Weavr Multi API. Fork and run against the sandbox (https://sandbox.weavr.io).
  name: Onboard a corporate and issue a virtual card
  slug: weavr-onboard-corporate-and-issue-card
artifact_total: 142
asyncapis:
- description: ''
  name: Weavr Webhooks
  slug: weavr-webhooks
collections:
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token API
  slug: open-weavr-access-token-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Access Tokens API
  slug: open-weavr-access-tokens-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Accounts API
  slug: open-weavr-accounts-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Additional Factors API
  slug: open-weavr-additional-factors-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Authentication Factors API
  slug: open-weavr-authentication-factors-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Authorised Signatories API
  slug: open-weavr-authorised-signatories-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Authorised Users API
  slug: open-weavr-authorised-users-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Buyer Authorised Users API
  slug: open-weavr-buyer-authorised-users-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Buyers API
  slug: open-weavr-buyers-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Card Payments API
  slug: open-weavr-card-payments-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Cards API
  slug: open-weavr-cards-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Confirmation Challenges API
  slug: open-weavr-confirmation-challenges-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Consumers API
  slug: open-weavr-consumers-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Corporates API
  slug: open-weavr-corporates-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Correspondent Bank Transfers API
  slug: open-weavr-correspondent-bank-transfers-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Customer Data & Due Diligence API
  slug: open-weavr-customer-data-due-diligence-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Factors API
  slug: open-weavr-factors-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Fees API
  slug: open-weavr-fees-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Incoming Wire Transfers API
  slug: open-weavr-incoming-wire-transfers-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Institutions API
  slug: open-weavr-institutions-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Linked Accounts API
  slug: open-weavr-linked-accounts-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Manage API
  slug: open-weavr-manage-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Managed Accounts API
  slug: open-weavr-managed-accounts-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Managed Cards API
  slug: open-weavr-managed-cards-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Operations API
  slug: open-weavr-operations-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Outgoing Wire Transfers API
  slug: open-weavr-outgoing-wire-transfers-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Passwords API
  slug: open-weavr-passwords-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Payment runs API
  slug: open-weavr-payment-runs-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Roles API
  slug: open-weavr-roles-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Sends API
  slug: open-weavr-sends-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Setup API
  slug: open-weavr-setup-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Sign-in API
  slug: open-weavr-sign-in-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Simulator API
  slug: open-weavr-simulator-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Simulator Linked accounts API
  slug: open-weavr-simulator-linked-accounts-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Spend Controls API
  slug: open-weavr-spend-controls-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Step up API
  slug: open-weavr-step-up-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Step-up Challenges API
  slug: open-weavr-step-up-challenges-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Tokens API
  slug: open-weavr-tokens-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Transaction Activity API
  slug: open-weavr-transaction-activity-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Transfers API
  slug: open-weavr-transfers-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Trusted Payees API
  slug: open-weavr-trusted-payees-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token User Impersonation API
  slug: open-weavr-user-impersonation-api
- collection_type: open
  name: Weavr Multi Product BackOffice Access Token Wiretransfers API
  slug: open-weavr-wiretransfers-api
common:
- group: build
  href: https://artifacts.apis.io/weavr/mcp/weavr-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/weavr-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/weavr/mcp/weavr-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/weavr-mcp.yml
- group: operate
  href: https://artifacts.apis.io/weavr/rate-limits/weavr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/weavr-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/weavr/rules/weavr-rules.yml
  title: ''
  type: Spectral
  url: rules/weavr-rules.yml
- group: design
  href: https://artifacts.apis.io/weavr/json-ld/weavr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/weavr-context.jsonld
- group: design
  href: https://artifacts.apis.io/weavr/vocabulary/weavr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/weavr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/weavr/asyncapi/weavr-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/weavr-webhooks.yml
- group: design
  href: https://artifacts.apis.io/weavr/errors/weavr-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/weavr-error-codes.yml
- group: other
  href: https://artifacts.apis.io/weavr/a2a/weavr-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/weavr-a2a.yml
- group: other
  href: https://artifacts.apis.io/weavr/hosts/weavr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/weavr-hosts.yml
- group: other
  href: https://artifacts.apis.io/weavr/vendors/weavr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/weavr-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.weavr.io/category/newsroom/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.weavr.io/blog/feed/
- group: commercial
  href: https://artifacts.apis.io/weavr/plans/weavr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/weavr-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/weavr/capabilities/weavr-capability-edges.yml
  title: Weavr Business Capability Map
  type: CapabilityMap
  url: capabilities/weavr-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/weavr/overlays/weavr-multi-backoffice-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/weavr-multi-backoffice-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.weavr.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.weavr.io/developers/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.weavr.io/
- group: docs
  title: ''
  type: APIReference
  url: https://api.weavr.io/products/multi/openapi
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.weavr.io/start/multi-welcome/
- group: operate
  title: ''
  type: Support
  url: https://support.weavr.io/
- group: company
  title: ''
  type: Blog
  url: https://www.weavr.io/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/weavr-io
- group: start
  title: ''
  type: SignUp
  url: https://portal.weavr.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.weavr.io/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.weavr.io/terms-policies/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.weavr.io/privacy-policy/
- group: operate
  title: ''
  type: StatusPage
  url: https://weavr.statuspage.io/
- group: auth
  href: https://artifacts.apis.io/weavr/authentication/weavr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/weavr-authentication.yml
- group: design
  href: https://artifacts.apis.io/weavr/conventions/weavr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/weavr-conventions.yml
- group: design
  href: https://artifacts.apis.io/weavr/conventions/weavr-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/weavr-conventions.yml
- group: design
  href: https://artifacts.apis.io/weavr/errors/weavr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/weavr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/weavr/lifecycle/weavr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/weavr-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/weavr/changelog/weavr-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/weavr-changelog.yml
- group: start
  href: https://artifacts.apis.io/weavr/sandbox/weavr-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/weavr-sandbox.yml
- group: design
  href: https://artifacts.apis.io/weavr/components/weavr-components.yml
  title: ''
  type: Components
  url: components/weavr-components.yml
- group: design
  href: https://artifacts.apis.io/weavr/data-model/weavr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/weavr-data-model.yml
- group: build
  href: https://artifacts.apis.io/weavr/packages/weavr-packages.yml
  title: ''
  type: Packages
  url: packages/weavr-packages.yml
- group: build
  href: https://artifacts.apis.io/weavr/packages/weavr-packages.yml
  title: ''
  type: SDKs
  url: packages/weavr-packages.yml
- group: design
  href: https://artifacts.apis.io/weavr/openapi/_original/weavr-webhooks-openapi-original.yml
  title: ''
  type: Webhooks
  url: openapi/_original/weavr-webhooks-openapi-original.yml
- group: agent
  href: https://artifacts.apis.io/weavr/well-known/weavr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/weavr-well-known.yml
- group: agent
  href: https://artifacts.apis.io/weavr/mcp/weavr-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/weavr-mcp.yml
- group: agent
  href: https://artifacts.apis.io/weavr/llms/weavr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/weavr-llms.txt
- group: agent
  href: https://artifacts.apis.io/weavr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/weavr/conformance/weavr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/weavr-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.weavr.io/
- group: auth
  href: https://artifacts.apis.io/weavr/security/weavr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/weavr-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/weavr/security/weavr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/weavr-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/weavr/agentic-access/weavr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/weavr-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/weavr/arazzo/weavr-onboard-corporate-and-issue-card.yml
  title: Onboard a corporate and issue a virtual card
  type: Arazzo
  url: arazzo/weavr-onboard-corporate-and-issue-card.yml
- group: design
  href: https://artifacts.apis.io/weavr/arazzo/weavr-fund-account-and-transfer.yml
  title: Fund a managed account and move money
  type: Arazzo
  url: arazzo/weavr-fund-account-and-transfer.yml
- group: commercial
  href: https://artifacts.apis.io/weavr/terms/weavr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/weavr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/weavr/privacy/weavr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/weavr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/weavr/eligibility/weavr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/weavr-eligibility.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/weavr-io/skills
created: '2026-07-17'
description: Weavr is an embedded-finance ("banking-as-a-service") platform that lets software companies embed regulated financial products — managed accounts, IBANs, virtual and physical cards, transfers, sends and wire payments — directly inside their applications. Its Multi API issues accounts and cards to corporate and consumer end-users with full KYB/KYC onboarding, Strong Customer Authentication (SCA) step-up challenges, and client-side "Secure Components" that tokenize sensitive data so the embedder stays out of PCI scope. Weavr operates through regulated EMI partners (Paynetics AD in the EU, Paynetics UK in the UK) and exposes a Multi API, a BackOffice programme-operations API, an Embedded Payment Run API, a Webhooks event surface and a sandbox Simulator API, backed by SDKs for Web, iOS, Android and React Native and an official agent-skills pack.
finops:
- has_sources: true
  method: derived
  name: Weavr Finops
  primary_unit: platform licence subscription
  service_category: ''
  slug: weavr-finops
  template: false
image: https://www.weavr.io/wp-content/uploads/2025/12/Image-8-1.png
json_schemas:
- name: BulkProcessesPaged
  property_count: 3
  slug: weavr-bulk-processes-paged
- name: CurrencyAmount
  property_count: 2
  slug: weavr-currency-amount
- name: Date
  property_count: 3
  slug: weavr-date
- name: DepositRequestByAccountId
  property_count: 10
  slug: weavr-deposit-request-by-account-id
- name: DepositRequest
  property_count: 13
  slug: weavr-deposit-request
- name: DepositResponse0
  property_count: 1
  slug: weavr-deposit-response0
- name: DepositResponse1
  property_count: 1
  slug: weavr-deposit-response1
- name: Email
  property_count: 0
  slug: weavr-email
- name: ImpersonateIdentityLoginRequest
  property_count: 2
  slug: weavr-impersonate-identity-login-request
- name: LinkedAccountRunRequest
  property_count: 1
  slug: weavr-linked-account-run-request
- name: Mobile
  property_count: 2
  slug: weavr-mobile
- name: OutgoingWireTransferCreateRequest
  property_count: 8
  slug: weavr-outgoing-wire-transfer-create-request
- name: OutgoingWireTransferUpdateBeneficiaryNameRequest
  property_count: 2
  slug: weavr-outgoing-wire-transfer-update-beneficiary-name-request
- name: ProfileId
  property_count: 0
  slug: weavr-profile-id
- name: PurchaseRequestByCardId
  property_count: 13
  slug: weavr-purchase-request-by-card-id
- name: PurchaseRequest
  property_count: 15
  slug: weavr-purchase-request
- name: PurchaseResponse
  property_count: 2
  slug: weavr-purchase-response
- name: RbacRole
  property_count: 3
  slug: weavr-rbac-role
- name: Response
  property_count: 1
  slug: weavr-response
- name: SendCreateRequest
  property_count: 7
  slug: weavr-send-create-request
- name: SimulateVerifyChallengeResponse
  property_count: 1
  slug: weavr-simulate-verify-challenge-response
- name: VerificationCode
  property_count: 0
  slug: weavr-verification-code
- name: VerifyRequestByAccountId
  property_count: 2
  slug: weavr-verify-request-by-account-id
jsonld:
- class_count: 120
  name: Weavr Context
  property_count: 194
  slug: weavr-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.weavr.io over HTTP; 11 tools listed.
  name: Weavr MCP Server
  slug: weavr
modified: '2026-10-06'
name: Weavr
nav: Providers
network: true
overview: 'Weavr publishes 5 API contracts, indexed on the [APIs.io](https://apis.io/) network as 54 APIs, including Access Token API, Access Tokens API, Accounts API, and 51 more. Tagged areas include Embedded Finance, Banking as a Service, Payments, Cards, and Fintech.


  The Weavr catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Weavr''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, pricing, and 49 more developer resources.'
plans:
- name: Weavr Plans Pricing
  plan_count: 2
  slug: weavr-plans-pricing
- name: Weavr Price Estimates
  plan_count: 0
  slug: weavr-price-estimates
random_paper: 29
rate_limits:
- limit_count: 3
  name: Weavr Rate Limits
  slug: weavr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Weavr API Rules
  rule_count: 14
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 3
  slug: weavr-rules
score:
  band: exemplar
  composite: 71.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 19.5
      score: 34.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 70.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 71.85
  coverage:
    artifact_dirs: 46
    catalog_earned: 88.8
    catalog_earned_first_party: 20.0
    catalog_gap: 26.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 35.6
    contract_quality: 78.4
    developer_ergonomics: 74.4
    discoverability: 81.7
    operational_transparency: 69.0
  previous_composite: 71.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 42.6
      total: 54
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: EU
      standard: psd2-sca
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 34.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/weavr/weavr-2026-08-17T082854.png
security:
- kind: authentication
  name: Weavr Authentication
  slug: weavr-authentication
  summary_line: apiKey/http · 4 schemes
- kind: domain-security
  name: Weavr Domain Security
  slug: weavr-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Weavr Trust Center
  slug: weavr-trust-center
  summary_line: ISO 27001, PCI DSS, CSA STAR
skill_count: 8
skills:
- name: weavr-api
  slug: weavr-api
  url: https://artifacts.apis.io/weavr/skills/weavr-api.md
- name: weavr-components
  slug: weavr-components
  url: https://artifacts.apis.io/weavr/skills/weavr-components.md
- name: weavr-glossary
  slug: weavr-glossary
  url: https://artifacts.apis.io/weavr/skills/weavr-glossary.md
- name: weavr-sdk-android
  slug: weavr-sdk-android
  url: https://artifacts.apis.io/weavr/skills/weavr-sdk-android.md
- name: weavr-sdk-ios
  slug: weavr-sdk-ios
  url: https://artifacts.apis.io/weavr/skills/weavr-sdk-ios.md
- name: weavr-sdk-react-native
  slug: weavr-sdk-react-native
  url: https://artifacts.apis.io/weavr/skills/weavr-sdk-react-native.md
- name: weavr-sdk-web
  slug: weavr-sdk-web
  url: https://artifacts.apis.io/weavr/skills/weavr-sdk-web.md
- name: weavr-simulator
  slug: weavr-simulator
  url: https://artifacts.apis.io/weavr/skills/weavr-simulator.md
slug: weavr
tags:
- Embedded Finance
- Banking as a Service
- Payments
- Cards
- Fintech
- Account
- KYC
- Company
website: https://www.weavr.io/
---
