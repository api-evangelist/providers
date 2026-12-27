---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    agent_skills: documented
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 61.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 3
  name: Chariot Agentic Access
  operation_count: 86
  slug: chariot-agentic-access
  summary_line: 86 operations · 35 acting · 3 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.givechariot.com
  baseurl_source: declared
  description: Bank account information and balances
  name: Chariot Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List deposit accounts
    question: Which deposit accounts does a customer have?
  - id: getAccount
    intent: Get a deposit account's balances
    question: What are the current balances and liabilities on a deposit account?
  phrasing_ops: 2
  slug: chariot-accounts-api
- baseURL: https://api.givechariot.com
  baseurl_source: declared
  description: The Authorization Tokens API from Chariot — 4 operation(s) for authorization tokens.
  name: Chariot Authorization Tokens API
  phrasing_intents:
  - id: create-authorization-token
    intent: Create a single-use authorization token
    question: How do I issue a one-time code so a donor can set up their account?
  - id: list-authorization-tokens
    intent: List authorization tokens for a donor account
    question: Which authorization tokens have been issued to a donor account?
  - id: get-authorization-token
    intent: Get an authorization token
    question: What status is a given authorization token in?
  - id: revoke-authorization-token
    intent: Revoke an unverified authorization token
    question: Can I invalidate an authorization token a donor never used?
  - id: verify-authorization-token
    intent: Verify an authorization token code
    question: How does a donor prove their identity after submitting a grant request?
  phrasing_ops: 5
  slug: chariot-authorization-tokens-api
- baseURL: https://api.givechariot.com
  baseurl_source: declared
  description: The Connects API from Chariot — 2 operation(s) for connects.
  name: Chariot Connects API
  phrasing_intents:
  - id: create-connect
    intent: Create a Connect for a nonprofit
    question: How do I set up a Chariot Connect for a nonprofit?
  - id: get-connect
    intent: Get a Connect
    question: How do I look up a Connect by its ID?
  phrasing_ops: 2
  slug: chariot-connects-api
- baseURL: https://api.givechariot.com
  baseurl_source: declared
  description: Account contact and holder information
  name: Chariot Contact API
  phrasing_intents:
  - id: getAccountContact
    intent: Get contact details for an account
    question: Who is the contact for a bank account?
  phrasing_ops: 1
  slug: chariot-contact-api
- baseURL: https://api.givechariot.com
  baseurl_source: declared
  description: Account customer (organization) identity
  name: Chariot Customers API
  phrasing_intents:
  - id: getCurrentCustomer
    intent: Get the current customer's organization
    question: Which nonprofit organization is my current customer?
  - id: listAccountCustomers
    intent: List customers on an account
    question: Which customers are associated with a given account?
  phrasing_ops: 2
  slug: chariot-customers-api
- baseURL: https://api.givechariot.com
  baseurl_source: declared
  description: The deposits API from Chariot — 2 operation(s) for deposits.
  name: Chariot Deposits API
  phrasing_intents:
  - id: listDeposits
    intent: List deposits
    question: Which deposits have settled in my account?
  - id: getDeposit
    intent: Get a deposit
    question: How do I look up one deposit by ID?
  phrasing_ops: 2
  slug: chariot-deposits-api
- baseURL: https://api.givechariot.com
  baseurl_source: declared
  description: The disbursements API from Chariot — 9 operation(s) for disbursements.
  name: Chariot Disbursements API
  phrasing_intents:
  - id: createDisbursement
    intent: Disburse money to an organization
    question: How do I send a grant payout to a nonprofit?
  - id: listDisbursements
    intent: List disbursements
    question: Which disbursements have I sent to a nonprofit?
  - id: bulkCreateDisbursements
    intent: Create many disbursements at once
    question: Can I create a batch of disbursements in one request?
  - id: getDisbursement
    intent: Get a disbursement
    question: What is the status of a specific disbursement?
  - id: approveDisbursement
    intent: Approve a pending disbursement
    question: How do I approve a disbursement that is waiting for approval?
  - id: bulkApproveDisbursements
    intent: Approve many disbursements at once
    question: Can I approve a batch of disbursements in a single request?
  - id: cancelDisbursement
    intent: Cancel a pending disbursement
    question: How do I cancel a disbursement before it is approved?
  - id: stopDisbursement
    intent: Stop payment on a check disbursement
    question: How do I stop a check disbursement so it can't be deposited?
  phrasing_ops: 10
  slug: chariot-disbursements-api
