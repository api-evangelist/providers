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
  - scopes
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: paginated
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
  score: 29.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 50
  human_in_the_loop: 1
  name: Altruist Agentic Access
  operation_count: 114
  slug: altruist-agentic-access
  summary_line: 114 operations · 50 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: OAuth 2.0 authorization-code API giving partners full access to Altruist custody data — accounts, households, positions, transactions, and cost basis — for advisor tools, reporting, and reconciliation
  name: Altruist Open API
  slug: altruist-open-api
- description: OAuth 2.0 password-grant API for account onboarding, funding, transfers, contacts, households, bank-link, user management, and time-weighted return performance reporting.
  name: Altruist Realtime API
  slug: altruist-realtime-api
- baseURL: https://integrations.altruist.com
  baseurl_source: contract
  description: ACAT transfer operations for managed brokerage accounts
  name: Altruist ACAT Transfers API
  phrasing_intents:
  - id: listAcatTransfers
    intent: List ACAT transfers for an account
    question: What ACAT transfers have been made into a managed brokerage account?
  - id: initiateAcatTransfer
    intent: Start an inbound ACAT transfer
    question: How do I move securities into a managed brokerage account with an ACAT?
  - id: resendAcatConfirmation
    intent: Resend an ACAT approval email
    question: The client never got the ACAT approval email; can I send it again?
  - id: getAcatTransfer
    intent: Get an ACAT transfer
    question: What is the status of a specific ACAT transfer?
  - id: cancelAcatTransfer
    intent: Cancel a pending ACAT transfer
    question: Can I cancel an ACAT transfer that is still waiting for approval?
  phrasing_ops: 5
  slug: altruist-acat-transfers-api
- baseURL: https://integrations.altruist.com
  baseurl_source: contract
  description: Account management
  name: Altruist Account API
  phrasing_intents:
  - id: getAccount
    intent: Get a financial account
    question: What are the details of one financial account?
  - id: updateAccount
    intent: Archive or unarchive a financial account
    question: How do I archive an account that is no longer used?
  - id: listAccounts
    intent: List financial accounts in an organization
    question: Which financial accounts does my organization hold?
  phrasing_ops: 3
  slug: altruist-account-api
- baseURL: https://integrations.altruist.com
  baseurl_source: contract
  description: Account data and operations
  name: Altruist Account Balance API
  phrasing_intents:
  - id: getAggregatedTransactions
    intent: Paginate aggregated retirement transactions
    question: Can I page through aggregated IRA transactions for a household?
  - id: getMmaSettings
    intent: Get Money Movement Authorization settings for an account
    question: Is Money Movement Authorization turned on for an account?
  - id: getCashSummary
    intent: Get the cash balance summary for an account
    question: What is the available cash balance and pending transactions for an account?
  - id: getAggregatedTransactions_1
    intent: Get aggregated retirement transactions for a tax year
    question: How much did a client contribute to retirement accounts this year?
  phrasing_ops: 4
  slug: altruist-account-balance-api
- baseURL: https://integrations.altruist.com
  baseurl_source: contract
  description: Multi-account draft bundle management
  name: Altruist Account Draft Bundles API
  phrasing_intents:
  - id: associateDraftToBundle
    intent: Move a draft into an account draft bundle
    question: How do I move a draft that already exists into a bundle?
  - id: removeDraftFromBundle
    intent: Remove a draft from an account draft bundle
    question: How do I take a draft out of a bundle?
  - id: updateDraftInBundle
    intent: Update a draft inside an account draft bundle
    question: How do I edit an account draft that is already in a bundle?
  - id: listBundles
    intent: List account draft bundles
    question: Which bundles of account drafts exist for a household?
  - id: createBundle
    intent: Create a bundle of account drafts
    question: How do I group several account drafts into one bundle?
  - id: listDraftsInBundle
    intent: List drafts in an account draft bundle
    question: Which individual account drafts are in a bundle?
  - id: createDraftInBundle
    intent: Add a draft to an account draft bundle
    question: How do I add a new account draft to an existing bundle?
  - id: getBundle
    intent: Get an account draft bundle
    question: What drafts are in a specific bundle?
  phrasing_ops: 10
  slug: altruist-account-draft-bundles-api
- baseURL: https://integrations.altruist.com
  baseurl_source: contract
  description: Account Group Management
  name: Altruist Account Group API
  phrasing_intents:
  - id: getAccountGroups
    intent: List account groups
    question: Which account groups exist in my organization?
  - id: createAccountGroup
    intent: Create an account group
    question: How do I create a new account group (rep code) for my organization?
  - id: getAccountGroup
    intent: Get an account group
    question: What code and label does a specific account group have?
  phrasing_ops: 3
  slug: altruist-account-group-api
- baseURL: https://integrations.altruist.com
  baseurl_source: contract
  description: Account portfolio management
  name: Altruist Account Portfolios API
  phrasing_intents:
  - id: getAccountPortfolio
    intent: Get an account's portfolio
    question: What holdings and allocation does a household account currently have?
  - id: deleteAccountPortfolio
    intent: Delete an account portfolio
    question: How do I remove a portfolio from an account?
  - id: assignAccountPortfolio
    intent: Assign a portfolio to an account
    question: How do I assign a portfolio to a household account?
  phrasing_ops: 3
  slug: altruist-account-portfolios-api
