---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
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
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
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
  score: 39.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 172
  human_in_the_loop: 1
  name: Column Agentic Access
  operation_count: 292
  slug: column-agentic-access
  summary_line: 292 operations · 172 acting · 1 human-in-the-loop
api_count: 2
apis:
- description: Primary API for Column covering core banking operations.
  name: Column API
  slug: column-main-api
- description: Issue, print, mail and deposit physical checks.
  name: Column Check Services API
  slug: column-check-services-api
- description: Loan disbursements, payments, sales and reporting.
  name: Column Lending API
  slug: column-lending-api
- description: Person and business entity onboarding plus bank accounts and account numbers.
  name: Column Entities & Accounts API
  slug: column-entities-accounts-api
- baseURL: https://api.column.com
  baseurl_source: declared
  description: HMAC-SHA256 signed event callbacks for ACH, wire, international wire (SWIFT), realtime (RTP/FedNow), book transfers, checks, bank accounts, identity verification, loans, and reporting.
  name: Column Webhooks
  slug: column-webhooks
- baseURL: https://api.column.com/
  baseurl_source: declared
  description: The AccountNumber API from Column, for accountnumber.
  name: Column Account Number API
  phrasing_intents:
  - id: AccountNumber_GetAccountNumber
    intent: Get a bank account's account number
    question: What does a specific account number on a bank account point to?
  - id: AccountNumber_UpdateAccountNumber
    intent: Update a bank account's account number
    question: Can I change whether checks issued against an account number need manual settlement?
  - id: AccountNumber_ListAccountNumbers
    intent: List account numbers for a bank account
    question: Which account numbers point to a given bank account?
  - id: AccountNumber_CreateAccountNumber
    intent: Create an account number for a bank account
    question: How do I add a new account number to a bank account?
  phrasing_ops: 4
  slug: column-accountnumber-api
- baseURL: https://api.column.com/
  baseurl_source: declared
  description: The Cards API from Column, for cards.
  name: Column Cards API
  phrasing_intents:
  - id: Cards_ListCardAccounts
    intent: List issuing card accounts
    question: Which card accounts exist in my issuing program?
  - id: Cards_CreateCardAccount
    intent: Create an issuing card account
    question: How do I issue a new card to a cardholder?
  - id: Cards_GetCardAccount
    intent: Get an issuing card account
    question: What are the details of one card account?
  - id: Cards_CloseCardAccount
    intent: Close an issuing card account
    question: How do I permanently close a card account?
  - id: Cards_ReinstateCardAccount
    intent: Reinstate a suspended card account
    question: Can I bring back a card account that was suspended?
  - id: Cards_SuspendCardAccount
    intent: Suspend an issuing card account
    question: How do I pause a card account and its active cards?
  - id: Cards_CreateCardAuthorizationPolicy
    intent: Create a card authorization policy
    question: How do I set spending limits for cardholders at the program level?
  - id: Cards_ListCardAuthorizationPolicyVersions
    intent: List versions of an authorization policy
    question: What versions exist for a card authorization policy?
  phrasing_ops: 67
  slug: column-cards-api
- baseURL: https://api.column.com/
  baseurl_source: declared
  description: The Counterparty API from Column, for counterparty.
  name: Column Counterparty API
  phrasing_intents:
  - id: Counterparty_ListCounterparties
    intent: List my counterparties
    question: Which bank accounts have I saved as counterparties?
  - id: Counterparty_CreateCounterparty
    intent: Add a counterparty
    question: How do I save a bank account as a counterparty for payments?
  - id: Counterparty_DeleteCounterparty
    intent: Delete a counterparty
    question: How do I remove a counterparty I no longer pay?
  - id: Counterparty_GetCounterparty
    intent: Get a counterparty
    question: What details are stored for one counterparty?
  phrasing_ops: 4
  slug: column-counterparty-api
- baseURL: https://api.column.com/
  baseurl_source: declared
  description: The Documents API from Column, for documents.
  name: Column Documents API
  phrasing_intents:
  - id: Documents_ListDocuments
    intent: List uploaded documents
    question: Which documents have I uploaded to Column?
  - id: Documents_UploadRegularDocument
    intent: Upload a file as a document
    question: How do I upload a file so it shows up as a document?
  - id: Documents_GetDocument
    intent: Get a document
    question: What are the details of one uploaded document?
  phrasing_ops: 3
  slug: column-documents-api
- baseURL: https://api.column.com/
  baseurl_source: declared
  description: The Event API from Column, for event.
  name: Column Event API
  phrasing_intents:
  - id: Event_ListEvents
    intent: List all events
    question: Can I list every event that happened in my workspace?
  - id: Event_GetEvent
    intent: Get a single event
    question: Can I look up one event by its ID?
  - id: Event_ListWebhookEvents
    intent: List events that triggered webhooks
    question: Which events actually sent webhooks?
  phrasing_ops: 3
  slug: column-event-api
- baseURL: https://api.column.com/
  baseurl_source: declared
  description: The FinancialInstitution API from Column, for financialinstitution.
  name: Column Financial Institution API
  phrasing_intents:
  - id: FinancialInstitution_GetIBAN
    intent: Validate an IBAN for a financial institution
    question: Is this IBAN valid for the financial institution I'm sending money to?
  - id: FinancialInstitution_ListFinancialInstitutions
    intent: List financial institutions
    question: Which financial institutions can I send money to?
  - id: FinancialInstitution_GetFinancialInstitution
    intent: Get a financial institution by routing number
    question: What is the name and routing number of a financial institution?
  phrasing_ops: 3
  slug: column-financialinstitution-api