- baseURL: https://api.givechariot.com
  baseurl_source: declared
  description: The donations API from Chariot — 2 operation(s) for donations.
  name: Chariot Donations API
  phrasing_intents:
  - id: listDonations
    intent: List donations
    question: How do I see all the donations made to my account?
  - id: getDonation
    intent: Get a donation
    question: How do I look up one donation by its ID?
  phrasing_ops: 2
  slug: chariot-donations-api
- baseURL: https://api.givechariot.com
  baseurl_source: declared
  description: The Donor Accounts API from Chariot — 4 operation(s) for donor accounts.
  name: Chariot Donor Accounts API
  phrasing_intents:
  - id: create-donor-account
    intent: Create a donor account
    question: How do I set up a donor account before they use DAFpay?
  - id: list-donor-accounts
    intent: List donor accounts
    question: Which donor accounts have a particular status?
  - id: get-donor-account
    intent: Get a donor account
    question: What status and details does a specific donor account have?
  - id: update-donor-account
    intent: Update a donor account
    question: Can I change a donor's email or external ID after creating the account?
  - id: disable-donor-account
    intent: Disable a donor account
    question: How do I stop a donor from submitting new grants without rejecting them?
  - id: enable-donor-account
    intent: Re-enable a disabled donor account
    question: Can I turn a disabled donor account back on?
  phrasing_ops: 6
  slug: chariot-donor-accounts-api
- baseURL: https://api.givechariot.com
  baseurl_source: declared
  conformant_ops: 1
  description: The Donor Advised Funds API from Chariot — 2 operation(s) for donor advised funds.
  name: Chariot Donor Advised Funds API
  phrasing_intents:
  - id: list-dafs
    intent: List donor advised funds
    question: Which donor advised funds exist in Chariot?
  - id: get-daf
    intent: Get a donor advised fund
    question: How do I look up one donor advised fund by ID?
  phrasing_ops: 2
  slug: chariot-donor-advised-funds-api
- baseURL: https://api.givechariot.com
  baseurl_source: declared
  description: The Event Subscriptions API from Chariot — 2 operation(s) for event subscriptions.
  name: Chariot Event Subscriptions API
  phrasing_intents:
  - id: createEventSubscription
    intent: Subscribe a webhook to events
    question: How do I get notified when a donation is created?
  - id: listEventSubscriptions
    intent: List event subscriptions
    question: Which webhooks am I receiving events on?
  - id: getEventSubscription
    intent: Get an event subscription
    question: Is a particular webhook active?
  - id: updateEventSubscription
    intent: Activate or disable a webhook
    question: Can I pause a webhook without deleting it?
  phrasing_ops: 4
  slug: chariot-event-subscriptions-api
- baseURL: https://api.givechariot.com
  baseurl_source: declared
  description: The Events API from Chariot — 2 operation(s) for events.
  name: Chariot Events API
  phrasing_intents:
  - id: listEvents
    intent: List events on my account
    question: What events have happened on my Chariot account?
  - id: getEvent
    intent: Get an event
    question: How do I look up one event by ID?
  phrasing_ops: 2
  slug: chariot-events-api
- baseURL: https://api.givechariot.com
  baseurl_source: declared
  description: The financial_accounts API from Chariot — 3 operation(s) for financial_accounts.
  name: Chariot Financial Accounts API
  phrasing_intents:
  - id: listFinancialAccounts
    intent: List financial accounts
    question: Which financial accounts does a user have?
  - id: getFinancialAccount
    intent: Get a financial account
    question: What are the details of one financial account?
  - id: getFinancialAccountBalance
    intent: Get a financial account balance
    question: What is the current balance of a financial account?
  phrasing_ops: 3
  slug: chariot-financial-accounts-api