- baseURL: https://openapi.altruist.com/altruist-open-api/
  baseurl_source: declared
  description: The accounts API from Altruist — 2 operation(s) for accounts.
  name: Altruist Accounts API
  phrasing_intents:
  - id: listAccounts
    intent: List a household's accounts (v1)
    question: Which account IDs belong to a household, using the v1 endpoint?
  - id: listAccountsV2
    intent: List a household's accounts (v2)
    question: How do I get all account IDs for a household with the v2 endpoint?
  phrasing_ops: 2
  slug: altruist-accounts-api
- baseURL: https://integrations.altruist.com
  baseurl_source: contract
  description: Bank link operations for full brokerage accounts
  name: Altruist Bank Links API
  phrasing_intents:
  - id: listBankLinks
    intent: List active bank links on a brokerage account
    question: Which funding accounts are linked to a brokerage account?
  - id: createBankLink
    intent: Link a funding account to a brokerage account
    question: How do I link a funding account to a brokerage account?
  - id: listBankLinksByFundingAccount
    intent: List bank links for a funding account
    question: Which brokerage accounts hold a given funding account?
  - id: getBankLink
    intent: Get a bank link
    question: What are the details of one bank link?
  - id: deleteBankLink
    intent: Unlink a funding account from a brokerage account
    question: How do I unlink a funding account from a brokerage account?
  phrasing_ops: 5
  slug: altruist-bank-links-api
- baseURL: https://integrations.altruist.com
  baseurl_source: contract
  description: Cash set aside (liquidation) operations for brokerage accounts
  name: Altruist Cash Set Aside API
  phrasing_intents:
  - id: listCashSetAsides
    intent: List cash set aside requests
    question: Which cash set aside requests have been made on a brokerage account?
  - id: createCashSetAside
    intent: Set aside cash for a future date
    question: How do I set aside cash from a brokerage account for a future date?
  - id: validateCashSetAside
    intent: Preview a cash set aside without creating it
    question: Can I see what a cash set aside would do to the account before I create it?
  - id: getCashSetAside
    intent: Get a cash set aside request
    question: What are the details of a specific cash set aside request?
  - id: cancelCashSetAside
    intent: Cancel a pending cash set aside
    question: How do I cancel a cash set aside request that hasn't happened yet?
  phrasing_ops: 5
  slug: altruist-cash-set-aside-api
- baseURL: https://integrations.altruist.com
  baseurl_source: contract
  description: Cash management settings for brokerage accounts
  name: Altruist Cash Settings API
  phrasing_intents:
  - id: getAccountCashSettings
    intent: Get cash management settings for a brokerage account
    question: What cash management settings are configured for a brokerage account?
  phrasing_ops: 1
  slug: altruist-cash-settings-api
- baseURL: https://integrations.altruist.com
  baseurl_source: contract
  description: Cash transfer operations between funding and brokerage accounts
  name: Altruist Cash Transfers API
  phrasing_intents:
  - id: listCashTransfers
    intent: List cash transfers on an account
    question: Which cash transfers have moved money into or out of an account?
  - id: createCashTransfer
    intent: Move money between accounts
    question: How do I move money from a funding account into a brokerage account?
  - id: cancelCashTransfer
    intent: Cancel a pending cash transfer
    question: Can I cancel a cash transfer that hasn't moved yet?
  phrasing_ops: 3
  slug: altruist-cash-transfers-api
- baseURL: https://integrations.altruist.com
  baseurl_source: contract
  description: Client Agreement management for account drafts
  name: Altruist Client Agreement API
  phrasing_intents:
  - id: getClientAgreementDetails
    intent: Get the client agreement for an account draft
    question: What does the client agreement look like for an account draft?
  - id: updateClientAgreement
    intent: Replace the client agreement on an account draft
    question: How do I upload a new client agreement to an account draft?
  - id: deleteClientAgreement
    intent: Remove the client agreement from an account draft
    question: Can I delete the client agreement from an account draft?
  - id: downloadClientAgreementFile
    intent: Download the client agreement file
    question: Can I download the client agreement file for an account draft?
  phrasing_ops: 4
  slug: altruist-client-agreement-api
- baseURL: https://integrations.altruist.com
  baseurl_source: contract
  description: IRA contribution limit operations
  name: Altruist Contribution Limits API
  phrasing_intents:
  - id: getContributionLimits
    intent: Get IRA contribution limits for an account
    question: What is the maximum IRA contribution I can make for a household account?
  - id: getContributionLimitForYear
    intent: Get one IRA contribution limit for a tax year
    question: What is the IRA contribution limit for a specific tax year?
  phrasing_ops: 2
  slug: altruist-contribution-limits-api
