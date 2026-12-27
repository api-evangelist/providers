---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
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
    auth_clarity: bearer
    cli: full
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
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 116
  human_in_the_loop: 6
  name: Lightspark Agentic Access
  operation_count: 179
  slug: lightspark-agentic-access
  summary_line: 179 operations · 116 acting · 6 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.lightspark.com/grid/2025-10-13
  baseurl_source: declared
  description: 'Endpoints for creating and managing agents (experimental), called by the partner''s backend using platform credentials. Covers the full agent lifecycle: creation, policy configuration, pausing, deletio'
  name: Lightspark Agent Management API
  phrasing_intents:
  - id: createAgent
    intent: Create an agent
    question: How do I install an agent on a customer's device?
  - id: listAgents
    intent: List agents
    question: Which agents are connected to my customer?
  - id: listAgentApprovals
    intent: List pending agent approval requests
    question: Which agent actions are waiting for my approval?
  - id: getAgentById
    intent: Get an agent
    question: How do I look up an agent by its ID?
  - id: updateAgent
    intent: Rename or pause an agent
    question: Can I pause an agent without deleting it?
  - id: deleteAgent
    intent: Delete an agent
    question: How do I permanently remove an agent?
  - id: updateAgentPolicy
    intent: Change an agent's policy
    question: How do I change an agent's spending limits?
  - id: regenerateAgentDeviceCode
    intent: Regenerate an agent's device code
    question: What do I do if an agent's device code expired?
  phrasing_ops: 12
  slug: lightspark-agent-management-api
- baseURL: https://api.lightspark.com/grid/2025-10-13
  baseurl_source: declared
  description: Endpoints called by the agent itself using its own credentials (obtained via device code redemption). Scoped to the agent's associated customer — all requests automatically operate on behalf of that c
  name: Lightspark Agent Operations API
  phrasing_intents:
  - id: getAgentMe
    intent: Get the agent's own profile and usage
    question: Which agent profile and usage does the agent software itself see?
  - id: agentGetCustomer
    intent: Get the agent's individual customer
    question: Which individual customer is my agent software operating on behalf of?
  - id: agentUpdateCustomer
    intent: Update the agent's individual customer
    question: How do I update the agent's individual customer's birth date or address?
  - id: agentCreateVerification
    intent: Submit the agent's customer for KYC verification
    question: How do I submit my agent's individual customer for KYC verification?
  - id: agentCreateKycLink
    intent: Generate a hosted KYC link for the agent's customer
    question: Can I generate a single-use hosted KYC link for my agent's customer?
  - id: agentCreateDeposit
    intent: Create a deposit for the agent's customer
    question: How does my agent software create a deposit for the customer?
  - id: agentGetDeposit
    intent: Get a deposit created by the agent
    question: Has my agent's deposit been funded yet?
  - id: agentListTransactions
    intent: List the agent's customer's transactions
    question: What transactions has my agent's customer made?
  phrasing_ops: 22
  slug: lightspark-agent-operations-api
- baseURL: https://api.lightspark.com/grid/2025-10-13
  baseurl_source: declared
  description: Endpoints to programmatically manage API tokens
  name: Lightspark API Tokens API
  phrasing_intents:
  - id: createToken
    intent: Create an API token
    question: How do I generate a new API token for my Grid app?
  - id: listTokens
    intent: List API tokens
    question: Which API tokens have I created on the Lightspark Grid?
  - id: getTokenById
    intent: Get an API token
    question: How do I look up one API token by its ID?
  - id: deleteTokenById
    intent: Delete an API token
    question: How do I revoke an API token I no longer use?
  phrasing_ops: 4
  slug: lightspark-api-tokens-api
- baseURL: https://api.lightspark.com/grid/2025-10-13
  baseurl_source: declared
  description: Card management endpoints. Issue debit cards against an internal account, freeze / unfreeze, close, manage card funding sources, and list card transactions.
  name: Lightspark Cards API
  phrasing_intents:
  - id: createCard
    intent: Issue a card
    question: How do I issue a new card to a cardholder?
  - id: listCards
    intent: List cards
    question: Which cards have been issued to a customer?
  - id: getCardById
    intent: Get a card
    question: What is the status of a specific card?
  - id: updateCardById
    intent: Update a card
    question: How do I freeze or close a card?
  - id: revealCard
    intent: Reveal a card's PAN, CVV and expiry
    question: How do I show a cardholder their full card details?
  - id: tokenizeCard
    intent: Add a card to a digital wallet
    question: How do I add a card to Apple Pay, Google Pay or Samsung Pay?
  - id: setCardPin
    intent: Set a card's online PIN
    question: How do I let a cardholder set their own PIN?
  - id: getCardPinUrl
    intent: Get a PIN-entry iframe URL
    question: How do I let a cardholder choose a PIN in a secure iframe?
  phrasing_ops: 9
  slug: lightspark-cards-api
- baseURL: https://api.lightspark.com/grid/2025-10-13
  baseurl_source: declared
  description: Endpoints for verifying a customer's email and phone via one-time codes. Required only for customers whose payment provider mandates contact verification (e.g. EU customers); other providers return 40
  name: Lightspark Contact Verification API
  phrasing_intents:
  - id: sendCustomerEmailVerification
    intent: Send an email verification code to a customer
    question: How do I send a one-time code to a customer's email to verify it?
  - id: confirmCustomerEmailVerification
    intent: Confirm a customer's email verification code
    question: How do I mark a customer's email as verified after they enter the code?
  - id: sendCustomerPhoneVerification
    intent: Send a phone verification code to a customer
    question: How do I send a one-time SMS code to a customer's phone?
  - id: confirmCustomerPhoneVerification
    intent: Confirm a customer's phone verification code
    question: How do I mark a customer's phone as verified after they enter the SMS code?
  phrasing_ops: 4
  slug: lightspark-contact-verification-api