- baseURL: https://api.givechariot.com
  baseurl_source: declared
  description: The Giving Pools API from Chariot — 2 operation(s) for giving pools.
  name: Chariot Giving Pools API
  phrasing_intents:
  - id: list-funds
    intent: List giving pools
    question: Which giving pools exist in my donor-advised fund?
  - id: get-fund
    intent: Get a giving pool
    question: How do I look up one giving pool by ID?
  phrasing_ops: 2
  slug: chariot-giving-pools-api
- baseURL: https://api.givechariot.com
  baseurl_source: declared
  description: The Grant Requests API from Chariot — 4 operation(s) for grant requests.
  name: Chariot Grant Requests API
  phrasing_intents:
  - id: list-grant-requests
    intent: List grant requests
    question: Which grants have I requested?
  - id: get-grant-request
    intent: Get a grant request
    question: What is the status of one grant request?
  - id: submit-grant-request
    intent: Submit a grant request
    question: How do I confirm I've sent a grant?
  - id: reject-grant-request
    intent: Reject a grant request
    question: How do I decline a grant request?
  phrasing_ops: 4
  slug: chariot-grant-requests-api
- baseURL: https://api.givechariot.com
  baseurl_source: declared
  description: The Grants API from Chariot — 4 operation(s) for grants.
  name: Chariot Grants API
  phrasing_intents:
  - id: list-grants
    intent: List grants for a donor account
    question: Which grants have been submitted to my donor-advised fund?
  - id: create-grant
    intent: Submit a grant from a donor session
    question: How do I submit a grant from a donor's DAFpay session?
  - id: get-grant
    intent: Get a grant
    question: What is the status of a specific grant?
  - id: simulateGrantCompletion
    intent: Simulate a grant being completed
    question: How do I test what happens when a grant is completed in sandbox?
  - id: simulateGrantCancellation
    intent: Simulate a grant being canceled
    question: How do I test a grant cancellation in sandbox?
  phrasing_ops: 5
  slug: chariot-grants-api
- baseURL: https://api.givechariot.com
  baseurl_source: declared
  description: The inboundTransfers API from Chariot — 5 operation(s) for inboundtransfers.
  name: Chariot Inbound Transfers API
  phrasing_intents:
  - id: createInboundTransfer
    intent: Transfer money into my account
    question: How do I move money into my Chariot account from a linked bank?
  - id: listInboundTransfers
    intent: List inbound transfers to my account
    question: Which transfers have come into my account?
  - id: getInboundTransfer
    intent: Get an inbound transfer
    question: Has a particular inbound transfer completed?
  - id: cancelInboundTransfer
    intent: Cancel an inbound transfer
    question: Can I cancel a transfer into my account before it settles?
  - id: simulateInboundTransferFailure
    intent: Simulate a failed inbound transfer
    question: Can I test what happens when an inbound transfer fails?
  - id: simulateInboundTransferCompletion
    intent: Simulate an inbound transfer completing
    question: Can I test what happens when an inbound transfer settles?
  phrasing_ops: 6
  slug: chariot-inboundtransfers-api
- baseURL: https://api.givechariot.com
  baseurl_source: declared
  description: The mailbox API from Chariot — 2 operation(s) for mailbox.
  name: Chariot Mailbox API
  phrasing_intents:
  - id: getMailboxUploadUrl
    intent: Get a presigned URL for a mailbox batch
    question: How do I upload a batch of scanned mail to a PO box?
  - id: provisionMailbox
    intent: Notify Chariot a PO box was provisioned
    question: How do I tell Chariot a new PO box was provisioned?
  phrasing_ops: 2
  slug: chariot-mailbox-api
