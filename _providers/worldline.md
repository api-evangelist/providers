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
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    idempotency: documented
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 415
  human_in_the_loop: 25
  name: Worldline Agentic Access
  operation_count: 695
  slug: worldline-agentic-access
  summary_line: 695 operations · 415 acting · 25 human-in-the-loop
api_count: 9
apis:
- baseURL: https://api.acquiring.worldline-solutions.com
  baseurl_source: declared
  description: Worldline Acquiring API provides partners integration for payment services.
  name: Acquiring API
  slug: acquiring-api
- description: Enterprise online payment processing API enabling merchants to accept payments globally through hosted checkout, hosted tokenization, and server-to-server integration. Supports payments, refunds, disp
  name: Worldline Connect (Global Collect) API
  slug: worldline-connect-global-collect-api
- description: 'Online payment API for SMBs providing access to 40+ alternative payment methods, 20+ local acquirers, and comprehensive payment operations including cancellations, captures, refunds, and Card on File '
  name: Worldline Direct (Global Online Pay) API
  slug: worldline-direct-global-online-pay-api
- description: Modular card management solution providing full-scope issuing services for card issuers including card lifecycle management, authentication, and value-added services.
  name: Worldline Financial Services Issuing API
  slug: worldline-financial-services-issuing-api
- description: Smart acquiring processing for all channels and ATM management. Includes merchant management, accept transactions, interchange fees, merchant analysis, statements, and transaction APIs.
  name: Worldline Financial Services Acquiring API
  slug: worldline-financial-services-acquiring-api
- description: Connectivity to more than 3,500 European banks in 21 countries supporting PSD2 open banking. Provides payment initiation, account information, verification of payee, iDEAL 2.0, WERO, and account-to-ac
  name: Worldline Open Banking API
  slug: worldline-open-banking-api
- description: API for building and deploying applications on Worldline SmartPOS Android payment terminals. Supports in-person payment acceptance, tap-to-pay, value-added services, and app lifecycle management throu
  name: Worldline SmartPOS API
  slug: worldline-smartpos-api