- baseURL: https://api.lightspark.com/grid/2025-10-13
  baseurl_source: declared
  description: Endpoints for creating and confirming quotes for cross-currency transfers
  name: Lightspark Cross-Currency Transfers API
  phrasing_intents:
  - id: lookupUma
    intent: Look up an address for cross-currency sending
    question: Which currencies can I send to a given UMA address?
  - id: lookupExternalAccount
    intent: Look up an external account's currencies and rates
    question: Which currencies can I send to a particular external account?
  - id: uploadPaymentDocument
    intent: Upload a supporting document for a payout
    question: How do I attach an invoice to a payout that needs one?
  - id: getPaymentDocument
    intent: Get a supporting document
    question: Which quote is a supporting document attached to?
  - id: getQuoteById
    intent: Get a transfer quote
    question: Has a quote I created been settled yet?
  - id: createQuote
    intent: Create a cross-currency transfer quote
    question: How do I get a quote to send money to an account or UMA address?
  - id: executeQuote
    intent: Execute a transfer quote
    question: How do I send the money once I have a quote?
  - id: estimateCryptoWithdrawalFee
    intent: Estimate a crypto withdrawal fee
    question: How much will it cost to withdraw USDC from my crypto account?
  phrasing_ops: 8
  slug: lightspark-cross-currency-transfers-api
- baseURL: https://api.lightspark.com/grid/2025-10-13
  baseurl_source: declared
  description: Customer management endpoints for creating and updating customer information
  name: Lightspark Customers API
  phrasing_intents:
  - id: createCustomer
    intent: Add a new customer
    question: How do I register a new customer with their bank account?
  - id: listCustomers
    intent: List customers
    question: Which customers have I onboarded in a given region?
  - id: getCustomerById
    intent: Get a customer
    question: What details are stored for a particular customer?
  - id: updateCustomerById
    intent: Update a customer's details
    question: How do I change a customer's email or phone number?
  - id: deleteCustomerById
    intent: Delete a customer
    question: How do I remove a customer I onboarded by mistake?
  - id: listAgreementDocuments
    intent: List the current agreement documents
    question: What agreements does Grid currently support?
  - id: getEndUserTerms
    intent: Get the current End User Terms
    question: What are the current End User Terms?
  - id: uploadCustomersCsv
    intent: Upload customers from a CSV file
    question: How do I bulk onboard many customers at once?
  phrasing_ops: 9
  slug: lightspark-customers-api
- baseURL: https://api.lightspark.com/grid/2025-10-13
  baseurl_source: declared
  description: Endpoints for discovering available payment rails, banks, and providers for a given country and currency corridor.
  name: Lightspark Discoveries API
  phrasing_intents:
  - id: getDiscoveries
    intent: List receiving institution names
    question: Which banks and payment providers can I send money to in a given country and currency?
  phrasing_ops: 1
  slug: lightspark-discoveries-api
- baseURL: https://api.lightspark.com/grid/2025-10-13
  baseurl_source: declared
  description: Endpoints for uploading and managing verification documents for customers and beneficial owners. Supports KYC and KYB document requirements.
  name: Lightspark Documents API
  phrasing_intents:
  - id: uploadDocument
    intent: Upload an identity verification document
    question: How do I upload a passport or driver's license for a customer?
  - id: listDocuments
    intent: List verification documents
    question: Which verification documents have I uploaded for a customer?
  - id: getDocument
    intent: Get a verification document
    question: What are the details of one uploaded verification document?
  - id: replaceDocument
    intent: Replace a verification document
    question: How do I fix a verification document that was rejected?
  - id: deleteDocument
    intent: Delete a verification document
    question: Can I delete a verification document I uploaded by mistake?
  phrasing_ops: 5
  slug: lightspark-documents-api
- baseURL: https://api.lightspark.com/grid/2025-10-13
  baseurl_source: declared
  description: Endpoints for registering and verifying end-user authentication credentials (email OTP, OAuth, passkey) used to sign Embedded Wallet actions.
  name: Lightspark Embedded Wallet Auth API
  phrasing_intents:
  - id: createAuthCredential
    intent: Add an authentication credential to an embedded wallet
    question: How do I add a passkey or SMS code login to my embedded wallet?
  - id: listAuthCredentials
    intent: List an embedded wallet's auth credentials
    question: Which email, SMS or passkey credentials are registered on my embedded wallet account?
  - id: revokeAuthCredential
    intent: Revoke an embedded wallet authentication credential
    question: How do I remove a compromised email or SMS credential from my embedded wallet?
  - id: verifyAuthCredential
    intent: Verify an embedded wallet credential and issue a session
    question: How do I complete the OTP login step for my embedded wallet?
  - id: challengeAuthCredential
    intent: Re-challenge an authentication credential
    question: How do I send a user a new one-time password for an email or SMS credential?
  - id: listAuthSessions
    intent: List active embedded wallet sessions
    question: Which devices are currently signed in to my embedded wallet?
  - id: revokeAuthSession
    intent: Revoke an embedded wallet session
    question: How do I sign out of a device on my embedded wallet?
  - id: refreshAuthSession
    intent: Rotate the signing key of an embedded wallet session
    question: How do I rotate the session signing key on my embedded wallet?
  phrasing_ops: 12
  slug: lightspark-embedded-wallet-auth-api
- baseURL: https://api.lightspark.com/grid/2025-10-13
  baseurl_source: declared
  description: Endpoints for retrieving cached foreign exchange rates. Rates are cached for approximately 5 minutes and include platform-specific fees.
  name: Lightspark Exchange Rates API
  phrasing_intents:
  - id: getExchangeRates
    intent: Get exchange rates for a corridor
    question: What is the exchange rate from USD to EUR?
  phrasing_ops: 1
  slug: lightspark-exchange-rates-api