- baseURL: https://api.givechariot.com
  baseurl_source: declared
  description: The nonprofitAddresses API from Chariot — 1 operation(s) for nonprofitaddresses.
  name: Chariot Nonprofit Addresses API
  phrasing_intents:
  - id: createNonprofitAddressSuggestion
    intent: Suggest mailing addresses for nonprofits
    question: How do I suggest a mailing address for a nonprofit?
  phrasing_ops: 1
  slug: chariot-nonprofitaddresses-api
- baseURL: https://api.givechariot.com
  baseurl_source: declared
  description: The nonprofitContacts API from Chariot — 1 operation(s) for nonprofitcontacts.
  name: Chariot Nonprofit Contacts API
  phrasing_intents:
  - id: createNonprofitContactSuggestion
    intent: Suggest nonprofit contacts for disbursement notifications
    question: How do I suggest contacts for nonprofits I want to notify about disbursements?
  phrasing_ops: 1
  slug: chariot-nonprofitcontacts-api
- baseURL: https://api.givechariot.com
  baseurl_source: declared
  description: The Organizations API from Chariot — 3 operation(s) for organizations.
  name: Chariot Organizations API
  phrasing_intents:
  - id: searchOrganizations
    intent: Find a nonprofit by name or EIN
    question: How do I look up a nonprofit by its name or EIN?
  - id: getOrganization
    intent: Get a nonprofit's details
    question: What details are available for a nonprofit organization?
  - id: onboardOrganization
    intent: Onboard a sandbox nonprofit for electronic disbursements
    question: How do I get a sandbox nonprofit to receive disbursements electronically?
  phrasing_ops: 3
  slug: chariot-organizations-api
- baseURL: https://api.givechariot.com
  baseurl_source: declared
  description: The Programs API from Chariot — 2 operation(s) for programs.
  name: Chariot Programs API
  phrasing_intents:
  - id: list-programs
    intent: List programs
    question: Which programs exist in my Chariot account?
  - id: get-program
    intent: Get a program
    question: How do I look up one program by ID?
  phrasing_ops: 2
  slug: chariot-programs-api
- baseURL: https://api.givechariot.com
  baseurl_source: declared
  description: The properties API from Chariot — 4 operation(s) for properties.
  name: Chariot Properties API
  phrasing_intents:
  - id: listProperties
    intent: List properties
    question: Which properties have I set up for my account?
  - id: getProperty
    intent: Get a property
    question: What are the details of one property?
  - id: listPropertyOptions
    intent: List options for an enum property
    question: What values can an enum property take?
  - id: assignProperty
    intent: Assign a property to donations or deposits
    question: How do I attach a property to a donation or deposit?
  phrasing_ops: 4
  slug: chariot-properties-api
- baseURL: https://api.givechariot.com
  baseurl_source: declared
  description: The recurring_grants API from Chariot — 2 operation(s) for recurring_grants.
  name: Chariot Recurring Grants API
  phrasing_intents:
  - id: list-recurring-grants
    intent: List recurring grants
    question: Which recurring grants have I set up?
  - id: create-recurring-grant
    intent: Submit a recurring grant
    question: How do I submit a recurring grant from a donor's DAFpay session?
  - id: get-recurring-grant
    intent: Get a recurring grant
    question: What are the details of one recurring grant?
  phrasing_ops: 3
  slug: chariot-recurring-grants-api
- baseURL: https://api.givechariot.com
  baseurl_source: declared
  description: Account statements and statement documents
  name: Chariot Statements API
  phrasing_intents:
  - id: listAccountStatements
    intent: List an account's statements
    question: What statements have been issued for an account?
  - id: getAccountStatement
    intent: Download an account statement
    question: How do I download a statement as PDF, CSV or BAI2?
  phrasing_ops: 2
  slug: chariot-statements-api
- baseURL: https://api.givechariot.com
  baseurl_source: declared
  description: Account transaction history
  name: Chariot Transactions API
  phrasing_intents:
  - id: listAccountTransactions
    intent: List transactions on an account
    question: What transactions have been posted to an account recently?
  phrasing_ops: 1
  slug: chariot-transactions-api