- description: Security APIs for authenticating sensitive financial transactions including FIDO-based two-factor authentication, WebProtector 3D Secure, risk-based authentication scoring, OAuth2 token management, an
  name: Worldline Identity and Authentication API
  slug: worldline-identity-and-authentication-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Account State Controller
  name: Worldline Account - AccountState API
  phrasing_intents:
  - id: getAccountStates
    intent: Get the current state of an issuing account
    question: What state is a card-issuing account in right now?
  phrasing_ops: 1
  slug: worldline-account-accountstate-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Account Api Controller
  name: Worldline Account API
  phrasing_intents:
  - id: retrieveAccountByIssuerExtRef
    intent: Get an account's details by external reference
    question: How do I look up a card account's details using its issuer external reference?
  - id: modifyAccountByIssuerExtRef
    intent: Update an account's parameters by external reference
    question: How do I change an account's IBAN or payment mode using its external reference?
  - id: retrieveAccountGuarantorByIssuerExtRef
    intent: Get an account's guarantor by external reference
    question: Who is the guarantor on a card account, looked up by external reference?
  - id: listAccountHistoryByIssuerExtRef
    intent: List an account's update history by external reference
    question: What changes have been made to a card account over time, looked up by external reference?
  - id: retrieveAccountOwnerByIssuerExtRef
    intent: Get an account's owner by external reference
    question: Who is the contract owner of a card account, looked up by external reference?
  - id: retrieveAccountBalanceByIssuerExtRef
    intent: Get an account's balance by external reference
    question: What is the current balance of a card account, looked up by external reference?
  - id: retrieveContractForAccountByIssuerExtRef
    intent: Get an account's contract by external reference
    question: What contract details are on a card account, looked up by external reference?
  - id: retrieveCorporateContractForAccountByIssuerExtRef
    intent: Get a cardholder's corporate contract
    question: Where are the terms of a cardholder's corporate contract stored?
  phrasing_ops: 36
  slug: worldline-account-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Account Authorization Controller
  name: Worldline Account - Authorization API
  phrasing_intents:
  - id: getMultipleBusinessCasesByExtAcctRef
    intent: List authorization business cases for an external account
    question: Which authorization business cases were run on a cardholder's external account?
  - id: enquireBusinessCases
    intent: Search authorization business cases
    question: How do I search authorization business cases by account reference?
  - id: getSingleBusinessCaseByExtAcctRef
    intent: Get an authorization business case by external account
    question: What were the details of one authorization business case on an external account?
  - id: getMultipleAuthorizationsByExtAcctRef
    intent: List authorizations on an external account
    question: Which authorizations ran on a cardholder's external account?
  - id: getSingleAuthorizationByExtAcctRef
    intent: Get an authorization on an external account
    question: What were the details of one authorization on an external account?
  - id: getMultipleBusinessCases
    intent: List authorization business cases for an account
    question: What authorization business cases were recorded on a card account during a given time period?
  - id: getSingleBusinessCase
    intent: Get an authorization business case
    question: How do I look up one authorization business case by its ID?
  - id: getMultipleAuthorizations
    intent: List authorizations on an account
    question: Which authorizations went through on a card account this month?
  phrasing_ops: 11
  slug: worldline-account-authorization-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Account Authorization Restriction Controller
  name: Worldline Account - Authorization Restriction API
  phrasing_intents:
  - id: getMultipleAuthorizationRestrictionsByExtAcctRef
    intent: List authorization restrictions on an external account
    question: What authorization restrictions are on an account when I only have its external reference?
  - id: getMultipleAuthorizationRestrictionOverridesByExtAcctRef
    intent: List restriction overrides by external account ref
    question: Which overrides apply to an authorization restriction when I only have the external account reference?
  - id: createAuthorizationRestrictionOverrideByExtAcctRef
    intent: Override a restriction on an external account (external ref)
    question: How do I temporarily lift a restriction on an external account reference?
  - id: getSingleAuthorizationRestrictionOverrideByExtAcctRef
    intent: Get one override of a restriction (external ref)
    question: What are the start and end times of a single override on an external account reference?
  - id: modifyAuthorizationRestrictionOverrideByExtAcctRef
    intent: Update an override of a restriction (external ref)
    question: Can I change the end time of an override on an external account reference?
  - id: deleteAuthorizationRestrictionOverrideByExtAcctRef
    intent: Delete an override of a restriction (external ref)
    question: Can I remove an override on an external account reference?
  - id: getMultipleAuthorizationRestrictions
    intent: List authorization restrictions on a card account
    question: Which authorization restrictions apply to a cardholder's account?
  - id: getSingleAuthorizationRestriction
    intent: Get one authorization restriction
    question: What does a specific authorization restriction on an account say?
  phrasing_ops: 16
  slug: worldline-account-authorization-restriction-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Account Cvv2 Try Counter Controller
  name: Worldline Account - Cvv2 Try Counter API
  phrasing_intents:
  - id: resetCvv2TryCounterByExtAcctRef
    intent: Reset the CVV2 try counter by external account reference
    question: How do I reset the CVV2 try counter for an account when I only have its external reference?
  - id: resetCvv2TryCounter
    intent: Reset the CVV2 try counter for an account
    question: How do I reset the CVV2 try counter for a cardholder's account?
  phrasing_ops: 2
  slug: worldline-account-cvv2-try-counter-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Account Future Updates Api Controller
  name: Worldline Account - Future Update API
  phrasing_intents:
  - id: listAccountFutureUpdatesByIssuerExtRef
    intent: List scheduled account changes by issuer account reference
    question: Can I see the future changes scheduled for a card account using its issuer account reference?
  - id: createAccountFutureUpdateByIssuerExtRef
    intent: Schedule a future change by issuer account reference
    question: How do I schedule a later change to a card account using the issuer's own account reference?
  - id: retrieveAccountFutureUpdateByIssuerExtRefAndFutureRef
    intent: Get a scheduled account change by issuer reference
    question: Can I fetch one future change of a card account using its issuer account reference?
  - id: modifyAccountFutureUpdateByExtRef
    intent: Modify a scheduled account change by issuer reference
    question: How do I change a future update on a card account with its issuer account reference?
  - id: listAccountFutureUpdates
    intent: List scheduled account changes
    question: What future account changes are planned for a card account?
  - id: createAccountFutureUpdate
    intent: Schedule a future account change
    question: How can I schedule a change to a card account's direct debit or IBAN on a later date, using its account reference?
  - id: retrieveAccountFutureUpdateByFutureRef
    intent: Get a scheduled change by account reference
    question: Can I look up one scheduled change on a card account using its account reference?
  - id: modifyAccountFutureUpdate
    intent: Modify a scheduled change by account reference
    question: How do I edit a pending future update on a card account identified by its account reference?
  phrasing_ops: 10
  slug: worldline-account-future-update-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Account Insurance Contract Api Controller
  name: Worldline Account - Insurance Contract API
  phrasing_intents:
  - id: listInsuranceContractsByIssuerAccExtRef
    intent: List a card account's insurance contracts (external ref)
    question: What insurance contracts is a cardholder's account subscribed to using its external reference?
  - id: createInsuranceContractByIssuerAccExtRef
    intent: Activate insurance on a card account (external ref)
    question: Can I activate a cardholder's insurance policy on an account found by its external reference?
  - id: retrieveInsuranceContractByIssuerAccExtRef
    intent: Get an insurance contract on a card account (external ref)
    question: What events and latest occurrence have been recorded on an account's insurance policy by external reference?
  - id: closeInsuranceContractByIssuerAccExtRef
    intent: Close an insurance contract on a card account (external ref)
    question: Can I close an insurance contract on an account identified by its external reference?
  - id: createInsuranceEventByIssuerAccExtRef
    intent: Record an insurance event on a card account (external ref)
    question: Can I record a life event like a death as an insurance event on an account found by its external reference?
  - id: listInsuranceContracts
    intent: List a card account's open insurance contracts
    question: What insurance packages is a card account subscribed to, looked up by its Worldline account reference?
  - id: createInsuranceContract
    intent: Activate insurance on a card account
    question: Can I activate a cardholder's insurance policy on an account using its issuer account reference?
  - id: retrieveInsuranceContract
    intent: Get one insurance contract on a card account
    question: What insured events and latest occurrences exist for one insurance package on an account, by account reference?
  phrasing_ops: 10
  slug: worldline-account-insurance-contract-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Account Offline Reservation Api Controller
  name: Worldline Account - Offline Reservation API
  phrasing_intents:
  - id: listOfflineReservationsForAccount
    intent: List an account's offline reservations
    question: Which funds are currently reserved on a card account?
  - id: createOfflineReservation
    intent: Reserve funds on an account
    question: How do I block funds on a card account?
  - id: listOfflineReservationsForAccountByExtRef
    intent: List an account's offline reservations
    question: What offline card reservations does an issuer account hold?
  - id: createOfflineReservationByExtRef
    intent: Reserve funds by account external reference
    question: Can I reserve funds on an account when I only know its external reference?
  - id: cancelOfflineReservation
    intent: Cancel an offline reservation
    question: How do I release reserved funds on an account?
  - id: cancelOfflineReservationByReservationExtRef
    intent: Cancel a reservation by its external reference
    question: How do I cancel an offline card reservation when I only know the reservation's external reference?
  - id: cancelOfflineReservationByAccountExtRef
    intent: Cancel an offline reservation on an account
    question: Can I cancel an offline reservation when I only have the account's external reference and the reservation reference?
  - id: cancelOfflineReservationByAccountExtRefAndByIssuerReservationExtRef
    intent: Cancel an external reservation under an account
    question: How do I cancel an offline reservation when I only know the external reservation reference and the issuer account external reference?
  phrasing_ops: 8
  slug: worldline-account-offline-reservation-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Account Operation Api Controller
  name: Worldline Account - Operation API
  phrasing_intents:
  - id: listOperationsByAccountIssuerExtRef
    intent: List operations on an account by external reference
    question: How do I see the transaction history for a card account using its external reference?
  - id: retrieveOperationByAccountIssuerExtRef
    intent: Get one operation on an account by external reference
    question: How do I look up the details of a single transaction on a card account?
  - id: postBalanceAdjustmentOperationByIssuerExtRef
    intent: Adjust a card account balance by external reference
    question: How do I credit or debit a cardholder's balance using an external reference?
  - id: postFeeOperationByIssuerExtRef
    intent: Post a fee on an account by external reference
    question: How do I charge a fee on a card account using its external reference?
  - id: resetBalanceByIssuerExtRef
    intent: Reset the balance of an account by external reference
    question: How do I reset a cardholder's balance using their issuer account reference?
  - id: postPaymentOperationByIssuerExtRef
    intent: Post a payment on an account by external reference
    question: How do I record a payment made to a cardholder account using the issuer reference?
  - id: postReimbursementOperationByIssuerExtRef
    intent: Reimburse an account by external reference
    question: How do I reimburse a cardholder's account using its external reference?
  - id: reverseReimbursementOperationByIssuerExtRef
    intent: Reverse a reimbursement by external reference
    question: How do I reverse a reimbursement posted on an account using its external reference?
  phrasing_ops: 36
  slug: worldline-account-operation-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Account Statement Api Controller
  name: Worldline Account - Statement API
  phrasing_intents:
  - id: listStatementsByAccountIssuerExtRef
    intent: List statements for an account by external reference
    question: Can I get the statement history for a cardholder account using its issuer external reference?
  - id: retrieveLastStatementByAccountIssuerExtRef
    intent: Get the last statement for an account by external reference
    question: What is the most recent statement balance for a cardholder account?
  - id: listLastStatementOperationsByAccountIssuerExtRef
    intent: List operations of the last statement for an account
    question: What charges made up the most recent statement for a cardholder account?
  - id: reprintLastStatementByAccountIssuerExtRef
    intent: Reprint the last statement by external reference
    question: How do I reprint the most recent statement for a cardholder account?
  - id: retrieveNextStatementByAccountIssuerExtRef
    intent: Get the next statement for an account by external reference
    question: What does the next statement look like before it closes?
  - id: listNextStatementOperationsByAccountIssuerExtRef
    intent: List operations since last cycle closure for an account
    question: What transactions have been posted to an account since the last statement cycle closed?
  - id: retrieveStatementByAccountIssuerExtRef
    intent: Get one statement by external reference and cycle date
    question: What were the balances on a specific statement cycle?
  - id: listStatementOperationsByAccountIssuerExtRef
    intent: List statement operations for an account
    question: Can I view the operations on one issued card's statement before pulling the statement?
  phrasing_ops: 18
  slug: worldline-account-statement-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Account Temporary Credit Limit Api Controller
  name: Worldline Account - Temporary Credit Limit API
  phrasing_intents:
  - id: createTemporaryCreditLimitByIssuerExtRef
    intent: Set a temporary credit limit by external account reference
    question: Can I raise a cardholder's credit limit for a limited time using their external account reference?
  - id: deleteTemporaryCreditLimitByIssuerExtRef
    intent: Delete a temporary credit limit by external account
    question: Can I remove a temporary credit limit on a card using its external reference?
  - id: createTemporaryCreditLimit
    intent: Give a card a temporary credit limit
    question: How do I raise a cardholder's credit limit for a limited period?
  - id: deleteTemporaryCreditLimit
    intent: Delete a temporary credit limit
    question: Can I take down a temporary credit limit on a card account?
  phrasing_ops: 4
  slug: worldline-account-temporary-credit-limit-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Account Velocity Limit Controller
  name: Worldline Account - Velocity Limit API
  phrasing_intents:
  - id: getMultipleVelocityLimitsByExtAcctRef
    intent: List velocity limits on an account by external reference
    question: What velocity limits are set on an account when I only know its external account reference?
  - id: getSingleVelocityLimitByExtAcctRef
    intent: Get one velocity limit by external reference
    question: How do I read a single velocity limit when I only have the account's external reference?
  - id: getMultipleVelocityLimitOverridesByExtAcctRef
    intent: List overrides on a velocity limit by external reference
    question: Which overrides exist on a velocity limit when I only know the account's external reference?
  - id: createVelocityLimitOverrideByExtAcctRef
    intent: Override a velocity limit by external reference
    question: How do I temporarily raise a velocity limit on an account when I only have its external reference?
  - id: getSingleVelocityLimitOverrideByExtAcctRef
    intent: Get a velocity limit override by external account reference
    question: Is there a way to fetch a velocity limit override when I only have the external account reference?
  - id: modifyVelocityLimitOverrideByExtAcctRef
    intent: Update an override on a velocity limit by external reference
    question: How do I change an existing override on a velocity limit when I only have the account's external reference?
  - id: deleteVelocityLimitOverrideByExtAcctRef
    intent: Delete a velocity limit override by external reference
    question: Can I remove a velocity limit override when I only have the external account reference?
  - id: getMultipleVelocityLimits
    intent: List a card issuer account's velocity limits
    question: What velocity limits are configured on a card issuer account?
  phrasing_ops: 16
  slug: worldline-account-velocity-limit-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Api Meta Info Api Controller
  name: Worldline Api Meta Info API
  phrasing_intents:
  - id: info
    intent: Get API metadata
    question: What does the issuing API's metadata endpoint return?
  phrasing_ops: 1
  slug: worldline-api-meta-info-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: The Authentication Resource API from Worldline — 1 operation(s) for authentication resource.
  name: Worldline Authentication Resource API
  phrasing_intents:
  - id: postV10WebauthnAuthn
    intent: Start a FIDO authentication challenge
    question: How do I begin a FIDO2 authentication challenge for a user?
  - id: patchV10WebauthnAuthn
    intent: Finish a FIDO authentication challenge
    question: How do I complete a FIDO authentication challenge with the user's assertion?
  phrasing_ops: 2
  slug: worldline-authentication-resource-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: The Authorization API from Worldline — 1 operation(s) for authorization.
  name: Worldline Authorization API
  phrasing_intents:
  - id: getAuthorizations
    intent: Look up authorizations by acquirer reference
    question: How do I find the authorization for a transaction using its acquirer reference number?
  phrasing_ops: 1
  slug: worldline-authorization-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: The Bulk Payment Initiation Service (Extended service) API from Worldline — 10 operation(s) for bulk payment initiation service (extended service).
  name: Worldline Bulk Payment Initiation Service (Extended service) API
  phrasing_intents:
  - id: bulkPaymentInitiate
    intent: Initiate a bulk payment on behalf of the payer
    question: How do I send a bulk payment to a beneficiary bank through open banking?
  - id: bulkPaymentStatus
    intent: Check the status of a bulk payment
    question: Has my bulk payment been completed yet?
  - id: bulkPaymentConfirmation
    intent: Confirm a payment request
    question: How do I confirm a bulk payment request after the PSU chose the payment?
  - id: bulkPaymentIdentification
    intent: Identify the payer for a bulk payment
    question: What do I do if the bulk payment needs payer identification in a decoupled flow?
  - id: bulkPaymentAuthorisation
    intent: Authorise a bulk payment
    question: How do I authorise a bulk payment when several payers need to sign it?
  - id: bulkPaymentAuthorisationUpdate
    intent: Update a bulk payment authorisation
    question: How do I change the authentication method on a bulk payment authorisation?
  - id: bulkPaymentCancellation
    intent: Cancel a bulk payment
    question: How do I cancel a bulk payment on behalf of the payer?
  - id: bulkPaymentCancellationIdentification
    intent: Identify PSU for a payment cancellation
    question: How do I identify the payer when cancelling a payment in a decoupled flow?
  phrasing_ops: 10
  slug: worldline-bulk-payment-initiation-service-extended-service-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Card Api Controller
  name: Worldline Card API
  phrasing_intents:
  - id: blockAllCards
    intent: Block all cards with the same PAN
    question: How do I block every card that shares a PAN with one I lost?
  - id: retrieveCardByIssuerExtRef
    intent: Get a card by its external reference
    question: How do I look up a card using the reference I gave the cardholder?
  - id: activateCardByIssuerExtRef
    intent: Activate a card by external reference
    question: How do I activate a card that is still in created status?
  - id: blockCardByIssuerExtRef
    intent: Block a card by external reference
    question: How do I block a single card that was lost or stolen?
  - id: blockAndReplaceCardByIssuerExtRef
    intent: Block and replace a card by external reference
    question: How do I block a card and issue a replacement in one request?
  - id: retrieveCardContractForCardByIssuerExtRef
    intent: Get a card's contract by external reference
    question: What does the card contract say for a card identified by its issuer reference?
  - id: listCardEventsByIssuerExternalRef
    intent: List events for a card by external reference
    question: What events have happened on a card, like PIN changes or activations?
  - id: deactivateCardByIssuerExtRef
    intent: Deactivate a card by external reference
    question: How do I deactivate an active card on demand?
  phrasing_ops: 43
  slug: worldline-card-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Card Pin State
  name: Worldline Card - CardPinState API
  phrasing_intents:
  - id: getCardPinStateByCard
    intent: Get the PIN state of a card
    question: What is the current PIN state of a card?
  - id: getCardPinStateByAcctNbr
    intent: Get the PIN state of a card by account reference
    question: Can I get a card's PIN state from its account reference?
  phrasing_ops: 2
  slug: worldline-card-cardpinstate-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Card Contract Api Controller
  name: Worldline Card Contract API
  phrasing_intents:
  - id: listCardContractsByGroupReference
    intent: List card contracts in a group
    question: Which card contracts share the same group reference?
  - id: retrieveCardContractByIssuerExtRef
    intent: Get a card contract by its external reference
    question: How do I look up a card contract using its issuer external reference?
  - id: modifyCardContractByIssuerExtRef
    intent: Update a card contract by external reference
    question: Can I change the artwork or renewal settings of a card contract by its external reference?
  - id: retrieveCardHolderByIssuerExtRef
    intent: Get the cardholder for a contract by external reference
    question: Who is the cardholder linked to a card contract by its external reference?
  - id: listCardsForCardContractByIssuerExtRef
    intent: List cards under a contract by external reference
    question: Which cards are linked to a card contract using its external reference?
  - id: closeCardContractByIssuerExtRef
    intent: Close a card contract by external reference
    question: Can I close a card contract using its external reference?
  - id: cancelCloseCardContract
    intent: Cancel a scheduled close of a card contract
    question: Can I cancel a future closure of a card contract?
  - id: cancelCloseCardContractByIssuerExtRef
    intent: Cancel a scheduled card contract closure
    question: How do I stop a card contract from closing on a date I already scheduled?
  phrasing_ops: 17
  slug: worldline-card-contract-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Card CVV Api Controller
  name: Worldline Card - CVV API
  phrasing_intents:
  - id: displayCvv
    intent: Display a card's CVV in the app
    question: How does an issuer show the CVV2 inside its mobile app?
  - id: validateCvv
    intent: Validate a card's CVV
    question: How do I check a cardholder typed the right CVV?
  - id: displayCvvByIssuerExtRef
    intent: Display a card's CVV2 by external reference
    question: How can a cardholder see their CVV2 in my banking app without it being stored?
  - id: validateCvvByIssuerExtRef
    intent: Validate a card's CVV
    question: Can a cardholder's entered CVV be checked against the stored value?
  phrasing_ops: 4
  slug: worldline-card-cvv-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Card EMV Controller
  name: Worldline Card - EMV API
  phrasing_intents:
  - id: getCardEmvCommands
    intent: Get EMV commands sent to a card
    question: What EMV commands were sent to a card between two times?
  phrasing_ops: 1
  slug: worldline-card-emv-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Card Letter API Controller
  name: Worldline Card - Letter API
  phrasing_intents:
  - id: retrieveLetterCardRef
    intent: Get a letter for a card by card reference
    question: How do I read a letter that was generated for a card?
  - id: deleteLetterCardRef
    intent: Delete a letter for a card by card reference
    question: How do I delete a letter for a card?
  - id: retrieveLetterCardExtRef
    intent: Get a card letter by card external reference
    question: Can I fetch a card's letter using the card's issuer external reference?
  - id: deleteLetterCardExtRef
    intent: Delete a card letter by card external reference
    question: How do I delete a card letter using the card's external reference?
  - id: validateLetterCardRef
    intent: Validate a letter for a card by card reference
    question: How do I mark a card letter as validated?
  - id: validateLetterCardExtRef
    intent: Validate a card letter by card external reference
    question: How do I validate a card letter once I have its external card reference?
  - id: generateLetterCardRef
    intent: Generate a card letter by card reference
    question: How do I generate a card letter from a letter template using the card reference?
  - id: generateLetterCardExtRef
    intent: Generate a letter for a card by external reference
    question: How do I generate a letter for a card when I only have its issuer external card reference?
  phrasing_ops: 12
  slug: worldline-card-letter-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Card Linked Account State Controller
  name: Worldline Card - LinkedAccountState API
  phrasing_intents:
  - id: enquireLinkedAccountStatesForPan
    intent: Look up linked account states by PAN
    question: What is the current effective state of the accounts linked to a given PAN?
  - id: getLinkedAccountStatesByCardReference
    intent: Get linked account states for a card
    question: What are the current effective states of every account linked to a card?
  phrasing_ops: 2
  slug: worldline-card-linkedaccountstate-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Card Order Api Controller
  name: Worldline Card - Order API
  phrasing_intents:
  - id: retrieveOrderByCardIssuerExtRef
    intent: Get an order for a card by external reference
    question: How do I look up the order for a card when I only have its external reference?
  - id: releaseCardOrderByCardIssuerExtRef
    intent: Release a card order by external reference (deprecated)
    question: Is the external-reference card order release still supported?
  - id: retrieveOrder
    intent: Get an order placed for a card
    question: What order was placed for a card and its PIN or TAN mailer?
  - id: releaseCardOrder
    intent: Release a card order (deprecated)
    question: Is there still an older release call for a card order?
  phrasing_ops: 4
  slug: worldline-card-order-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Card Pin Api Controller
  name: Worldline Card - Pin API
  phrasing_intents:
  - id: displayPin
    intent: Display a card's PIN in the app
    question: How does an issuer show a cardholder's PIN inside the mobile app?
  - id: setPin
    intent: Set a card's PIN after creation
    question: How does an issuer set a cardholder's PIN after the card is created?
  - id: displayPinByIssuerExtRef
    intent: Show the PIN for a card (external reference)
    question: How does an issuer pull a cardholder's PIN into their mobile app using the external card reference?
  - id: displayPinByPan
    intent: Display a card's PIN by PAN and expiry
    question: How can an issuer display a card's PIN when only the PAN and expiry date are known?
  - id: setPinByPan
    intent: Set a card's PIN by PAN and expiry
    question: Can an issuer set a card's PIN when only the PAN and expiry date are available?
  - id: setPinByIssuerExtRef
    intent: Set a card PIN (external reference)
    question: How does an issuer set a PIN on a card after it's created, using the external card reference?
  phrasing_ops: 6
  slug: worldline-card-pin-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Card Pin Try Counter Api Controller
  name: Worldline Card - Pin Try Counter API
  phrasing_intents:
  - id: resetPinTryCounter
    intent: Reset a card's PIN try counter
    question: How do I reset the PIN try counter on a card?
  - id: resetPinTryCounterByIssuerExtRef
    intent: Reset PIN try counter by external card reference
    question: How do I clear the wrong-PIN attempts on a card I only know by its external reference?
  phrasing_ops: 2
  slug: worldline-card-pin-try-counter-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Company Address Api Controller
  name: Worldline Company - Address API
  phrasing_intents:
  - id: createCompanyAddressByCustomerRef
    intent: Create an address for a company customer
    question: How do I add a postal address for a company customer?
  - id: retrieveCompanyAddressByCustomerRefAndAddressRef
    intent: Get a company address by customer reference
    question: What is the company's mailing address when I only have the company's customer reference?
  - id: modifyCompanyAddress
    intent: Update a company customer's address
    question: How do I change the postal address of a company customer?
  - id: retrieveCompanyAddressByCustomerRefAndExtAddressRef
    intent: Get a company address by its external reference
    question: Can I find a company address using the external reference I gave it?
  - id: modifyCompanyAddressByCustomerRefAndExtAddressRef
    intent: Update a company address by its external reference
    question: How do I edit a company address when I only have its external reference?
  - id: createCompanyAddressByCustomerIssuerExtRef
    intent: Add an address to a company by its external reference
    question: How can I add a head office postal address to a company using its external customer reference?
  - id: retrieveCompanyByIssuerExtRefAndAddressRef
    intent: Get a company address by its address reference
    question: What does a company's current address look like when I have its address reference?
  - id: modifyCompanyAddressByCustomerExtRefAndAddressRef
    intent: Update a company address by external reference
    question: How do I correct the email on a company address I identified by external reference?
  phrasing_ops: 26
  slug: worldline-company-address-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Company Api Controller
  name: Worldline Company API
  phrasing_intents:
  - id: retrieveCompanyByCustomerRef
    intent: Get a company's details by customer reference
    question: How do I look up a company's details using its customer reference?
  - id: updateCompany
    intent: Replace a company's details
    question: How do I change a company's corporate name or VAT code in full?
  - id: updateCompanyPartially
    intent: Patch a company's details
    question: Can I change just a company's VAT code without resending everything?
  - id: listCompanyHistory
    intent: List a company's update history
    question: What changed on a company's record over time?
  - id: retrieveCompanyByIssuerExtRef
    intent: Get company information by issuer customer reference
    question: Is it possible to look up a company's profile using only the issuer customer reference?
  - id: updateCompanyByIssuerExtRef
    intent: Replace a company's attributes by issuer external reference
    question: Can I overwrite every attribute of a company when I look it up by its issuer external reference?
  - id: updateCompanyPartiallyByIssuerExtRef
    intent: Patch a company's attributes by issuer external reference
    question: Can I change just the activity code of a company when I look it up by its issuer external reference?
  - id: listCompanyHistoryByIssuerExtRef
    intent: List a company's change history by issuer customer reference
    question: What changes have been made to a company's profile over time, fetched by its issuer customer reference?
  phrasing_ops: 18
  slug: worldline-company-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Company Related Api Controller
  name: Worldline Company - Related API
  phrasing_intents:
  - id: listCorporateContract
    intent: List a company's corporate contracts
    question: What contracts does a company hold with the issuer?
  - id: listCorporateContractByExtRef
    intent: List a company's contracts by external reference
    question: Can I find a company's contracts using its external customer reference?
  phrasing_ops: 2
  slug: worldline-company-related-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Contract Api Controller
  name: Worldline Contract API
  phrasing_intents:
  - id: getBrandAdvice
    intent: Get brand advice for a card contract
    question: Which card brand should I choose for a new card on a contract?
  - id: adviceProductExtension
    intent: Get a product extension advice
    question: What product extension should a new card on a contract use?
  - id: retrieveBrandAdviceConfigByIssuerProductExtRef
    intent: Get a product's brand advice config
    question: What brand advice algorithm is configured for a product?
  - id: modifyBrandAdviceConfigByIssuerProductExtRef
    intent: Update a product's brand advice config
    question: Can I change the brand advice algorithm settings for a product?
  - id: createConsumerContract
    intent: Create a consumer contract
    question: How do I create a new consumer contract with its first card?
  - id: signContract
    intent: Sign a contract by contract reference
    question: How do I sign a contract using its contract reference?
  - id: signExternalContract
    intent: Sign a contract by external reference
    question: How do I sign a contract using its issuer external reference?
  - id: retrieveContractByIssuerExtRef
    intent: Get a contract by external reference
    question: How do I look up a contract using its issuer external reference?
  phrasing_ops: 75
  slug: worldline-contract-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Contract Global Search API Controller
  name: Worldline Contract - Global Search API
  phrasing_intents:
  - id: globalSearchContract
    intent: Search consumer card contracts
    question: How do I find a card contract by a card's PAN?
  phrasing_ops: 1
  slug: worldline-contract-global-search-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Corporate Contract API Controller
  name: Worldline Corporate Contract API
  phrasing_intents:
  - id: retrieveCorporateEmployeeAccounts
    intent: Get one employee card account
    question: How do I look up a single employee card account by its reference?
  - id: updateCorporateEmployeeAccount
    intent: Update a corporate employee account
    question: Can I change which invoice delivery channel an employee account uses?
  - id: retrieveCorporateEmployeeAccountsWithExtAccountRef
    intent: Get an employee account by its external reference
    question: How do I find an employee card account using its issuer external reference?
  - id: updateCorporateEmployeeAccountByExtAccount
    intent: Update a corporate employee account by external reference
    question: Can I update an employee account using the account's external reference?
  - id: retrieveCorporateEmployeeAccountsWithExtContractRefAndExtAccountRef
    intent: Get an employee account by external contract and account ref
    question: How do I find an employee card account using the external reference of its contract?
  - id: updateCorporateEmployeeAccountByExtContractAndExtAccount
    intent: Update employee account by external contract and account
    question: Can I update an employee account when I only have the external contract reference and the external account reference?
  - id: retrieveCorporateEmployeeAccountsWithExtContractRef
    intent: Retrieve a corporate employee account by external contract
    question: How do I look up one employee account when I only have the external contract reference?
  - id: updateCorporateEmployeeAccountByExtContractAndAccount
    intent: Update employee account by external contract reference
    question: Can I update an employee account when I have the external contract reference and the account's own reference?
  phrasing_ops: 43
  slug: worldline-corporate-contract-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Corporate Contract Global Search API Controller
  name: Worldline Corporate Contract - Global Search API
  phrasing_intents:
  - id: searchCorporateContracts
    intent: Search corporate contracts
    question: How do I find corporate contracts by company name?
  phrasing_ops: 1
  slug: worldline-corporate-contract-global-search-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Credit Transfer Api Controller
  name: Worldline Credit Transfer API
  phrasing_intents:
  - id: createCreditTransfer
    intent: Transfer funds from a card account to a bank account
    question: How do I pay a beneficiary from a card account's credit balance?
  - id: retrieveCreditTransfer
    intent: Get a credit transfer instruction
    question: What is the status of a credit transfer I created?
  - id: cancelCreditTransfer
    intent: Cancel a credit transfer
    question: How do I stop a card account credit transfer before it goes out?
  phrasing_ops: 3
  slug: worldline-credit-transfer-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: The Currency Conversion (Extended services) API from Worldline — 1 operation(s) for currency conversion (extended services).
  name: Worldline Currency Conversion (Extended services) API
  phrasing_intents:
  - id: exchangeRate
    intent: Get an exchange rate for a payment amount
    question: What is the exchange rate from euros to US dollars for a payment?
  phrasing_ops: 1
  slug: worldline-currency-conversion-extended-services-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Customer Address Api Controller
  name: Worldline Customer - Address API
  slug: worldline-customer-address-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Customer Api Controller
  name: Worldline Customer API
  phrasing_intents:
  - id: listCustomers
    intent: Search cardholders
    question: How do I find a cardholder by last name?
  - id: createCustomer
    intent: Create a cardholder
    question: How do I add a new cardholder to an issuer?
  - id: retrieveCustomerByIssuerExtRef
    intent: Get a cardholder by issuer reference
    question: How do I look up a cardholder using the reference the issuer gave me?
  - id: updateCustomerByIssuerExtRef
    intent: Update a customer by external reference
    question: How do I update a cardholder's details when I only know their issuer external reference?
  - id: updateCustomerPartiallyByIssuerExtRef
    intent: Partially update a cardholder by issuer reference
    question: Can I change just a cardholder's phone number using their external reference?
  - id: listCustomerHistoryByIssuerExtRef
    intent: List a cardholder's update history
    question: How do I see the change history of a cardholder?
  - id: listAddressesForCustomerByIssuerExtRef
    intent: List a cardholder's addresses
    question: How do I get all the addresses on file for a cardholder?
  - id: retrieveCustomer
    intent: Get a cardholder's details
    question: How do I look up a cardholder's full profile by customer reference?
  phrasing_ops: 18
  slug: worldline-customer-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Customer Related Api Controller
  name: Worldline Customer - Related API
  phrasing_intents:
  - id: listAccountsForAccountOwnerByIssuerExtRef
    intent: List accounts for a cardholder by external reference
    question: Which accounts are linked to a cardholder when I only have the issuer customer external reference?
  - id: listCardContractsForCardHolderByIssuerExtRef
    intent: List card contracts for a cardholder by external reference
    question: What card contracts does a cardholder have when I only know their external reference?
  - id: listContractsForContractOwnerByIssuerExtRef
    intent: List all contracts a customer is in, by external reference
    question: Which contracts is a customer a party to, when I only have their external reference?
  - id: listAccountsForAccountOwner
    intent: List accounts for a cardholder
    question: Which accounts are linked to a cardholder?
  - id: createAddressAndSubscription
    intent: Create an address and subscribe to an add-on for a customer
    question: How do I add a new postal address and subscribe a customer to an add-on service?
  - id: createAddressAndSubscriptionByCustomerIssuerExtRef
    intent: Create an address for a customer
    question: How do I add a new address for a cardholder?
  - id: listCardContractsForCardHolder
    intent: List card contracts for a cardholder
    question: What card contracts is a particular cardholder linked to?
  - id: listContractsForContractOwner
    intent: List all contracts a customer is linked to
    question: Which contracts is a customer linked to, whether as owner, card holder or account owner?
  phrasing_ops: 8
  slug: worldline-customer-related-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: The Debtor Preference Retrieval API from Worldline — 1 operation(s) for debtor preference retrieval.
  name: Worldline Debtor Preference Retrieval API
  phrasing_intents:
  - id: getAllPsuBanksWithAccounts
    intent: Get a payer's preferred bank and account
    question: Which bank and account does a payer prefer for payments?
  phrasing_ops: 1
  slug: worldline-debtor-preference-retrieval-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Direct Debit Api Controller
  name: Worldline Direct Debit API
  phrasing_intents:
  - id: createDirectDebit
    intent: Request a direct debit to increase open to buy
    question: How do I increase a cardholder's open to buy by debiting their bank account?
  - id: retrieveDirectDebit
    intent: Get a direct debit instruction
    question: What is the status of a direct debit I requested?
  - id: cancelDirectDebit
    intent: Cancel a direct debit not yet collected
    question: Can I cancel a direct debit that hasn't been collected yet?
  phrasing_ops: 3
  slug: worldline-direct-debit-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Dispute Api Controller
  name: Worldline Dispute API
  phrasing_intents:
  - id: createDispute
    intent: Open a dispute folder for a disputed operation
    question: How do I open a dispute folder for a transaction my issuer already disputed?
  - id: getDisputeFolderInformation
    intent: Get a dispute folder's details
    question: What is the status of a dispute folder I opened?
  - id: getDisputeFolderInfoByExternalOperationReference
    intent: Get a dispute folder for an operation
    question: Which dispute folder was opened for a disputed transaction?
  - id: getDisputeFolderInfoByIssDisputeExtRef
    intent: Get a card dispute folder
    question: What is the reason and status of a card dispute?
  - id: createPosting
    intent: Post a refund or write-off to a dispute folder
    question: How do I post a refund to a dispute folder?
  - id: createPostingByIssDisputeExtRef
    intent: Post a chargeback outcome to a dispute
    question: How do I write off a disputed charge to the issuer account?
  - id: createEvent
    intent: Add an event to a dispute folder
    question: How do I record a communication with the cardholder inside a dispute folder?
  - id: createEventByIssDisputeExtRef
    intent: Add an event to a dispute
    question: How do I note a communication from the cardholder to a dispute?
  phrasing_ops: 13
  slug: worldline-dispute-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Event Store Controller
  name: Worldline Event Store API
  phrasing_intents:
  - id: getByIssuerIdBusinessRefTypeBusinessRefValAndEventDateBetweenDays
    intent: List business events on a reference
    question: What events happened on a card or account between two dates?
  - id: addEventByIssuerIdBusinessRefTypeAndBusinessRefValue
    intent: Add a business event
    question: How do I record a comment on a card or account?
  - id: getByIssuerIdBusinessRefTypeValMapAndEventDateBetweenDays
    intent: Search events across references
    question: Can I search events across several cards or accounts at once?
  phrasing_ops: 3
  slug: worldline-event-store-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: The Holding API from Worldline — 3 operation(s) for holding.
  name: Worldline Holding API
  phrasing_intents:
  - id: getHoldingOverviewList
    intent: List holdings for an acquirer
    question: Which holdings does an acquirer have?
  - id: PostHolding
    intent: Add a holding
    question: How do I add a new holding for an acquirer?
  - id: getHolding
    intent: Get a holding
    question: What are the details of one holding?
  - id: deleteHolding
    intent: Terminate a holding
    question: How do I terminate a holding?
  - id: patchHolding
    intent: Rename a holding
    question: How do I rename a holding?
  - id: getHoldingAddresses
    intent: List a holding's addresses
    question: Where is a holding located?
  phrasing_ops: 6
  slug: worldline-holding-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: The Interchange fee API from Worldline — 7 operation(s) for interchange fee.
  name: Worldline Interchange fee API
  phrasing_intents:
  - id: getInterchangeFee
    intent: Get the interchange fee for one transaction
    question: What interchange fee was charged on a specific card transaction?
  - id: getInterchangeFeeListForPayment
    intent: List interchange fees for a payment
    question: Which interchange fees were charged on a payment?
  - id: getInterchangeFeeOnMerchantHierarchyLevel
    intent: List interchange fees for a holding
    question: What interchange fees apply to a whole holding of merchants?
  - id: getInterchangeFeeOnMerchantLevel
    intent: List interchange fees for a merchant
    question: What interchange fees apply to one merchant?
  - id: getInterchangeFeeOnContractLevel
    intent: List interchange fees for a contract
    question: What interchange fees apply to a contract?
  - id: getInterchangeFeeOnSiteLevel
    intent: List interchange fees for a site
    question: What interchange fees apply to one site?
  - id: getInterchangeFeeOnTerminalLevel
    intent: List interchange fees for a terminal
    question: What interchange fees apply to one terminal?
  phrasing_ops: 7
  slug: worldline-interchange-fee-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Issuer Api Controller
  name: Worldline Issuer API
  phrasing_intents:
  - id: listIssuers
    intent: List issuers
    question: Which issuers are configured in the issuing solution?
  phrasing_ops: 1
  slug: worldline-issuer-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Issuer Velocity Limit Controller
  name: Worldline Issuer - Velocity Limit API
  phrasing_intents:
  - id: getDefaultVelocityLimitsForIssuer
    intent: Get default velocity limits for an issuer
    question: What are the default daily and monthly transaction limits for my issuer?
  phrasing_ops: 1
  slug: worldline-issuer-velocity-limit-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: The Merchant API from Worldline — 4 operation(s) for merchant.
  name: Worldline Merchant API
  phrasing_intents:
  - id: getMerchantOverviewList
    intent: Search merchants
    question: Which merchants operate under a given acquirer?
  - id: PostMerchant
    intent: Add a merchant
    question: How do I onboard a new merchant into an acquirer?
  - id: getMerchant
    intent: Retrieve a merchant
    question: What details are stored for a specific merchant?
  - id: deleteMerchant
    intent: Remove a merchant
    question: How do I delete a merchant from my contract system?
  - id: patchMerchant
    intent: Update a merchant
    question: Can I change a merchant's name or VAT number in the contract?
  - id: getMerchantAddresses
    intent: List a merchant's addresses
    question: Where is a merchant's business address listed in the contract?
  - id: postMerchantAddresses
    intent: Add addresses to a merchant
    question: How do I add a business or invoice address to a merchant?
  - id: patchMerchantAddresses
    intent: Update a merchant's addresses
    question: Can I change the business address of an existing merchant?
  phrasing_ops: 9
  slug: worldline-merchant-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Message Subscription Api Controller
  name: Worldline Message - Subscription API
  phrasing_intents:
  - id: createSubscription
    intent: Subscribe an issuer to card contract messages
    question: How do I get an issuer's card contracts sent to my endpoint?
  - id: searchSubscriptions
    intent: Search an issuer's message subscriptions
    question: Which message subscriptions exist for an issuer?
  - id: getSubscriptionByReference
    intent: Get a message subscription by reference
    question: What services is a particular message subscription subscribed to?
  - id: modifySubscriptionByReference
    intent: Change a message subscription
    question: How do I change which services a message subscription covers?
  - id: deleteSubscriptionByReference
    intent: Delete a message subscription
    question: How do I stop an issuer's card contract messages going to my endpoint?
  phrasing_ops: 5
  slug: worldline-message-subscription-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Message Subscription Event Api Controller
  name: Worldline Message - Subscription Event API
  phrasing_intents:
  - id: getSubscriptionEventsBySubscriptionServiceReference
    intent: List events for a subscription service
    question: What events have been published for a card subscription service?
  - id: createSubscriptionEvent
    intent: Subscribe a service to an event
    question: How do I subscribe a card service to an event?
  - id: getSubscriptionEventByReference
    intent: Get one subscription event
    question: What are the details of a single subscription event?
  - id: modifySubscriptionEventByReference
    intent: Change a subscription event
    question: How do I change the event a subscription service is subscribed to?
  - id: deleteSubscriptionEventByReference
    intent: Delete a subscription event
    question: How do I unsubscribe a service from an event?
  phrasing_ops: 5
  slug: worldline-message-subscription-event-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Message Subscription Service Api Controller
  name: Worldline Message - Subscription Service API
  phrasing_intents:
  - id: getSubscriptionServicesBySubscriptionReference
    intent: List the services on a subscription
    question: Which services are subscribed to a card issuing subscription?
  - id: createSubscriptionService
    intent: Subscribe a service to a subscription
    question: How do I subscribe a new service to an existing subscription?
  - id: getSubscriptionServiceByReference
    intent: Get one subscription service
    question: What events and contacts does a specific subscription service have?
  - id: modifySubscriptionServiceByReference
    intent: Change a subscription service
    question: Can I change which events a subscription service listens for?
  - id: deleteSubscriptionServiceByReference
    intent: Delete a subscription service
    question: How do I stop a service from receiving subscription events?
  phrasing_ops: 5
  slug: worldline-message-subscription-service-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Apple Pay Controller
  name: Worldline Mobile Payment Operations API
  phrasing_intents:
  - id: createAppleTokenizedCard
    intent: Provision an Apple Pay token for a card
    question: How do I push an Apple Pay token to a card?
  - id: createVtsTokenizedCard
    intent: Provision a VTS Google or Samsung token for a card
    question: How do I provision a Google or Samsung token for a card through VTS?
  - id: createMdesTokenizedCard
    intent: Provision a Mastercard MDES token for a card
    question: How do I provision a Mastercard MDES token for a card?
  - id: getCryptoOTPByToken
    intent: Generate a crypto OTP for a token
    question: How do I generate a crypto OTP for a token?
  - id: getCryptoOTPByCardReference
    intent: Generate a crypto OTP for a card
    question: How do I generate a one-time password for a cardholder's card?
  - id: getTokenData_1
    intent: List tokens attached to a card
    question: Which tokens are attached to a card?
  - id: getTokenDetails
    intent: Get details of a token
    question: What details are stored for a token?
  - id: updateToken
    intent: Update a token's status
    question: How do I update a token's status?
  phrasing_ops: 16
  slug: worldline-mobile-payment-operations-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Operation Global Search API Controller
  name: Worldline Operation - Global Search API
  phrasing_intents:
  - id: globalSearchOperation
    intent: Search card operations across accounts and contracts
    question: How do I find card operations for a particular issuer company?
  phrasing_ops: 1
  slug: worldline-operation-global-search-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: The Payment API from Worldline — 5 operation(s) for payment.
  name: Worldline Payment API
  phrasing_intents:
  - id: getPayment
    intent: Get one payment by id
    question: How do I look up a single payment by its id?
  - id: getPaymentsForSearchCriteria
    intent: Search a merchant's payments between dates
    question: How do I pull a merchant's payments for a date range?
  - id: getPaymentsForHolding
    intent: List payments on a holding
    question: Which payments are linked to a specific holding?
  - id: getPaymentsForMerchant
    intent: List a merchant's payments
    question: How do I see all payments made by one merchant?
  - id: getPaymentsForContract
    intent: List payments on a contract
    question: Which payments are associated with a contract?
  phrasing_ops: 5
  slug: worldline-payment-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: The Payment Initiation Service API from Worldline — 11 operation(s) for payment initiation service.
  name: Worldline Payment Initiation Service API
  phrasing_intents:
  - id: paymentInitiate
    intent: Initiate a payment on behalf of the user
    question: How do I pay a customer's invoice through open banking?
  - id: paymentStatus
    intent: Check a payment's status
    question: Has my payment been completed yet?
  - id: paymentConfirmation
    intent: Confirm a payment
    question: How do I confirm a payment after the user approves it?
  - id: paymentIdentification
    intent: Identify the user in a decoupled flow
    question: How do I identify the user after a decoupled payment initiation?
  - id: getPaymentsByPaymentIdQrcode
    intent: Get a payment's QR code
    question: Can I generate a QR code for a payment?
  - id: paymentAuthorisation
    intent: Authorise a payment
    question: How do I authorise a payment when several users must approve it?
  - id: paymentAuthorisationUpdate
    intent: Update a payment authorisation
    question: Can I change the authorisation method on a payment?
  - id: paymentCancellation
    intent: Cancel a payment
    question: How do I cancel a payment on behalf of the user?
  phrasing_ops: 11
  slug: worldline-payment-initiation-service-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: The Periodic Payment Initiation Service (Extended service) API from Worldline — 10 operation(s) for periodic payment initiation service (extended service).
  name: Worldline Periodic Payment Initiation Service (Extended service) API
  phrasing_intents:
  - id: periodicPaymentInitiate
    intent: Initiate a periodic payment
    question: How do I set up a recurring payment for a customer?
  - id: periodicPaymentStatus
    intent: Check a periodic payment's status
    question: Has my periodic payment been completed yet?
  - id: periodicPaymentConfirmation
    intent: Confirm a periodic payment
    question: How do I confirm a periodic payment after the PSU authorizes it?
  - id: PeriodicPaymentIdentification
    intent: Identify the PSU for a periodic payment
    question: How do I identify the payer in a decoupled periodic payment flow?
  - id: periodicPaymentAuthorisation
    intent: Authorise a periodic payment
    question: How do I authorise a periodic payment when multiple payers are involved?
  - id: periodicPaymentAuthorisationUpdate
    intent: Update a periodic payment authorisation
    question: How do I change the authentication method on a periodic payment authorisation?
  - id: periodicPaymentCancellation
    intent: Cancel a periodic payment
    question: How do I cancel a recurring payment on behalf of the customer?
  - id: periodicPaymentCancellationIdentification
    intent: Start cancelling a periodic payment (decoupled)
    question: How do I begin cancelling a periodic payment when the payer is not present?
  phrasing_ops: 10
  slug: worldline-periodic-payment-initiation-service-extended-service-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Product Override API Controller
  name: Worldline Product Override API
  phrasing_intents:
  - id: retrieveProductExtensionLoadBalancing
    intent: Get load balancing for product extensions
    question: How is card issuance distributed across product extension profiles?
  - id: modifyProductExtensionBalancing
    intent: Override product extension load balancing
    question: Can I change the device token threshold for a card product?
  - id: retrieveCardProducersLoadBalancing
    intent: Get load balancing between card producers
    question: How are card producers split for a card template?
  - id: modifyCardProducersLoadBalancing
    intent: Override card producer load balancing
    question: Can I change the percentages card producers use for new cards?
  phrasing_ops: 4
  slug: worldline-product-override-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: The Refund Initiation Service V3 (Extended services) API from Worldline — 6 operation(s) for refund initiation service v3 (extended services).
  name: Worldline Refund Initiation Service V3 (Extended services) API
  phrasing_intents:
  - id: refundInitiate
    intent: Initiate a refund
    question: How do I start a refund for a payment?
  - id: refundStatus
    intent: Check a refund's status
    question: Has my refund been processed yet?
  - id: refundConfirmation
    intent: Confirm a refund request
    question: How do I confirm a refund after the bank asks for it?
  - id: refundIdentification
    intent: Identify the payer for a refund
    question: How do I identify the payer in a decoupled refund?
  - id: refundAuthorisation
    intent: Authorise a refund explicitly
    question: How do I explicitly authorise a refund?
  - id: refundAuthorisationUpdate
    intent: Change a refund authorisation
    question: How do I change an existing refund authorisation?
  phrasing_ops: 6
  slug: worldline-refund-initiation-service-v3-extended-services-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: The Registration Resource API from Worldline — 1 operation(s) for registration resource.
  name: Worldline Registration Resource API
  phrasing_intents:
  - id: postV10WebauthnRegister
    intent: Start a WebAuthn registration session
    question: How do I begin registering a WebAuthn security key for a user?
  - id: patchV10WebauthnRegister
    intent: Finish a WebAuthn registration session
    question: How do I complete the WebAuthn registration with the attestation blob?
  phrasing_ops: 2
  slug: worldline-registration-resource-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: The Relying Party Resource API from Worldline — 2 operation(s) for relying party resource.
  name: Worldline Relying Party Resource API
  phrasing_intents:
  - id: postV10AdminRelyingParties
    intent: Create a relying party
    question: How do I register a new relying party for FIDO authentication?
  - id: patchV10AdminRelyingPartiesByIdOrigins
    intent: Declare allowed origins for a relying party
    question: How do I tell the FIDO server which origins a relying party is allowed from?
  phrasing_ops: 2
  slug: worldline-relying-party-resource-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: The Retrieve transaction totals API from Worldline — 2 operation(s) for retrieve transaction totals.
  name: Worldline Retrieve transaction totals API
  phrasing_intents:
  - id: getTotalsPerDayUsingGET
    intent: Get daily transaction totals
    question: How many purchases, refunds and chargebacks did a merchant have each day?
  - id: getTotalsPerMonthUsingGET
    intent: Get monthly transaction totals
    question: What were a terminal's monthly totals?
  phrasing_ops: 2
  slug: worldline-retrieve-transaction-totals-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: The Retrieve transaction totals per brand API from Worldline — 2 operation(s) for retrieve transaction totals per brand.
  name: Worldline Retrieve transaction totals per brand API
  phrasing_intents:
  - id: getBrandTotalsPerDayUsingGET
    intent: Get daily totals per brand
    question: How many purchases, refunds and chargebacks did each brand do each day?
  - id: getBrandTotalsPerMonthUsingGET
    intent: Get monthly totals per brand
    question: What were my monthly brand totals for a contract?
  phrasing_ops: 2
  slug: worldline-retrieve-transaction-totals-per-brand-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: The Scheduled Payment Initiation Service (Extended service) API from Worldline — 10 operation(s) for scheduled payment initiation service (extended service).
  name: Worldline Scheduled Payment Initiation Service (Extended service) API
  phrasing_intents:
  - id: scheduledPaymentInitiate
    intent: Initiate a scheduled payment
    question: How do I set up a recurring payment on behalf of a customer?
  - id: scheduledPaymentStatus
    intent: Check a scheduled payment's status
    question: Has my scheduled payment been completed yet?
  - id: scheduledPaymentConfirmation
    intent: Confirm a scheduled payment
    question: How do I confirm a scheduled payment after the bank asks for it?
  - id: scheduledPaymentIdentification
    intent: Identify the payer for a scheduled payment
    question: How do I identify the payer in a decoupled scheduled payment flow?
  - id: scheduledPaymentAuthorisation
    intent: Authorise a scheduled payment
    question: How do I authorise a scheduled payment when the payer has to confirm it?
  - id: scheduledPaymentAuthorisationUpdate
    intent: Update a scheduled payment authorisation
    question: How do I change the authentication method on a scheduled payment authorisation?
  - id: scheduledPaymentCancellation
    intent: Cancel a scheduled payment
    question: How do I cancel a scheduled payment on behalf of the customer?
  - id: scheduledPaymentCancellationIdentification
    intent: Identify the payer for a scheduled payment cancellation
    question: How do I start a decoupled cancellation of a scheduled scheduled payment?
  phrasing_ops: 10
  slug: worldline-scheduled-payment-initiation-service-extended-service-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: The Site API from Worldline — 8 operation(s) for site.
  name: Worldline Site API
  phrasing_intents:
  - id: getSiteOverviewList
    intent: List sites for an acquirer
    question: Which sites does an acquirer have set up?
  - id: postSiteCaid
    intent: Add a site using a Card Acceptor ID
    question: How do I add a site to a contract using its Card Acceptor ID?
  - id: getSiteCaid
    intent: Get a site by card acceptor ID
    question: What are the details of a site identified by its card acceptor ID?
  - id: deleteSiteCaid
    intent: Terminate a site by card acceptor ID
    question: How do I close a site when its card acceptor ID is known?
  - id: patchSiteCaid
    intent: Update a site by card acceptor ID
    question: Can I rename a site using its card acceptor ID?
  - id: getSiteAddressesCaid
    intent: Get a site's addresses by card acceptor ID
    question: What addresses are configured for a site by its card acceptor ID?
  - id: patchSitePatchSiteAddressCaidAddresses
    intent: Update a site's addresses by card acceptor ID
    question: Can I change a site's street name using its acceptor ID?
  - id: postSite
    intent: Add a site to a contract
    question: How do I add a new site under an existing contract?
  phrasing_ops: 17
  slug: worldline-site-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: The Statement API from Worldline — 4 operation(s) for statement.
  name: Worldline Statement API
  phrasing_intents:
  - id: getStatement
    intent: Get one statement by ID
    question: How do I pull a single statement by its ID?
  - id: searchStatements
    intent: List statements for an acquirer
    question: Which statements has my acquirer issued?
  - id: searchStatementsByMerchantId
    intent: List a merchant's statements
    question: What statements has a particular merchant received?
  - id: searchStatementsByContractId
    intent: List statements for a contract
    question: Which statements are tied to a specific contract?
  phrasing_ops: 4
  slug: worldline-statement-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: The Terminal API from Worldline — 10 operation(s) for terminal.
  name: Worldline Terminal API
  phrasing_intents:
  - id: getTerminalOverviewList
    intent: List terminals for an acquirer
    question: Which terminals are registered under my acquirer?
  - id: postSiteTerminalCaid
    intent: Add a terminal to a card acceptor site
    question: How do I add a new terminal to a card acceptor site?
  - id: getSiteTerminalCaid
    intent: Get a terminal at a card acceptor site
    question: What are the details of a terminal at a card acceptor site?
  - id: deleteSiteTerminalCaid
    intent: Terminate a terminal at a card acceptor site
    question: How do I retire a terminal at a card acceptor site?
  - id: patchSiteTerminalCaid
    intent: Update a terminal at a card acceptor site
    question: Can I change the merchant category code of a terminal at a card acceptor site?
  - id: getSiteTerminalAddressesCaid
    intent: Get addresses of a terminal at a card acceptor site
    question: Where is the terminal located at a card acceptor site?
  - id: postTerminal
    intent: Add a terminal to a contract site
    question: How do I add a terminal to a site under a contract?
  - id: getTerminal
    intent: Get a terminal under a contract site
    question: What are the details of a terminal at a contract site?
  phrasing_ops: 16
  slug: worldline-terminal-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: The Token Resource API from Worldline — 1 operation(s) for token resource.
  name: Worldline Token Resource API
  phrasing_intents:
  - id: postOauth2Token
    intent: Get an access token for the FIDO server
    question: How do I get an access token for the FIDO server?
  phrasing_ops: 1
  slug: worldline-token-resource-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Transaction API Controller
  name: Worldline Transaction API
  phrasing_intents:
  - id: retrieveTransactionDetailsByTransactionId
    intent: Get a card-issuing transaction's details
    question: What cardholder and merchant details are on a card-issuing transaction?
  - id: createDisputeFromTransaction
    intent: Dispute a card-issuing transaction
    question: How do I open a dispute on an issuing transaction?
  - id: getDisputeFolderInfoByTransactionId
    intent: Get a card-issuing dispute folder
    question: Is a card-issuing transaction disputed, and what's the reason?
  - id: getTransaction
    intent: Get an acquiring transaction (deprecated v2.0)
    question: Can I still use the older v2.0 call to fetch an acquiring transaction?
  - id: getTransactionById
    intent: Retrieve an acquiring transaction
    question: Can I look up an acquiring transaction by its transactionId?
  - id: getTransactionBySearchCriteria
    intent: Search acquiring transactions
    question: How do I find acquiring transactions by merchant reference or PSP reference?
  - id: getTransactionListByPaymentId
    intent: Get acquiring transactions for a payment
    question: Which acquiring transactions were paid out in a given payment?
  - id: getTransactionsOnHoldingLevel
    intent: Get acquiring transactions on a holding
    question: How do I see all acquiring transactions on a holding?
  phrasing_ops: 12
  slug: worldline-transaction-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: Transaction Global Search API Controller
  name: Worldline Transaction - Global Search API
  phrasing_intents:
  - id: searchTransaction
    intent: Search card transactions
    question: Can I find a card transaction by PAN or transaction ID?
  phrasing_ops: 1
  slug: worldline-transaction-global-search-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: The Transaction Lifecycle API from Worldline — 1 operation(s) for transaction lifecycle.
  name: Worldline Transaction Lifecycle API
  phrasing_intents:
  - id: getLifeCycle
    intent: Get a transaction's lifecycle stages
    question: How do I see the presentment and dispute history for a chargeback?
  phrasing_ops: 1
  slug: worldline-transaction-lifecycle-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: The User Resource API from Worldline — 2 operation(s) for user resource.
  name: Worldline User Resource API
  phrasing_intents:
  - id: getV10UsersByUsernameAuthenticators
    intent: List a user's authenticators
    question: Which authenticators are registered to a user?
  - id: deleteV10UsersByUsernameAuthenticatorsByAuthenticatorId
    intent: Remove a user's authenticator
    question: How do I remove a security key from a user?
  - id: patchV10UsersByUsernameAuthenticatorsByAuthenticatorId
    intent: Rename a user's authenticator
    question: Can I rename a user's security key?
  phrasing_ops: 3
  slug: worldline-user-resource-api