- baseURL: https://api.lightspark.com/grid/2025-10-13
  baseurl_source: declared
  description: External account management endpoints for creating and managing external bank accounts
  name: Lightspark External Accounts API
  phrasing_intents:
  - id: listCustomerExternalAccounts
    intent: List a customer's external accounts
    question: Which bank accounts and wallets does a customer have on file?
  - id: createCustomerExternalAccount
    intent: Add an external account for a customer
    question: How do I register a bank account for a customer?
  - id: getCustomerExternalAccountById
    intent: Get a customer external account
    question: What are the details of one of a customer's external accounts?
  - id: deleteCustomerExternalAccountById
    intent: Delete a customer external account
    question: How do I remove a bank account from a customer?
  - id: createExternalAccountOwnershipChallenge
    intent: Start ownership verification for a customer account
    question: How do I prove I own a self-custody crypto wallet on file for a customer?
  - id: verifyExternalAccountOwnership
    intent: Verify a customer wallet signature
    question: How do I complete a wallet signature challenge for a customer's crypto account?
  - id: listPlatformExternalAccounts
    intent: List the platform's external accounts
    question: Which external accounts belong to the platform itself?
  - id: createPlatformExternalAccount
    intent: Add an external account for the platform
    question: How do I register a bank account for the platform?
  phrasing_ops: 12
  slug: lightspark-external-accounts-api
- baseURL: https://api.lightspark.com/grid/2025-10-13
  baseurl_source: declared
  description: Internal account management endpoints for creating and managing internal accounts
  name: Lightspark Internal Accounts API
  phrasing_intents:
  - id: createInternalAccount
    intent: Create a rule-based internal account
    question: How do I issue a new account number to each of my payers?
  - id: listCustomerInternalAccounts
    intent: List a customer's internal accounts
    question: Which internal accounts does a customer have?
  - id: listPlatformInternalAccounts
    intent: List platform internal accounts
    question: What internal accounts does the platform have?
  - id: updateInternalAccount
    intent: Change an embedded wallet's privacy setting
    question: How do I turn on privacy for an embedded wallet?
  - id: exportInternalAccount
    intent: Export an embedded wallet's credentials
    question: How do I export an embedded wallet's credentials?
  phrasing_ops: 5
  slug: lightspark-internal-accounts-api
- baseURL: https://api.lightspark.com/grid/2025-10-13
  baseurl_source: declared
  description: Endpoints for creating, claiming and managing UMA invitations
  name: Lightspark Invitations API
  phrasing_intents:
  - id: createInvitation
    intent: Invite a customer to the Money Grid
    question: How do I invite a friend to send me money over the Money Grid?
  - id: getInvitation
    intent: Look up an invitation by code
    question: What are the details of an invitation I was sent?
  - id: claimInvitation
    intent: Claim an invitation
    question: How do I accept an invitation sent to me?
  - id: cancelInvitation
    intent: Cancel an invitation
    question: Can I cancel an invitation before it is claimed?
  phrasing_ops: 4
  slug: lightspark-invitations-api
- baseURL: https://api.lightspark.com/grid/2025-10-13
  baseurl_source: declared
  description: Endpoints for Know Your Customer (KYC) and Know Your Business (KYB) verification, including managing beneficial owners and triggering verification for customers.
  name: Lightspark KYC/KYB Verifications API
  phrasing_intents:
  - id: createCustomerKycLink
    intent: Generate a KYC link for a customer
    question: How do I send an identity verification link to a customer?
  - id: createBeneficialOwner
    intent: Add a beneficial owner to a business
    question: How do I add a director or company officer to a business customer?
  - id: listBeneficialOwners
    intent: List a business customer's beneficial owners
    question: Who are the beneficial owners of a business customer?
  - id: getBeneficialOwner
    intent: Get a beneficial owner
    question: What details are on file for one beneficial owner?
  - id: updateBeneficialOwner
    intent: Update a beneficial owner
    question: Can I change a beneficial owner's roles or ownership percentage?
  - id: deleteBeneficialOwner
    intent: Remove a beneficial owner
    question: How do I remove a beneficial owner from a business?
  - id: createVerification
    intent: Submit a customer for KYC or KYB verification
    question: How do I trigger KYC for an individual customer?
  - id: listVerifications
    intent: List KYC and KYB verifications
    question: Which customers are currently undergoing verification?
  phrasing_ops: 9
  slug: lightspark-kyc-kyb-verifications-api
- baseURL: https://api.lightspark.com/grid/2025-10-13
  baseurl_source: declared
  description: Platform configuration endpoints for managing global settings. You can also configure these settings in the Grid dashboard.
  name: Lightspark Platform Configuration API
  phrasing_intents:
  - id: getPlatformConfig
    intent: Get the platform configuration
    question: What are the current platform settings for my Grid account?
  - id: updatePlatformConfig
    intent: Update the platform configuration
    question: How do I change the platform's supported currencies or webhook endpoint?
  phrasing_ops: 2
  slug: lightspark-platform-configuration-api
- baseURL: https://api.lightspark.com/grid/2025-10-13
  baseurl_source: declared
  description: Endpoints for transferring funds between internal and external accounts with the same currency
  name: Lightspark Same-Currency Transfers API
  phrasing_intents:
  - id: createTransferIn
    intent: Send funds into an account from an external source
    question: How do I move money into a Lightspark account from an external account?
  - id: createTransferOut
    intent: Send funds out of an account to an external destination
    question: How do I send money out of an account to an external recipient?
  phrasing_ops: 2
  slug: lightspark-same-currency-transfers-api
- baseURL: https://api.lightspark.com/grid/2025-10-13
  baseurl_source: declared
  description: Endpoints to trigger test cases in sandbox
  name: Lightspark Sandbox API
  slug: lightspark-sandbox-api