- baseURL: https://api.givechariot.com
  baseurl_source: declared
  description: The unintegrated_grants API from Chariot — 2 operation(s) for unintegrated_grants.
  name: Chariot Unintegrated Grants API
  phrasing_intents:
  - id: list-unintegrated-grants
    intent: List grants not yet integrated into Connect
    question: Which grants have not been integrated into my Connect yet?
  - id: get-unintegrated-grant
    intent: Get one unintegrated grant
    question: How do I look up a single grant that hasn't been integrated yet?
  phrasing_ops: 2
  slug: chariot-unintegrated-grants-api
- baseURL: https://api.givechariot.com
  baseurl_source: declared
  description: The Payment Sources API from Chariot — 2 operation(s) for payment sources.
  name: Chariot Payment Sources API
  phrasing_intents:
  - id: listPaymentSources
    intent: List payment sources
    question: Which segregated addresses are set up for incoming deposits?
  - id: getPaymentSource
    intent: Get a payment source
    question: How do I look up one payment source by ID?
  phrasing_ops: 2
  slug: chariot-payment-sources-api
- baseURL: https://api.givechariot.com
  baseurl_source: declared
  description: The Verification Requests API from Chariot — 2 operation(s) for verification requests.
  name: Chariot Verification Requests API
  phrasing_intents:
  - id: createVerificationRequest
    intent: Request verification of an unlisted nonprofit
    question: How do I get an organization not in Chariot's search verified?
  - id: listVerificationRequests
    intent: List verification requests
    question: Which unlisted nonprofits have I requested verification for?
  - id: getVerificationRequest
    intent: Get a verification request
    question: What is the status of a verification request I submitted?
  phrasing_ops: 3
  slug: chariot-verification-requests-api
artifact_total: 99
asyncapis:
- description: ''
  name: Chariot Webhooks
  slug: chariot-webhooks
collections:
- collection_type: postman
  name: Chariot FDX Accounts API
  slug: postman-chariot-accounts-api
- collection_type: postman
  name: Chariot FDX Accounts Authorization Tokens API
  slug: postman-chariot-authorization-tokens-api
- collection_type: postman
  name: Chariot FDX Accounts Connects API
  slug: postman-chariot-connects-api
- collection_type: postman
  name: Chariot FDX Accounts Contact API
  slug: postman-chariot-contact-api
- collection_type: postman
  name: Chariot FDX Accounts Customers API
  slug: postman-chariot-customers-api
- collection_type: postman
  name: Chariot FDX Accounts deposits API
  slug: postman-chariot-deposits-api
- collection_type: postman
  name: Chariot FDX Accounts disbursements API
  slug: postman-chariot-disbursements-api
- collection_type: postman
  name: Chariot FDX Accounts donations API
  slug: postman-chariot-donations-api
- collection_type: postman
  name: Chariot FDX Accounts Donor Accounts API
  slug: postman-chariot-donor-accounts-api
- collection_type: postman
  name: Chariot FDX Accounts Donor Advised Funds API
  slug: postman-chariot-donor-advised-funds-api
- collection_type: postman
  name: Chariot FDX Accounts Event Subscriptions API
  slug: postman-chariot-event-subscriptions-api
- collection_type: postman
  name: Chariot FDX Accounts Events API
  slug: postman-chariot-events-api
- collection_type: postman
  name: Chariot FDX Accounts financial_accounts API
  slug: postman-chariot-financial-accounts-api
- collection_type: postman
  name: Chariot FDX Accounts Giving Pools API
  slug: postman-chariot-giving-pools-api
- collection_type: postman
  name: Chariot FDX Accounts Grant Requests API
  slug: postman-chariot-grant-requests-api
- collection_type: postman
  name: Chariot FDX Accounts Grants API
  slug: postman-chariot-grants-api
- collection_type: postman
  name: Chariot FDX Accounts inboundTransfers API
  slug: postman-chariot-inboundtransfers-api