- baseURL: https://api.connect.worldline-solutions.com
  baseurl_source: declared
  description: The Health Check API from Worldline — 1 operation(s) for health check.
  name: Worldline Health Check API
  phrasing_intents:
  - id: getHealthCheckResponseUsingGET
    intent: Check the global status of the issuing solution
    question: Is the card issuing solution up and responding?
  phrasing_ops: 1
  slug: worldline-health-check-api
artifact_total: 333
asyncapis:
- description: ''
  name: Worldline Webhooks
  slug: worldline-webhooks
collections:
- collection_type: open
  name: Worldline Card Issuing Account - AccountState API
  slug: open-worldline-account-accountstate-api
- collection_type: open
  name: Worldline Card Issuing - AccountState Account API
  slug: open-worldline-account-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Account - Authorization API
  slug: open-worldline-account-authorization-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Account - Authorization Restriction API
  slug: open-worldline-account-authorization-restriction-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Account - Cvv2 Try Counter API
  slug: open-worldline-account-cvv2-try-counter-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Account - Future Update API
  slug: open-worldline-account-future-update-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Account - Insurance Contract API
  slug: open-worldline-account-insurance-contract-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Account - Offline Reservation API
  slug: open-worldline-account-offline-reservation-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Account - Operation API
  slug: open-worldline-account-operation-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Account - Statement API
  slug: open-worldline-account-statement-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Account - Temporary Credit Limit API
  slug: open-worldline-account-temporary-credit-limit-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Account - Velocity Limit API
  slug: open-worldline-account-velocity-limit-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Api Meta Info API
  slug: open-worldline-api-meta-info-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Authentication Resource API
  slug: open-worldline-authentication-resource-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Authorization API
  slug: open-worldline-authorization-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Bulk Payment Initiation Service (Extended service) API
  slug: open-worldline-bulk-payment-initiation-service-extended-service-api