- baseURL: https://openapi.altruist.com/altruist-open-api/
  baseurl_source: declared
  description: The cost-basis API from Altruist — 2 operation(s) for cost-basis.
  name: Altruist Cost Basis API
  phrasing_intents:
  - id: listCostBasis
    intent: Get the most recent cost basis for an account
    question: What is the most recent cost basis for each position in an account?
  - id: listCostBasisV2
    intent: Get the most recent cost basis for an account (v2)
    question: Can I get an account's cost basis using the v2 endpoint?
  phrasing_ops: 2
  slug: altruist-cost-basis-api
- baseURL: https://openapi.altruist.com/altruist-open-api/
  baseurl_source: declared
  description: The data-feed API from Altruist — 2 operation(s) for data-feed.
  name: Altruist Data Feed API
  phrasing_intents:
  - id: enableDataFeed
    intent: Enable a data feed for a partner
    question: How do I turn on a data feed for my partner?
  - id: getDataFeeds
    intent: List data feeds for a partner
    question: Which data feeds are available to my partner?
  - id: getDataFeedById
    intent: Check a data feed's status
    question: Is a specific data feed enabled for my partner?
  - id: disableDataFeedById
    intent: Disable a data feed
    question: How do I stop a data feed from my partner?
  phrasing_ops: 4
  slug: altruist-data-feed-api
- baseURL: https://integrations.altruist.com
  baseurl_source: contract
  description: Beneficiary management for account drafts within bundles
  name: Altruist Draft Beneficiaries API
  phrasing_intents:
  - id: getBeneficiary
    intent: Get one beneficiary on an account draft
    question: What are the details of a single beneficiary on an account draft?
  - id: updateBeneficiary
    intent: Replace a beneficiary on an account draft
    question: How do I fully replace an existing beneficiary on an account draft?
  - id: deleteBeneficiary
    intent: Remove one beneficiary from an account draft
    question: How do I remove a single beneficiary from an account draft?
  - id: listBeneficiaries
    intent: List beneficiaries on an account draft
    question: Which beneficiaries are set up on an account draft in a bundle?
  - id: createBeneficiary
    intent: Add a beneficiary to an account draft
    question: How do I add a beneficiary to an account draft in a bundle?
  - id: batchDeleteBeneficiaries
    intent: Remove several beneficiaries from an account draft
    question: Can I delete multiple beneficiaries from an account draft in one request?
  - id: setAllocations
    intent: Set beneficiary allocation percentages on a draft
    question: How do I set allocation percentages for beneficiaries on an account draft?
  phrasing_ops: 7
  slug: altruist-draft-beneficiaries-api
- baseURL: https://integrations.altruist.com
  baseurl_source: contract
  description: Funding accounts from voided checks used for transfers
  name: Altruist Funding Accounts API
  phrasing_intents:
  - id: getFundingAccount
    intent: Get a funding account
    question: What details are on a funding account?
  - id: updateFundingAccount
    intent: Update a funding account
    question: Can I change a funding account's details?
  - id: getAllFundingAccounts
    intent: List a user's funding accounts
    question: Which funding accounts does a user have?
  - id: createFundingAccount
    intent: Create a funding account
    question: How do I add a funding account for a user?
  phrasing_ops: 4
  slug: altruist-funding-accounts-api
- baseURL: https://integrations.altruist.com
  baseurl_source: contract
  description: Brokerage accounts eligible to receive ACH funding
  name: Altruist Funding Eligible Accounts API
  phrasing_intents:
  - id: listFundingEligibleAccounts
    intent: List brokerage accounts eligible for ACH funding
    question: Which of a client's brokerage accounts can receive ACH funding?
  phrasing_ops: 1
  slug: altruist-funding-eligible-accounts-api
- baseURL: https://openapi.altruist.com/altruist-open-api/
  baseurl_source: declared
  description: The historical-data-feed API from Altruist — 1 operation(s) for historical-data-feed.
  name: Altruist Historical Data Feed API
  phrasing_intents:
  - id: requestHistoricalDataFile
    intent: Request a historical data file for reps
    question: How do I get historical data for my reps?
  phrasing_ops: 1
  slug: altruist-historical-data-feed-api
- baseURL: https://integrations.altruist.com
  baseurl_source: contract
  description: Accounts assigned to a household
  name: Altruist Household Accounts API
  phrasing_intents:
  - id: listHouseholdAccounts
    intent: List accounts assigned to a household
    question: Which bank and investment accounts belong to a household?
  - id: assignAccountToHousehold
    intent: Assign an account to a household
    question: How do I add a client's bank account to their household?
  - id: unassignAccount
    intent: Remove an account from a household
    question: How do I take an account out of a household without deleting it?
  phrasing_ops: 3
  slug: altruist-household-accounts-api
- baseURL: https://integrations.altruist.com
  baseurl_source: contract
  description: Household management
  name: Altruist Household API
  phrasing_intents:
  - id: getAllHouseholdsByOrgId
    intent: List households in an organization
    question: Which households exist in my organization?
  - id: createHousehold
    intent: Create a household
    question: How do I add a new household to an organization?
  - id: getHouseholdById
    intent: Get a household
    question: How do I look up one household by id?
  - id: deleteHousehold
    intent: Delete a household
    question: How do I delete a household?
  - id: updateHousehold
    intent: Rename a household
    question: How do I rename an existing household?
  phrasing_ops: 5
  slug: altruist-household-api