- baseURL: https://api.column.com/
  baseurl_source: declared
  description: The IdentityEntity API from Column, for identityentity.
  name: Column Identity Entity API
  phrasing_intents:
  - id: IdentityEntity_GetEntities
    intent: List all legal entities
    question: Which businesses and people are registered on my platform?
  - id: IdentityEntity_DeleteEntity
    intent: Delete a legal entity
    question: How do I delete a business or person entity?
  - id: IdentityEntity_GetEntity
    intent: Get a legal entity
    question: What are the details of one business or person entity?
  - id: IdentityEntity_GetAdditionalRequirements
    intent: Get an entity's additional requirements
    question: What additional information is still needed for an entity?
  - id: IdentityEntity_SubmitAdditionalRequirements
    intent: Submit an entity's additional requirements
    question: How do I submit extra details for a business entity?
  - id: IdentityEntity_GetAssociatedPersons
    intent: List associated persons for a business
    question: Who are the people linked to a business entity?
  - id: IdentityEntity_LinkAssociatedPerson
    intent: Link a person to a business entity
    question: How do I add a person as an associated person on a business?
  - id: IdentityEntity_UpdateAssociatedPersons
    intent: Replace an entity's associated persons
    question: How do I set the full list of people linked to a business?
  phrasing_ops: 18
  slug: column-identityentity-api
- baseURL: https://api.column.com/
  baseurl_source: declared
  description: The LendingDisbursements API from Column, for lendingdisbursements.
  name: Column Lending Disbursements API
  phrasing_intents:
  - id: LendingDisbursements_ListDisbursements
    intent: List a loan's disbursements
    question: Which disbursements have been made on a particular loan?
  - id: LendingDisbursements_CreateDisbursement
    intent: Disburse funds to a loan
    question: How do I send funds to a borrower's bank account?
  - id: LendingDisbursements_GetDisbursement
    intent: Get a disbursement
    question: What amount and status does a disbursement have?
  - id: LendingDisbursements_UpdateDisbursementHold
    intent: Change a disbursement hold amount
    question: Can I change the amount of a disbursement that is on hold?
  - id: LendingDisbursements_CancelDisbursementHold
    intent: Cancel a disbursement hold
    question: How do I cancel a disbursement hold without sending the funds?
  - id: LendingDisbursements_ClearDisbursementHold
    intent: Clear a disbursement hold
    question: How do I release funds that are on hold?
  phrasing_ops: 6
  slug: column-lendingdisbursements-api
- baseURL: https://api.column.com/
  baseurl_source: declared
  description: The LendingLoan API from Column, for lendingloan.
  name: Column Lending Loan API
  phrasing_intents:
  - id: LendingLoan_ListLoans
    intent: List loans
    question: Which loans are currently active on my platform?
  - id: LendingLoan_CreateLoan
    intent: Create a loan
    question: How do I create a new loan for an entity?
  - id: LendingLoan_GetLoan
    intent: Get a loan
    question: What are the details of a specific loan?
  - id: LendingLoan_UpdateLoan
    intent: Update a loan
    question: How do I change a loan's interest configuration?
  - id: LendingLoan_GetLoanHistory
    intent: Get a loan's daily summary history
    question: What has changed with a loan each day?
  - id: LendingLoan_ListLoanPrograms
    intent: List loan programs
    question: What loan programs are available on my platform?
  - id: LendingLoan_GetLoanProgram
    intent: Get a loan program
    question: What are the settings of a specific loan program?
  - id: LendingLoan_UpdateLoanProgram
    intent: Update a loan program
    question: How do I change the default interest configuration of a loan program?
  phrasing_ops: 8
  slug: column-lendingloan-api
- baseURL: https://api.column.com/
  baseurl_source: declared
  description: The LendingPayments API from Column, for lendingpayments.
  name: Column Lending Payments API
  phrasing_intents:
  - id: LendingPayments_ApplyLoanCollateral
    intent: Apply collateral to a secured loan
    question: How do I apply locked collateral to a secured loan's principal?
  - id: LendingPayments_ListLoanPayments
    intent: List loan payments
    question: Which payments have been made on a particular loan?
  - id: LendingPayments_CreateLoanPayment
    intent: Pay down a loan
    question: How do I make a payment against a loan?
  - id: LendingPayments_GetLoanPayment
    intent: Get a loan payment
    question: What are the details of one loan payment?
  - id: LendingPayments_ReturnLoanPayment
    intent: Return a loan payment
    question: How do I refund a payment I made to a loan?
  phrasing_ops: 5
  slug: column-lendingpayments-api
- baseURL: https://api.column.com/
  baseurl_source: declared
  description: The LendingSale API from Column, for lendingsale.
  name: Column Lending Sale API
  phrasing_intents:
  - id: LendingSale_CreateSale
    intent: Sell a portion of a loan
    question: How do I sell a share of a loan to investors?
  - id: LendingSale_ListSales
    intent: List loan sales
    question: Which loans have been sold recently?
  - id: LendingSale_GetSale
    intent: Get a loan sale
    question: What are the details of a specific loan sale?
  - id: LendingSale_GetDailyLoansAvailableForSale
    intent: List loans available for sale
    question: Which loans are available to sell today?
  - id: LendingSale_GetDailySoldLoans
    intent: List loans already sold
    question: Which loans were sold yesterday?
  phrasing_ops: 5
  slug: column-lendingsale-api