- collection_type: open
  name: Worldline Issuing Account - AccountState Card API
  slug: open-worldline-card-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Card - CardPinState API
  slug: open-worldline-card-cardpinstate-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Card Contract API
  slug: open-worldline-card-contract-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Card - CVV API
  slug: open-worldline-card-cvv-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Card - EMV API
  slug: open-worldline-card-emv-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Card - Letter API
  slug: open-worldline-card-letter-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Card - LinkedAccountState API
  slug: open-worldline-card-linkedaccountstate-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Card - Order API
  slug: open-worldline-card-order-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Card - Pin API
  slug: open-worldline-card-pin-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Card - Pin Try Counter API
  slug: open-worldline-card-pin-try-counter-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Company - Address API
  slug: open-worldline-company-address-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Company API
  slug: open-worldline-company-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Company - Related API
  slug: open-worldline-company-related-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Contract API
  slug: open-worldline-contract-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Contract - Global Search API
  slug: open-worldline-contract-global-search-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Corporate Contract API
  slug: open-worldline-corporate-contract-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Corporate Contract - Global Search API
  slug: open-worldline-corporate-contract-global-search-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Credit Transfer API
  slug: open-worldline-credit-transfer-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Currency Conversion (Extended services) API
  slug: open-worldline-currency-conversion-extended-services-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Customer - Address API
  slug: open-worldline-customer-address-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Customer API
  slug: open-worldline-customer-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Customer - Related API
  slug: open-worldline-customer-related-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Debtor Preference Retrieval API
  slug: open-worldline-debtor-preference-retrieval-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Direct Debit API
  slug: open-worldline-direct-debit-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Dispute API
  slug: open-worldline-dispute-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Event Store API
  slug: open-worldline-event-store-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState HealthCheck API
  slug: open-worldline-healthcheck-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Holding API
  slug: open-worldline-holding-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Interchange fee API
  slug: open-worldline-interchange-fee-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Issuer API
  slug: open-worldline-issuer-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Issuer - Velocity Limit API
  slug: open-worldline-issuer-velocity-limit-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Merchant API
  slug: open-worldline-merchant-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Message - Subscription API
  slug: open-worldline-message-subscription-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Message - Subscription Event API
  slug: open-worldline-message-subscription-event-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Message - Subscription Service API
  slug: open-worldline-message-subscription-service-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Mobile Payment Operations API
  slug: open-worldline-mobile-payment-operations-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Operation - Global Search API
  slug: open-worldline-operation-global-search-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Payment API
  slug: open-worldline-payment-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Payment Initiation Service API
  slug: open-worldline-payment-initiation-service-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Periodic Payment Initiation Service (Extended service) API
  slug: open-worldline-periodic-payment-initiation-service-extended-service-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Product Override API
  slug: open-worldline-product-override-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Refund Initiation Service V3 (Extended services) API
  slug: open-worldline-refund-initiation-service-v3-extended-services-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Registration Resource API
  slug: open-worldline-registration-resource-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Relying Party Resource API
  slug: open-worldline-relying-party-resource-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Retrieve transaction totals API
  slug: open-worldline-retrieve-transaction-totals-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Retrieve transaction totals per brand API
  slug: open-worldline-retrieve-transaction-totals-per-brand-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Scheduled Payment Initiation Service (Extended service) API
  slug: open-worldline-scheduled-payment-initiation-service-extended-service-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Site API
  slug: open-worldline-site-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Statement API
  slug: open-worldline-statement-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Terminal API
  slug: open-worldline-terminal-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Token Resource API
  slug: open-worldline-token-resource-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Transaction API
  slug: open-worldline-transaction-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Transaction - Global Search API
  slug: open-worldline-transaction-global-search-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState Transaction Lifecycle API
  slug: open-worldline-transaction-lifecycle-api
