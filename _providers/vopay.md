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
    error_semantics: documented
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 257
  human_in_the_loop: 0
  name: VoPay Agentic Access
  operation_count: 404
  slug: vopay-agentic-access
  summary_line: 404 operations · 257 acting
api_count: 23
apis:
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Account Endpoints API from VoPay — 20 operation(s) for account endpoints.
  name: VoPay Account Endpoints API
  phrasing_intents:
  - id: AccountBalanceGet
    intent: Get my account balance
    question: How much money is available in my VoPay account right now?
  - id: AccountBalancesGet
    intent: List balances in all currencies
    question: What are my balances across every currency?
  - id: AccountFundMyAccountPOST
    intent: Fund my account from my bank
    question: How do I top up my VoPay account by debiting my bank?
  - id: AccountFundMyAccountSchedulePOST
    intent: Schedule a bank-funded deposit
    question: Can I set up recurring deposits from my bank into my account?
  - id: AccountWithdrawMyAccountPOST
    intent: Withdraw funds to my bank
    question: How do I move money from my account to my bank account?
  - id: AccountWithdrawMyAccountSchedulePOST
    intent: Schedule a bank withdrawal
    question: Can I schedule regular withdrawals to my bank?
  - id: AccountTransactionsGet
    intent: List my account transactions
    question: What transactions have affected my account balance?
  - id: AccountTransactionsCodesGet
    intent: List transaction codes
    question: What transaction codes can I assign to my transactions?
  phrasing_ops: 22
  slug: vopay-account-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Account Onboarding Endpoints API from VoPay — 7 operation(s) for account onboarding endpoints.
  name: VoPay Account Onboarding Endpoints API
  phrasing_intents:
  - id: AccountShareHolderInfoGET
    intent: List shareholder information
    question: What shareholders are on file for my account?
  - id: AccountShareHolderPOST
    intent: Add a shareholder
    question: How do I add a shareholder to a newly created account?
  - id: AccountShareHolderEditPOST
    intent: Edit a shareholder
    question: How do I correct a shareholder's address or date of birth?
  - id: AccountSigningAuthorityInfoGET
    intent: List signing authority information
    question: Who are the signing authorities on my account?
  - id: AccountSigningAuthorityAddPost
    intent: Add a signing authority
    question: How do I add a signing authority to a new account?
  - id: AccountSigningAuthorityEditPost
    intent: Edit a signing authority
    question: How do I change a signing authority's email address?
  - id: AccountBusinessTypesGET
    intent: List business industry categories
    question: What industries and categories can I classify my company under?
  phrasing_ops: 7
  slug: vopay-account-onboarding-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Account Verification Endpoints API from VoPay — 5 operation(s) for account verification endpoints.
  name: VoPay Account Verification Endpoints API
  phrasing_intents:
  - id: AccountVerificationInitiate
    intent: Start a bank account micro deposit verification
    question: How do I verify a US or Canadian bank account with micro deposits?
  - id: AccountVerificationConfirm
    intent: Confirm a bank account micro deposit
    question: How do I confirm the micro deposit amounts I received for a bank account?
  - id: AccountVerificationCard
    intent: Verify a credit or debit card
    question: How do I verify a card with a card token?
  - id: AccountVerificationInterac
    intent: Verify an Interac email address
    question: How do I verify an Interac email address?
  - id: AccountVerification
    intent: Get a bank account verification request
    question: Has a bank account verification request been confirmed?
  phrasing_ops: 5
  slug: vopay-account-verification-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The ACH Endpoints API from VoPay — 10 operation(s) for ach endpoints.
  name: VoPay ACH Endpoints API
  phrasing_intents:
  - id: ACHFundPost
    intent: Fund my account by debiting a customer's bank
    question: How do I debit a customer's bank account to fund my VoPay account?
  - id: ACHWithdrawPost
    intent: Send funds to a customer's bank account
    question: How do I send money from my account into a customer's bank account?
  - id: ACHFundSchedulePOST
    intent: Schedule a recurring ACH debit
    question: Can I schedule a recurring debit from a customer's bank account?
  - id: ACHWithdrawSchedulePOST
    intent: Schedule a recurring ACH withdrawal
    question: Can I schedule a recurring payment out of my account?
  - id: ACHVoidPost
    intent: Void an ACH transaction
    question: Can I cancel an ACH transaction that hasn't settled yet?
  - id: AchFundTransactionGet
    intent: Look up an ACH fund transaction
    question: What are the details of a specific ACH fund transaction?
  - id: AchWithdrawTransactionGet
    intent: Look up an ACH withdrawal transaction
    question: What are the details of a specific ACH withdrawal?
  - id: AchScheduledTransactionGet
    intent: Look up scheduled ACH transactions
    question: Which ACH transactions are scheduled?
  phrasing_ops: 10
  slug: vopay-ach-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The API Key Endpoints API from VoPay — 10 operation(s) for api key endpoints.
  name: VoPay API Key Endpoints API
  phrasing_intents:
  - id: APIKeysGet
    intent: List my account's API key IDs
    question: Which API key IDs belong to my account?
  - id: APIKeysRetrievePost
    intent: Fetch an account API key with its secret
    question: How do I get the actual secret of an API key on my account?
  - id: APIKeysAddPost
    intent: Add an API key to my account
    question: How do I add a new API key to my account?
  - id: APIKeysEditPost
    intent: Rename an account API key
    question: Can I change the label on an existing account API key?
  - id: APIKeysDeletePost
    intent: Delete an account API key
    question: How do I revoke an API key from my account?
  - id: APIPartnerKeysGet
    intent: List API keys on a partner account
    question: Which API keys does my partner account hold?
  - id: APIPartnerKeysRetrievePost
    intent: Show a sensitive partner API key
    question: Can I see the full value of an API key I added to my partner account?
  - id: APIPartnerKeysAddPost
    intent: Register an API key on a partner account
    question: What does it take to register an existing API key under my partner account?
  phrasing_ops: 10
  slug: vopay-api-key-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Bank Account Endpoints API from VoPay — 6 operation(s) for bank account endpoints.
  name: VoPay Bank Account Endpoints API
  phrasing_intents:
  - id: BankAccountGenerateEmbedUrlPost
    intent: Generate a bank account login URL
    question: How do I embed a bank login iframe so customers can pay from their bank account?
  - id: BankAccountAddPOST
    intent: Add a bank account to my account
    question: How do I add a bank account to my VoPay account by account number?
  - id: BankAccountDeletePOSt
    intent: Delete a bank account
    question: How do I remove a bank account from my account?
  - id: BankAccountGET
    intent: List bank accounts on my account
    question: Which bank accounts are linked to my account?
  - id: BankAccountSetMyBankAccountPOST
    intent: Set my bank account as operational or billing
    question: How do I make my own bank account the default operational account?
  - id: BankAccountDefaultBankAccountGET
    intent: Get my default bank account
    question: What bank account is my default operational account?
  phrasing_ops: 6
  slug: vopay-bank-account-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Batch Request Endpoints API from VoPay — 17 operation(s) for batch request endpoints.
  name: VoPay Batch Request Endpoints API
  phrasing_intents:
  - id: BatchContactsAddPost
    intent: Add many contacts in one batch
    question: How do I add a whole list of new contacts to VoPay at once?
  - id: BatchEFTFundPost
    intent: Fund many EFT accounts in one batch
    question: Can I fund a batch of EFT accounts in a single request?
  - id: BatchEFTWithdrawPost
    intent: Withdraw many EFT accounts in one batch
    question: How do I withdraw money from a batch of EFT accounts at once?
  - id: BatchInteracMoneyRequestPost
    intent: Request money from many Interac users in one batch
    question: Can I send Interac money requests to a batch of people in one call?
  - id: BatchInteracBulkPayoutPost
    intent: Pay many people by Interac bulk payout
    question: How do I pay a batch of people by Interac in one request?
  - id: BatchVopayInstantPost
    intent: Withdraw many VoPay Instant payments in one batch
    question: Can I withdraw VoPay Instant funds from many accounts in one batch?
  - id: BatchELinxPost
    intent: Submit many eLinx beneficiary requests
    question: How do I add a batch of eLinx beneficiaries to VoPay?
  - id: BatchDebitCardPushFundsPost
    intent: Push funds to many debit cards in one batch
    question: Can I push funds to a batch of debit cards in a single request?
  phrasing_ops: 17
  slug: vopay-batch-request-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Bill Pay Endpoints API from VoPay — 8 operation(s) for bill pay endpoints.
  name: VoPay Bill Pay Endpoints API
  phrasing_intents:
  - id: BillPayCreatePost
    intent: Pay a bill through bill pay
    question: How do I pay a utility bill through bill pay?
  - id: BillPayCancelPost
    intent: Cancel a bill pay transaction
    question: How do I cancel a scheduled bill payment?
  - id: BillPayTransactionGet
    intent: Get a bill pay transaction
    question: Has my bill payment gone through?
  - id: BillPayMerchantsGet
    intent: List bill pay merchants
    question: Which merchants can I pay through bill pay?
  - id: BillPayAccountMerchantsAddPost
    intent: Add a merchant to my bill pay account
    question: How do I add a new merchant to my bill pay account?
  - id: BillPayAccountMerchantsEditPost
    intent: Edit a merchant on my bill pay account
    question: Can I change the nickname or payment account of a merchant on my account?
  - id: BillPayAccountMerchantsGet
    intent: List merchants on my bill pay account
    question: Which merchants are set up on my bill pay account?
  - id: BillPayGenerateEmbedUrlPost
    intent: Generate a URL for a bill pay iframe
    question: Can I embed a bill pay form in my own website?
  phrasing_ops: 8
  slug: vopay-bill-pay-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Blocked Accounts API from VoPay — 3 operation(s) for blocked accounts.
  name: VoPay Blocked Accounts API
  phrasing_intents:
  - id: BlockedAccountBlockPOST
    intent: Block a sub-account
    question: How do I freeze a sub-account under my secured account?
  - id: BlockedAccountUnblockPOST
    intent: Unblock a sub-account
    question: How do I unfreeze a sub-account I blocked?
  - id: BlockedAccountSetAutoUnblockThresholdPOST
    intent: Set a balance threshold to auto-unblock
    question: How do I automatically unblock a sub-account when its balance hits a certain level?
  phrasing_ops: 3
  slug: vopay-blocked-accounts-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Branding Endpoints API from VoPay — 6 operation(s) for branding endpoints.
  name: VoPay Branding Endpoints API
  phrasing_intents:
  - id: BrandingPOST
    intent: Apply branding to a product
    question: How do I set my logo and colors on the payment portal?
  - id: BrandingDetailsGet
    intent: Get branding details for a product
    question: What colors and logo are set on my portal?
  - id: BrandingDeletePost
    intent: Delete branding from a product
    question: How do I remove my branding from the portal?
  - id: PartnerBrandingPOST
    intent: Apply branding to a product
    question: How do I set my own logo and color on the onboarding portal?
  - id: PartnerBrandingDetailsGet
    intent: Fetch current branding details for a product
    question: What logo and colors are currently applied to my onboarding portal?
  - id: PartnerBrandingDeletePost
    intent: Remove branding from a product
    question: How do I clear my custom branding from a product?
  phrasing_ops: 6
  slug: vopay-branding-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Client Account Auto Balance Transfer Endpoints API from VoPay — 4 operation(s) for client account auto balance transfer endpoints.
  name: VoPay Client Account Auto Balance Transfer Endpoints API
  phrasing_intents:
  - id: ClientAccountAutoBalanceTransferPOST
    intent: Start an auto-balance transfer to a bank
    question: How do I move funds from my VoPay wallet to my bank on a schedule?
  - id: ClientAccountAutoBalanceTransferGET
    intent: Get one auto balance transfer
    question: How do I see the details of a single auto balance transfer?
  - id: ClientAccountAutoBalanceTransferListGET
    intent: List all auto balance transfers
    question: Which auto balance transfers are set up on my account?
  - id: ClientAccountAutoBalanceTransferCancelPOST
    intent: Cancel an auto balance transfer
    question: How do I stop an auto balance transfer before it starts?
  - id: ClientAccountAutoBalanceTransferReportGET
    intent: Get auto balance transfer transactions
    question: How do I reconcile the transactions behind an auto balance transfer?
  phrasing_ops: 5
  slug: vopay-client-account-auto-balance-transfer-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Client Account Creation Endpoints API from VoPay — 4 operation(s) for client account creation endpoints.
  name: VoPay Client Account Creation Endpoints API
  phrasing_intents:
  - id: ClientAccountIndividualPOST
    intent: Create an individual client account
    question: How do I create a personal client account with VoPay?
  - id: ClientAccountBusinessPOST
    intent: Create a business client account
    question: How do I create a business client account for a company?
  - id: ClientAccountReceiveOnlyPOST
    intent: Create a receive-only client account
    question: Can I create a client account that can only receive money?
  - id: ClientAccountStandardPOST
    intent: Create a standard client account
    question: How do I create a standard client account without a business?
  phrasing_ops: 4
  slug: vopay-client-account-creation-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Client Account Labels Endpoints API from VoPay — 3 operation(s) for client account labels endpoints.
  name: VoPay Client Account Labels Endpoints API
  phrasing_intents:
  - id: ClientAccountLabelGet
    intent: List labels on a client account
    question: What labels have been created on a client account?
  - id: ClientAccountLabelAddPost
    intent: Create a label on a client account
    question: How do I create a new label on a client account?
  - id: ClientAccountLabelDeletePost
    intent: Delete a label from a client account
    question: How do I remove a label from a client account?
  phrasing_ops: 3
  slug: vopay-client-account-labels-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Client Account Management Endpoints API from VoPay — 8 operation(s) for client account management endpoints.
  name: VoPay Client Account Management Endpoints API
  phrasing_intents:
  - id: ClientAccountGET
    intent: List client accounts
    question: Which client accounts do I have set up?
  - id: ClientAccountBalanceGet
    intent: Get a client account's balance
    question: How much money is available in a client account?
  - id: ClientAccountEditPost
    intent: Update a client account's KYC details
    question: How do I change a client's address or phone number?
  - id: ClientAccountDeletePOST
    intent: Delete a client account
    question: How do I permanently remove a client account?
  - id: ClientAccountDeactivatePOST
    intent: Deactivate a client account
    question: How do I deactivate a client account without deleting it?
  - id: ClientAccountActivatePOST
    intent: Reactivate a client account
    question: How do I reactivate a deactivated client account?
  - id: ClientAccountGenerateEmbedURLPOST
    intent: Generate an onboarding link for a client
    question: How do I send a new client a link to set up their account?
  - id: ClientAccountPaymentMethodsGET
    intent: List a client account's payment methods
    question: Which payment methods are linked to a client account?
  phrasing_ops: 8
  slug: vopay-client-account-management-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Client Account Notes Endpoints API from VoPay — 4 operation(s) for client account notes endpoints.
  name: VoPay Client Account Notes Endpoints API
  phrasing_intents:
  - id: ClientAccountNotesAddPOST
    intent: Add a note to a client account
    question: How do I add a note to a client account?
  - id: ClientAccountNotesEditPOST
    intent: Edit a note on a client account
    question: How do I edit an existing note on a client account?
  - id: ClientAccountNotesDeletePOST
    intent: Delete a note from a client account
    question: How do I delete a note from a client account?
  - id: ClientAccountNotesGET
    intent: List notes on a client account
    question: What notes are on a client account?
  phrasing_ops: 4
  slug: vopay-client-account-notes-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Client Account Transfer Endpoints API from VoPay — 10 operation(s) for client account transfer endpoints.
  name: VoPay Client Account Transfer Endpoints API
  phrasing_intents:
  - id: ClientAccountTransferPOST
    intent: Transfer money from one client account to another
    question: How do I move money directly from one client account to another?
  - id: ClientAccountFundTransferPOST
    intent: Fund a client account and transfer it in one request
    question: Can I fund a client account from its bank account and send the money to another client account in one request?
  - id: ClientAccountTransferWithdrawPOST
    intent: Transfer money to a client account and withdraw it
    question: How do I move money from one client account to another and pull it out to the recipient's bank right away?
  - id: ClientAccountFundTransferWithdrawPOST
    intent: Fund, transfer and withdraw between client accounts
    question: How do I pull money from a client's bank, pass it to another client account and have it paid out to that recipient's bank?
  - id: AccountClientAccountTransactionsGet
    intent: List transactions affecting a client account
    question: What transactions have affected a client account's balance?
  - id: ClientAccountFundTransferSchedulePOST
    intent: Schedule a fund-and-transfer between client accounts
    question: Can I schedule a transfer that funds a client account from its bank and then sends the money to another client account?
  - id: ClientAccountTransferWithdrawSchedulePOST
    intent: Schedule a transfer-and-withdraw between client accounts
    question: Can I schedule a transfer to a client account and have it withdrawn into their bank account automatically?
  - id: ClientAccountFundTransferWithdrawSchedulePOST
    intent: Schedule a recurring fund-then-transfer to a client account
    question: Can I schedule money to be pulled from a client's bank into their own account and sent to someone else on a recurring basis?
  phrasing_ops: 10
  slug: vopay-client-account-transfer-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Client Account Wallets Endpoints API from VoPay — 7 operation(s) for client account wallets endpoints.
  name: VoPay Client Account Wallets Endpoints API
  phrasing_intents:
  - id: ClientAccounWalletsGet
    intent: List a client account's wallets
    question: What wallets exist under a client account?
  - id: ClientAccountWalletsCreatePost
    intent: Create a wallet for a client account
    question: How do I open a new wallet for a client account?
  - id: ClientAccountWalletsTransferPost
    intent: Transfer funds between client account wallets
    question: How do I move money from one wallet to another under a client account?
  - id: ClientAccountWalletsDeletePost
    intent: Delete a client account wallet
    question: Can I delete a wallet that still holds funds?
  - id: ClientAccountWalletsEditPost
    intent: Rename a client account wallet
    question: How do I rename an existing wallet for a client account?
  - id: ClientAccountWalletsDeactivatePost
    intent: Deactivate a client account wallet
    question: How do I temporarily disable a wallet on a client account?
  - id: ClientAccountWalletsActivatePost
    intent: Reactivate a client account wallet
    question: How do I turn a deactivated wallet back on?
  phrasing_ops: 7
  slug: vopay-client-account-wallets-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Contact Endpoints API from VoPay — 8 operation(s) for contact endpoints.
  name: VoPay Contact Endpoints API
  phrasing_intents:
  - id: ContactAddPOST
    intent: Add a contact with bank details
    question: How do I add a new contact and pull their bank account details from Plaid or Flinks?
  - id: ContactEditPOST
    intent: Edit a contact
    question: How do I change an existing contact's phone number?
  - id: ContactDeactivatePOST
    intent: Deactivate a contact
    question: How do I deactivate a contact so they can no longer receive payments?
  - id: ContactActivatePOST
    intent: Reactivate a deactivated contact
    question: How do I reactivate a contact I deactivated earlier?
  - id: ContactGET
    intent: List contacts
    question: What contacts are on my account?
  - id: ContactPaymentMethodsGET
    intent: List a contact's payment methods
    question: Which payment methods are on file for a contact?
  - id: ContactTransactionsGET
    intent: List a contact's transactions
    question: What transactions have been made with a contact?
  - id: ClientAccountGenerateEmbedURLPOST
    intent: Generate an onboarding link for a contact
    question: How do I send a new contact a link to add their bank details?
  phrasing_ops: 8
  slug: vopay-contact-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Contact Labels Endpoints API from VoPay — 3 operation(s) for contact labels endpoints.
  name: VoPay Contact Labels Endpoints API
  phrasing_intents:
  - id: ContactLabelGet
    intent: List labels on a contact
    question: What labels are set on a customer's contact?
  - id: ContactLabelAddPost
    intent: Add a label to a contact
    question: How do I tag a customer with a new label?
  - id: ContactLabelDeletePost
    intent: Remove a label from a contact
    question: Can I remove a label from a customer?
  phrasing_ops: 3
  slug: vopay-contact-labels-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Contact Notes Endpoints API from VoPay — 4 operation(s) for contact notes endpoints.
  name: VoPay Contact Notes Endpoints API
  phrasing_intents:
  - id: ContactNotesAddPOST
    intent: Add a note to a contact
    question: How do I add a note to a customer contact?
  - id: ContactNotesEditPOST
    intent: Edit a contact note
    question: Can I edit a note already on a contact?
  - id: ContactNotesDeletePOST
    intent: Delete a contact note
    question: How do I delete a note from a contact?
  - id: ContactNotesGET
    intent: List a contact's notes
    question: What notes are on a contact?
  phrasing_ops: 4
  slug: vopay-contact-notes-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Contact Verification Endpoints API from VoPay — 8 operation(s) for contact verification endpoints.
  name: VoPay Contact Verification Endpoints API
  phrasing_intents:
  - id: ContactVerificationEmail
    intent: Send an email verification to a contact
    question: How do I send a one-time code to a contact's email for verification?
  - id: ContactVerificationEmailConfirm
    intent: Confirm an email verification with an OTP
    question: How do I confirm the one-time code a contact received by email?
  - id: ContactVerificationPhone
    intent: Send an SMS verification to a contact's phone
    question: How do I text a one-time code to a contact's phone number?
  - id: ContactVerificationPhoneConfirm
    intent: Confirm a phone verification with an SMS OTP
    question: How do I confirm the SMS code a contact received?
  - id: ContactVerificationIDNonDoc
    intent: Verify a contact's ID without documents
    question: Can I verify a Canadian contact's identity without them uploading documents?
  - id: ContactVerificationGenerateEmbedUrl
    intent: Generate an embeddable verification iframe URL
    question: How do I get a link that embeds a verification form in my site?
  - id: ContactVerificationNameScreen
    intent: Verify a contact's name
    question: How do I verify a contact's name matches their ID?
  - id: ContactVerificationRequestsGet
    intent: List contact verification requests
    question: Which email and phone verifications have I sent?
  phrasing_ops: 8
  slug: vopay-contact-verification-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Convenience Fees API from VoPay — 2 operation(s) for convenience fees.
  name: VoPay Convenience Fees API
  phrasing_intents:
  - id: ConvenienceFeeSettingsGET
    intent: Get convenience fee settings
    question: What transaction and processing fees apply per payment rail on my account?
  - id: ConvenienceFeeSettingsPOST
    intent: Set or update a convenience fee
    question: How do I charge a flat fee per transaction for a payment rail?
  - id: ConvenienceFeeSettingsDELETE
    intent: Delete a convenience fee setting
    question: How do I remove a convenience fee from a transaction type?
  - id: ConvenienceFeeRulesGET
    intent: Get convenience fee jurisdiction rules
    question: Which states or provinces do I not charge convenience fees in?
  - id: ConvenienceFeeRulesPOST
    intent: Waive convenience fees in a jurisdiction
    question: How do I stop charging convenience fees in a particular province?
  - id: ConvenienceFeeRulesDELETE
    intent: Remove a jurisdiction fee rule
    question: How do I stop waiving convenience fees in one state?
  phrasing_ops: 6
  slug: vopay-convenience-fees-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Credit Card Endpoints API from VoPay — 8 operation(s) for credit card endpoints.
  name: VoPay Credit Card Endpoints API
  phrasing_intents:
  - id: CreditCardGenerateEmbedURLPOST
    intent: Generate a URL to embed a credit card form
    question: How do I let a customer add a credit card to my account?
  - id: CreditCardDeletePOST
    intent: Delete a saved credit card
    question: How do I remove a customer's saved credit card?
  - id: CreditCardGET
    intent: List saved credit cards
    question: Which credit cards are saved on my account?
  - id: CreditCardSetMyCreditCardPOST
    intent: Set a credit card as the account holder's card
    question: How do I mark a card as belonging to the account holder?
  - id: CreditCardDefaultCreditCardGET
    intent: Get the account holder's default card
    question: What card is set as the default for the account holder?
  - id: CreditCardChargePOST
    intent: Charge a saved credit card
    question: How do I fund my account by charging a saved card?
  - id: CreditCardVoidPost
    intent: Void a completed credit card transaction
    question: How do I reverse a completed card charge?
  - id: CreditCardChargeTransactionsGET
    intent: Get a credit card transaction
    question: What are the full details of a credit card transaction?
  phrasing_ops: 8
  slug: vopay-credit-card-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Debit Card Endpoints API from VoPay — 9 operation(s) for debit card endpoints.
  name: VoPay Debit Card Endpoints API
  phrasing_intents:
  - id: DebtiCardGenerateEmbedURLPOST
    intent: Generate a URL to embed a debit card form
    question: How do I get a customer to enter their debit card details in my app?
  - id: DebitCardDeletePOST
    intent: Delete a debit card from my account
    question: How do I remove a card a customer added to my account?
  - id: DebitCardGET
    intent: List debit cards on my account
    question: Which debit cards are linked to my account?
  - id: DebitCardSetDebitCardPOST
    intent: Set a debit card as the default
    question: How do I make a customer's debit card the default on my account?
  - id: DebitCardDefaultDebitCardGET
    intent: Get my account's default debit card
    question: What is the default debit card on my account?
  - id: OCTPushFundsPOST
    intent: Push funds to a debit card
    question: How do I send money instantly from my account to a customer's debit card?
  - id: OCTPushFundsTransactionsGET
    intent: Look up an OCT push transaction
    question: What happened in a specific OCT push transaction?
  - id: AFTPullFundsPOST
    intent: Pull funds from a debit card
    question: How do I pull money from a customer's debit card into my account?
  phrasing_ops: 9
  slug: vopay-debit-card-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Delivery Channel Endpoints API from VoPay — 3 operation(s) for delivery channel endpoints.
  name: VoPay Delivery Channel Endpoints API
  phrasing_intents:
  - id: DeliveryChannelsGET
    intent: List delivery methods for a corridor
    question: Which payment methods can I use for a corridor?
  - id: DeliveryChannelFieldsGET
    intent: List fields required for a delivery method
    question: What fields does a delivery method require?
  - id: DeliveryChannelFieldsDataGET
    intent: List stored delivery method data
    question: What data is stored against my contacts?
  phrasing_ops: 3
  slug: vopay-delivery-channel-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Delivery Method Endpoints API from VoPay — 5 operation(s) for delivery method endpoints.
  name: VoPay Delivery Method Endpoints API
  phrasing_intents:
  - id: CountriesGET
    intent: List countries for cross-border payments
    question: Which countries support cross-border transactions for a given use case?
  - id: DeliveryMethodsGET
    intent: List a recipient's stored delivery methods
    question: What delivery methods are saved for a recipient contact?
  - id: AddDeliveryMethodPOST
    intent: Add a delivery method for a recipient
    question: How do I add a bank account as a delivery method for a recipient?
  - id: EditDeliveryMethodPOST
    intent: Edit a stored delivery method
    question: Can I change the bank account number on an existing delivery method?
  - id: DeleteDeliveryMethodPOST
    intent: Delete a delivery method for a recipient
    question: How do I remove a stored delivery method from a recipient?
  phrasing_ops: 5
  slug: vopay-delivery-method-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Digital Wallet Endpoints API from VoPay — 16 operation(s) for digital wallet endpoints.
  name: VoPay Digital Wallet Endpoints API
  phrasing_intents:
  - id: GooglePayGenerateEmbedURLPOST
    intent: Generate a URL to embed a Google Pay login iframe
    question: How do I let a customer add a Google Pay card to my account?
  - id: GooglePayDeletePOST
    intent: Delete a Google Pay token
    question: How do I remove a Google Pay card from my account?
  - id: GooglePayGET
    intent: List Google Pay cards on my account
    question: Which Google Pay cards are saved on my account?
  - id: GooglePaySetMyGooglePayPOST
    intent: Set a Google Pay card as my default
    question: How do I make a Google Pay card my default payment method?
  - id: GooglePayDefaultGooglePayGET
    intent: Get my default Google Pay card
    question: Which Google Pay card is my default payment method?
  - id: ApplePayGenerateEmbedURLPOST
    intent: Generate a URL to embed an Apple Pay login iframe
    question: How do I let a customer add an Apple Pay card to my account?
  - id: ApplePayDeletePOST
    intent: Delete an Apple Pay token
    question: How do I remove an Apple Pay card from my account?
  - id: ApplePayGET
    intent: List Apple Pay credit cards on my account
    question: Which Apple Pay credit cards are linked to my VoPay account?
  phrasing_ops: 16
  slug: vopay-digital-wallet-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Dispute Management Endpoints API from VoPay — 11 operation(s) for dispute management endpoints.
  name: VoPay Dispute Management Endpoints API
  phrasing_intents:
  - id: DisputeManagementGenerateEmbedURLPOST
    intent: Generate a URL to embed the dispute management iframe
    question: How do I embed the dispute management interface into my own app?
  - id: DisputeManagementListGET
    intent: List disputes and chargebacks
    question: Which disputes are still under review?
  - id: DisputeManagementDetailGET
    intent: Get a dispute's details
    question: What are the details of a specific dispute?
  - id: DisputeManagementDocumentGET
    intent: Download a dispute document
    question: How do I download the evidence document a cardholder submitted?
  - id: DisputeManagementAcceptPOST
    intent: Accept a dispute
    question: How do I accept a chargeback and close it?
  - id: DisputeManagementChallengePOST
    intent: Challenge a dispute with evidence
    question: How do I fight a chargeback by uploading evidence?
  - id: DisputeManagementRespondPOST
    intent: Respond to a retrieval request
    question: How do I answer a cardholder's retrieval request?
  - id: DisputeManagementAddNotePOST
    intent: Add a note to a dispute
    question: Can I annotate a dispute with my own notes?
  phrasing_ops: 11
  slug: vopay-dispute-management-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Document Endpoints API from VoPay — 2 operation(s) for document endpoints.
  name: VoPay Document Endpoints API
  phrasing_intents:
  - id: DocumentPost
    intent: Upload an account document
    question: How do I upload a KYC or invoice document for onboarding?
  - id: DocumentURLGet
    intent: Get the download URL for an uploaded document
    question: How long is the document download link valid?
  phrasing_ops: 2
  slug: vopay-document-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The EFT Endpoint API from VoPay — 14 operation(s) for eft endpoint.
  name: VoPay EFT Endpoint API
  phrasing_intents:
  - id: EftFundPost
    intent: Debit a customer's bank account
    question: How do I take money out of a customer's bank account and deposit it into my VoPay account?
  - id: EftFundStatusGet
    intent: Check a fund transaction's status
    question: Has my EFT debit to a customer's bank account gone through?
  - id: EftFundTransactionGet
    intent: Get a fund transaction's details
    question: What are the full details of a customer's EFT debit?
  - id: EftWithdrawPost
    intent: Pay a customer from my account
    question: How do I pay a customer out of my VoPay account?
  - id: EftWithdrawTransactionGet
    intent: Get a pay-out transaction's details
    question: What are the details of a pay-out I sent to a customer?
  - id: EftWithdrawStatusGet
    intent: Check a pay-out transaction's status
    question: Has my EFT pay-out to a customer gone through?
  - id: EftSchedulePOST
    intent: Schedule a recurring EFT debit
    question: How do I set up a recurring debit from a customer's bank account?
  - id: EftWithdrawSchedulePOST
    intent: Schedule a recurring EFT pay-out
    question: How do I set up a recurring pay-out from my account?
  phrasing_ops: 14
  slug: vopay-eft-endpoint-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The eLinx Endpoints API from VoPay — 3 operation(s) for elinx endpoints.
  name: VoPay eLinx Endpoints API
  phrasing_intents:
  - id: eLinxPOST
    intent: Send an eLinx request
    question: How do I send a payment request to a recipient's bank account?
  - id: eLinxGET
    intent: List eLinx requests
    question: Which eLinx requests have been sent to my recipients?
  - id: eLinxCancelPOST
    intent: Cancel an eLinx request
    question: Can I cancel an eLinx request that hasn't been completed yet?
  - id: eLinxSettingsUpdatePOST
    intent: Update eLinx settings
    question: How do I change the default eLinx notification method?
  - id: eLinxSettingsGET
    intent: Get eLinx settings
    question: What eLinx settings are configured for my account?
  phrasing_ops: 5
  slug: vopay-elinx-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Embedded Experience Endpoints API from VoPay — 2 operation(s) for embedded experience endpoints.
  name: VoPay Embedded Experience Endpoints API
  phrasing_intents:
  - id: GenerateEmbedURLPOST
    intent: Generate a cross-border iframe link
    question: How do I get a link to the cross-border iframe for my account?
  - id: RecipientContactGenerateEmbedURLPOST
    intent: Generate an onboarding link for a recipient contact
    question: How do I generate an onboarding link for a new recipient contact?
  phrasing_ops: 2
  slug: vopay-embedded-experience-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Fednow Endpoints API from VoPay — 2 operation(s) for fednow endpoints.
  name: VoPay Fednow Endpoints API
  phrasing_intents:
  - id: FednowWithdrawPost
    intent: Send a FedNow withdrawal to a bank account
    question: How do I send funds out of my VoPay account to a recipient's bank account instantly?
  - id: FednowWithdrawTransactionGet
    intent: Look up a FedNow withdrawal transaction
    question: How do I check the status of a FedNow withdrawal I sent?
  phrasing_ops: 2
  slug: vopay-fednow-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Fedwire Endpoints API from VoPay — 6 operation(s) for fedwire endpoints.
  name: VoPay Fedwire Endpoints API
  phrasing_intents:
  - id: FedwireFundPost
    intent: Fund a US bank account by debiting a customer
    question: How do I debit a customer's US bank account to fund my own account?
  - id: FedwireWithdrawPost
    intent: Send funds to a customer's US bank account
    question: How do I send funds to a customer's US bank account?
  - id: FedwireVoidPost
    intent: Void a Fedwire transaction
    question: How do I cancel a Fedwire transaction that hasn't settled yet?
  - id: FedwireRefundPost
    intent: Refund a Fedwire transaction
    question: How do I refund a customer's Fedwire transaction?
  - id: FedwireFundTransactionGet
    intent: Get a Fedwire fund transaction
    question: What are the details of a Fedwire fund transaction?
  - id: FedwireWithdrawTransactionGet
    intent: Get a Fedwire withdraw transaction
    question: What are the details of a Fedwire withdraw transaction?
  phrasing_ops: 6
  slug: vopay-fedwire-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The File Conversion Endpoints API from VoPay — 8 operation(s) for file conversion endpoints.
  name: VoPay File Conversion Endpoints API
  phrasing_intents:
  - id: FileConversionUploadPOST
    intent: Upload a file for conversion or bank submission
    question: How do I upload a file so it can be converted to another format?
  - id: FileConversionSubmitPOST
    intent: Submit an uploaded file for transmission
    question: How do I send an already-uploaded file to a banking partner?
  - id: FileConversionDownloadGET
    intent: Download a converted file
    question: Where do I get the converted file back?
  - id: FileConversionDownloadSourceGET
    intent: Download the original uploaded file
    question: How do I retrieve the original file I uploaded for conversion?
  - id: FileConversionConfigurationsGET
    intent: List file conversion configurations
    question: Which file formats and conversion options are supported?
  - id: FileConversionHistoryGET
    intent: List file conversion history
    question: What file conversion jobs have been processed on my account?
  - id: FileConversionPreprocessingConfigurationsGET
    intent: List preprocessing configurations for a file format
    question: What preprocessing configurations exist for a given source file format?
  - id: FileConversionTransactionsGET
    intent: List formatted transactions for a conversion
    question: What transactions were generated by a file conversion job?
  phrasing_ops: 8
  slug: vopay-file-conversion-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Government Identifier Endpoints API from VoPay — 4 operation(s) for government identifier endpoints.
  name: VoPay Government Identifier Endpoints API
  phrasing_intents:
  - id: GovernmentIdentifierGET
    intent: List government identifiers for a corridor
    question: Which government identifiers are stored for a client in a given corridor?
  - id: GovernmentIdentifierSchemasGET
    intent: List government identifier schemas
    question: Which government identifier formats are available for recipient contact IDs?
  - id: AddGovernmentIdentifierPOST
    intent: Add a government identifier
    question: How do I add a passport or national ID number for a recipient?
  - id: DeleteGovernmentIdentifierPOST
    intent: Delete a government identifier
    question: How do I remove a government ID from a recipient?
  phrasing_ops: 4
  slug: vopay-government-identifier-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Integration Endpoints API from VoPay — 4 operation(s) for integration endpoints.
  name: VoPay Integration Endpoints API
  phrasing_intents:
  - id: SetPlaidCredentialsPost
    intent: Configure a Plaid integration
    question: How do I connect my account to Plaid?
  - id: SetFlinksCredentialsPost
    intent: Configure a Flinks integration
    question: How do I connect my account to Flinks?
  - id: SetInveriteCredentialsPost
    intent: Configure an Inverite integration
    question: How do I connect my account to Inverite?
  - id: SetGlobalPayCredentialsPost
    intent: Configure a Global Pay integration
    question: How do I connect my account to Global Pay?
  phrasing_ops: 4
  slug: vopay-integration-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Interac Endpoints API from VoPay — 14 operation(s) for interac endpoints.
  name: VoPay Interac Endpoints API
  phrasing_intents:
  - id: EmailAddPOST
    intent: Add an Interac email to an account
    question: How do I add an Interac email address to my VoPay account?
  - id: EmailEditPOST
    intent: Update an Interac email
    question: How do I change the name or phone number on an Interac email?
  - id: EmailDeletePOST
    intent: Remove an Interac email from an account
    question: How do I unlink a bank email address from my VoPay account?
  - id: EmailGET
    intent: List Interac emails on an account
    question: Which Interac email addresses are linked to my account?
  - id: EmailSetMyEmailPOST
    intent: Mark an Interac email as the account holder's
    question: How do I identify an Interac email as belonging to the account holder?
  - id: EmailDefaultEmailGET
    intent: Get the default Interac email
    question: What is the default Interac email on my account?
  - id: InteracAutoDepositGET
    intent: Check Interac auto-deposit status
    question: Is auto-deposit turned on for a given Interac email?
  - id: InteracMoneyRequestPost
    intent: Send an Interac money request
    question: How do I ask a friend for money over Interac e-Transfers?
  phrasing_ops: 14
  slug: vopay-interac-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The IQ11 Data Enrichment Endpoints API from VoPay — 2 operation(s) for iq11 data enrichment endpoints.
  name: VoPay IQ11 Data Enrichment Endpoints API
  phrasing_intents:
  - id: Iq11EnrichDataPOST
    intent: Enrich transaction data for a token
    question: How do I enrich the transaction data behind an iQ11 token?
  - id: Iq11EnrichDataGET
    intent: Get enriched transaction reports
    question: How do I fetch the credit transactions report generated from enriched data?
  - id: Iq11EnrichDataStatusGet
    intent: Check an enrichment request's status
    question: Has the data enrichment request for my token finished?
  phrasing_ops: 3
  slug: vopay-iq11-data-enrichment-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The IQ11 Endpoints API from VoPay — 5 operation(s) for iq11 endpoints.
  name: VoPay IQ11 Endpoints API
  phrasing_intents:
  - id: Iq11GenerateEmbedUrlPost
    intent: Generate a payment login URL for iQ11
    question: How do I get a unique iFrame URL so customers can log in to their bank and pay?
  - id: Iq11TokenInfoGet
    intent: Get the payment details behind an iQ11 token
    question: What bank account details are stored behind an iQ11 token?
  - id: Iq11TokenizePost
    intent: Tokenize a bank account or email payment method
    question: How do I turn a customer's bank account details into an iQ11 token?
  - id: Iq11TransactionsGet
    intent: List a customer's transaction history
    question: What transactions has a customer made through iQ11?
  - id: Iq11BalanceGet
    intent: Get a bank account balance from a token
    question: What is the current balance of the bank account behind an iQ11 token?
  phrasing_ops: 5
  slug: vopay-iq11-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Journal Entry Endpoints API from VoPay — 5 operation(s) for journal entry endpoints.
  name: VoPay Journal Entry Endpoints API
  phrasing_intents:
  - id: JournalEntryAddPost
    intent: Add an offbook journal entry
    question: How do I record a transaction that happened outside VoPay?
  - id: JournalEntryEditPost
    intent: Edit a saved journal entry
    question: Can I change the amount on a journal entry I already saved?
  - id: JournalEntryDeletePost
    intent: Delete a saved journal entry
    question: How do I remove a journal entry from my account?
  - id: JournalEntryDeleteTransfer
    intent: Transfer offbook funds between accounts
    question: Can I move offbook funds from one account to another?
  - id: JournalEntryGet
    intent: Get a saved journal entry
    question: What are the details of a journal entry I saved?
  phrasing_ops: 5
  slug: vopay-journal-entry-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Partner Endpoints API from VoPay — 14 operation(s) for partner endpoints.
  name: VoPay Partner Endpoints API
  phrasing_intents:
  - id: AccountPOST
    intent: Create a VoPay account for a user
    question: How do I create a VoPay account for a new user?
  - id: AccountGET
    intent: List accounts created by a partner
    question: Which accounts have I created as a partner?
  - id: AccountBusinessCasePOST
    intent: Submit a business case for an account
    question: How do I provide the business use case for an account I'm onboarding?
  - id: AccountSetPermissionsPOST
    intent: Set permissions and limits on accounts
    question: How do I limit how much a sub-account can withdraw?
  - id: PartnerBillingPackagesGET
    intent: List billing packages available to a partner
    question: What billing packages can I assign to my accounts?
  - id: PartnerInvoiceDetailsGET
    intent: Get a partner's billing invoice details
    question: How many transactions did my partner account have in a billing cycle?
  - id: PartnerAccountTransactionsURLGET
    intent: List a partner's account transactions
    question: What transactions have been made on my partner account?
  - id: PartnerAccountTransferPost
    intent: Transfer funds between partner accounts
    question: Can I move money from one partner account to another?
  phrasing_ops: 15
  slug: vopay-partner-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Payments API from VoPay — 1 operation(s) for payments.
  name: VoPay Payments API
  phrasing_intents:
  - id: postV3Payment
    intent: Pay money over a payment rail
    question: How do I send a payment over a specific rail like ACH or SEPA Instant?
  phrasing_ops: 1
  slug: vopay-payments-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The PayPal Endpoints API from VoPay — 8 operation(s) for paypal endpoints.
  name: VoPay PayPal Endpoints API
  phrasing_intents:
  - id: PayPalAddPOST
    intent: Add a PayPal account to my account
    question: How do I link a PayPal account to my VoPay account?
  - id: PayPalDeletePOST
    intent: Remove a PayPal account from my account
    question: How do I unlink a PayPal account from my VoPay account?
  - id: PayPalRecipientsGET
    intent: List my PayPal recipients
    question: Which PayPal accounts are linked to my VoPay account?
  - id: PayPalSetMyRecipientPOST
    intent: Set a PayPal recipient on my account
    question: How do I make a PayPal recipient the default for my account?
  - id: PayPalDefaultRecipientGET
    intent: Get my account's default PayPal recipient
    question: Which PayPal account is my default recipient?
  - id: PaypalGenerateEmbedURLPOST
    intent: Generate a PayPal login embed URL
    question: How do I generate a link for users to connect their PayPal account?
  - id: PayPalWithdrawPOST
    intent: Send funds to a PayPal account
    question: How do I send money from my VoPay account to a PayPal recipient?
  - id: PayPalWithdrawTransactionsGET
    intent: Look up a PayPal withdrawal transaction
    question: How do I see the details of one PayPal withdrawal?
  phrasing_ops: 8
  slug: vopay-paypal-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Ping Endpoints API from VoPay — 3 operation(s) for ping endpoints.
  name: VoPay Ping Endpoints API
  phrasing_intents:
  - id: PingPost
    intent: Ping the VoPay platform to test connectivity
    question: How do I test that my app can reach the VoPay platform?
  - id: AuthPingPost
    intent: Validate my credentials on the VoPay platform
    question: How do I check that my account ID and API key work on VoPay?
  - id: PartnerAuthPingPost
    intent: Validate partner credentials on the VoPay platform
    question: How do I test my partner credentials on the VoPay platform?
  phrasing_ops: 3
  slug: vopay-ping-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Recipient Contact Endpoints API from VoPay — 5 operation(s) for recipient contact endpoints.
  name: VoPay Recipient Contact Endpoints API
  phrasing_intents:
  - id: RecipientContactsGET
    intent: List recipient contacts
    question: Who are the recipients on my account?
  - id: RecipientContactsAddPOST
    intent: Add a recipient contact
    question: How do I add a new recipient contact with an email and phone?
  - id: RecipientContactsEditPOST
    intent: Edit a recipient contact
    question: How do I update an existing recipient's address or phone?
  - id: RecipientContactsFavoritesAddPOST
    intent: Favorite a recipient contact
    question: How do I add a recipient contact to my favorites?
  - id: RecipientContactsFavoritesDeletePOST
    intent: Remove a recipient from favorites
    question: How do I unfavorite a recipient contact?
  phrasing_ops: 5
  slug: vopay-recipient-contact-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Recipient Lookup Endpoints API from VoPay — 4 operation(s) for recipient lookup endpoints.
  name: VoPay Recipient Lookup Endpoints API
  phrasing_intents:
  - id: BanksNamesGET
    intent: List supported bank names
    question: Which bank names can I look up for a country?
  - id: BanksCitiesGET
    intent: List supported bank cities
    question: Which cities have supported banks in a country?
  - id: BanksBranchesGET
    intent: List supported bank branches
    question: Which branches of a bank are supported in a city?
  - id: BanksLocationsGET
    intent: List supported bank locations
    question: Which bank locations are supported for a branch?
  phrasing_ops: 4
  slug: vopay-recipient-lookup-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Remittance Endpoints API from VoPay — 1 operation(s) for remittance endpoints.
  name: VoPay Remittance Endpoints API
  phrasing_intents:
  - id: RemittanceCreatePost
    intent: Create a tax remittance transaction
    question: How do I pay a federal payroll tax remittance?
  phrasing_ops: 1
  slug: vopay-remittance-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The RTP Endpoints API from VoPay — 2 operation(s) for rtp endpoints.
  name: VoPay RTP Endpoints API
  phrasing_intents:
  - id: RtpWithdrawPost
    intent: Send an RTP withdrawal to a bank account
    question: How do I send a real-time payment from my VoPay account to a recipient's bank account?
  - id: RtpWithdrawTransactionGet
    intent: Look up an RTP withdrawal transaction
    question: How do I check the status of a real-time payment I sent?
  phrasing_ops: 2
  slug: vopay-rtp-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Scheduled Payments API from VoPay — 5 operation(s) for scheduled payments.
  name: VoPay Scheduled Payments API
  phrasing_intents:
  - id: ScheduledPaymentPOST
    intent: Schedule a recurring payment
    question: How do I schedule a payment that repeats every month?
  - id: ScheduledPaymentGET
    intent: List scheduled payments
    question: Which recurring payments are scheduled on my account?
  - id: ScheduledPaymentCancelPOST
    intent: Cancel a scheduled payment
    question: How do I stop a recurring payment and all its future occurrences?
  - id: UpcomingPaymentCancelPOST
    intent: Cancel just the next scheduled payment
    question: Can I skip only the next occurrence of a recurring payment?
  - id: ScheduledPaymentEditPOST
    intent: Change the amount of a scheduled payment
    question: How do I raise the amount of a recurring payment?
  - id: UpcomingPaymentEditPOST
    intent: Change one upcoming payment
    question: Can I change the amount of just the next scheduled payment?
  phrasing_ops: 6
  slug: vopay-scheduled-payments-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The SEPA Endpoints API from VoPay — 2 operation(s) for sepa endpoints.
  name: VoPay SEPA Endpoints API
  phrasing_intents:
  - id: SepaWithdrawPost
    intent: Send a SEPA Instant payment
    question: How do I pay a creditor instantly by SEPA Instant?
  - id: SepaWithdrawTransactionGet
    intent: Get a SEPA Instant withdrawal
    question: What are the details of a SEPA Instant withdrawal?
  phrasing_ops: 2
  slug: vopay-sepa-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Sub-Account Endpoints API from VoPay — 6 operation(s) for sub-account endpoints.
  name: VoPay Sub-Account Endpoints API
  phrasing_intents:
  - id: SubaccountGET
    intent: List sub-accounts
    question: Which sub-accounts does my main account manage?
  - id: SubaccountPOST
    intent: Create a sub-account
    question: How do I create a new sub-account for a client?
  - id: SubaccountEditPOST
    intent: Edit a sub-account
    question: How do I change the business name or email of an existing sub-account?
  - id: SubaccountTransactionGET
    intent: List sub-account transactions
    question: What transactions have happened in a sub-account over a date range?
  - id: SubaccountSetPermissionsPOST
    intent: Set permissions and limits on a sub-account
    question: How do I let a sub-account send EFT funds and how much can it send?
  - id: SubaccountSendOnboardingApplicationPOST
    intent: Resend an onboarding application
    question: How do I resend the onboarding application to a sub-account?
  - id: SubaccountDeactivatePOST
    intent: Deactivate a sub-account
    question: How do I deactivate a sub-account?
  phrasing_ops: 7
  slug: vopay-sub-account-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Support Endpoints API from VoPay — 8 operation(s) for support endpoints.
  name: VoPay Support Endpoints API
  phrasing_intents:
  - id: fetchTicketsGET
    intent: List support tickets for an account
    question: How do I see all support tickets on my account?
  - id: submitTicketPOST
    intent: Submit a support ticket
    question: How do I open a support ticket through the API?
  - id: submitTicketCommentPOST
    intent: Comment on a support ticket
    question: How do I reply to a support ticket conversation?
  - id: submitTicketAttachmentPOST
    intent: Attach a file to a support ticket
    question: How do I upload a document to a support ticket?
  - id: partnerFetchTicketsGET
    intent: List partner support tickets
    question: How do I see support tickets for my partner account?
  - id: PartnersubmitTicketPOST
    intent: Submit a partner support ticket
    question: How do I raise a support ticket on behalf of a partner?
  - id: submitTicketCommentPartnerPOST
    intent: Comment on a partner support ticket
    question: How do I add a comment to an existing ticket on my partner account?
  - id: submitTicketAttachmentPartnerPOST
    intent: Attach a file to a partner support ticket
    question: How do I upload a file attachment to a partner support ticket?
  phrasing_ops: 8
  slug: vopay-support-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Transaction Management Endpoints API from VoPay — 7 operation(s) for transaction management endpoints.
  name: VoPay Transaction Management Endpoints API
  phrasing_intents:
  - id: AccountTransactionResubmitPost
    intent: Resubmit a failed transaction on a different rail
    question: How do I retry a returned EFT withdrawal as an ACH payment?
  - id: AccountTransactionsCancelPost
    intent: Cancel a pending transaction
    question: How do I cancel a paylink that hasn't been paid yet?
  - id: AccountTransactionsRefundPost
    intent: Refund a completed transaction
    question: How do I refund a completed credit card payment?
  - id: AccountTransactionReturnPost
    intent: Return an EFT or ACH transaction
    question: How do I return an ACH or EFT transaction that bounced?
  - id: AccountTransactionConfirmPost
    intent: Confirm a flagged transaction
    question: How do I get a flagged transaction processed?
  - id: AccountTransactionHoldPost
    intent: Place a hold on funds
    question: How do I reserve funds in my account for a client?
  - id: AccountTransactionHoldReleasePost
    intent: Release a pending hold
    question: How do I release a hold so the funds are available again?
  phrasing_ops: 7
  slug: vopay-transaction-management-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Venmo Endpoints API from VoPay — 8 operation(s) for venmo endpoints.
  name: VoPay Venmo Endpoints API
  phrasing_intents:
  - id: VenmoAddPOST
    intent: Add a Venmo account to my account
    question: How do I link a Venmo account to my VoPay account?
  - id: VenmoDeletePOST
    intent: Delete a linked Venmo account
    question: How do I unlink a Venmo account from my account?
  - id: VenmoRecipientsGET
    intent: List my Venmo recipients
    question: Which Venmo accounts are linked to my account?
  - id: VenmoSetMyRecipientPOST
    intent: Set my Venmo recipient as default
    question: How do I make a Venmo recipient my default Venmo wallet?
  - id: VenmoDefaultRecipientGET
    intent: Get my default Venmo recipient
    question: Which Venmo account is my default Venmo wallet?
  - id: VenmoGenerateEmbedURLPOST
    intent: Generate a Venmo login embed URL
    question: How do I let users connect their Venmo account through my app?
  - id: VenmoWithdrawPOST
    intent: Send money to a Venmo account
    question: How do I send money from my account to someone's Venmo wallet?
  - id: VenmoWithdrawTransactionsGET
    intent: Look up a Venmo withdrawal
    question: Was a Venmo payment I sent actually received?
  phrasing_ops: 8
  slug: vopay-venmo-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Virtual Account Endpoints API from VoPay — 5 operation(s) for virtual account endpoints.
  name: VoPay Virtual Account Endpoints API
  phrasing_intents:
  - id: VirtualAccountGET
    intent: List my virtual accounts
    question: Which virtual accounts have I created?
  - id: VirtualAccountCreatePOST
    intent: Create a virtual account
    question: How do I create a virtual account for a customer?
  - id: VirtualAccountClosePOST
    intent: Close a virtual account
    question: How do I close a virtual account?
  - id: VirtualAccountBalanceGET
    intent: Get a virtual account's balance
    question: What is the balance of a virtual account?
  - id: VirtualAccountTransactionsGET
    intent: List a virtual account's transactions
    question: What transactions have been posted to a virtual account?
  - id: VirtualAccountSimulateCreditPOST
    intent: Simulate a credit to a virtual account
    question: How do I test a virtual account by adding funds?
  phrasing_ops: 6
  slug: vopay-virtual-account-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Vopay Instant Endpoints API from VoPay — 3 operation(s) for vopay instant endpoints.
  name: VoPay Instant Endpoints API
  phrasing_intents:
  - id: RtrWithdrawPost
    intent: Send funds out of my account
    question: How do I send money from my VoPay account to a recipient's bank account?
  - id: RTRTransactionsCancelPost
    intent: Cancel an in-progress instant withdrawal
    question: Can I stop a VoPay Instant payment before the recipient deposits it?
  - id: RtrWithdrawTransactionGet
    intent: Look up an instant withdrawal
    question: Has a particular instant withdrawal been paid out?
  phrasing_ops: 3
  slug: vopay-vopay-instant-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Watchlist Endpoints API from VoPay — 4 operation(s) for watchlist endpoints.
  name: VoPay Watchlist Endpoints API
  phrasing_intents:
  - id: GetWatchlistGET
    intent: List watchlisted corridors
    question: Which currency corridors am I watching for a client account?
  - id: GetWatchlistRatesGET
    intent: Get FX rates for watchlisted currencies
    question: What FX rate is my watchlisted currency trading at?
  - id: AddWatchlistPOST
    intent: Add a currency to the watchlist
    question: How do I start watching a currency corridor?
  - id: DeleteWatchlistPOST
    intent: Remove a currency from the watchlist
    question: How do I stop watching a currency corridor?
  phrasing_ops: 4
  slug: vopay-watchlist-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Webhook Endpoints API from VoPay — 10 operation(s) for webhook endpoints.
  name: VoPay Webhook Endpoints API
  phrasing_intents:
  - id: AccountWebhookUrlPost
    intent: Set a webhook URL for my account
    question: How do I get notified when a customer's paylink status changes?
  - id: AccountWebhookUrlInfoGet
    intent: Get my account's webhook URL
    question: What URL am I currently receiving account webhook notifications at?
  - id: AccountWebhookUrlTestPost
    intent: Test my account's webhook URL
    question: Can I send a test notification to my account webhook URL?
  - id: AccountWebhooksGet
    intent: List my account's sent webhook notifications
    question: Which account webhook notifications have been sent recently?
  - id: AccountWebhookResendPost
    intent: Resend an account webhook notification
    question: Can I resend a webhook notification I missed?
  - id: PartnerWebhookUrlPost
    intent: Set a webhook URL for partner accounts
    question: How do I get notified when partner accounts I create change status?
  - id: PartnerWebhookUrlInfoGet
    intent: Get my webhook URL
    question: Where is my webhook URL configured?
  - id: PartnerWebhookUrlTestGet
    intent: Test my partner webhook URL
    question: Can I send a test notification to my partner webhook URL?
  phrasing_ops: 10
  slug: vopay-webhook-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Withdraw Endpoints API from VoPay — 8 operation(s) for withdraw endpoints.
  name: VoPay Withdraw Endpoints API
  phrasing_intents:
  - id: GetQuotePOST
    intent: Get a crossborder withdrawal quote
    question: How much will a crossborder withdrawal cost me?
  - id: GetWithdrawQuotesGET
    intent: List crossborder withdrawal quotes
    question: Which crossborder withdrawal quotes do I have?
  - id: CreateWithdrawPOST
    intent: Create a crossborder withdrawal from a quote
    question: How do I turn a crossborder withdrawal quote into a transaction?
  - id: ConfirmWithdrawPOST
    intent: Confirm a partially complete withdrawal
    question: How do I confirm a crossborder withdrawal that is still pending?
  - id: CancelWithdrawPOST
    intent: Cancel a partially complete withdrawal
    question: How do I cancel a crossborder withdrawal that is still pending?
  - id: GetWithdrawTransactionsGET
    intent: List crossborder withdrawal transactions
    question: What crossborder withdrawals have I sent?
  - id: GetWithdrawTransactionGET
    intent: Get a crossborder withdrawal transaction
    question: What are the details of one crossborder withdrawal?
  - id: RecallRequestPOST
    intent: Request a recall of a crossborder withdrawal
    question: How do I recall a crossborder withdrawal that was sent by mistake?
  phrasing_ops: 8
  slug: vopay-withdraw-endpoints-api