- baseURL: https://api.column.com/
  baseurl_source: declared
  description: The Reporting API from Column, for reporting.
  name: Column Reporting API
  phrasing_intents:
  - id: Reporting_ListSettlementReports
    intent: List settlement reports
    question: Which settlement reports are available for my platform?
  - id: Reporting_ScheduleSettlementReport
    intent: Schedule a settlement report
    question: How do I schedule a settlement report for a date range?
  - id: Reporting_GetSettlementReport
    intent: Get a settlement report
    question: How do I fetch the details of one settlement report?
  phrasing_ops: 3
  slug: column-reporting-api
- baseURL: https://api.column.com/
  baseurl_source: declared
  description: The TaxForms API from Column, for taxforms.
  name: Column Tax Forms API
  phrasing_intents:
  - id: TaxForms_CreateTaxForm
    intent: Simulate creating a tax form
    question: Can I test a tax form workflow without waiting for the 7-day filing grace period?
  phrasing_ops: 1
  slug: column-taxforms-api
- baseURL: https://api.column.com/
  baseurl_source: declared
  description: The Transfer API from Column, for transfer.
  name: Column Transfer API
  phrasing_intents:
  - id: Transfer_SearchTransfers
    intent: List transfers
    question: Which ACH transfers did I send or receive?
  phrasing_ops: 1
  slug: column-transfer-api
- baseURL: https://api.column.com/
  baseurl_source: declared
  description: Originate and receive ACH transfers with returns and reversal handling.
  name: Column ACH Transfers API
  phrasing_intents:
  - id: TransferACH_ReceiveACHCreditTransfer
    intent: Simulate an incoming ACH credit
    question: How do I simulate a customer depositing money into my account over ACH?
  - id: TransferACH_ReceiveACHDebitTransfer
    intent: Simulate an incoming ACH debit
    question: How do I simulate a customer withdrawing money from my account over ACH?
  - id: TransferACH_SettleACHTransfer
    intent: Force settlement of an outgoing ACH transfer
    question: How do I force an outgoing ACH transfer to settle immediately in the sandbox?
  - id: TransferACH_ListTransfers
    intent: List ACH transfers
    question: Which ACH transfers have been sent or received under my developer account?
  - id: TransferACH_CreateTransfer
    intent: Create an ACH transfer
    question: How do I send money from my account to a counterparty over ACH?
  - id: TransferACH_GetTransfer
    intent: Get an ACH transfer
    question: What are the details of one ACH transfer?
  - id: TransferACH_CancelTransfer
    intent: Cancel an ACH transfer before it's sent
    question: How do I cancel an ACH transfer that hasn't been sent yet?
  - id: TransferACH_ClearTransfer
    intent: Release a held ACH transfer
    question: How do I release a held ACH transfer so it can be sent?
  phrasing_ops: 12
  slug: column-transferach-api
- baseURL: https://api.column.com/
  baseurl_source: declared
  description: The TransferACHPositivePayRules API from Column, for transferachpositivepayrules.
  name: Column Transfer ACH Positive Pay Rules API
  phrasing_intents:
  - id: TransferACHPositivePayRules_CreateACHPositivePayRule
    intent: Create an ACH positive pay rule
    question: How do I block ACH debits under a certain amount on a bank account?
  - id: TransferACHPositivePayRules_DeleteACHPositivePayRule
    intent: Delete an ACH positive pay rule
    question: How do I remove an ACH positive pay rule?
  - id: TransferACHPositivePayRules_GetACHPositivePayRule
    intent: Get an ACH positive pay rule
    question: What amount and condition does a particular ACH positive pay rule use?
  - id: TransferACHPositivePayRules_ListACHPositivePayRulesByBankAccount
    intent: List ACH positive pay rules on a bank account
    question: Which ACH positive pay rules are on a bank account?
  phrasing_ops: 4
  slug: column-transferachpositivepayrules-api
- baseURL: https://api.column.com/
  baseurl_source: declared
  description: The TransferAdmin API from Column, for transferadmin.
  name: Column Transfer Admin API
  phrasing_intents:
  - id: TransferAdmin_GetAdminTransfer
    intent: Get an admin transfer
    question: What are the details of an admin transfer I issued?
  phrasing_ops: 1
  slug: column-transferadmin-api
- baseURL: https://api.column.com/
  baseurl_source: declared
  description: Internal ledger movements between Column accounts.
  name: Column Book Transfers API
  phrasing_intents:
  - id: TransferBook_ListBookTransfers
    intent: List book transfers
    question: Which book transfers have I sent between two bank accounts?
  - id: TransferBook_CreateBookTransfer
    intent: Send a book transfer
    question: How do I send funds from one of my accounts to another?
  - id: TransferBook_GetBookTransfer
    intent: Get a book transfer
    question: What are the details of one book transfer?
  - id: TransferBook_UpdateBookTransfer
    intent: Update a book transfer
    question: Can I change the amount of a book transfer that is on hold?
  - id: TransferBook_CancelBookTransfer
    intent: Cancel a book transfer hold
    question: Can I cancel a book transfer that is still on hold?
  - id: TransferBook_ClearBookTransfer
    intent: Clear a book transfer hold
    question: How do I move funds from a book transfer hold into the receiver's account?
  phrasing_ops: 6
  slug: column-transferbook-api