- baseURL: https://api.lightspark.com/grid/2025-10-13
  baseurl_source: declared
  description: Stablecoin issuance endpoints. Link provider accounts, register provider-created stablecoins, create mint/burn quotes, execute them, and track the resulting operations.
  name: Lightspark Stablecoins API
  phrasing_intents:
  - id: registerStablecoin
    intent: Register an existing provider stablecoin
    question: How do I register a stablecoin I already created with Brale?
  - id: listStablecoins
    intent: List stablecoins registered to my platform
    question: Which stablecoins have I registered to the Money Grid?
  - id: getStablecoin
    intent: Get a registered stablecoin
    question: What is the issuance status of a stablecoin I registered?
  - id: requestStablecoinGridEnablement
    intent: Request a registered stablecoin for Grid settlement
    question: How do I ask Lightspark to approve a stablecoin as a Grid settlement currency?
  - id: createStablecoinMint
    intent: Mint new stablecoin tokens
    question: How do I mint new tokens of a registered stablecoin?
  - id: createStablecoinBurn
    intent: Burn stablecoin tokens for fiat
    question: How do I redeem stablecoin tokens back into fiat?
  - id: listStablecoinOperations
    intent: List mint and burn operations for a stablecoin
    question: What mints and burns have been processed for a stablecoin?
  - id: getStablecoinOperation
    intent: Get a stablecoin mint or burn operation
    question: What is the status of a stablecoin mint or burn I created?
  phrasing_ops: 12
  slug: lightspark-stablecoins-api
- baseURL: https://api.lightspark.com/grid/2025-10-13
  baseurl_source: declared
  description: Endpoints for authorizing money-movement operations that require Strong Customer Authentication. Relevant only for customers in a region where SCA is required (e.g. EU); customers outside SCA-regulate
  name: Lightspark Strong Customer Authentication API
  phrasing_intents:
  - id: listScaFactors
    intent: List a customer's enrolled SCA factors
    question: Which 2FA factors has a customer enrolled in the EU?
  - id: startScaFactorEnrollment
    intent: Start enrolling a Strong Customer Authentication factor
    question: How do I add an authenticator app or passkey as a login factor?
  - id: confirmScaFactorEnrollment
    intent: Confirm an SCA factor enrollment
    question: How do I finish enrolling a TOTP factor after getting its secret?
  - id: deleteScaFactor
    intent: Delete an enrolled SCA factor
    question: How do I remove a passkey factor a customer enrolled?
  - id: startScaLogin
    intent: Start a strong customer authentication login
    question: How do I begin a login with a chosen SCA factor?
  - id: completeScaLogin
    intent: Complete a strong customer authentication login
    question: How do I finish an SCA login with a code or passkey assertion?
  - id: recordSecurityEvent
    intent: Record a security event for the risk engine
    question: How do I feed a sign-in or sensitive view into the adaptive-authentication risk engine?
  - id: startTwoFactorReset
    intent: Start a 2FA factor reset
    question: How do I recover a lost 2FA factor through liveness verification?
  phrasing_ops: 16
  slug: lightspark-strong-customer-authentication-api
- baseURL: https://api.lightspark.com/grid/2025-10-13
  baseurl_source: declared
  description: Endpoints for retrieving transaction information
  name: Lightspark Transactions API
  phrasing_intents:
  - id: listTransactions
    intent: List transactions
    question: Which transactions have been made on a customer's account?
  - id: getTransactionById
    intent: Get a transaction
    question: What are the details of a specific transaction?
  - id: confirmReceiptDelivery
    intent: Confirm a receipt was delivered
    question: How do I confirm the customer received their transaction receipt?
  - id: approvePendingPayment
    intent: Approve a pending incoming payment
    question: How do I approve an incoming payment that was acknowledged with a 202?
  - id: rejectPendingPayment
    intent: Reject a pending incoming payment
    question: How do I decline a pending incoming payment?
  - id: cancelTransaction
    intent: Cancel a pending bank transfer
    question: Can I cancel a pending ACH or wire transfer?
  phrasing_ops: 6
  slug: lightspark-transactions-api
- baseURL: https://api.lightspark.com/grid/2025-10-13
  baseurl_source: declared
  description: Webhook endpoints and configuration for receiving notifications
  name: Lightspark Webhooks API
  slug: lightspark-webhooks-api
- baseURL: https://api.lightspark.com/grid/2025-10-13
  baseurl_source: declared
  description: A support chat between the cardholder and Lightspark's care agent, driven from the partner's own app. The platform calls with its ordinary Grid credential, but the person typing is the cardholder rath
  name: Lightspark Embedded Care API
  phrasing_intents:
  - id: sendCareChatMessage
    intent: Send a message to a cardholder chat
    question: How do I send a cardholder's message to the support chat?
  - id: endCareChat
    intent: End a cardholder chat
    question: How do I close a cardholder chat when they're done?
  phrasing_ops: 2
  slug: lightspark-embedded-care-api
- baseURL: https://api.lightspark.com/grid/2025-10-13
  baseurl_source: declared
  description: Build, deliver, and evidence a Regulation E periodic statement for a customer's internal account. A statement period is a calendar month in US Central time (`America/Chicago`). A statement is issued f
  name: Lightspark Periodic Statements API
  phrasing_intents:
  - id: listInternalAccountBalanceChanges
    intent: List an account's balance changes over a period
    question: How do I see every change to an account's balance in a window?
  - id: confirmStatementDelivery
    intent: Record a periodic statement as delivered
    question: How do I tell Grid that I issued a customer's periodic statement?
  phrasing_ops: 2
  slug: lightspark-periodic-statements-api
artifact_total: 166
asyncapis:
- description: ''
  name: Lightspark Grid Webhooks
  slug: lightspark-grid-webhooks
collections:
- collection_type: postman
  name: Grid Agent Management API
  slug: postman-lightspark-agent-management-api