- baseURL: https://earthnode-dev.vopay.com/api/v2
  baseurl_source: declared
  description: The Zelle Endpoints API from VoPay — 6 operation(s) for zelle endpoints.
  name: VoPay Zelle Endpoints API
  phrasing_intents:
  - id: ZelleWithdrawPOST
    intent: Send a Zelle payment to a recipient
    question: How do I send a Zelle payment to someone's email or phone number?
  - id: ZelleWithdrawTransactionGET
    intent: Get one Zelle withdrawal transaction
    question: What is the status of a specific Zelle withdrawal?
  - id: ZelleWithdrawTransactionsGET
    intent: List Zelle withdrawals in a date range
    question: Which Zelle payments did I send last month?
  - id: ZelleCancelPOST
    intent: Cancel a pending Zelle withdrawal
    question: Can I cancel a Zelle payment that hasn't gone out yet?
  - id: ZelleWithdrawNameMatchPOST
    intent: Approve or reject a Zelle payment pending name match
    question: A Zelle payment was held because the name didn't match — how do I approve it?
  - id: ZelleRecipientsGET
    intent: List saved Zelle recipients
    question: Who have I previously sent Zelle payments to?
  phrasing_ops: 6
  slug: vopay-zelle-endpoints-api
artifact_total: 100
asyncapis:
- description: VoPay webhook (event notification) surface. VoPay delivers 24 event types via HTTP POST to the URL configured with account/webhook-url or partner/webhook-url. Every payload carries a ValidationKey = s
  name: VoPay Webhooks
  slug: vopay-webhooks-asyncapi