- baseURL: https://api.column.com/
  baseurl_source: declared
  description: The TransferCheck API from Column, for transfercheck.
  name: Column Transfer Check API
  phrasing_intents:
  - id: TransferCheck_ListCheckTransfers
    intent: List check transfers
    question: Which checks have been sent through my platform?
  - id: TransferCheck_GetCheckTransfer
    intent: Get a check transfer
    question: What is the status of one check transfer?
  - id: TransferCheck_GetPreviewPDF
    intent: Preview a delivered check
    question: Can I see a preview of a check I delivered?
  - id: TransferCheck_CreateCheckReturn
    intent: Return an incoming check
    question: How do I return a check an ODFI sent me?
  - id: TransferCheck_GetCheckReturns
    intent: List returns on a check
    question: What returns have been filed against a check?
  - id: TransferCheck_StopPayment
    intent: Stop a check payment
    question: Can I stop a check that hasn't cleared yet?
  - id: TransferCheck_DepositCheck
    intent: Deposit a check into an account
    question: How do I deposit a check into my bank account?
  - id: TransferCheck_ProcessCheckBackImage
    intent: Preprocess a check's back image
    question: Can I get MICR data from the back of a check?
  phrasing_ops: 11
  slug: column-transfercheck-api
- baseURL: https://api.column.com/
  baseurl_source: declared
  description: The TransferCheckLockbox API from Column, for transferchecklockbox.
  name: Column Transfer Check Lockbox API
  phrasing_intents:
  - id: TransferCheckLockbox_ListLockboxes
    intent: List check lockboxes
    question: Which check lockboxes exist on my platform?
  - id: TransferCheckLockbox_CreateLockbox
    intent: Create a check lockbox
    question: How do I get mailed checks delivered to a lockbox?
  - id: TransferCheckLockbox_DeleteLockbox
    intent: Close a check lockbox
    question: How do I stop mailed checks going to a lockbox?
  - id: TransferCheckLockbox_GetLockbox
    intent: Get a check lockbox
    question: What are the details of a check lockbox?
  phrasing_ops: 4
  slug: column-transferchecklockbox-api
- baseURL: https://api.column.com/
  baseurl_source: declared
  description: The TransferChecks API from Column, for transferchecks.
  name: Column Transfer Checks API
  phrasing_intents:
  - id: TransferChecks_DepositIssuedCheck
    intent: Deposit an issued check
    question: How do I deposit a check a customer wrote, for testing?
  - id: TransferChecks_SettleCheckTransfer
    intent: Settle a deposited check
    question: How do I make deposited check funds available right away?
  phrasing_ops: 2
  slug: column-transferchecks-api
- baseURL: https://api.column.com/
  baseurl_source: declared
  description: Instant RTP/FedNow transfers and Request for Payment (RFP).
  name: Column Realtime Transfers API
  phrasing_intents:
  - id: TransferRealtime_ReceiveCredit
    intent: Credit an account with a simulated realtime transfer
    question: How do I simulate a realtime credit to an account?
  - id: TransferRealtime_ReceiveRFP
    intent: Receive a simulated realtime Request for Payment
    question: How do I simulate receiving a Request for Payment in real time?
  - id: TransferRealtime_ListTransfers
    intent: List realtime transfers
    question: Which realtime transfers have been made under my platform?
  - id: TransferRealtime_CreateTransfer
    intent: Send a realtime transfer
    question: How do I send a realtime transfer between two accounts?
  - id: TransferRealtime_GetTransfer
    intent: Get a realtime transfer
    question: What are the details of one realtime transfer?
  - id: TransferRealtime_CancelTransfer
    intent: Cancel a held outgoing realtime transfer
    question: How do I cancel an outgoing realtime transfer that is still on hold?
  - id: TransferRealtime_ClearTransfer
    intent: Release the hold on a realtime transfer
    question: How do I release a held realtime transfer so it goes out?
  - id: TransferRealtime_ReturnTransfer
    intent: Return a realtime transfer
    question: How do I return a realtime transfer that was sent by mistake?
  phrasing_ops: 18
  slug: column-transferrealtime-api
- baseURL: https://api.column.com/
  baseurl_source: declared
  description: Cross-border wires with FX quoting and amendments.
  name: Column International Wires API
  phrasing_intents:
  - id: TransferSwift_ListTransfers
    intent: List international wire transfers
    question: Which international wire transfers have I sent?
  - id: TransferSwift_CreateTransfer
    intent: Send an international wire transfer
    question: How do I send money abroad from my Column account?
  - id: TransferSwift_GetTransfer
    intent: Get an international wire transfer
    question: What is the status of an international wire I sent?
  - id: TransferSwift_CreateAmendment
    intent: Amend an outgoing international wire
    question: Can I correct the beneficiary name on an outgoing wire?
  - id: TransferSwift_CancelTransfer
    intent: Cancel an outgoing international wire
    question: Can I recall funds from a beneficiary before the wire settles?
  - id: TransferSwift_ClearHeldTransfer
    intent: Release a held international wire
    question: How do I send a wire that is currently on hold?
  - id: TransferSwift_CancelHeldTransfer
    intent: Abort a held international wire
    question: Can I cancel a wire that is still on hold?
  - id: TransferSwift_ReturnTransfer
    intent: Return an incoming international wire
    question: Can I send an incoming wire back to the originator?
  phrasing_ops: 14
  slug: column-transferswift-api