- collection_type: postman
  name: Grid Agent Management Agent Operations API
  slug: postman-lightspark-agent-operations-api
- collection_type: postman
  name: Grid Agent Management API Tokens API
  slug: postman-lightspark-api-tokens-api
- collection_type: postman
  name: Grid Agent Management Available UMA Providers API
  slug: postman-lightspark-available-uma-providers-api
- collection_type: postman
  name: Grid Agent Management Cards API
  slug: postman-lightspark-cards-api
- collection_type: postman
  name: Grid Agent Management Contact Verification API
  slug: postman-lightspark-contact-verification-api
- collection_type: postman
  name: Grid Agent Management Cross-Currency Transfers API
  slug: postman-lightspark-cross-currency-transfers-api
- collection_type: postman
  name: Grid Agent Management Customers API
  slug: postman-lightspark-customers-api
- collection_type: postman
  name: Grid Agent Management Discoveries API
  slug: postman-lightspark-discoveries-api
- collection_type: postman
  name: Grid Agent Management Documents API
  slug: postman-lightspark-documents-api
- collection_type: postman
  name: Grid Agent Management Embedded Wallet Auth API
  slug: postman-lightspark-embedded-wallet-auth-api
- collection_type: postman
  name: Grid Agent Management Exchange Rates API
  slug: postman-lightspark-exchange-rates-api
- collection_type: postman
  name: Grid Agent Management External Accounts API
  slug: postman-lightspark-external-accounts-api
- collection_type: postman
  name: Grid Agent Management Internal Accounts API
  slug: postman-lightspark-internal-accounts-api
- collection_type: postman
  name: Grid Agent Management Invitations API
  slug: postman-lightspark-invitations-api
- collection_type: postman
  name: Grid Agent Management KYC/KYB Verifications API
  slug: postman-lightspark-kyc-kyb-verifications-api
- collection_type: postman
  name: Grid Agent Management Platform Configuration API
  slug: postman-lightspark-platform-configuration-api
- collection_type: postman
  name: Grid Agent Management Same-Currency Transfers API
  slug: postman-lightspark-same-currency-transfers-api
- collection_type: postman
  name: Grid Agent Management Sandbox API
  slug: postman-lightspark-sandbox-api
- collection_type: postman
  name: Grid Agent Management Stablecoins API
  slug: postman-lightspark-stablecoins-api
- collection_type: postman
  name: Grid Agent Management Strong Customer Authentication API
  slug: postman-lightspark-strong-customer-authentication-api
- collection_type: postman
  name: Grid Agent Management Transactions API
  slug: postman-lightspark-transactions-api
- collection_type: open
  name: Grid Agent Management API
  slug: open-lightspark-agent-management-api
- collection_type: open
  name: Grid Agent Management Agent Operations API
  slug: open-lightspark-agent-operations-api
- collection_type: open
  name: Grid Agent Management API Tokens API
  slug: open-lightspark-api-tokens-api
- collection_type: open
  name: Grid Agent Management Available UMA Providers API
  slug: open-lightspark-available-uma-providers-api
- collection_type: open
  name: Grid Agent Management Cards API
  slug: open-lightspark-cards-api
- collection_type: open
  name: Grid Agent Management Contact Verification API
  slug: open-lightspark-contact-verification-api
- collection_type: open
  name: Grid Agent Management Cross-Currency Transfers API
  slug: open-lightspark-cross-currency-transfers-api
- collection_type: open
  name: Grid Agent Management Customers API
  slug: open-lightspark-customers-api
- collection_type: open
  name: Grid Agent Management Discoveries API
  slug: open-lightspark-discoveries-api
- collection_type: open
  name: Grid Agent Management Documents API
  slug: open-lightspark-documents-api
- collection_type: open
  name: Grid Agent Management Embedded Wallet Auth API
  slug: open-lightspark-embedded-wallet-auth-api
- collection_type: open
  name: Grid Agent Management Exchange Rates API
  slug: open-lightspark-exchange-rates-api
- collection_type: open
  name: Grid Agent Management External Accounts API
  slug: open-lightspark-external-accounts-api
- collection_type: open
  name: Grid Agent Management Internal Accounts API
  slug: open-lightspark-internal-accounts-api
- collection_type: open
  name: Grid Agent Management Invitations API
  slug: open-lightspark-invitations-api
- collection_type: open
  name: Grid Agent Management KYC/KYB Verifications API
  slug: open-lightspark-kyc-kyb-verifications-api
- collection_type: open
  name: Grid Agent Management Platform Configuration API
  slug: open-lightspark-platform-configuration-api
- collection_type: open
  name: Grid Agent Management Same-Currency Transfers API
  slug: open-lightspark-same-currency-transfers-api
- collection_type: open
  name: Grid Agent Management Sandbox API
  slug: open-lightspark-sandbox-api
- collection_type: open
  name: Grid Agent Management Stablecoins API
  slug: open-lightspark-stablecoins-api
- collection_type: open
  name: Grid Agent Management Strong Customer Authentication API
  slug: open-lightspark-strong-customer-authentication-api
- collection_type: open
  name: Grid Agent Management Transactions API
  slug: open-lightspark-transactions-api
common:
- group: operate
  href: https://artifacts.apis.io/lightspark/rate-limits/lightspark-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lightspark-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/lightspark/rules/lightspark-rules.yml
  title: ''
  type: Spectral
  url: rules/lightspark-rules.yml
- group: design
  href: https://artifacts.apis.io/lightspark/rules/lightspark-grid-api-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/lightspark-grid-api-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/lightspark/json-ld/lightspark-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/lightspark-context.jsonld
- group: design
  href: https://artifacts.apis.io/lightspark/vocabulary/lightspark-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lightspark-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/lightspark/changelog/lightspark-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/lightspark-changelog.yml