- collection_type: open
  name: Worldline Card Issuing Account - AccountState User Resource API
  slug: open-worldline-user-resource-api
common:
- group: design
  href: https://artifacts.apis.io/worldline/asyncapi/worldline-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/worldline-webhooks.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.connect.worldline-solutions.com/documentation/api-versioning/
- group: design
  href: https://artifacts.apis.io/worldline/lifecycle/worldline-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/worldline-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/worldline/errors/worldline-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/worldline-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/worldline/conformance/worldline-conformance.yml
  title: ''
  type: Conformance
  url: conformance/worldline-conformance.yml
- group: other
  href: https://artifacts.apis.io/worldline/hosts/worldline-hosts.yml
  title: ''
  type: Hosts
  url: hosts/worldline-hosts.yml
- group: other
  href: https://artifacts.apis.io/worldline/vendors/worldline-vendors.yml
  title: ''
  type: Vendors
  url: vendors/worldline-vendors.yml
- group: build
  href: https://artifacts.apis.io/worldline/packages/worldline-packages.yml
  title: ''
  type: SDKs
  url: packages/worldline-packages.yml
- group: build
  href: https://artifacts.apis.io/worldline/packages/worldline-packages.yml
  title: ''
  type: Packages
  url: packages/worldline-packages.yml