- baseURL: https://api.column.com/
  baseurl_source: declared
  description: Send domestic wires with drawdowns and return-request workflows.
  name: Column Wire Transfers API
  phrasing_intents:
  - id: TransferWire_ReceiveInternationalWire
    intent: Simulate an incoming international wire
    question: How do I credit an account with an incoming international wire in the sandbox?
  - id: TransferWire_ReceiveWireTransfer
    intent: Simulate an incoming wire transfer
    question: How do I set a balance on my account by simulating an incoming wire?
  - id: TransferWire_ReceiveWireDrawdownRequest
    intent: Simulate an incoming wire drawdown request
    question: How do I simulate a wire drawdown request into an account?
  - id: TransferWire_ReceiveWireReturnRequest
    intent: Simulate an incoming wire return request
    question: How do I simulate a wire return request for a wire I already received?
  - id: TransferWire_SettleWireTransfer
    intent: Force settlement of an outgoing wire
    question: How do I force an outgoing wire transfer to settle in the sandbox?
  - id: TransferWire_ListWireTransfers
    intent: List wire transfers
    question: What wire transfers have been sent or received under my platform?
  - id: TransferWire_CreateWireTransfer
    intent: Send a wire transfer
    question: How do I send a wire transfer from my account to a counterparty?
  - id: TransferWire_GetWireTransfer
    intent: Get a wire transfer
    question: What is the status of a wire transfer I sent?
  phrasing_ops: 20
  slug: column-transferwire-api
- baseURL: https://api.column.com/
  baseurl_source: declared
  description: The Webhook API from Column, for webhook.
  name: Column Webhook API
  phrasing_intents:
  - id: Webhook_ListEndpointWebhookDeliveries
    intent: List deliveries to a webhook endpoint
    question: Which deliveries has a webhook endpoint received?
  - id: Webhook_ListEventWebhookDeliveries
    intent: List deliveries for a webhook event
    question: What deliveries have been sent for a given event?
  - id: Webhook_ListWebhookEndpoints
    intent: List webhook endpoints
    question: Which webhook endpoints do I have?
  - id: Webhook_CreateWebhookEndpoint
    intent: Create a webhook endpoint
    question: How do I add a new webhook URL to receive events?
  - id: Webhook_DeleteWebhookEndpoint
    intent: Delete a webhook endpoint
    question: How do I stop a webhook endpoint from receiving events?
  - id: Webhook_GetWebhookEndpoint
    intent: Get a webhook endpoint
    question: What URL and events does a specific webhook endpoint have?
  - id: Webhook_UpdateWebhookEndpoint
    intent: Update a webhook endpoint
    question: Can I change the URL of an existing webhook endpoint?
  - id: Webhook_VerifyWebhookEndpoint
    intent: Send a test event to a webhook endpoint
    question: How do I check that a webhook endpoint is receiving events correctly?
  phrasing_ops: 16
  slug: column-webhook-api
- baseURL: https://api.column.com/
  baseurl_source: declared
  description: The TransferFxtrade API from Column, for transferfxtrade.
  name: Column Transfer Fxtrade API
  slug: column-transferfxtrade-api
- baseURL: https://api.column.com/
  baseurl_source: declared
  description: The TransferLocal API from Column, for transferlocal.
  name: Column Transfer Local API
  slug: column-transferlocal-api
- baseURL: https://api.column.com/
  baseurl_source: declared
  description: The Bank Account API from Column — 6 operation(s) for bank account.
  name: Column Bank Account API
  phrasing_intents:
  - id: BankAccount_ListBankAccounts
    intent: List bank accounts
    question: Which bank accounts on my platform have a balance below a certain amount?
  - id: BankAccount_CreateBankAccount
    intent: Create a bank account
    question: How do I open a new checking account for an entity?
  - id: BankAccount_DeleteBankAccount
    intent: Delete a bank account
    question: How do I permanently close a bank account?
  - id: BankAccount_GetBankAccount
    intent: Get a bank account
    question: What is the current balance and status of a specific bank account?
  - id: BankAccount_UpdateBankAccount
    intent: Update a bank account
    question: How do I change the display name of an existing bank account?
  - id: BankAccount_ListBankAccountActivities
    intent: List a bank account's activity
    question: What transactions posted to a bank account each day?
  - id: BankAccount_GetBankAccountHistory
    intent: Get a bank account's daily summary history
    question: What was the daily balance of an account over the last year?
  - id: BankAccount_AddBankAccountOwner
    intent: Add an owner to a bank account
    question: How do I make another entity a joint owner of a bank account?
  phrasing_ops: 9
  slug: column-bank-account-api
artifact_total: 175
asyncapis:
- description: ''
  name: Column Webhooks
  slug: column-webhooks
collections:
- collection_type: open
  name: Column Account Numbers API
  slug: open-column-account-numbers-api
- collection_type: open
  name: Column Account Numbers ACH Transfers API
  slug: open-column-ach-transfers-api
- collection_type: open
  name: Column Webhooks
  slug: open-column-asyncapi
- collection_type: open
  name: Column Account Numbers Bank Accounts API
  slug: open-column-bank-accounts-api
- collection_type: open
  name: Column Account Numbers Book Transfers API
  slug: open-column-book-transfers-api
- collection_type: open
  name: Column Account Numbers Check Transfers API
  slug: open-column-check-transfers-api
- collection_type: open
  name: Column Account Numbers Counterparties API
  slug: open-column-counterparties-api
- collection_type: open
  name: Column Account Numbers Entities API
  slug: open-column-entities-api
- collection_type: open
  name: Column Account Numbers Events API
  slug: open-column-events-api
- collection_type: open
  name: Column Account Numbers International Wires API
  slug: open-column-international-wires-api
- collection_type: open
  name: Column Account Numbers Realtime Transfers API
  slug: open-column-realtime-transfers-api