- baseURL: https://integrations.altruist.com
  baseurl_source: contract
  description: Household contact management
  name: Altruist Household Contact API
  phrasing_intents:
  - id: getHouseholdContacts
    intent: List a household's contacts
    question: Who are the people on a household's contact list?
  - id: createHouseholdContact
    intent: Add a contact to a household
    question: How do I add a new person to a household's contact list?
  - id: getHouseholdContact
    intent: Get one household contact
    question: How do I look up a single contact on a household?
  phrasing_ops: 3
  slug: altruist-household-contact-api
- baseURL: https://openapi.altruist.com/altruist-open-api/
  baseurl_source: declared
  description: The households API from Altruist — 2 operation(s) for households.
  name: Altruist Households API
  phrasing_intents:
  - id: listHouseholds
    intent: List households the current user belongs to
    question: Which households is the current user a member of?
  - id: listHouseholdsV2
    intent: List households (v2)
    question: Is there a v2 endpoint for listing my households?
  phrasing_ops: 2
  slug: altruist-households-api
- baseURL: https://integrations.altruist.com
  baseurl_source: contract
  description: Time weighted returns and performance analytics
  name: Altruist Performance Analytics API
  phrasing_intents:
  - id: getTimeWeightedReturnsForResourceGroup
    intent: Get time-weighted returns for several resources
    question: How do I get time-weighted returns for a group of accounts or portfolios?
  phrasing_ops: 1
  slug: altruist-performance-analytics-api
- baseURL: https://integrations.altruist.com
  baseurl_source: contract
  description: Plaid bank linking operations
  name: Altruist Plaid API
  phrasing_intents:
  - id: createPlaidFundingAccount
    intent: Link a bank account to a user
    question: How do I connect a customer's bank account to their funding account?
  - id: createLinkToken
    intent: Get a token to start a bank link
    question: How do I start a Plaid Link session for a user?
  phrasing_ops: 2
  slug: altruist-plaid-api
- baseURL: https://integrations.altruist.com
  baseurl_source: contract
  description: Firm-level points of contact for an organization
  name: Altruist Point of Contact API
  phrasing_intents:
  - id: getPointsOfContact
    intent: List points of contact
    question: Who are the points of contact for my organization?
  phrasing_ops: 1
  slug: altruist-point-of-contact-api
- baseURL: https://integrations.altruist.com
  baseurl_source: contract
  description: Portfolio management
  name: Altruist Portfolios API
  phrasing_intents:
  - id: getPortfolios
    intent: List portfolios in an organization
    question: Which portfolios exist in my organization?
  - id: getPortfolio
    intent: Get a portfolio
    question: What are the details of one portfolio?
  - id: getWeightedModelsForPortfolio
    intent: List models weighted in a portfolio
    question: Which models are weighted in a portfolio?
  - id: getModel
    intent: Get a model
    question: What are the settings of a specific model?
  - id: getSecurities
    intent: List securities in a model
    question: Which securities make up a model?
  - id: getPortfolios_1
    intent: List marketplace portfolios
    question: Which model portfolios are available in the marketplace for my org?
  phrasing_ops: 6
  slug: altruist-portfolios-api
- baseURL: https://openapi.altruist.com/altruist-open-api/
  baseurl_source: declared
  description: The positions API from Altruist — 2 operation(s) for positions.
  name: Altruist Positions API
  phrasing_intents:
  - id: listPositions
    intent: Get the most recent positions for an account
    question: What positions does a brokerage account hold right now?
  - id: listPositionsV2
    intent: Get an account's latest positions (v2)
    question: Which v2 endpoint returns an account's most recent positions?
  phrasing_ops: 2
  slug: altruist-positions-api
- baseURL: https://integrations.altruist.com
  baseurl_source: contract
  description: Recurring ACH transfer scheduling for brokerage accounts
  name: Altruist Scheduled Transfers API
  phrasing_intents:
  - id: listScheduledTransfers
    intent: List scheduled transfers
    question: Which ACH deposits or withdrawals are scheduled for a brokerage account?
  - id: createScheduledTransfer
    intent: Schedule an ACH deposit or withdrawal
    question: How do I set up a recurring ACH deposit into a brokerage account?
  - id: cancelScheduledTransfer
    intent: Cancel a scheduled transfer
    question: How do I stop a recurring ACH transfer that hasn't run yet?
  phrasing_ops: 3
  slug: altruist-scheduled-transfers-api
- baseURL: https://openapi.altruist.com/altruist-open-api/
  baseurl_source: declared
  description: The transactions API from Altruist — 1 operation(s) for transactions.
  name: Altruist Transactions API
  phrasing_intents:
  - id: listTransactionsForRangeV2
    intent: Get transaction data for a date range
    question: Can I pull a month's worth of transactions for an account?
  phrasing_ops: 1
  slug: altruist-transactions-api