- group: start
  title: ''
  type: Login
  url: https://worldline.com/en/home/top-navigation/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.connect.worldline-solutions.com/getting-started/index
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/worldline
- group: auth
  href: https://artifacts.apis.io/worldline/security/worldline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/worldline-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://worldline.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.acquiring.worldline-solutions.com/api-reference
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.worldline.com/en/home
- group: operate
  title: ''
  type: Support
  url: https://support.worldline.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://developer.worldline.com/en/compliancy/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.worldline.com/en/compliancy/terms-of-use
- group: docs
  title: ''
  type: Documentation
  url: https://developer.worldline.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/worldline-global-collect
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wl-online-payments-direct
- group: design
  href: https://artifacts.apis.io/worldline/rules/worldline-rules.yml
  title: ''
  type: Spectral
  url: rules/worldline-rules.yml
- group: design
  href: https://artifacts.apis.io/worldline/json-ld/worldline-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/worldline-context.jsonld
- group: design
  href: https://artifacts.apis.io/worldline/vocabulary/worldline-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/worldline-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/worldline/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/worldline/data-model/worldline-data-model.yml
  title: ''
  type: DataModel
  url: data-model/worldline-data-model.yml
- group: design
  href: https://artifacts.apis.io/worldline/conventions/worldline-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/worldline-conventions.yml
- group: design
  href: https://artifacts.apis.io/worldline/conventions/worldline-conventions.yml
  title: ''
  type: Conventions
  url: conventions/worldline-conventions.yml
- group: design
  href: https://artifacts.apis.io/worldline/errors/worldline-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/worldline-problem-types.yml