collections:
- collection_type: open
  name: Accounts
  slug: open-vopay-account-api-reference
- collection_type: open
  name: Account Onboarding
  slug: open-vopay-account-onboarding
- collection_type: open
  name: Bill Pay
  slug: open-vopay-bill-pay-references
- collection_type: open
  name: Blocked Accounts
  slug: open-vopay-blocked-accounts-api-reference
- collection_type: open
  name: Branding
  slug: open-vopay-branding-api-reference
- collection_type: open
  name: Client Accounts
  slug: open-vopay-client-accounts
- collection_type: open
  name: Contact
  slug: open-vopay-contact
- collection_type: open
  name: Convenience Fees
  slug: open-vopay-convenience-fee-api-reference
- collection_type: open
  name: Dispute Management Endpoints
  slug: open-vopay-dispute-management-api-reference
- collection_type: open
  name: eLinx
  slug: open-vopay-elinx
- collection_type: open
  name: File Conversion
  slug: open-vopay-file-conversion-api-reference
- collection_type: open
  name: Global Cash Management
  slug: open-vopay-global-cash-management
- collection_type: open
  name: Integrations and Support
  slug: open-vopay-integrations-and-support
- collection_type: open
  name: IQ11
  slug: open-vopay-iq11
- collection_type: open
  name: Payments
  slug: open-vopay-payment-api-reference