- baseURL: https://integrations.altruist.com
  baseurl_source: contract
  description: Transfer management for account drafts
  name: Altruist Transfers API
  phrasing_intents:
  - id: getTransferById
    intent: Get a transfer on an account draft
    question: What is the status of one transfer on an account draft?
  - id: updateTransfer
    intent: Update a transfer on an account draft
    question: How do I change the status of a transfer on an account draft?
  - id: deleteTransfer
    intent: Delete a transfer on an account draft
    question: How do I remove a transfer from an account draft?
  - id: getAllTransfers
    intent: List transfers on an account draft
    question: What transfers are on a household's account draft?
  - id: createTransfer
    intent: Create a transfer on an account draft
    question: How do I move money into a household's account draft?
  phrasing_ops: 5
  slug: altruist-transfers-api
- baseURL: https://integrations.altruist.com
  baseurl_source: contract
  description: Trusted contact management
  name: Altruist Trusted Contact API
  phrasing_intents:
  - id: getTrustedContact
    intent: Get a household's trusted contact
    question: Who is the trusted contact on a household's draft account?
  - id: updateTrustedContact
    intent: Set or change a household's trusted contact
    question: How do I add or change the trusted contact on a draft account?
  - id: deleteTrustedContact
    intent: Remove a household's trusted contact
    question: How do I remove the trusted contact from a draft account?
  phrasing_ops: 3
  slug: altruist-trusted-contact-api
- baseURL: https://integrations.altruist.com
  baseurl_source: contract
  description: User creation for records referenced by account drafts (e.g. minors, employers)
  name: Altruist User API
  phrasing_intents:
  - id: createUser
    intent: Create a minor or employer user
    question: How do I create a minor user record for an account draft?
  phrasing_ops: 1
  slug: altruist-user-api
- baseURL: https://integrations.altruist.com
  baseurl_source: contract
  description: Account opening and management
  name: Altruist User Invitation API
  phrasing_intents:
  - id: getInviteStatus
    intent: Check whether a user has been invited
    question: Has a user been invited to an organization yet?
  - id: createInvite
    intent: Invite a user to an organization
    question: How do I invite a new advisor to my organization?
  - id: getInvite
    intent: Get an invitation
    question: What are the details of a specific invitation?
  phrasing_ops: 3
  slug: altruist-user-invitation-api
- baseURL: https://integrations.altruist.com
  baseurl_source: contract
  description: User profile management
  name: Altruist User Profile API
  phrasing_intents:
  - id: getUserProfileByUserId
    intent: Get a user's profile
    question: What does a user's profile look like, including their address and employment?
  - id: updateUserProfile
    intent: Update a user's profile
    question: How do I update a client's name or phone number in their profile?
  phrasing_ops: 2
  slug: altruist-user-profile-api
- baseURL: https://integrations.altruist.com
  baseurl_source: declared
  description: Verification endpoints for the @PreRelease annotation. Not a public API.
  name: Altruist Demo Pre-Release API
  phrasing_intents:
  - id: alwaysOn
    intent: Check the pre-release demo server
    question: Is the pre-release demo server up?
  phrasing_ops: 1
  slug: altruist-demo-pre-release-api
- baseURL: https://integrations.altruist.com
  baseurl_source: declared
  description: Health check
  name: Altruist Health API
  phrasing_intents:
  - id: getHealth
    intent: Check the service health
    question: Is the service up and responding?
  phrasing_ops: 1
  slug: altruist-health-api
artifact_total: 136
common:
- group: agent
  href: https://artifacts.apis.io/altruist/agentic-access/altruist-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/altruist-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/altruist/finops/altruist-finops.yml
  title: ''
  type: FinOps
  url: finops/altruist-finops.yml
- group: design
  href: https://artifacts.apis.io/altruist/rules/altruist-rules.yml
  title: ''
  type: Spectral
  url: rules/altruist-rules.yml
- group: design
  href: https://artifacts.apis.io/altruist/json-ld/altruist-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/altruist-context.jsonld
- group: design
  href: https://artifacts.apis.io/altruist/vocabulary/altruist-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/altruist-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/altruist/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/altruist/data-model/altruist-data-model.yml
  title: ''
  type: DataModel
  url: data-model/altruist-data-model.yml
- group: design
  href: https://artifacts.apis.io/altruist/errors/altruist-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/altruist-problem-types.yml
- group: other
  href: https://artifacts.apis.io/altruist/overlays/altruist-acat-transfers-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/altruist-acat-transfers-api-phrasing-overlay.yaml
- group: other
  href: https://artifacts.apis.io/altruist/hosts/altruist-hosts.yml
  title: ''
  type: Hosts
  url: hosts/altruist-hosts.yml
- group: build
  href: https://artifacts.apis.io/altruist/integrations/altruist-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/altruist-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/altruist/vendors/altruist-vendors.yml
  title: ''
  type: Vendors
  url: vendors/altruist-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://altruist.com/news/series-e/