- group: design
  href: https://artifacts.apis.io/lightspark/errors/lightspark-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lightspark-problem-types.yml
- group: other
  href: https://artifacts.apis.io/lightspark/a2a/lightspark-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/lightspark-a2a.yml
- group: other
  href: https://artifacts.apis.io/lightspark/hosts/lightspark-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lightspark-hosts.yml
- group: other
  href: https://artifacts.apis.io/lightspark/vendors/lightspark-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lightspark-vendors.yml
- group: other
  href: https://artifacts.apis.io/lightspark/capabilities/lightspark-capability-edges.yml
  title: Lightspark Business Capability Map
  type: CapabilityMap
  url: capabilities/lightspark-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/lightspark/overlays/lightspark-grid-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lightspark-grid-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/lightsparkdev/grid-api/issues
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/lightsparkdev/grid-api/blob/main/LICENSE
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/lightspark/overview
- group: company
  title: ''
  type: Website
  url: https://lightspark.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.lightspark.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lightspark.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.lightspark.com/api-reference/authentication
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.lightspark.com/global-p2p/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.lightspark.com/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.lightspark.com/faq
- group: company
  title: ''
  type: Blog
  url: https://www.lightspark.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lightsparkdev
- group: start
  title: ''
  type: SignUp
  url: https://app.lightspark.com
- group: start
  title: ''
  type: Login
  url: https://app.lightspark.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lightspark.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lightspark.com/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lightspark.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.lightspark.com/changelog
- group: operate
  href: https://artifacts.apis.io/lightspark/changelog/lightspark-changelog.yml
  title: ''
  type: ChangeLogArtifact
  url: changelog/lightspark-changelog.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.lightspark.com/api-reference/environments
- group: design
  href: https://artifacts.apis.io/lightspark/lifecycle/lightspark-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lightspark-lifecycle.yml
- group: auth
  title: ''
  type: Security
  url: https://www.lightspark.com/news/lightspark/expanding-our-bug-bounty-program
- group: auth
  href: https://artifacts.apis.io/lightspark/security/lightspark-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lightspark-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lightspark/security/lightspark-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lightspark-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lightspark/security/lightspark-trust-center.yml
  title: ''
  type: Compliance
  url: security/lightspark-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/lightspark/security/lightspark-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightspark-domain-security.yml
- group: design
  href: https://artifacts.apis.io/lightspark/conformance/lightspark-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lightspark-conformance.yml
- group: auth
  href: https://artifacts.apis.io/lightspark/authentication/lightspark-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lightspark-authentication.yml
- group: agent
  href: https://artifacts.apis.io/lightspark/agentic-access/lightspark-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lightspark-agentic-access.yml
- group: agent
  href: https://artifacts.apis.io/lightspark/mcp/lightspark-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lightspark-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lightspark/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/lightspark/llms/lightspark-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lightspark-llms.txt
- group: build
  href: https://artifacts.apis.io/lightspark/packages/lightspark-packages.yml
  title: ''
  type: Packages
  url: packages/lightspark-packages.yml
- group: build
  href: https://artifacts.apis.io/lightspark/packages/lightspark-packages.yml
  title: ''
  type: SDKs
  url: packages/lightspark-packages.yml
- group: build
  href: https://artifacts.apis.io/lightspark/cli/lightspark-cli.yml
  title: ''
  type: CLI
  url: cli/lightspark-cli.yml
- group: start
  href: https://artifacts.apis.io/lightspark/sandbox/lightspark-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/lightspark-sandbox.yml
- group: design
  href: https://artifacts.apis.io/lightspark/conventions/lightspark-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lightspark-conventions.yml
- group: design
  href: https://artifacts.apis.io/lightspark/conventions/lightspark-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/lightspark-conventions.yml
- group: design
  href: https://artifacts.apis.io/lightspark/errors/lightspark-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/lightspark-error-codes.yml
- group: other
  href: https://artifacts.apis.io/lightspark/errors/lightspark-problem-types.yml
  title: ''
  type: ProblemTypes
  url: errors/lightspark-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lightspark/data-model/lightspark-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lightspark-data-model.yml
- group: design
  href: https://artifacts.apis.io/lightspark/asyncapi/lightspark-grid-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/lightspark-grid-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/lightspark/well-known/lightspark-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lightspark-well-known.yml
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/lightsparkdev/grid-api/blob/db243ccb20e4ad10ecc9ee81e0d60268a2a141a4/.spectral.yaml
- group: commercial
  href: https://artifacts.apis.io/lightspark/terms/lightspark-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lightspark-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lightspark/privacy/lightspark-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lightspark-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/lightspark/deprecation/lightspark-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/lightspark-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/lightspark/compliance/lightspark-compliance.yml
  title: ''
  type: Attestations
  url: compliance/lightspark-compliance.yml
- group: other
  href: https://artifacts.apis.io/lightspark/eligibility/lightspark-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lightspark-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lightspark/ai-preferences/lightspark-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lightspark-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lightspark/data-license/lightspark-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lightspark-data-license.yml
created: '2026-07-17'
description: 'Lightspark builds global money-movement infrastructure on open payment networks. Its developer product is the Grid API — a dated-version REST API (OpenAPI 3.1, 104 paths, 564 schemas, 12 webhooks) for cross-border payouts, on/off-ramps, stablecoins, embedded wallets, card issuing, KYC/KYB verification and payments to Universal Money Addresses ($user@domain). Grid is unusually agent-native: it ships a first-class agent surface with device-code credentials, per-agent policy and human-in-the-loop approvals, a hosted MCP server, a published Claude agent skill, an open-source CLI, and generated TypeScript and Kotlin SDKs. Lightspark also operates the Spark and UMA protocol stacks and is backed by a16z, Matrix Partners, Paradigm and Ribbit Capital.'
image: https://images.prismic.io/lightspark-web/ageHhqYofJOwHSa5_og-05-2026.png?auto=format,compress
json_schemas:
- name: AgentActionListResponse
  property_count: 4
  slug: lightspark-agent-action-list-response