- collection_type: open
  name: Payment Methods
  slug: open-vopay-payment-method-api-reference
- collection_type: open
  name: Payment Rails
  slug: open-vopay-payment-rails-api-reference
- collection_type: open
  name: Ping
  slug: open-vopay-ping
- collection_type: open
  name: Remittance API
  slug: open-vopay-remittance-api-reference
- collection_type: open
  name: Scheduled Payments
  slug: open-vopay-scheduled-payments-api-reference
- collection_type: open
  name: Transaction Management
  slug: open-vopay-transaction-management
- collection_type: open
  name: verification
  slug: open-vopay-verification
- collection_type: open
  name: Virtual Accounts
  slug: open-vopay-virtual-account-api-reference
common:
- group: design
  href: https://artifacts.apis.io/vopay/rules/vopay-rules.yml
  title: ''
  type: Spectral
  url: rules/vopay-rules.yml
- group: design
  href: https://artifacts.apis.io/vopay/json-ld/vopay-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vopay-context.jsonld
- group: design
  href: https://artifacts.apis.io/vopay/vocabulary/vopay-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vopay-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vopay/mcp/vopay-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vopay-mcp.yml
- group: other
  href: https://artifacts.apis.io/vopay/hosts/vopay-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vopay-hosts.yml
- group: build
  href: https://artifacts.apis.io/vopay/integrations/vopay-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/vopay-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vopay/vendors/vopay-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vopay-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://vopay.com/newsroom/