- collection_type: postman
  name: Chariot FDX Accounts mailbox API
  slug: postman-chariot-mailbox-api
- collection_type: postman
  name: Chariot FDX Accounts nonprofitAddresses API
  slug: postman-chariot-nonprofitaddresses-api
- collection_type: postman
  name: Chariot FDX Accounts nonprofitContacts API
  slug: postman-chariot-nonprofitcontacts-api
- collection_type: postman
  name: Chariot FDX Accounts Organizations API
  slug: postman-chariot-organizations-api
- collection_type: postman
  name: Chariot FDX Accounts paymentSources API
  slug: postman-chariot-paymentsources-api
- collection_type: postman
  name: Chariot FDX Accounts Programs API
  slug: postman-chariot-programs-api
- collection_type: postman
  name: Chariot FDX Accounts properties API
  slug: postman-chariot-properties-api
- collection_type: postman
  name: Chariot FDX Accounts recurring_grants API
  slug: postman-chariot-recurring-grants-api
- collection_type: postman
  name: Chariot FDX Accounts Statements API
  slug: postman-chariot-statements-api
- collection_type: postman
  name: Chariot FDX Accounts Transactions API
  slug: postman-chariot-transactions-api
- collection_type: postman
  name: Chariot FDX Accounts unintegrated_grants API
  slug: postman-chariot-unintegrated-grants-api
- collection_type: postman
  name: Chariot FDX Accounts verificationRequests API
  slug: postman-chariot-verificationrequests-api
- collection_type: open
  name: Chariot FDX Accounts API
  slug: open-chariot-accounts-api
- collection_type: open
  name: Chariot FDX Accounts Authorization Tokens API
  slug: open-chariot-authorization-tokens-api
- collection_type: open
  name: Chariot FDX Accounts Connects API
  slug: open-chariot-connects-api
- collection_type: open
  name: Chariot FDX Accounts Contact API
  slug: open-chariot-contact-api
- collection_type: open
  name: Chariot FDX Accounts Customers API
  slug: open-chariot-customers-api
- collection_type: open
  name: Chariot FDX Accounts Deposits API
  slug: open-chariot-deposits-api
- collection_type: open
  name: Chariot FDX Accounts Disbursements API
  slug: open-chariot-disbursements-api
- collection_type: open
  name: Chariot FDX Accounts Donations API
  slug: open-chariot-donations-api
- collection_type: open
  name: Chariot FDX Accounts Donor Accounts API
  slug: open-chariot-donor-accounts-api
- collection_type: open
  name: Chariot FDX Accounts Donor Advised Funds API
  slug: open-chariot-donor-advised-funds-api
- collection_type: open
  name: Chariot FDX Accounts Event Subscriptions API
  slug: open-chariot-event-subscriptions-api
- collection_type: open
  name: Chariot FDX Accounts Events API
  slug: open-chariot-events-api
- collection_type: open
  name: Chariot FDX Accounts Financial Accounts API
  slug: open-chariot-financial-accounts-api
- collection_type: open
  name: Chariot FDX Accounts Giving Pools API
  slug: open-chariot-giving-pools-api
- collection_type: open
  name: Chariot FDX Accounts Grant Requests API
  slug: open-chariot-grant-requests-api
- collection_type: open
  name: Chariot FDX Accounts Grants API
  slug: open-chariot-grants-api
- collection_type: open
  name: Chariot FDX Accounts Inbound Transfers API
  slug: open-chariot-inboundtransfers-api
- collection_type: open
  name: Chariot FDX Accounts Mailbox API
  slug: open-chariot-mailbox-api
- collection_type: open
  name: Chariot FDX Accounts Nonprofit Addresses API
  slug: open-chariot-nonprofitaddresses-api
- collection_type: open
  name: Chariot FDX Accounts Nonprofit Contacts API
  slug: open-chariot-nonprofitcontacts-api
- collection_type: open
  name: Chariot FDX Accounts Organizations API
  slug: open-chariot-organizations-api