- name: AgentAction
  property_count: 12
  slug: lightspark-agent-action
- name: AgentDeviceCodeRedeemResponse
  property_count: 4
  slug: lightspark-agent-device-code-redeem-response
- name: AgentDeviceCode
  property_count: 4
  slug: lightspark-agent-device-code
- name: AgentPolicyUpdateRequest
  property_count: 5
  slug: lightspark-agent-policy-update-request
- name: Agent
  property_count: 9
  slug: lightspark-agent
- name: ApiTokenCreateRequest
  property_count: 2
  slug: lightspark-api-token-create-request
- name: ApiToken
  property_count: 7
  slug: lightspark-api-token
- name: ApprovePaymentRequest
  property_count: 1
  slug: lightspark-approve-payment-request
- name: Auth Credential Challenge Request
  property_count: 1
  slug: lightspark-auth-credential-challenge-request
- name: Auth Method Response
  property_count: 8
  slug: lightspark-auth-method-response
- name: Authentication Session
  property_count: 9
  slug: lightspark-auth-session
- name: Authentication Signed Request Challenge
  property_count: 4
  slug: lightspark-auth-signed-request-challenge
- name: BeneficialOwnerCreateRequest
  property_count: 4
  slug: lightspark-beneficial-owner-create-request
- name: BeneficialOwnerListResponse
  property_count: 4
  slug: lightspark-beneficial-owner-list-response
- name: BeneficialOwner
  property_count: 8
  slug: lightspark-beneficial-owner
- name: BeneficiaryTrustConfirmRequest
  property_count: 4
  slug: lightspark-beneficiary-trust-confirm-request
- name: BulkCustomerImportJob
  property_count: 5
  slug: lightspark-bulk-customer-import-job
- name: CardCreateRequest
  property_count: 4
  slug: lightspark-card-create-request
- name: CardListResponse
  property_count: 4
  slug: lightspark-card-list-response
- name: CardRevealResponse
  property_count: 2
  slug: lightspark-card-reveal-response
- name: Card
  property_count: 16
  slug: lightspark-card
- name: Card Transaction
  property_count: 20
  slug: lightspark-card-transaction
- name: CardUpdateRequest
  property_count: 2
  slug: lightspark-card-update-request
- name: ConfirmReceiptDeliveryRequest
  property_count: 1
  slug: lightspark-confirm-receipt-delivery-request
- name: ContactVerificationConfirmRequest
  property_count: 1
  slug: lightspark-contact-verification-confirm-request
- name: CustomerCreateRequestOneOf
  property_count: 0
  slug: lightspark-customer-create-request-one-of
- name: CustomerListResponse
  property_count: 4
  slug: lightspark-customer-list-response
- name: CustomerOneOf
  property_count: 0
  slug: lightspark-customer-one-of
- name: Customer
  property_count: 12
  slug: lightspark-customer
- name: CustomerUpdateRequestOneOf
  property_count: 0
  slug: lightspark-customer-update-request-one-of
- name: Delegated Key
  property_count: 10
  slug: lightspark-delegated-key
- name: DiscoveryListResponse
  property_count: 1
  slug: lightspark-discovery-list-response
- name: DocumentListResponse
  property_count: 4
  slug: lightspark-document-list-response
- name: Document
  property_count: 10
  slug: lightspark-document
- name: EstimateCryptoWithdrawalFeeRequest
  property_count: 5
  slug: lightspark-estimate-crypto-withdrawal-fee-request
- name: EstimateCryptoWithdrawalFeeResponse
  property_count: 5
  slug: lightspark-estimate-crypto-withdrawal-fee-response
- name: ExchangeRateListResponse
  property_count: 1
  slug: lightspark-exchange-rate-list-response
- name: ExecuteQuoteRequest
  property_count: 1
  slug: lightspark-execute-quote-request
- name: ExternalAccountCreateRequest
  property_count: 5
  slug: lightspark-external-account-create-request
- name: ExternalAccountListResponse
  property_count: 4
  slug: lightspark-external-account-list-response
- name: ExternalAccount
  property_count: 9
  slug: lightspark-external-account
- name: Incoming Transaction
  property_count: 20
  slug: lightspark-incoming-transaction
- name: Internal Account Export Request
  property_count: 1
  slug: lightspark-internal-account-export-request
- name: Internal Account Export Response
  property_count: 2
  slug: lightspark-internal-account-export-response
- name: InternalAccountListResponse
  property_count: 4
  slug: lightspark-internal-account-list-response
- name: InternalAccount
  property_count: 10
  slug: lightspark-internal-account
- name: Internal Account Update Request
  property_count: 1
  slug: lightspark-internal-account-update-request
- name: KycLinkResponse
  property_count: 4
  slug: lightspark-kyc-link-response
- name: Outgoing Transaction
  property_count: 29
  slug: lightspark-outgoing-transaction
- name: PlatformConfig
  property_count: 9
  slug: lightspark-platform-config
- name: PlatformConfigUpdateRequest
  property_count: 4
  slug: lightspark-platform-config-update-request
- name: PlatformExternalAccountCreateRequest
  property_count: 3
  slug: lightspark-platform-external-account-create-request
- name: QuoteRequest
  property_count: 11
  slug: lightspark-quote-request
- name: Quote
  property_count: 18
  slug: lightspark-quote
- name: ReceiverExternalAccountLookupResponse
  property_count: 4
  slug: lightspark-receiver-external-account-lookup-response
- name: RejectPaymentRequest
  property_count: 1
  slug: lightspark-reject-payment-request
- name: SandboxCardClearingRequest
  property_count: 2
  slug: lightspark-sandbox-card-clearing-request