- group: commercial
  href: https://artifacts.apis.io/vopay/plans/vopay-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vopay-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/vopay/capabilities/vopay-capability-edges.yml
  title: VoPay Business Capability Map
  type: CapabilityMap
  url: capabilities/vopay-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/vopay/overlays/vopay-account-api-reference-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/vopay-account-api-reference-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/vopay/security/vopay-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vopay-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vopay/security/vopay-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vopay-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/vopay/agentic-access/vopay-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vopay-agentic-access.yml
- group: company
  title: ''
  type: Website
  url: https://vopay.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.vopay.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vopay.com/docs/api-overview
- group: docs
  title: ''
  type: APIReference
  url: https://docs.vopay.com/reference/getting-started-with-your-api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.vopay.com/docs/getting-started
- group: start
  title: ''
  type: SignUp
  url: https://vopay.com/api-sandbox/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vopay.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://vopay.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://blog.vopay.com/
- group: operate
  title: ''
  type: Support
  url: https://vopay.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vopay.com/legal/term-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vopay.com/legal/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vopay
- group: auth
  href: https://artifacts.apis.io/vopay/authentication/vopay-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vopay-authentication.yml
- group: design
  href: https://artifacts.apis.io/vopay/conventions/vopay-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vopay-conventions.yml
- group: design
  href: https://artifacts.apis.io/vopay/conventions/vopay-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vopay-conventions.yml