- collection_type: open
  name: Column Account Numbers Webhooks API
  slug: open-column-webhooks-api
- collection_type: open
  name: Column Account Numbers Wire Transfers API
  slug: open-column-wire-transfers-api
- collection_type: open
  name: Column API
  slug: open-column
common:
- group: design
  href: https://artifacts.apis.io/column/rules/column-rules.yml
  title: ''
  type: Spectral
  url: rules/column-rules.yml
- group: design
  href: https://artifacts.apis.io/column/json-ld/column-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/column-context.jsonld
- group: design
  href: https://artifacts.apis.io/column/vocabulary/column-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/column-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/column/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/column/asyncapi/column-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/column-webhooks.yml
- group: design
  href: https://artifacts.apis.io/column/data-model/column-data-model.yml
  title: ''
  type: DataModel
  url: data-model/column-data-model.yml
- group: operate
  href: https://artifacts.apis.io/column/changelog/column-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/column-changelog.yml
- group: design
  href: https://artifacts.apis.io/column/conventions/column-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/column-conventions.yml
- group: design
  href: https://artifacts.apis.io/column/conventions/column-conventions.yml
  title: ''
  type: Conventions
  url: conventions/column-conventions.yml
- group: design
  href: https://artifacts.apis.io/column/errors/column-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/column-problem-types.yml
- group: design
  href: https://artifacts.apis.io/column/conformance/column-conformance.yml
  title: ''
  type: Conformance
  url: conformance/column-conformance.yml
- group: other
  href: https://artifacts.apis.io/column/overlays/column-account-numbers-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/column-account-numbers-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/column/llms/column-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/column-llms.txt
- group: other
  href: https://artifacts.apis.io/column/hosts/column-hosts.yml
  title: ''
  type: Hosts
  url: hosts/column-hosts.yml
- group: build
  href: https://artifacts.apis.io/column/integrations/column-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/column-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/column/vendors/column-vendors.yml
  title: ''
  type: Vendors
  url: vendors/column-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://column.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://column.com/legal/privacy-notice/
- group: company
  title: ''
  type: Newsroom
  url: https://column.com/press/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.column.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/column
- group: other
  href: https://artifacts.apis.io/column/capabilities/column-capability-edges.yml
  title: Column Business Capability Map
  type: CapabilityMap
  url: capabilities/column-capability-edges.yml
- group: design
  title: ''
  type: Webhooks
  url: https://docs.column.com/api/webhooks/
- group: start
  title: ''
  type: Sandbox
  url: https://docs.column.com/guides/sandbox-and-testing
- group: docs
  title: ''
  type: APIReference
  url: https://docs.column.com/api/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.column.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://column.com/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.column.com/guides/getting-started
- group: start
  title: ''
  type: Login
  url: https://dashboard.column.com/login
- group: agent
  href: https://artifacts.apis.io/column/agentic-access/column-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/column-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/column/security/column-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/column-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/column/authentication/column-authentication.yml
  title: ''
  type: Authentication
  url: authentication/column-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/column-bank
- group: company
  title: ''
  type: Website
  url: https://column.com/
- group: company
  title: ''
  type: Blog
  url: https://column.com/blog
- group: commercial
  href: https://artifacts.apis.io/column/plans/column-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/column-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/column/rate-limits/column-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/column-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/column/finops/column-finops.yml
  title: ''
  type: FinOps
  url: finops/column-finops.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://column.com/llms.txt
created: '2026-05-08'
description: Column is a nationally chartered bank that provides a programmable banking platform for fintechs and technology companies. It offers API‑driven services to move, hold, and lend dollars at scale, including operating accounts, domestic and international payments, card programs, and lending infrastructure. The platform is built from scratch with direct connections to the Federal Reserve, The Clearing House, and global networks.
finops:
- has_sources: true
  method: generated
  name: Column Finops
  primary_unit: ''
  service_category: Fintech
  slug: column-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/column.png
json_schemas:
- name: AccountNumber
  property_count: 10
  slug: column-account-number
- name: ACHPositivePayRuleResponse
  property_count: 6
  slug: column-achpositive-pay-rule-response
- name: ACHTransfer
  property_count: 53
  slug: column-achtransfer
- name: ApplyLoanCollateralRequest
  property_count: 3
  slug: column-apply-loan-collateral-request
- name: BankAccountList
  property_count: 2
  slug: column-bank-account-list
- name: BankAccountSummaryHistory
  property_count: 2
  slug: column-bank-account-summary-history
- name: BankAccountWithDetails
  property_count: 19
  slug: column-bank-account-with-details
- name: BookTransferList
  property_count: 2
  slug: column-book-transfer-list
- name: BookTransfer
  property_count: 13
  slug: column-book-transfer
- name: CancelLocalTransferRequest
  property_count: 1
  slug: column-cancel-local-transfer-request
- name: CardDispute
  property_count: 29
  slug: column-card-dispute
- name: Card
  property_count: 26
  slug: column-card
- name: CardToken
  property_count: 22
  slug: column-card-token
- name: CardTransaction
  property_count: 21
  slug: column-card-transaction
- name: CheckFrontImagingResponse
  property_count: 13
  slug: column-check-front-imaging-response
- name: CheckTransfer
  property_count: 58
  slug: column-check-transfer
- name: ClearBookTransferRequest
  property_count: 3
  slug: column-clear-book-transfer-request
- name: clearDisbursementRequest
  property_count: 2
  slug: column-clear-disbursement-request
- name: Counterparty
  property_count: 21
  slug: column-counterparty