- group: other
  href: https://artifacts.apis.io/altruist/capabilities/altruist-capability-edges.yml
  title: Altruist Business Capability Map
  type: CapabilityMap
  url: capabilities/altruist-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/altruist/plans/altruist-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/altruist-plans-pricing.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://altruist.com/feed/
- group: company
  title: ''
  type: Website
  url: https://altruist.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.altruist.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.altruist.com/docs/overview
- group: docs
  title: ''
  type: APIReference
  url: https://developer.altruist.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.altruist.com/docs/getting-started-with-open-api
- group: auth
  href: https://artifacts.apis.io/altruist/authentication/altruist-authentication.yml
  title: ''
  type: Authentication
  url: authentication/altruist-authentication.yml
- group: auth
  href: https://artifacts.apis.io/altruist/scopes/altruist-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/altruist-scopes.yml
- group: design
  href: https://artifacts.apis.io/altruist/errors/altruist-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/altruist-error-codes.yml
- group: design
  href: https://artifacts.apis.io/altruist/lifecycle/altruist-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/altruist-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.altruist.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.altruist.com/docs/deprecation-policy
- group: design
  href: https://artifacts.apis.io/altruist/conventions/altruist-conventions.yml
  title: ''
  type: Conventions
  url: conventions/altruist-conventions.yml
- group: design
  href: https://artifacts.apis.io/altruist/conformance/altruist-conformance.yml
  title: ''
  type: Conformance
  url: conformance/altruist-conformance.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.altruist.com/
- group: auth
  href: https://artifacts.apis.io/altruist/security/altruist-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/altruist-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/altruist/security/altruist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/altruist-domain-security.yml
- group: auth
  title: ''
  type: Security
  url: https://altruist.com/legal/security/
- group: start
  href: https://artifacts.apis.io/altruist/sandbox/altruist-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/altruist-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/altruist/well-known/altruist-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/altruist-well-known.yml
- group: agent
  href: https://artifacts.apis.io/altruist/mcp/altruist-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/altruist-mcp.yml
- group: agent
  href: https://artifacts.apis.io/altruist/llms/altruist-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/altruist-llms.txt
- group: operate
  title: ''
  type: Support
  url: https://developer.altruist.com/docs/support-policy
- group: company
  title: ''
  type: Blog
  url: https://altruist.com/engineering-blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://hazel.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.altruist.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://altruist.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://altruist.com/legal/privacy-policy/
- group: build
  title: ''
  type: Integrations
  url: https://altruist.com/integrations/
- group: commercial
  href: https://artifacts.apis.io/altruist/terms/altruist-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/altruist-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/altruist/privacy/altruist-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/altruist-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/altruist/deprecation/altruist-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/altruist-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/altruist/compliance/altruist-compliance.yml
  title: ''
  type: Attestations
  url: compliance/altruist-compliance.yml
- group: other
  href: https://artifacts.apis.io/altruist/eligibility/altruist-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/altruist-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/altruist/ai-preferences/altruist-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/altruist-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/altruist/data-license/altruist-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/altruist-data-license.yml
created: '2026-07-17'
description: Altruist is a modern, vertically integrated RIA custodian and technology platform for independent financial advisors. It combines self-clearing custody infrastructure with software for digital account opening, fractional model-based trading, rebalancing, tax management, fee billing, and performance reporting in a single workspace. Altruist runs a developer program with an OAuth 2.0 Open API (accounts, households, positions, transactions, cost basis), a Realtime API (account onboarding, funding, transfers, contacts, bank-link, time-weighted return), and custodial flat-file (SFTP) data feeds, so advisor tools and fintech partners such as Orion, Tamarac, Black Diamond, and Advyzon can integrate directly with the custodian. Backed by ICONIQ Capital and Insight Partners.
finops:
- has_sources: true
  method: derived
  name: Altruist Finops
  primary_unit: seat
  service_category: ''
  slug: altruist-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/altruist.png
json_schemas:
- name: AcatTransferV1
  property_count: 8
  slug: altruist-acat-transfer-v1
- name: AccountCashSettingsV1
  property_count: 8
  slug: altruist-account-cash-settings-v1
- name: AccountDetailV1
  property_count: 12
  slug: altruist-account-detail-v1
- name: AccountGroupV1
  property_count: 4
  slug: altruist-account-group-v1
- name: AccountPortfolioAssignmentV1
  property_count: 2
  slug: altruist-account-portfolio-assignment-v1
- name: AccountSummaryV1
  property_count: 9
  slug: altruist-account-summary-v1
- name: AccountUpdateRequestV1
  property_count: 1
  slug: altruist-account-update-request-v1
- name: Accounts
  property_count: 2
  slug: altruist-accounts
- name: AggregatedTxnInfoV1
  property_count: 16
  slug: altruist-aggregated-txn-info-v1
- name: BankLinkListV1
  property_count: 1
  slug: altruist-bank-link-list-v1
- name: BankLinkV1
  property_count: 4
  slug: altruist-bank-link-v1
- name: BatchDeleteBeneficiariesRequestV1
  property_count: 1
  slug: altruist-batch-delete-beneficiaries-request-v1
- name: BeneficiaryV1
  property_count: 18
  slug: altruist-beneficiary-v1