- group: design
  href: https://artifacts.apis.io/vopay/errors/vopay-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/vopay-error-codes.yml
- group: build
  href: https://artifacts.apis.io/vopay/errors/vopay-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/vopay-decline-codes.yml
- group: start
  href: https://artifacts.apis.io/vopay/sandbox/vopay-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/vopay-sandbox.yml
- group: design
  href: https://artifacts.apis.io/vopay/lifecycle/vopay-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vopay-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/vopay/changelog/vopay-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vopay-changelog.yml
- group: design
  href: https://artifacts.apis.io/vopay/conformance/vopay-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vopay-conformance.yml
- group: design
  href: https://artifacts.apis.io/vopay/data-model/vopay-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vopay-data-model.yml
- group: design
  href: https://artifacts.apis.io/vopay/components/vopay-components.yml
  title: ''
  type: Components
  url: components/vopay-components.yml
- group: agent
  href: https://artifacts.apis.io/vopay/well-known/vopay-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vopay-well-known.yml
- group: auth
  href: https://artifacts.apis.io/vopay/well-known/vopay-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vopay-security.txt
- group: agent
  href: https://artifacts.apis.io/vopay/llms/vopay-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vopay-llms.txt
- group: agent
  href: https://artifacts.apis.io/vopay/mcp/vopay-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/vopay-mcp.yml