- collection_type: open
  name: Chariot FDX Accounts Payment Sources API
  slug: open-chariot-paymentsources-api
- collection_type: open
  name: Chariot FDX Accounts Programs API
  slug: open-chariot-programs-api
- collection_type: open
  name: Chariot FDX Accounts Properties API
  slug: open-chariot-properties-api
- collection_type: open
  name: Chariot FDX Accounts Recurring Grants API
  slug: open-chariot-recurring-grants-api
- collection_type: open
  name: Chariot FDX Accounts Statements API
  slug: open-chariot-statements-api
- collection_type: open
  name: Chariot FDX Accounts Transactions API
  slug: open-chariot-transactions-api
- collection_type: open
  name: Chariot FDX Accounts Unintegrated Grants API
  slug: open-chariot-unintegrated-grants-api
- collection_type: open
  name: Chariot FDX Accounts Verification Requests API
  slug: open-chariot-verificationrequests-api
common:
- group: commercial
  href: https://artifacts.apis.io/chariot/plans/chariot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chariot-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.givechariot.com/
- group: other
  href: https://artifacts.apis.io/chariot/capabilities/chariot-capability-edges.yml
  title: Chariot Business Capability Map
  type: CapabilityMap
  url: capabilities/chariot-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/chariot/overlays/chariot-fdx-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/chariot-fdx-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/chariot/overview
- group: commercial
  href: https://artifacts.apis.io/chariot/terms/chariot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chariot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chariot/privacy/chariot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chariot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chariot/eligibility/chariot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chariot-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chariot/ai-preferences/chariot-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chariot-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chariot/data-license/chariot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chariot-data-license.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.givechariot.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.givechariot.com/chariot-documentation
- group: docs
  title: ''
  type: APIReference
  url: https://docs.givechariot.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.givechariot.com/guides
- group: operate
  title: ''
  type: Support
  url: https://help.givechariot.com/
- group: company
  title: ''
  type: Blog
  url: https://www.givechariot.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/chariot-giving
- group: commercial
  title: ''
  type: Pricing
  url: https://www.givechariot.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.givechariot.com/signup
- group: start
  title: ''
  type: Login
  url: https://dashboard.givechariot.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.givechariot.com/legal-nonprofit
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.givechariot.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.givechariot.com
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.givechariot.com/changelog
- group: build
  title: ''
  type: Postman
  url: https://raw.githubusercontent.com/chariot-giving/chariot-openapi/main/postman/collections/Chariot%20API.json
- group: auth
  href: https://artifacts.apis.io/chariot/authentication/chariot-authentication.yml
  title: ''
  type: Authentication
  url: authentication/chariot-authentication.yml
- group: auth
  href: https://artifacts.apis.io/chariot/scopes/chariot-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/chariot-scopes.yml
- group: auth
  href: https://artifacts.apis.io/chariot/security/chariot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chariot-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/chariot/agentic-access/chariot-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/chariot-agentic-access.yml
- group: build
  href: https://artifacts.apis.io/chariot/packages/chariot-packages.yml
  title: ''
  type: Packages
  url: packages/chariot-packages.yml
- group: build
  href: https://artifacts.apis.io/chariot/packages/chariot-packages.yml
  title: ''
  type: SDKs
  url: packages/chariot-packages.yml
- group: agent
  href: https://artifacts.apis.io/chariot/well-known/chariot-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chariot-well-known.yml
- group: agent
  href: https://artifacts.apis.io/chariot/mcp/chariot-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/chariot-mcp.yml
- group: agent
  href: https://artifacts.apis.io/chariot/llms/chariot-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chariot-llms.txt
- group: design
  href: https://artifacts.apis.io/chariot/conformance/chariot-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chariot-conformance.yml
- group: design
  href: https://artifacts.apis.io/chariot/errors/chariot-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/chariot-problem-types.yml
- group: design
  href: https://artifacts.apis.io/chariot/lifecycle/chariot-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chariot-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chariot/conventions/chariot-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chariot-conventions.yml