- group: other
  href: https://artifacts.apis.io/worldline/capabilities/worldline-capability-edges.yml
  title: Worldline Business Capability Map
  type: CapabilityMap
  url: capabilities/worldline-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/worldline/agentic-access/worldline-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/worldline-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/worldline/authentication/worldline-authentication.yml
  title: ''
  type: Authentication
  url: authentication/worldline-authentication.yml
- group: auth
  href: https://artifacts.apis.io/worldline/scopes/worldline-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/worldline-scopes.yml
- group: start
  title: ''
  type: Portal
  url: https://developer.worldline.com/en/home
- group: start
  title: ''
  type: FinancialServicesPortal
  url: https://financial-services.developer.worldline.com/home
- group: start
  title: ''
  type: Signup
  url: https://financial-services.developer.worldline.com/user/register
- group: commercial
  href: https://artifacts.apis.io/worldline/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/worldline/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/worldline/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: commercial
  href: https://artifacts.apis.io/worldline/terms/worldline-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/worldline-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/worldline/privacy/worldline-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/worldline-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/worldline/data-license/worldline-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/worldline-data-license.yml
created: '2026-11-08'
description: Worldline is a global payments and financial services provider offering acquiring, processing, and digital payment solutions for merchants and partners. Through its developer portal, Worldline exposes APIs that enable partners to integrate card‑based authorizations, refunds, recurring payments, and other transaction services. The platform supports multiple currencies, strong customer authentication, and comprehensive reporting, helping businesses streamline payment operations worldwide.
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
json_schemas:
- name: AddCardsAccountsRequest
  property_count: 7
  slug: worldline-add-cards-accounts-request
- name: AddCorporateContractEntityRequest
  property_count: 3
  slug: worldline-add-corporate-contract-entity-request
- name: AddCorporateEmployeeCardsAndAccountsRequest
  property_count: 2
  slug: worldline-add-corporate-employee-cards-and-accounts-request
- name: AddCorporateVcaServiceCardsAndAccountsRequest
  property_count: 2
  slug: worldline-add-corporate-vca-service-cards-and-accounts-request
- name: ApiResponseEntityAddressVersions
  property_count: 2
  slug: worldline-api-response-entity-address-versions
- name: ApiResponseEntityCancelAccountDelinquencyResponse
  property_count: 2
  slug: worldline-api-response-entity-cancel-account-delinquency-response
- name: ApiResponseEntityCancelAccountFutureUpdateResponse
  property_count: 2
  slug: worldline-api-response-entity-cancel-account-future-update-response
- name: ApiResponseEntityCancelCloseCardContractResponse
  property_count: 2
  slug: worldline-api-response-entity-cancel-close-card-contract-response
- name: ApiResponseEntityCancelCreditTransferResponse
  property_count: 2
  slug: worldline-api-response-entity-cancel-credit-transfer-response
- name: ApiResponseEntityCancelDirectDebitResponse
  property_count: 2
  slug: worldline-api-response-entity-cancel-direct-debit-response
- name: ApiResponseEntityCancelOfflineReservationResponse
  property_count: 2
  slug: worldline-api-response-entity-cancel-offline-reservation-response
- name: ApiResponseEntityCardPinStateList
  property_count: 2
  slug: worldline-api-response-entity-card-pin-state-list
- name: ApiResponseEntityCardPinState
  property_count: 2
  slug: worldline-api-response-entity-card-pin-state
- name: ApiResponseEntityCloseCardContractResponse
  property_count: 2
  slug: worldline-api-response-entity-close-card-contract-response
- name: ApiResponseEntityCloseInsuranceContractResponse
  property_count: 2
  slug: worldline-api-response-entity-close-insurance-contract-response
- name: ApiResponseEntityCreateAccountFutureUpdateResponse
  property_count: 2
  slug: worldline-api-response-entity-create-account-future-update-response
- name: ApiResponseEntityCreateAddressAndSubscriptionResponse
  property_count: 2
  slug: worldline-api-response-entity-create-address-and-subscription-response
- name: ApiResponseEntityCreateAddressUsageResponse
  property_count: 2
  slug: worldline-api-response-entity-create-address-usage-response
- name: ApiResponseEntityCreateAuthorizationRestrictionOverride
  property_count: 2
  slug: worldline-api-response-entity-create-authorization-restriction-override
- name: ApiResponseEntityCreateContactResponse
  property_count: 2
  slug: worldline-api-response-entity-create-contact-response
- name: ApiResponseEntityCreateCreditTransferResponse
  property_count: 2
  slug: worldline-api-response-entity-create-credit-transfer-response
- name: ApiResponseEntityCreateCustomerResponse
  property_count: 2
  slug: worldline-api-response-entity-create-customer-response
- name: ApiResponseEntityCreateDirectDebitResponse
  property_count: 2
  slug: worldline-api-response-entity-create-direct-debit-response
- name: ApiResponseEntityCreateInsuranceContractResponse
  property_count: 2
  slug: worldline-api-response-entity-create-insurance-contract-response
- name: ApiResponseEntityCreateInsuranceEventResponse
  property_count: 2
  slug: worldline-api-response-entity-create-insurance-event-response
- name: ApiResponseEntityCreateOfflineReservationResponse
  property_count: 2
  slug: worldline-api-response-entity-create-offline-reservation-response
- name: ApiResponseEntityCreateTemporaryCreditLimitResponse
  property_count: 2
  slug: worldline-api-response-entity-create-temporary-credit-limit-response
- name: ApiResponseEntityCreateVelocityLimitOverride
  property_count: 2
  slug: worldline-api-response-entity-create-velocity-limit-override
- name: ApiResponseEntityCreditTransfer
  property_count: 2
  slug: worldline-api-response-entity-credit-transfer
- name: ApiResponseEntityDeactivateAddressResponse
  property_count: 2
  slug: worldline-api-response-entity-deactivate-address-response
- name: ApiResponseEntityDeleteAddressUsageResponse
  property_count: 2
  slug: worldline-api-response-entity-delete-address-usage-response
- name: ApiResponseEntityDeleteAuthorizationRestrictionOverride
  property_count: 2
  slug: worldline-api-response-entity-delete-authorization-restriction-override
- name: ApiResponseEntityDeleteCardLetterResponse
  property_count: 2
  slug: worldline-api-response-entity-delete-card-letter-response
- name: ApiResponseEntityDeleteTemporaryCreditLimitResponse
  property_count: 2
  slug: worldline-api-response-entity-delete-temporary-credit-limit-response
- name: ApiResponseEntityDeleteVelocityLimitOverride
  property_count: 2
  slug: worldline-api-response-entity-delete-velocity-limit-override
- name: ApiResponseEntityDirectDebit
  property_count: 2
  slug: worldline-api-response-entity-direct-debit
- name: ApiResponseEntityEmptyEntity
  property_count: 2
  slug: worldline-api-response-entity-empty-entity
- name: ApiResponseEntityEMVCommands
  property_count: 2
  slug: worldline-api-response-entity-emvcommands
- name: ApiResponseEntityEnquireVelocityChecks
  property_count: 2
  slug: worldline-api-response-entity-enquire-velocity-checks
- name: ApiResponseEntityEventStoreList
  property_count: 2
  slug: worldline-api-response-entity-event-store-list
- name: ApiResponseEntityGenerateCardLetterResponse
  property_count: 2
  slug: worldline-api-response-entity-generate-card-letter-response
- name: ApiResponseEntityGetAccountStates
  property_count: 2
  slug: worldline-api-response-entity-get-account-states
- name: ApiResponseEntityGetAuthorizationRestrictionOverrideHistory
  property_count: 2
  slug: worldline-api-response-entity-get-authorization-restriction-override-history
- name: ApiResponseEntityGetAuthorizationRestrictionOverrides
  property_count: 2
  slug: worldline-api-response-entity-get-authorization-restriction-overrides
- name: ApiResponseEntityGetAuthorization
  property_count: 2
  slug: worldline-api-response-entity-get-authorization
- name: ApiResponseEntityGetAuthorizations
  property_count: 2
  slug: worldline-api-response-entity-get-authorizations
- name: ApiResponseEntityGetBusinessCase
  property_count: 2
  slug: worldline-api-response-entity-get-business-case
- name: ApiResponseEntityGetBusinessCases
  property_count: 2
  slug: worldline-api-response-entity-get-business-cases
- name: ApiResponseEntityGetCvvResponse
  property_count: 2
  slug: worldline-api-response-entity-get-cvv-response
- name: ApiResponseEntityGetPinResponse
  property_count: 2
  slug: worldline-api-response-entity-get-pin-response
- name: ApiResponseEntityGetReserves
  property_count: 2
  slug: worldline-api-response-entity-get-reserves
- name: ApiResponseEntityGetVelocityLimitOverrideHistoryResponse
  property_count: 2
  slug: worldline-api-response-entity-get-velocity-limit-override-history-response
- name: ApiResponseEntityGlobalSearchContract
  property_count: 2
  slug: worldline-api-response-entity-global-search-contract
- name: ApiResponseEntityInfo
  property_count: 2
  slug: worldline-api-response-entity-info
- name: ApiResponseEntityListAccountFutureUpdate
  property_count: 2
  slug: worldline-api-response-entity-list-account-future-update
- name: ApiResponseEntityListAccount
  property_count: 2
  slug: worldline-api-response-entity-list-account
- name: ApiResponseEntityListCardContract
  property_count: 2
  slug: worldline-api-response-entity-list-card-contract
- name: ApiResponseEntityListContract
  property_count: 2
  slug: worldline-api-response-entity-list-contract
- name: ApiResponseEntityListCompany
  property_count: 2
  slug: worldline-api-response-entity-list-corporate-contracts
- name: ApiResponseEntityListInsuranceContract
  property_count: 2
  slug: worldline-api-response-entity-list-insurance-contract
- name: ApiResponseEntityListIssuer
  property_count: 2
  slug: worldline-api-response-entity-list-issuer
- name: ApiResponseEntityListOfflineReservationsResponse
  property_count: 2
  slug: worldline-api-response-entity-list-offline-reservations-response
- name: ApiResponseEntityListOperation
  property_count: 2
  slug: worldline-api-response-entity-list-operation
- name: ApiResponseEntityListStatement
  property_count: 2
  slug: worldline-api-response-entity-list-statement
- name: ApiResponseEntityListTemporaryCreditLimit
  property_count: 2
  slug: worldline-api-response-entity-list-temporary-credit-limit
- name: ApiResponseEntityModifyAccountFutureUpdateResponse
  property_count: 2
  slug: worldline-api-response-entity-modify-account-future-update-response
- name: ApiResponseEntityModifyCardContractResponse
  property_count: 2
  slug: worldline-api-response-entity-modify-card-contract-response
- name: ApiResponseEntityModifyContactResponse
  property_count: 2
  slug: worldline-api-response-entity-modify-contact-response
- name: ApiResponseEntityModifyCreditLimitResponse
  property_count: 2
  slug: worldline-api-response-entity-modify-credit-limit-response
- name: ApiResponseEntityModifyVelocityLimitOverride
  property_count: 2
  slug: worldline-api-response-entity-modify-velocity-limit-override
- name: ApiResponseEntityOrder
  property_count: 2
  slug: worldline-api-response-entity-order
- name: ApiResponseEntityPrefilledLetterTemplatesResponse
  property_count: 2
  slug: worldline-api-response-entity-prefilled-letter-templates-response
- name: ApiResponseEntityReleaseOrderResponse
  property_count: 2
  slug: worldline-api-response-entity-release-order-response
- name: ApiResponseEntityReprintStatementResponse
  property_count: 2
  slug: worldline-api-response-entity-reprint-statement-response
- name: ApiResponseEntityRetrieveLetterTemplates
  property_count: 2
  slug: worldline-api-response-entity-retrieve-letter-templates
- name: ApiResponseEntitySetPinResponse
  property_count: 2
  slug: worldline-api-response-entity-set-pin-response
- name: ApiResponseEntityStatement
  property_count: 2
  slug: worldline-api-response-entity-statement