- group: build
  href: https://artifacts.apis.io/vopay/mcp/vopay-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/vopay-tool-crosswalk.yml
- group: auth
  title: ''
  type: Security
  url: https://vopay.com/.well-known/security.txt
- group: docs
  href: https://artifacts.apis.io/vopay/asyncapi/vopay-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/vopay-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/vopay/asyncapi/vopay-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/vopay-webhooks-asyncapi.yml
- group: agent
  href: https://artifacts.apis.io/vopay/skills/vopay-eft-collect-funds.md
  title: Collect funds by EFT
  type: AgentSkill
  url: skills/vopay-eft-collect-funds.md
- group: agent
  href: https://artifacts.apis.io/vopay/skills/vopay-verify-bank-account-iq11.md
  title: Verify a bank account with IQ11
  type: AgentSkill
  url: skills/vopay-verify-bank-account-iq11.md
- group: agent
  href: https://artifacts.apis.io/vopay/skills/vopay-interac-request-money.md
  title: Request money by Interac e-Transfer
  type: AgentSkill
  url: skills/vopay-interac-request-money.md
- group: commercial
  href: https://artifacts.apis.io/vopay/terms/vopay-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/vopay-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/vopay/privacy/vopay-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/vopay-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/vopay/eligibility/vopay-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/vopay-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/vopay/data-license/vopay-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/vopay-data-license.yml