- group: design
  href: https://artifacts.apis.io/chariot/conventions/chariot-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/chariot-conventions.yml
- group: operate
  href: https://artifacts.apis.io/chariot/changelog/chariot-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chariot-changelog.yml
- group: design
  href: https://artifacts.apis.io/chariot/asyncapi/chariot-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/chariot-webhooks.yml
- group: design
  href: https://artifacts.apis.io/chariot/data-model/chariot-data-model.yml
  title: ''
  type: DataModel
  url: data-model/chariot-data-model.yml
- group: start
  href: https://artifacts.apis.io/chariot/sandbox/chariot-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/chariot-sandbox.yml
- group: design
  href: https://artifacts.apis.io/chariot/components/chariot-components.yml
  title: ''
  type: Components
  url: components/chariot-components.yml
- group: agent
  href: https://artifacts.apis.io/chariot/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: Chariot is the leading payments platform for charitable giving, best known for DAFpay — the first donor-advised fund (DAF) payment option, named one of TIME's Best Inventions of 2025. Its REST API lets nonprofits, fundraising platforms, and grantmakers connect donor-advised funds, accept DAF donations through the embeddable Chariot Connect flow, move grant money via disbursements and inbound transfers, subscribe to webhook events, and read connected bank-account data through a Financial Data Exchange (FDX) v6 open-banking API. Chariot is building financial infrastructure for the multi-hundred-billion-dollar donor-advised fund market, the fastest-growing segment of philanthropy.
finops:
- has_sources: true
  method: derived
  name: Chariot Finops
  primary_unit: ''
  service_category: ''
  slug: chariot-finops
  template: true
image: https://givechariot.com/api/media/file/daf-giving-simplified-1200x630.png
layout: provider
mcp_servers:
- description: 'Chariot publishes a hosted MCP server over its documentation surface (Fern/Mintlify-style docs MCP) for AI clients such as Claude Code and Cursor. It exposes the Chariot docs and API reference as MCP '
  name: Chariot MCP Server
  slug: chariot-docs
modified: '2026-07-18'
name: Chariot
nav: Providers
network: true
overview: 'Chariot publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Accounts API, Authorization Tokens API, Connects API, and 26 more. Tagged areas include Payments, Donor-Advised Funds, Charitable Giving, Non-Profit, and Fintech.


  The Chariot catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Chariot''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 38 more developer resources.'
plans:
- name: Chariot Plans Pricing
  plan_count: 0
  slug: chariot-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: Chariot API Rules
  rule_count: 75
  severity_counts:
    error: 56
    hint: 0
    info: 8
    warn: 11
  slug: chariot-rules
scopes:
- name: Chariot Scopes
  scope_count: 4
  slug: chariot-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: strong
  composite: 55.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 20.4
      score: 29.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.83
  coverage:
    artifact_dirs: 43
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 61.9
    developer_ergonomics: 76.2
    discoverability: 71.7
    operational_transparency: 38.1
  previous_composite: 55.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 17.2
      total: 29
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 29.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/chariot/chariot-2026-07-25T205102.png
security:
- kind: authentication
  name: Chariot Authentication
  slug: chariot-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Chariot Domain Security
  slug: chariot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Accept a DAF donation with Chariot Connect
  slug: chariot-accept-daf-donation
  url: https://artifacts.apis.io/chariot/skills/chariot-accept-daf-donation.md
- name: Create and approve a disbursement
  slug: chariot-create-disbursement
  url: https://artifacts.apis.io/chariot/skills/chariot-create-disbursement.md
- name: Subscribe to Chariot webhooks
  slug: chariot-subscribe-events
  url: https://artifacts.apis.io/chariot/skills/chariot-subscribe-events.md
slug: chariot
tags:
- Payments
- Donor-Advised Funds
- Charitable Giving
- Non-Profit
- Fintech
- DAFpay
- Grants
- Disbursements
- Open Banking
- FDX
- Webhook
- Company
website: https://www.givechariot.com/
---