- name: CreateAccountNumberParams
  property_count: 4
  slug: column-create-account-number-params
- name: CreateAchTransfer
  property_count: 25
  slug: column-create-ach-transfer
- name: CreateACHPositivePayRuleRequest
  property_count: 5
  slug: column-create-achpositive-pay-rule-request
- name: CreateAmendmentRequest
  property_count: 12
  slug: column-create-amendment-request
- name: CreateBankAccountRequest
  property_count: 10
  slug: column-create-bank-account-request
- name: CreateBookTransferRequest
  property_count: 10
  slug: column-create-book-transfer-request
- name: CreateBusinessEntity
  property_count: 27
  slug: column-create-business-entity
- name: CreateCounterparty
  property_count: 16
  slug: column-create-counterparty
- name: CreateDisbursementRequest
  property_count: 9
  slug: column-create-disbursement-request
- name: CreateFXTradeRequest
  property_count: 10
  slug: column-create-fxtrade-request
- name: CreateInternationalWireTransferRequest
  property_count: 16
  slug: column-create-international-wire-transfer-request
- name: CreateLoanPaymentRequest
  property_count: 9
  slug: column-create-loan-payment-request
- name: CreateLoanRequest
  property_count: 16
  slug: column-create-loan-request
- name: CreateLoanSaleRequest
  property_count: 5
  slug: column-create-loan-sale-request
- name: CreateLocalTransferRequest
  property_count: 11
  slug: column-create-local-transfer-request
- name: CreateLockboxRequest
  property_count: 4
  slug: column-create-lockbox-request
- name: CreatePersonEntity
  property_count: 24
  slug: column-create-person-entity
- name: CreateRealtimeRFP
  property_count: 6
  slug: column-create-realtime-rfp
- name: CreateRealtimeTransfer
  property_count: 11
  slug: column-create-realtime-transfer
- name: CreateWebhookEndpointRequest
  property_count: 3
  slug: column-create-webhook-endpoint-request
- name: CreateWireDrawdownRequest
  property_count: 6
  slug: column-create-wire-drawdown-request
- name: CreateWireTransferRequest
  property_count: 15
  slug: column-create-wire-transfer-request
- name: CustomerFacingAdminTransfer
  property_count: 10
  slug: column-customer-facing-admin-transfer
- name: DepositCheckRequest
  property_count: 9
  slug: column-deposit-check-request
- name: DocumentList
  property_count: 2
  slug: column-document-list
- name: Document
  property_count: 9
  slug: column-document
- name: EmptyResponse
  property_count: 0
  slug: column-empty-response
- name: EntityAdditionalRequirementsJSON
  property_count: 31
  slug: column-entity-additional-requirements-json
- name: Entity
  property_count: 13
  slug: column-entity
- name: Event
  property_count: 4
  slug: column-event
- name: FinancialInstitution
  property_count: 18
  slug: column-financial-institution
- name: FXQuote
  property_count: 11
  slug: column-fxquote
- name: FXTradeConfig
  property_count: 3
  slug: column-fxtrade-config
- name: FXTradeList
  property_count: 2
  slug: column-fxtrade-list
- name: FXTrade
  property_count: 24
  slug: column-fxtrade
- name: IBAN
  property_count: 9
  slug: column-iban
- name: IssueCheckRequest
  property_count: 10
  slug: column-issue-check-request
- name: ListAccountNumbersResponse
  property_count: 2
  slug: column-list-account-numbers-response
- name: ListACHPositivePayRulesResponse
  property_count: 2
  slug: column-list-achpositive-pay-rules-response
- name: ListBankAccountActivitiesResponse
  property_count: 3
  slug: column-list-bank-account-activities-response
- name: ListCheckReturnResponse
  property_count: 2
  slug: column-list-check-return-response
- name: ListCheckTransfers
  property_count: 2
  slug: column-list-check-transfers
- name: ListCounterpartiesResponse
  property_count: 2
  slug: column-list-counterparties-response
- name: ListEventsResponse
  property_count: 2
  slug: column-list-events-response
- name: ListFinancialInstitution
  property_count: 2
  slug: column-list-financial-institution
- name: ListLoanDisbursements
  property_count: 2
  slug: column-list-loan-disbursements
- name: ListLoanPayment
  property_count: 2
  slug: column-list-loan-payment
- name: ListLoanProgramsResponse
  property_count: 2
  slug: column-list-loan-programs-response
- name: ListLoanSalesResponse
  property_count: 2
  slug: column-list-loan-sales-response
- name: ListLockboxes
  property_count: 2
  slug: column-list-lockboxes
- name: ListSettlementReportsResponse
  property_count: 2
  slug: column-list-settlement-reports-response
- name: ListTransfers
  property_count: 3
  slug: column-list-transfers
- name: ListWebhookDeliveries
  property_count: 1
  slug: column-list-webhook-deliveries
- name: ListWebhookEndpoints
  property_count: 1
  slug: column-list-webhook-endpoints
- name: LoanDisbursement
  property_count: 12
  slug: column-loan-disbursement
- name: LoanPayment
  property_count: 19
  slug: column-loan-payment
- name: LoanProgram
  property_count: 15
  slug: column-loan-program
- name: LoanSale
  property_count: 13
  slug: column-loan-sale
- name: LoanSaleSummary
  property_count: 8
  slug: column-loan-sale-summary
- name: Loan
  property_count: 26
  slug: column-loan
- name: LocalTransferList
  property_count: 2
  slug: column-local-transfer-list