- name: ApiResponseEntityValidateCardLetterResponse
  property_count: 2
  slug: worldline-api-response-entity-validate-card-letter-response
- name: ApiResponseEntityValidateCvvResponse
  property_count: 2
  slug: worldline-api-response-entity-validate-cvv-response
- name: AssertionResponse
  property_count: 2
  slug: worldline-assertion-response
- name: AuthOptionRequest
  property_count: 3
  slug: worldline-auth-option-request
- name: AuthOptionResponse
  property_count: 9
  slug: worldline-auth-option-response
- name: Authorization
  property_count: 32
  slug: worldline-authorization
- name: BlockAllCardsRequest
  property_count: 27
  slug: worldline-block-all-cards-request
- name: BlockCardRequest
  property_count: 25
  slug: worldline-block-card-request
- name: BulkPaymentInitiationRequest
  property_count: 5
  slug: worldline-bulk-payment-initiation-request
- name: BusinessCasesEnquiryRequest
  property_count: 4
  slug: worldline-business-cases-enquiry-request
- name: BusinessRefTypeValues
  property_count: 2
  slug: worldline-business-ref-type-values
- name: CancelCreditTransferRequest
  property_count: 1
  slug: worldline-cancel-credit-transfer-request
- name: CancelDirectDebitRequest
  property_count: 1
  slug: worldline-cancel-direct-debit-request
- name: CancelMandateRequest
  property_count: 4
  slug: worldline-cancel-mandate-request
- name: CancelOfflineReservationRequest
  property_count: 1
  slug: worldline-cancel-offline-reservation-request
- name: CloseCardContractRequest
  property_count: 4
  slug: worldline-close-card-contract-request
- name: CorrelationResponse
  property_count: 1
  slug: worldline-correlation-response
- name: CreateAccountFutureUpdateRequest
  property_count: 17
  slug: worldline-create-account-future-update-request
- name: CreateAddOnSubscriptionRequest
  property_count: 7
  slug: worldline-create-add-on-subscription-request
- name: CreateAddressAndSubscriptionRequest
  property_count: 3
  slug: worldline-create-address-and-subscription-request
- name: CreateAddressRequest
  property_count: 10
  slug: worldline-create-address-request
- name: CreateAddressUsageRequest
  property_count: 3
  slug: worldline-create-address-usage-request
- name: CreateAuthorizationRestrictionOverrideRequest
  property_count: 5
  slug: worldline-create-authorization-restriction-override-request
- name: CreateCompanyRequest
  property_count: 17
  slug: worldline-create-company-request
- name: CreateContactRequest
  property_count: 9
  slug: worldline-create-contact-request
- name: CreateCorporateContractRequest
  property_count: 6
  slug: worldline-create-corporate-contract-request
- name: CreateCreditTransferRequest
  property_count: 8
  slug: worldline-create-credit-transfer-request
- name: CreateCustomerRequest
  property_count: 36
  slug: worldline-create-customer-request
- name: CreateDirectDebitRequest
  property_count: 4
  slug: worldline-create-direct-debit-request
- name: CreateDisputeRequest
  property_count: 10
  slug: worldline-create-dispute-request
- name: CreateDocumentRequest
  property_count: 5
  slug: worldline-create-document-request
- name: CreateEventRequest
  property_count: 2
  slug: worldline-create-event-request
- name: CreateEventStoreEventRequest
  property_count: 7
  slug: worldline-create-event-store-event-request
- name: CreateEventStoreEventResponse
  property_count: 1
  slug: worldline-create-event-store-event-response
- name: CreateInsuranceContractRequest
  property_count: 2
  slug: worldline-create-insurance-contract-request
- name: CreateInsuranceEventRequest
  property_count: 3
  slug: worldline-create-insurance-event-request
- name: CreateMandateRequest
  property_count: 20
  slug: worldline-create-mandate-request
- name: CreateOfflineReservationRequest
  property_count: 3
  slug: worldline-create-offline-reservation-request
- name: CreateOperationBonusRequest
  property_count: 12
  slug: worldline-create-operation-bonus-request
- name: CreateOperationPaymentRequest
  property_count: 12
  slug: worldline-create-operation-payment-request
- name: CreateOperationReimbursementRequest
  property_count: 10
  slug: worldline-create-operation-reimbursement-request
- name: CreatePostingRequest
  property_count: 4
  slug: worldline-create-posting-request
- name: CreateSuperFolderRequest
  property_count: 2
  slug: worldline-create-super-folder-request
- name: CreateTemporaryCreditLimitRequest
  property_count: 4
  slug: worldline-create-temporary-credit-limit-request
- name: CreateVelocityLimitOverrideRequest
  property_count: 12
  slug: worldline-create-velocity-limit-override-request
- name: ExchangeRateRequest
  property_count: 3
  slug: worldline-exchange-rate-request
- name: ExchangeRateResponse
  property_count: 5
  slug: worldline-exchange-rate-response
- name: GenerateCardLetterRequest
  property_count: 3
  slug: worldline-generate-card-letter-request
- name: GenerateChargebackRequest
  property_count: 6
  slug: worldline-generate-chargeback-request
- name: GetCvvRequest
  property_count: 1
  slug: worldline-get-cvv-request
- name: GetLinkedAccountStatesRequest
  property_count: 1
  slug: worldline-get-linked-account-states-request
- name: GetPinByPanRequest
  property_count: 8
  slug: worldline-get-pin-by-pan-request
- name: GetPinRequest
  property_count: 2
  slug: worldline-get-pin-request
- name: GlobalSearchContractRequest
  property_count: 9
  slug: worldline-global-search-contract-request
- name: GlobalSearchCorporateContractRequest
  property_count: 5
  slug: worldline-global-search-corporate-contract-request
- name: HoldingAddressData
  property_count: 2
  slug: worldline-holding-address-data
- name: HoldingData
  property_count: 4
  slug: worldline-holding-data
- name: HoldingListData
  property_count: 6
  slug: worldline-holding-list-data
- name: InterchangeFee
  property_count: 17
  slug: worldline-interchange-fee
- name: MerchantListData
  property_count: 6
  slug: worldline-merchant-list-data
- name: ModifyAccountFutureUpdateRequest
  property_count: 23
  slug: worldline-modify-account-future-update-request
- name: ModifyAccountRequest
  property_count: 34
  slug: worldline-modify-account-request
- name: ModifyAddressRequest
  property_count: 8
  slug: worldline-modify-address-request
- name: ModifyAllCardsBlockingInformationRequest
  property_count: 13
  slug: worldline-modify-all-cards-blocking-information-request
- name: ModifyAuthorizationRestrictionOverrideRequest
  property_count: 5
  slug: worldline-modify-authorization-restriction-override-request
- name: ModifyCardBlockingInformationRequest
  property_count: 11
  slug: worldline-modify-card-blocking-information-request
- name: ModifyCardContractRequest
  property_count: 25
  slug: worldline-modify-card-contract-request
- name: ModifyCompanyRequest
  property_count: 15
  slug: worldline-modify-company-request
- name: ModifyContactRequest
  property_count: 9
  slug: worldline-modify-contact-request
- name: ModifyContractFeeRequest
  property_count: 5
  slug: worldline-modify-contract-fee-request
- name: ModifyContractRequest
  property_count: 12
  slug: worldline-modify-contract-request
- name: ModifyCorporateContractRequest
  property_count: 12
  slug: worldline-modify-corporate-contract-request
- name: ModifyCustomerRequest
  property_count: 36
  slug: worldline-modify-customer-request
- name: ModifyVelocityLimitOverrideRequest
  property_count: 12
  slug: worldline-modify-velocity-limit-override-request
- name: Operation
  property_count: 4
  slug: worldline-operation
- name: PaymentAuthorisationRequest
  property_count: 2
  slug: worldline-payment-authorisation-request
- name: PaymentAuthorisationUpdateRequest
  property_count: 4
  slug: worldline-payment-authorisation-update-request
- name: PaymentDetailedInformation
  property_count: 4
  slug: worldline-payment-detailed-information
- name: PaymentIdentificationResponse
  property_count: 2
  slug: worldline-payment-identification-response
- name: PaymentInitiationResponse
  property_count: 3
  slug: worldline-payment-initiation-response
- name: PostHoldingResponse
  property_count: 2
  slug: worldline-post-holding-response
- name: PsuBankPreferences
  property_count: 3
  slug: worldline-psu-bank-preferences
- name: RemindPINRequest
  property_count: 10
  slug: worldline-remind-pinrequest
- name: ReorderPINRequest
  property_count: 10
  slug: worldline-reorder-pinrequest
- name: RetrieveCardPinStateRequest
  property_count: 3
  slug: worldline-retrieve-card-pin-state-request
- name: ReverseOperationBalanceAdjustmentRequest
  property_count: 10
  slug: worldline-reverse-operation-balance-adjustment-request
- name: ReverseOperationPaymentRequest
  property_count: 9
  slug: worldline-reverse-operation-payment-request
- name: ReverseOperationReimbursementRequest
  property_count: 9
  slug: worldline-reverse-operation-reimbursement-request
- name: SetPinByPanRequest
  property_count: 8
  slug: worldline-set-pin-by-pan-request
- name: SetPinRequest
  property_count: 3
  slug: worldline-set-pin-request
- name: ValidateCvvRequest
  property_count: 3
  slug: worldline-validate-cvv-request
jsonld:
- class_count: 120
  name: Worldline Context
  property_count: 574
  slug: worldline-context
layout: provider
modified: '2026-11-08'
name: Worldline
nav: Providers
network: true
overview: 'Worldline publishes 9 API contracts, indexed on the [APIs.io](https://apis.io/) network as 79 APIs, including Acquiring API, Account - AccountState API, Account API, and 76 more. Tagged areas include Payments, Financial Services, Acquiring, Partners, and Payment Processing.


  The Worldline catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Worldline''s developer surface includes getting-started guide, documentation, support, authentication, developer portal, signup flow, and 37 more developer resources.'
plans:
- name: Plans
  plan_count: 5
  slug: plans
random_paper: 16
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Worldline API Rules
  rule_count: 16
  severity_counts:
    error: 6
    hint: 0
    info: 4
    warn: 6
  slug: worldline-rules
scopes:
- name: Worldline Scopes
  scope_count: 7
  slug: worldline-scopes
  summary_line: 7 scopes · clientCredentials
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 19.5
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.9
  coverage:
    artifact_dirs: 41
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 68.2
    developer_ergonomics: 69.2
    discoverability: 67.9
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 83.3
      derived: 0
      marker_coverage: 0.0
      total: 72
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/worldline/worldline-2026-10-11T194447.png
security:
- kind: authentication
  name: Worldline Authentication
  slug: worldline-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Worldline Domain Security
  slug: worldline-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: worldline-create-and-retrieve-customer
  slug: worldline-create-and-retrieve-customer
  url: https://artifacts.apis.io/worldline/skills/worldline-create-and-retrieve-customer.md
- name: worldline-direct-debit-workflow
  slug: worldline-direct-debit-workflow
  url: https://artifacts.apis.io/worldline/skills/worldline-direct-debit-workflow.md
- name: worldline-get-account-full-info
  slug: worldline-get-account-full-info
  url: https://artifacts.apis.io/worldline/skills/worldline-get-account-full-info.md
- name: worldline-payment-initiation-flow
  slug: worldline-payment-initiation-flow
  url: https://artifacts.apis.io/worldline/skills/worldline-payment-initiation-flow.md
- name: worldline-transaction-dispute
  slug: worldline-transaction-dispute
  url: https://artifacts.apis.io/worldline/skills/worldline-transaction-dispute.md
slug: worldline
tags:
- Payments
- Financial Services
- Acquiring
- Partners
- Payment Processing
- Issuing
- Open Banking
- Digital Banking
- Fintech
- Europe
website: https://worldline.com/
---