- name: SandboxUmaReceiveRequest
  property_count: 5
  slug: lightspark-sandbox-uma-receive-request
- name: ScaAuthorization
  property_count: 3
  slug: lightspark-sca-authorization
- name: ScaLoginCompleteRequest
  property_count: 5
  slug: lightspark-sca-login-complete-request
- name: ScaLoginStart
  property_count: 6
  slug: lightspark-sca-login-start
- name: Signed Request Challenge
  property_count: 3
  slug: lightspark-signed-request-challenge
- name: StablecoinProviderAccountLinkRequest
  property_count: 4
  slug: lightspark-stablecoin-provider-account-link-request
- name: StablecoinProviderAccountListResponse
  property_count: 4
  slug: lightspark-stablecoin-provider-account-list-response
- name: StablecoinProviderAccount
  property_count: 8
  slug: lightspark-stablecoin-provider-account
- name: TokenListResponse
  property_count: 4
  slug: lightspark-token-list-response
- name: TransactionListResponse
  property_count: 4
  slug: lightspark-transaction-list-response
- name: TransactionOneOf
  property_count: 0
  slug: lightspark-transaction-one-of
- name: TransferInRequest
  property_count: 3
  slug: lightspark-transfer-in-request
- name: TransferOutRequest
  property_count: 4
  slug: lightspark-transfer-out-request
- name: TwoFactorResetStatus
  property_count: 5
  slug: lightspark-two-factor-reset-status
- name: UmaInvitationClaimRequest
  property_count: 1
  slug: lightspark-uma-invitation-claim-request
- name: UmaInvitationCreateRequest
  property_count: 4
  slug: lightspark-uma-invitation-create-request
- name: UmaInvitation
  property_count: 10
  slug: lightspark-uma-invitation
- name: UmaProviderListResponse
  property_count: 4
  slug: lightspark-uma-provider-list-response
- name: VerificationListResponse
  property_count: 4
  slug: lightspark-verification-list-response
- name: Verification
  property_count: 6
  slug: lightspark-verification
jsonld:
- class_count: 120
  name: Lightspark Context
  property_count: 140
  slug: lightspark-context
layout: provider
mcp_servers:
- description: Remote MCP server at grid-mcp.stlmcp.com.
  name: Lightspark MCP Server
  slug: lightspark-mcp-yml
modified: '2026-07-19'
name: Lightspark
nav: Providers
network: true
overview: 'Lightspark publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Agent Management API, Agent Operations API, API Tokens API, and 21 more. Tagged areas include Company, Payments, Cross-Border Payments, Stablecoins, and Bitcoin.


  The Lightspark catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Lightspark''s developer surface includes changelog, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 56 more developer resources.'
plans:
- name: Lightspark Plans Pricing
  plan_count: 0
  slug: lightspark-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 5
  name: Lightspark Rate Limits
  slug: lightspark-rate-limits
rules:
- authorship: provider
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Lightspark — grid api rules
  rule_count: 13
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 4
  slug: lightspark-grid-api-spectral-rules
- authorship: unmarked
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Lightspark — grid spectral rules
  rule_count: 13
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 4
  slug: lightspark-grid-spectral
- authorship: generated
  effective_rule_count: 59
  extends:
  - spectral:oas
  name: Lightspark API Rules
  rule_count: 18
  severity_counts:
    error: 14
    hint: 0
    info: 2
    warn: 2
  slug: lightspark-rules
score:
  band: strong
  composite: 65.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.12
      facet: regulatory
      mean: 19.5
      score: 33.6
      weight: 0.15
    - against: base
      contribution: -6.82
      facet: open_source
      score: 0.0
      weight: 0.1
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 68.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.57
  coverage:
    artifact_dirs: 47
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 35.6
    contract_quality: 85.1
    developer_ergonomics: 82.0
    discoverability: 75.0
    operational_transparency: 69.0
  open_source:
    applies: true
    score: 0.0
  previous_composite: 65.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 95.8
      total: 24
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 33.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/lightspark/lightspark-2026-07-25T225132.png
security:
- kind: authentication
  name: Lightspark Authentication
  slug: lightspark-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Lightspark Domain Security
  slug: lightspark-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Lightspark Vulnerability Disclosure
  slug: lightspark-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Lightspark Trust Center
  slug: lightspark-trust-center
  summary_line: SOC 2 Type 1
skill_count: 7
skills:
- name: lightspark-agent-payments
  slug: lightspark-agent-payments
  url: https://artifacts.apis.io/lightspark/skills/lightspark-agent-payments.md
- name: lightspark-card-issuing
  slug: lightspark-card-issuing
  url: https://artifacts.apis.io/lightspark/skills/lightspark-card-issuing.md
- name: lightspark-cross-border-payout
  slug: lightspark-cross-border-payout
  url: https://artifacts.apis.io/lightspark/skills/lightspark-cross-border-payout.md
- name: lightspark-customer-onboarding-kyc
  slug: lightspark-customer-onboarding-kyc
  url: https://artifacts.apis.io/lightspark/skills/lightspark-customer-onboarding-kyc.md
- name: grid-api
  slug: lightspark-grid-api-SKILL
  url: https://artifacts.apis.io/lightspark/skills/lightspark-grid-api-SKILL.md
- name: lightspark-uma-payment
  slug: lightspark-uma-payment
  url: https://artifacts.apis.io/lightspark/skills/lightspark-uma-payment.md
- name: lightspark-webhook-verification
  slug: lightspark-webhook-verification
  url: https://artifacts.apis.io/lightspark/skills/lightspark-webhook-verification.md
slug: lightspark
tags:
- Company
- Payments
- Cross-Border Payments
- Stablecoins
- Bitcoin
- Lightning Network
- Embedded Finance
- Agentic Payments
- Cards
- KYC
- Financial Services
- Foreign Exchange
website: https://lightspark.com
---