- name: BundleV1Request
  property_count: 3
  slug: altruist-bundle-v1-request
- name: CashBalanceV1
  property_count: 11
  slug: altruist-cash-balance-v1
- name: CashSetAsidePageResponse
  property_count: 2
  slug: altruist-cash-set-aside-page-response
- name: CashSetAsideV1
  property_count: 11
  slug: altruist-cash-set-aside-v1
- name: CashSetAsideValidationRequestV1
  property_count: 3
  slug: altruist-cash-set-aside-validation-request-v1
- name: CashSetAsideValidationV1
  property_count: 9
  slug: altruist-cash-set-aside-validation-v1
- name: CashTransferResponseV1
  property_count: 4
  slug: altruist-cash-transfer-response-v1
- name: ClientAgreementV1
  property_count: 5
  slug: altruist-client-agreement-v1
- name: ContactV1
  property_count: 9
  slug: altruist-contact-v1
- name: ContributionLimitV1
  property_count: 2
  slug: altruist-contribution-limit-v1
- name: CostBasis
  property_count: 2
  slug: altruist-cost-basis
- name: CreateBankLinkRequestV1
  property_count: 1
  slug: altruist-create-bank-link-request-v1
- name: CreateBeneficiaryRequestV1
  property_count: 13
  slug: altruist-create-beneficiary-request-v1
- name: CreateCashSetAsideRequestV1
  property_count: 4
  slug: altruist-create-cash-set-aside-request-v1
- name: CreateCashTransferRequestV1
  property_count: 5
  slug: altruist-create-cash-transfer-request-v1
- name: CreatePlaidFundingAccountRequestV1
  property_count: 2
  slug: altruist-create-plaid-funding-account-request-v1
- name: CreatePlaidLinkTokenRequestV1
  property_count: 1
  slug: altruist-create-plaid-link-token-request-v1
- name: CreateScheduledTransferRequestV1
  property_count: 9
  slug: altruist-create-scheduled-transfer-request-v1
- name: CreateUserRequestV1
  property_count: 8
  slug: altruist-create-user-request-v1
- name: CustodialAccountDraftV1
  property_count: 12
  slug: altruist-custodial-account-draft-v1
- name: DataFeedRequestBody
  property_count: 1
  slug: altruist-data-feed-request-body
- name: DataFeed
  property_count: 5
  slug: altruist-data-feed
- name: FundingAccountV1
  property_count: 11
  slug: altruist-funding-account-v1
- name: GetContributionLimitsResponseV1
  property_count: 1
  slug: altruist-get-contribution-limits-response-v1
- name: HistoricalDataFeedRequestBody
  property_count: 1
  slug: altruist-historical-data-feed-request-body
- name: HouseholdAccountAddRequestV1
  property_count: 2
  slug: altruist-household-account-add-request-v1
- name: HouseholdInputV1
  property_count: 1
  slug: altruist-household-input-v1
- name: HouseholdV1
  property_count: 5
  slug: altruist-household-v1
- name: Households
  property_count: 1
  slug: altruist-households
- name: InvitedUserStatusResponseV1
  property_count: 3
  slug: altruist-invited-user-status-response-v1
- name: JointWrosAccountDraftV1
  property_count: 11
  slug: altruist-joint-wros-account-draft-v1
- name: MinorRetirementAccountDraftV1
  property_count: 11
  slug: altruist-minor-retirement-account-draft-v1
- name: MmaSettingsV1
  property_count: 3
  slug: altruist-mma-settings-v1
- name: ModelV1
  property_count: 7
  slug: altruist-model-v1
- name: PageResponseAcatTransferV1
  property_count: 4
  slug: altruist-page-response-acat-transfer-v1
- name: PageResponseAccountGroupV1
  property_count: 4
  slug: altruist-page-response-account-group-v1
- name: PageResponseAccountSummaryV1
  property_count: 4
  slug: altruist-page-response-account-summary-v1
- name: PageResponseAggregatedTxnInfoV1
  property_count: 4
  slug: altruist-page-response-aggregated-txn-info-v1
- name: PageResponseBankLinkV1
  property_count: 4
  slug: altruist-page-response-bank-link-v1
- name: PageResponseBeneficiaryV1
  property_count: 4
  slug: altruist-page-response-beneficiary-v1
- name: PageResponseCashTransferV1
  property_count: 4
  slug: altruist-page-response-cash-transfer-v1
- name: PageResponseContactV1
  property_count: 4
  slug: altruist-page-response-contact-v1
- name: PageResponseFundingAccountV1
  property_count: 4
  slug: altruist-page-response-funding-account-v1
- name: PageResponseHouseholdV1
  property_count: 4
  slug: altruist-page-response-household-v1
- name: PageResponsePortfolioV1
  property_count: 4
  slug: altruist-page-response-portfolio-v1
- name: PageResponseScheduledTransferV1
  property_count: 4
  slug: altruist-page-response-scheduled-transfer-v1
- name: PageResponseTransferV1
  property_count: 4
  slug: altruist-page-response-transfer-v1