created: '2026-07-24'
description: VoPay is a Vancouver, Canada based fintech offering an API-first embedded finance and payments-as-a-service platform that lets software companies, marketplaces, lenders, and enterprises move money across Canadian and North American bank rails from a single set of REST endpoints. Its Fintech-as-a-Service suite spans EFT, Interac e-Transfer, ACH, RTP/FedNow/FedWire, VoPay Instant, card and digital-wallet payments, cross-border and global cash management, virtual accounts, ledgering, scheduled and recurring payments, bank-account verification (IQ11), KYC/AML onboarding, and dispute management. VoPay ships a genuine public developer portal (docs.vopay.com) with a sandbox, an OpenAPI-backed API reference segmented by product, webhooks for transaction and account events, and API-key-plus-shared-secret signature authentication with IP whitelisting. Its home market is Canada, where it operates as an API-native money-movement layer over Interac and Payments Canada rails.
finops:
- has_sources: true
  method: derived
  name: VoPay Finops
  primary_unit: ''
  service_category: ''
  slug: vopay-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
json_schemas:
- name: Rail_Default
  property_count: 0
  slug: vopay-rail-default
- name: Rail_EFT
  property_count: 2
  slug: vopay-rail-eft
- name: Rail_SEPAInstant
  property_count: 2
  slug: vopay-rail-sepainstant
jsonld:
- class_count: 2
  name: Vopay Context
  property_count: 4
  slug: vopay-context
layout: provider
mcp_servers:
- description: 'VoPay''s hosted docs MCP server on its ReadMe developer portal: five meta tools that list, search and describe the OpenAPI specs behind docs.vopay.com and execute a request (HAR) against the API. Not o'
  name: VoPay API
  slug: vopay-api
modified: '2026-09-16'
name: VoPay
nav: Providers
network: true
overview: 'VoPay publishes 23 API contracts, indexed on the [APIs.io](https://apis.io/) network as 61 APIs, including Account Endpoints API, Account Onboarding Endpoints API, Account Verification Endpoints API, and 58 more. Tagged areas include Payments, Canada, Embedded Finance, Payments-as-a-Service, and Account-to-Account.


  The VoPay catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  VoPay''s developer surface includes documentation, API reference, getting-started guide, signup flow, pricing, engineering blog, support, and 46 more developer resources.'
plans:
- name: VoPay Plans Pricing
  plan_count: 3
  slug: vopay-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: VoPay API Rules
  rule_count: 13
  severity_counts:
    error: 9
    hint: 0
    info: 1
    warn: 3
  slug: vopay-rules
score:
  band: strong
  composite: 61.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 20.4
      score: 26.0
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 57.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.01
  coverage:
    artifact_dirs: 43
    catalog_earned: 62.8
    catalog_earned_first_party: 12.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 57.5
    developer_ergonomics: 61.0
    discoverability: 81.7
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 16.4
      total: 61
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/vopay/vopay-2026-08-17T082823.png
security:
- kind: authentication
  name: VoPay Authentication
  slug: vopay-authentication
  summary_line: apiKey/signature · 1 scheme
- kind: domain-security
  name: VoPay Domain Security
  slug: vopay-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: VoPay Vulnerability Disclosure
  slug: vopay-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: vopay-eft-collect-funds
  slug: vopay-eft-collect-funds
  url: https://artifacts.apis.io/vopay/skills/vopay-eft-collect-funds.md
- name: vopay-interac-request-money
  slug: vopay-interac-request-money
  url: https://artifacts.apis.io/vopay/skills/vopay-interac-request-money.md
- name: vopay-verify-bank-account-iq11
  slug: vopay-verify-bank-account-iq11
  url: https://artifacts.apis.io/vopay/skills/vopay-verify-bank-account-iq11.md
slug: vopay
tags:
- Payments
- Canada
- Embedded Finance
- Payments-as-a-Service
- Account-to-Account
- EFT
- Interac e-Transfer
- ACH
- Real-Time Payments
- Cross-Border
- Money Transfer
- Bank Account Verification
- KYC
- Virtual Accounts
- Open Banking
website: https://vopay.com/
---