- name: LocalTransfer
  property_count: 32
  slug: column-local-transfer
- name: Lockbox
  property_count: 11
  slug: column-lockbox
- name: QueryFXQuoteRequest
  property_count: 5
  slug: column-query-fxquote-request
- name: RealtimeReturnRequest
  property_count: 10
  slug: column-realtime-return-request
- name: RealtimeRFP
  property_count: 24
  slug: column-realtime-rfp
- name: RealtimeTransfer
  property_count: 35
  slug: column-realtime-transfer
- name: ReturnLocalTransferRequest
  property_count: 1
  slug: column-return-local-transfer-request
- name: SettlementReportRequest
  property_count: 4
  slug: column-settlement-report-request
- name: SettlementReport
  property_count: 19
  slug: column-settlement-report
- name: SimulateCardAuthorizationRequest
  property_count: 16
  slug: column-simulate-card-authorization-request
- name: SimulateCardFinancialRequest
  property_count: 12
  slug: column-simulate-card-financial-request
- name: SimulateCreateTaxFormRequest
  property_count: 3
  slug: column-simulate-create-tax-form-request
- name: SimulateDepositIssuedCheckRequest
  property_count: 4
  slug: column-simulate-deposit-issued-check-request
- name: SimulateRealtimeReceiveCreditRequest
  property_count: 3
  slug: column-simulate-realtime-receive-credit-request
- name: SimulateReceiveLocalTransferRequest
  property_count: 3
  slug: column-simulate-receive-local-transfer-request
- name: SimulateReceiveWireDrawdownRequest
  property_count: 4
  slug: column-simulate-receive-wire-drawdown-request
- name: SimulateSettleCheckTransferRequest
  property_count: 1
  slug: column-simulate-settle-check-transfer-request
- name: SwiftTracking
  property_count: 11
  slug: column-swift-tracking
- name: SwiftTransfer
  property_count: 61
  slug: column-swift-transfer
- name: TaxForm
  property_count: 24
  slug: column-tax-form
- name: UpdateAccountNumberRequest
  property_count: 4
  slug: column-update-account-number-request
- name: UpdateBankAccountRequest
  property_count: 9
  slug: column-update-bank-account-request
- name: UpdateBookTransferRequest
  property_count: 3
  slug: column-update-book-transfer-request
- name: UpdateBusinessEntity
  property_count: 25
  slug: column-update-business-entity
- name: updateDisbursementRequest
  property_count: 2
  slug: column-update-disbursement-request
- name: UpdateFXTradeConfigRequest
  property_count: 3
  slug: column-update-fxtrade-config-request
- name: UpdateLoanProgramRequest
  property_count: 4
  slug: column-update-loan-program-request
- name: UpdateLoanRequest
  property_count: 12
  slug: column-update-loan-request
- name: UpdatePersonEntity
  property_count: 23
  slug: column-update-person-entity
- name: UpdateWebhookEndpointRequest
  property_count: 4
  slug: column-update-webhook-endpoint-request
- name: VerifyWebhookEndpointRequest
  property_count: 1
  slug: column-verify-webhook-endpoint-request
- name: WebhookEndpoint
  property_count: 8
  slug: column-webhook-endpoint
- name: WireDrawdownRequest
  property_count: 27
  slug: column-wire-drawdown-request
- name: WireReturnRequest
  property_count: 15
  slug: column-wire-return-request
- name: WireTransfer
  property_count: 71
  slug: column-wire-transfer
jsonld:
- class_count: 120
  name: Column Context
  property_count: 423
  slug: column-context
layout: provider
modified: '2026-05-30'
name: Column
nav: Providers
network: true
overview: 'Column publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Webhooks, Account Number API, Cards API, and 30 more. Tagged areas include Fintech, Banking, Banking as a Service, ACH, and Wires.


  The Column catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Column''s developer surface includes changelog, documentation, sandbox, API reference, getting-started guide, authentication, engineering blog, and 32 more developer resources.'
plans:
- name: Column Plans Pricing
  plan_count: 1
  slug: column-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 1
  name: Column Rate Limits
  slug: column-rate-limits
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: Column API Rules
  rule_count: 61
  severity_counts:
    error: 44
    hint: 0
    info: 4
    warn: 13
  slug: column-rules
score:
  band: developing
  composite: 50.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 20.4
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.06
  coverage:
    artifact_dirs: 36
    catalog_earned: 66.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 76.5
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 54.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 50.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 96.6
      total: 29
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/column/column-2026-10-11T103336.png
security:
- kind: authentication
  name: Column Authentication
  slug: column-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Column Domain Security
  slug: column-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: column-create-and-settle-ach-transfer
  slug: column-create-and-settle-ach-transfer
  url: https://artifacts.apis.io/column/skills/column-create-and-settle-ach-transfer.md
- name: column-create-international-wire-transfer
  slug: column-create-international-wire-transfer
  url: https://artifacts.apis.io/column/skills/column-create-international-wire-transfer.md
- name: column-create-verify-webhook-endpoint
  slug: column-create-verify-webhook-endpoint
  url: https://artifacts.apis.io/column/skills/column-create-verify-webhook-endpoint.md
- name: column-transfer-wire-create-and-settle
  slug: column-transfer-wire-create-and-settle
  url: https://artifacts.apis.io/column/skills/column-transfer-wire-create-and-settle.md
slug: column
tags:
- Fintech
- Banking
- Banking as a Service
- ACH
- Wires
- Embedded Finance
website: https://column.com/
---