- name: PageResponseWeightedModelV1
  property_count: 4
  slug: altruist-page-response-weighted-model-v1
- name: PageResponseWeightedSecurityV1
  property_count: 4
  slug: altruist-page-response-weighted-security-v1
- name: PageableAccountSummaryV1
  property_count: 8
  slug: altruist-pageable-account-summary-v1
- name: PageablePointOfContactV1
  property_count: 8
  slug: altruist-pageable-point-of-contact-v1
- name: Pagination
  property_count: 3
  slug: altruist-pagination
- name: PlaidLinkTokenResponseV1
  property_count: 1
  slug: altruist-plaid-link-token-response-v1
- name: PortfolioV1
  property_count: 13
  slug: altruist-portfolio-v1
- name: Positions
  property_count: 2
  slug: altruist-positions
- name: ScheduledTransferIdV1
  property_count: 2
  slug: altruist-scheduled-transfer-id-v1
- name: ScheduledTransferV1
  property_count: 14
  slug: altruist-scheduled-transfer-v1
- name: SetBeneficiaryAllocationsRequestV1
  property_count: 1
  slug: altruist-set-beneficiary-allocations-request-v1
- name: SimpleIraAccountDraftV1
  property_count: 14
  slug: altruist-simple-ira-account-draft-v1
- name: Solo401kAccountDraftV1
  property_count: 13
  slug: altruist-solo401k-account-draft-v1
- name: TimeWeightedReturnsResourceGroupRequestV1
  property_count: 4
  slug: altruist-time-weighted-returns-resource-group-request-v1
- name: TimeWeightedReturnsResourceGroupResponseV1
  property_count: 1
  slug: altruist-time-weighted-returns-resource-group-response-v1
- name: Transactions
  property_count: 2
  slug: altruist-transactions
- name: TransferV1
  property_count: 8
  slug: altruist-transfer-v1
- name: TrustedContactV1
  property_count: 4
  slug: altruist-trusted-contact-v1
- name: UpdateBeneficiaryRequestV1
  property_count: 13
  slug: altruist-update-beneficiary-request-v1
- name: UserInviteRequestV1
  property_count: 3
  slug: altruist-user-invite-request-v1
- name: UserInviteResponseV1
  property_count: 4
  slug: altruist-user-invite-response-v1
- name: UserProfileV1
  property_count: 22
  slug: altruist-user-profile-v1
- name: UserV1
  property_count: 3
  slug: altruist-user-v1
jsonld:
- class_count: 119
  name: Altruist Context
  property_count: 293
  slug: altruist-context
layout: provider
modified: '2026-10-06'
name: Altruist
nav: Providers
network: true
overview: 'Altruist publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 39 APIs, including ACAT Transfers API, Account API, Account Balance API, and 36 more. Tagged areas include Company, Fintech, Custody, Wealth Management, and Financial Advisors.


  The Altruist catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Altruist''s developer surface includes documentation, API reference, getting-started guide, authentication, sandbox, support, engineering blog, and 44 more developer resources.'
plans:
- name: Altruist Plans Pricing
  plan_count: 4
  slug: altruist-plans-pricing
- name: Altruist Price Estimates
  plan_count: 0
  slug: altruist-price-estimates
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Altruist API Rules
  rule_count: 59
  severity_counts:
    error: 37
    hint: 0
    info: 2
    warn: 20
  slug: altruist-rules
scopes:
- name: Altruist Scopes
  scope_count: 1
  slug: altruist-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: exemplar
  composite: 68.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.63
      facet: regulatory
      mean: 15.1
      score: 39.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.58
  coverage:
    artifact_dirs: 46
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 35.6
    contract_quality: 71.7
    developer_ergonomics: 64.5
    discoverability: 80.4
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 68.6
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 37
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 39.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/altruist/altruist-2026-07-25T195845.png
security:
- kind: authentication
  name: Altruist Authentication
  slug: altruist-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Altruist Domain Security
  slug: altruist-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Altruist Trust Center
  slug: altruist-trust-center
  summary_line: SOC 2
skill_count: 4
skills:
- name: altruist-cash-transfer-create-and-list
  slug: altruist-cash-transfer-create-and-list
  url: https://artifacts.apis.io/altruist/skills/altruist-cash-transfer-create-and-list.md
- name: altruist-create-and-retrieve-funding-account
  slug: altruist-create-and-retrieve-funding-account
  url: https://artifacts.apis.io/altruist/skills/altruist-create-and-retrieve-funding-account.md
- name: altruist-create-and-retrieve-transfer
  slug: altruist-create-and-retrieve-transfer
  url: https://artifacts.apis.io/altruist/skills/altruist-create-and-retrieve-transfer.md
- name: altruist-create-bundle-with-drafts
  slug: altruist-create-bundle-with-drafts
  url: https://artifacts.apis.io/altruist/skills/altruist-create-bundle-with-drafts.md
slug: altruist
tags:
- Company
- Fintech
- Custody
- Wealth Management
- Financial Advisors
- RIA
- Investing
- OAuth
- Authentication
website: https://altruist.com/
---
