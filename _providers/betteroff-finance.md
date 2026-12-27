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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: partial
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 63.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 153
  human_in_the_loop: 1
  name: betteroff-finance Agentic Access
  operation_count: 248
  slug: betteroff-finance-agentic-access
  summary_line: 248 operations · 153 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The accounting API from betteroff-finance — 2 operation(s) for accounting.
  name: betteroff-finance Accounting API
  phrasing_intents:
  - id: getAccountingStatus
    intent: Check the accounting sync status
    question: Is my accounting data in sync?
  - id: postAccountingRetry
    intent: Retry the accounting sync
    question: How do I force a retry of the accounting sync?
  phrasing_ops: 2
  slug: betteroff-finance-accounting-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The accounts API from betteroff-finance — 10 operation(s) for accounts.
  name: betteroff-finance Accounts API
  phrasing_intents:
  - id: getAccounts
    intent: List my accounts
    question: Which accounts do I have set up?
  - id: postAccounts
    intent: Create an account
    question: How do I add a new account?
  - id: patchAccountsReorder
    intent: Reorder my accounts
    question: How do I change the order my accounts appear?
  - id: patchAccountsId
    intent: Update an account
    question: How do I rename or hide an account?
  - id: deleteAccountsId
    intent: Delete an account
    question: How do I remove an account?
  - id: getAccountsIdFundingConfig
    intent: Get an account's funding config
    question: What funding configuration does an account have?
  - id: postAccountsIdFundingLinkAuthIntent
    intent: Start a funding link auth for an account
    question: How do I start a funding link authorization for an account?
  - id: postAccountsIdFundingLinkComplete
    intent: Complete a funding link authorization
    question: How do I finish a funding link authorization with a customer ID?
  phrasing_ops: 13
  slug: betteroff-finance-accounts-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The action-requests API from betteroff-finance — 2 operation(s) for action-requests.
  name: betteroff-finance Action Requests API
  phrasing_intents:
  - id: postActionRequestsIdApprove
    intent: Approve an action request
    question: How do I approve an action request from a customer?
  - id: postActionRequestsIdCancel
    intent: Cancel an action request
    question: Can I cancel an action request a customer submitted?
  phrasing_ops: 2
  slug: betteroff-finance-action-requests-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The analytics API from betteroff-finance — 1 operation(s) for analytics.
  name: betteroff-finance Analytics API
  phrasing_intents:
  - id: getAnalyticsConversions
    intent: Get conversion analytics
    question: What are the conversion analytics for my account?
  phrasing_ops: 1
  slug: betteroff-finance-analytics-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The billing API from betteroff-finance — 10 operation(s) for billing.
  name: betteroff-finance Billing API
  phrasing_intents:
  - id: getBillingDetails
    intent: Get my billing details
    question: What is my current billing address and payment method?
  - id: getBillingCheckoutStatus
    intent: Check the status of my billing checkout
    question: Is my billing checkout still pending or has it succeeded?
  - id: postBillingCheckout
    intent: Start a billing checkout
    question: How do I start a billing checkout for a new subscription tier?
  - id: postBillingAssistantBoost
    intent: Pay for an assistant boost
    question: How do I pay for an assistant boost?
  - id: postBillingTaxes
    intent: Pay taxes for a tax year
    question: How do I pay taxes for a given tax year?
  - id: postBillingCancelIntent
    intent: Cancel my subscription
    question: How do I cancel my subscription?
  - id: postBillingPause
    intent: Pause billing
    question: How do I pause billing?
  - id: getBillingPortal
    intent: Open the billing portal
    question: Where can I manage my billing and subscription?
  phrasing_ops: 10
  slug: betteroff-finance-billing-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The categories API from betteroff-finance — 4 operation(s) for categories.
  name: betteroff-finance Categories API
  phrasing_intents:
  - id: getCategories
    intent: List transaction categories
    question: What categories are set up for transaction tagging?
  - id: postCategories
    intent: Create a transaction category
    question: How do I add a new category like Utilities?
  - id: postCategoriesAssign
    intent: Tag a transaction with a category
    question: How do I tag a transaction with an existing category?
  - id: patchCategoriesId
    intent: Rename or recolor a category
    question: Can I rename an existing category?
  - id: deleteCategoriesId
    intent: Delete a transaction category
    question: How do I delete a category I no longer use?
  - id: postCategoriesMerge
    intent: Merge two transaction categories
    question: How do I merge two similar categories into one?
  phrasing_ops: 6
  slug: betteroff-finance-categories-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The category-rules API from betteroff-finance — 1 operation(s) for category-rules.
  name: betteroff-finance Category Rules API
  phrasing_intents:
  - id: postCategoryRulesRemove
    intent: Remove a category rule
    question: How do I delete a rule that categorizes my transactions?
  phrasing_ops: 1
  slug: betteroff-finance-category-rules-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The chat API from betteroff-finance — 9 operation(s) for chat.
  name: betteroff-finance Chat API
  phrasing_intents:
  - id: postChatBrowserOverview
    intent: Get a browser overview for chat
    question: Can I get a browser overview of the chat conversation?
  - id: postChat
    intent: Send a chat message
    question: How do I send a message to the chat?
  - id: getChatUsage
    intent: Get chat usage statistics
    question: How much chat usage have I had?
  - id: getChatConsentSummary
    intent: Get chat consent summary
    question: What consent summary does the chat have?
  - id: getChatConversations
    intent: List chat conversations
    question: Which chat conversations do I have?
  - id: getChatConversationsId
    intent: Get a chat conversation
    question: How do I read one chat conversation?
  - id: patchChatConversationsId
    intent: Rename a chat conversation
    question: How do I rename a chat conversation?
  - id: deleteChatConversationsId
    intent: Delete a chat conversation
    question: How do I delete a chat conversation?
  phrasing_ops: 11
  slug: betteroff-finance-chat-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The checklist API from betteroff-finance — 10 operation(s) for checklist.
  name: betteroff-finance Checklist API
  phrasing_intents:
  - id: getChecklistOpportunityDocuments
    intent: List documents needed for a checklist opportunity
    question: What documents are required for a checklist opportunity?
  - id: postChecklistOpportunityDocuments
    intent: Upload a document for a checklist opportunity
    question: How do I upload a document for a checklist opportunity?
  - id: getChecklistOpportunityDocumentsId
    intent: Get one checklist opportunity document
    question: Can I fetch a single checklist opportunity document by id?
  - id: deleteChecklistOpportunityDocumentsId
    intent: Delete a checklist opportunity document
    question: How do I remove a checklist opportunity document?
  - id: getChecklistOpportunitiesIdHistory
    intent: Get the history of a checklist opportunity
    question: What has changed on a checklist opportunity over time?
  - id: postChecklistOpportunities
    intent: Create a checklist opportunity
    question: How do I create a checklist opportunity for a year?
  - id: postChecklistRetirement
    intent: Create a retirement checklist
    question: How do I create a retirement checklist for an account?
  - id: postChecklistItems
    intent: Update a checklist item
    question: How do I mark a checklist item as done?
  phrasing_ops: 12
  slug: betteroff-finance-checklist-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The connections API from betteroff-finance — 12 operation(s) for connections.
  name: betteroff-finance Connections API
  phrasing_intents:
  - id: getConnectionsResult
    intent: Get the result of a connection attempt
    question: What did the user's connection attempt return?
  - id: patchConnectionsId
    intent: Rename a connection
    question: Can I change the nickname of an existing connection?
  - id: deleteConnectionsId
    intent: Delete a connection
    question: How do I disconnect a user's connection?
  - id: postConnectionsExitReason
    intent: Report why a connection was exited
    question: How do I log why a user disconnected?
  - id: postConnectionsEvents
    intent: Send a connection event
    question: Can I report a connection event like a link session error?
  - id: postConnectionsIdDelete
    intent: Delete a connection by posting
    question: Is there a POST endpoint to delete a connection?
  - id: postConnectionsIdRefresh
    intent: Refresh a connection
    question: How do I refresh a user's connection?
  - id: postConnectionsStart
    intent: Start a connection
    question: How do I start a connection for a user?
  phrasing_ops: 13
  slug: betteroff-finance-connections-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The corrections API from betteroff-finance — 3 operation(s) for corrections.
  name: betteroff-finance Corrections API
  phrasing_intents:
  - id: postCorrectionsIdApply
    intent: Apply a correction
    question: How do I apply a correction to a transaction?
  - id: postCorrectionsIdUndo
    intent: Undo a correction
    question: How do I reverse a correction I applied by mistake?
  - id: postCorrectionsIdDecline
    intent: Decline a correction
    question: How do I decline a correction that was proposed?
  phrasing_ops: 3
  slug: betteroff-finance-corrections-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The export API from betteroff-finance — 8 operation(s) for export.
  name: betteroff-finance Export API
  phrasing_intents:
  - id: getExportAccount
    intent: Get the export account
    question: Which account is set up for data exports?
  - id: getExportFullBackup
    intent: Download a full data backup
    question: Can I download a complete backup of my exported data?
  - id: getExportTaxReport
    intent: Get a tax report for a year
    question: Can I export my tax report for a given year?
  - id: getExportSnapshots
    intent: List data snapshots for export
    question: What snapshots are available for export?
  - id: getExportAccountStatement
    intent: Export an account statement
    question: Can I export a statement for one account?
  - id: getExportSpendingReport
    intent: Export a spending report
    question: Can I export a spending report for a period?
  - id: getExportBillCalendar
    intent: Export the bill calendar
    question: Can I export my upcoming bills as a calendar?
  - id: getExportPortfolioPerformance
    intent: Export portfolio performance
    question: Can I export how my portfolio has performed?
  phrasing_ops: 8
  slug: betteroff-finance-export-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The feedback API from betteroff-finance — 1 operation(s) for feedback.
  name: betteroff-finance Feedback API
  phrasing_intents:
  - id: postFeedback
    intent: Send product feedback
    question: How do I send feedback about the BetterOff product?
  phrasing_ops: 1
  slug: betteroff-finance-feedback-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The holdings API from betteroff-finance — 3 operation(s) for holdings.
  name: betteroff-finance Holdings API
  phrasing_intents:
  - id: patchHoldingsManualId
    intent: Edit a manually added holding
    question: Can I change the cost basis of a holding I added myself?
  - id: deleteHoldingsManualId
    intent: Delete a manually added holding
    question: How do I remove a holding I added manually?
  - id: postHoldingsManual
    intent: Add a manually entered holding
    question: How do I add a stock I hold outside my brokerage?
  - id: postHoldingsIdOpeningBasis
    intent: Set a holding's opening cost basis
    question: How do I set the cost basis for a holding I already added?
  phrasing_ops: 4
  slug: betteroff-finance-holdings-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The household API from betteroff-finance — 7 operation(s) for household.
  name: betteroff-finance Household API
  phrasing_intents:
  - id: getHouseholdInvitationsId
    intent: Get a household invitation
    question: What is the status of a household invitation I sent?
  - id: postHouseholdInvitationsIdAccept
    intent: Accept a household invitation
    question: How do I accept a household invitation?
  - id: getHouseholdSuccession
    intent: Get household succession details
    question: Who is the successor of my household?
  - id: postHouseholdSuccession
    intent: Set or confirm household succession
    question: How do I name a successor for my household?
  - id: getHousehold
    intent: Get my household
    question: What is my household's name and members?
  - id: postHouseholdInvitations
    intent: Invite someone to a household
    question: How do I invite a family member to my household?
  - id: postHouseholdInvitationsIdCancel
    intent: Cancel a household invitation
    question: How do I withdraw a household invitation?
  - id: deleteHouseholdMembersId
    intent: Remove a household member
    question: How do I remove someone from my household?
  phrasing_ops: 8
  slug: betteroff-finance-household-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The imessage API from betteroff-finance — 2 operation(s) for imessage.
  name: betteroff-finance Imessage API
  phrasing_intents:
  - id: getImessageLink
    intent: Get the iMessage link
    question: How do I get the iMessage link for a contact?
  - id: postImessageLink
    intent: Send an iMessage link to a phone number
    question: How do I send an iMessage link to a contact's phone number?
  - id: deleteImessageLink
    intent: Delete the iMessage link
    question: How do I remove the iMessage link?
  - id: getImessageHistory
    intent: Get iMessage history
    question: What iMessages have been sent to a contact?
  phrasing_ops: 4
  slug: betteroff-finance-imessage-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The imports API from betteroff-finance — 3 operation(s) for imports.
  name: betteroff-finance Imports API
  phrasing_intents:
  - id: getImportsDestinations
    intent: List destinations for data imports
    question: Which destinations can I import data into?
  - id: getImports
    intent: List data imports
    question: What data imports have I run?
  - id: postImports
    intent: Import a CSV file into an account
    question: How do I import a CSV of transactions into an account?
  - id: postImportsIdUndo
    intent: Undo an import
    question: How do I undo an import I just ran?
  phrasing_ops: 4
  slug: betteroff-finance-imports-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The investing API from betteroff-finance — 48 operation(s) for investing.
  name: betteroff-finance Investing API
  phrasing_intents:
  - id: getInvestingAttestation
    intent: Get the investing attestation
    question: What attestation do I need to start investing?
  - id: postInvestingAttestation
    intent: Submit an investing attestation
    question: How do I submit my investing attestation?
  - id: getInvestingDecibelAccountStream
    intent: Stream Decibel account activity
    question: Can I stream Decibel account activity for an owner?
  - id: getInvestingHyperliquidAccountEvents
    intent: Get Hyperliquid account events
    question: What events have happened on my Hyperliquid account?
  - id: getInvestingVaultsfyiPositions
    intent: Get vaultsfyi positions
    question: What positions do I hold in vaultsfyi?
  - id: getInvestingVaultsfyiContext
    intent: Get vaultsfyi context
    question: What context does vaultsfyi need to make predictions?
  - id: getInvestingPredictionCatalogue
    intent: List investing prediction models
    question: Which prediction models are available for investing?
  - id: getInvestingPredictionRules
    intent: Get investing prediction rules
    question: What rules govern investing predictions?
  phrasing_ops: 49
  slug: betteroff-finance-investing-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The markets API from betteroff-finance — 2 operation(s) for markets.
  name: betteroff-finance Markets API
  phrasing_intents:
  - id: getMarketsCatalogue
    intent: List all markets
    question: Which markets are available for trading?
  - id: getMarketsPerps
    intent: List perpetual markets
    question: Which markets offer perpetual contracts?
  phrasing_ops: 2
  slug: betteroff-finance-markets-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The money API from betteroff-finance — 9 operation(s) for money.
  name: betteroff-finance Money API
  phrasing_intents:
  - id: getMoneyActivity
    intent: List money activity
    question: What transactions have been recorded in my money activity?
  - id: postMoneyConnect
    intent: Connect a money account
    question: How do I connect a bank account to my money account?
  - id: postMoneyDisconnect
    intent: Disconnect a money account
    question: How do I disconnect a bank account from my money account?
  - id: postMoneyTransfers
    intent: Transfer money between accounts
    question: How do I send money from one account to another?
  - id: postMoneyRequestsIdApprove
    intent: Approve a money request
    question: How do I approve a pending money request?
  - id: postMoneyRules
    intent: Create a recurring money rule
    question: How do I set up a recurring transfer on a schedule?
  - id: postMoneyRulesIdStop
    intent: Stop a recurring money rule
    question: How do I stop a recurring money rule?
  - id: postMoneyOperations
    intent: Record a money operation
    question: How do I record a money operation against a wallet?
  phrasing_ops: 9
  slug: betteroff-finance-money-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The observations API from betteroff-finance — 4 operation(s) for observations.
  name: betteroff-finance Observations API
  phrasing_intents:
  - id: postObservationsDismiss
    intent: Dismiss observations
    question: How do I dismiss a list of observations?
  - id: postObservationsRestore
    intent: Restore dismissed observations
    question: Can I undo the dismissal of observations?
  - id: postObservationsSnooze
    intent: Snooze observations
    question: How do I snooze observations for later?
  - id: postObservationsRate
    intent: Rate observations
    question: How do I rate observations as helpful or not?
  phrasing_ops: 4
  slug: betteroff-finance-observations-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The onboarding API from betteroff-finance — 5 operation(s) for onboarding.
  name: betteroff-finance Onboarding API
  phrasing_intents:
  - id: postOnboardingWelcomeHoldings
    intent: Save welcome screen holdings
    question: How do I save the holdings a user picked on the onboarding welcome screen?
  - id: postOnboardingWelcomeSkip
    intent: Skip the onboarding welcome screen
    question: How do I skip the onboarding welcome screen?
  - id: postOnboardingBankPick
    intent: Pick a bank for onboarding
    question: How do I choose a bank for onboarding?
  - id: postOnboardingHeardAbout
    intent: Record how a user heard about us
    question: How do I record the source a user said they heard about us from?
  - id: postOnboardingSetupChecklistHide
    intent: Hide the onboarding setup checklist
    question: How do I hide the onboarding setup checklist?
  phrasing_ops: 5
  slug: betteroff-finance-onboarding-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The outbound-webhooks API from betteroff-finance — 6 operation(s) for outbound-webhooks.
  name: betteroff-finance Outbound Webhooks API
  phrasing_intents:
  - id: getOutboundWebhooksEndpoints
    intent: List outbound webhook endpoints
    question: Which webhook endpoints are configured to receive BetterOff events?
  - id: postOutboundWebhooksEndpoints
    intent: Add an outbound webhook endpoint
    question: How do I send BetterOff events to my own server by webhook?
  - id: deleteOutboundWebhooksEndpointsId
    intent: Delete an outbound webhook endpoint
    question: How do I stop a webhook endpoint from receiving events?
  - id: postOutboundWebhooksEndpointsIdTest
    intent: Send a test event to a webhook endpoint
    question: Can I send a test event to a webhook endpoint to check it works?
  - id: getOutboundWebhooksEndpointsIdDeliveries
    intent: List deliveries to a webhook endpoint
    question: Which events has a webhook endpoint already received?
  - id: postOutboundWebhooksEndpointsIdDeliveriesDeliveryIdRedeliver
    intent: Redeliver a webhook delivery
    question: Can I resend a webhook delivery that failed?
  - id: postOutboundWebhooksEndpointsIdEnable
    intent: Enable a webhook endpoint
    question: How do I turn an outbound webhook endpoint back on?
  phrasing_ops: 7
  slug: betteroff-finance-outbound-webhooks-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The recurring API from betteroff-finance — 5 operation(s) for recurring.
  name: betteroff-finance Recurring API
  phrasing_intents:
  - id: postRecurringClassify
    intent: Classify recurring transactions
    question: How do I mark a recurring transaction as a specific classification?
  - id: postRecurringMerge
    intent: Merge recurring transactions
    question: How do I combine several recurring transactions into one?
  - id: postRecurringSplit
    intent: Split recurring transactions
    question: How do I break up a recurring transaction into several?
  - id: postRecurringArchive
    intent: Archive recurring transactions
    question: How do I archive recurring transactions?
  - id: postRecurringUnarchive
    intent: Restore archived recurring transactions
    question: How do I bring archived recurring transactions back?
  phrasing_ops: 5
  slug: betteroff-finance-recurring-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The referral API from betteroff-finance — 2 operation(s) for referral.
  name: betteroff-finance Referral API
  phrasing_intents:
  - id: getReferral
    intent: Get my referral link
    question: What is my referral link?
  - id: getReferralStats
    intent: Get my referral stats
    question: How many people have I referred?
  phrasing_ops: 2
  slug: betteroff-finance-referral-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The search API from betteroff-finance — 1 operation(s) for search.
  name: betteroff-finance Search API
  phrasing_intents:
  - id: getSearch
    intent: Search the BetterOff database
    question: How do I search the BetterOff database for a phrase?
  phrasing_ops: 1
  slug: betteroff-finance-search-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The settings API from betteroff-finance — 13 operation(s) for settings.
  name: betteroff-finance Settings API
  phrasing_intents:
  - id: patchSettingsTradingPasskey
    intent: Set the trading passkey
    question: How do I change my trading passkey?
  - id: patchSettingsPrivacyConsent
    intent: Turn on or off product analytics and AI processing
    question: Can I opt out of product analytics?
  - id: deleteSettingsSecurityDeleteAccount
    intent: Permanently delete my account
    question: How do I permanently delete my account?
  - id: postSettingsSecurityCancelDeletion
    intent: Cancel a pending account deletion
    question: Can I stop a pending account deletion?
  - id: getSettingsContactEmail
    intent: Get my account contact email
    question: What email address is on my account?
  - id: postSettingsContactEmail
    intent: Set my account contact email
    question: How do I change the email address on my account?
  - id: deleteSettingsContactEmail
    intent: Remove my account contact email
    question: Can I clear the contact email from my account?
  - id: getSettingsContactEmailBillingEmail
    intent: Get my billing email
    question: What billing email is linked to my account?
  phrasing_ops: 16
  slug: betteroff-finance-settings-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The solana API from betteroff-finance — 2 operation(s) for solana.
  name: betteroff-finance Solana API
  phrasing_intents:
  - id: getSolanaSignature
    intent: Get a Solana transaction signature
    question: What is the signature of a Solana transaction?
  - id: postSolanaWalletSync
    intent: Sync a Solana wallet
    question: How do I sync a Solana wallet with BetterOff?
  phrasing_ops: 2
  slug: betteroff-finance-solana-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The taxes API from betteroff-finance — 2 operation(s) for taxes.
  name: betteroff-finance Taxes API
  phrasing_intents:
  - id: postTaxesBasis
    intent: Report a security sale's cost basis
    question: How do I report the cost basis of a stock I sold for taxes?
  - id: postTaxesBrokerStatements
    intent: Upload a broker statement for taxes
    question: How do I upload a brokerage statement for tax reporting?
  phrasing_ops: 2
  slug: betteroff-finance-taxes-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The tools API from betteroff-finance — 30 operation(s) for tools.
  name: betteroff-finance Tools API
  phrasing_intents:
  - id: betteroff_search_markets
    intent: Search FX, Hyperliquid and prediction markets
    question: How do I find Hyperliquid spot and perpetual markets?
  - id: betteroff_get_overview
    intent: Get a household financial overview
    question: What is my latest stored net worth and account coverage?
  - id: betteroff_get_setup_status
    intent: Check what is left to set up
    question: What is still missing to finish setting up?
  - id: betteroff_list_accounts
    intent: List connected accounts and balances
    question: Which accounts are connected and what are their balances?
  - id: betteroff_get_net_worth_history
    intent: Get net worth over time
    question: How has my net worth changed over time?
  - id: betteroff_explain_net_worth_change
    intent: Explain a net worth change
    question: What caused my net worth to go up or down between two dates?
  - id: betteroff_search_transactions
    intent: Search transactions
    question: How much did I spend at a merchant in a category?
  - id: betteroff_analyze_spending
    intent: Analyze spending by category or merchant
    question: Where did my money go this month?
  phrasing_ops: 30
  slug: betteroff-finance-tools-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The transactions API from betteroff-finance — 7 operation(s) for transactions.
  name: betteroff-finance Transactions API
  phrasing_intents:
  - id: getTransactions
    intent: List transactions
    question: How do I see all my transactions in Betteroff?
  - id: patchTransactionsId
    intent: Edit a transaction
    question: Can I change the category or notes on a transaction?
  - id: deleteTransactionsId
    intent: Delete a transaction
    question: How do I remove a transaction I entered by mistake?
  - id: postTransactionsCategoryUndo
    intent: Undo a transaction category
    question: How do I undo the category a rule applied to several transactions?
  - id: getTransactionsIdSplits
    intent: List a transaction's splits
    question: How do I see how a split transaction was divided?
  - id: postTransactionsIdSplits
    intent: Split a transaction
    question: How do I split a single transaction into parts?
  - id: deleteTransactionsIdSplits
    intent: Remove a transaction's splits
    question: How do I remove the splits from a transaction?
  - id: postTransactionsBulkDelete
    intent: Delete several transactions at once
    question: Can I delete many transactions in one request?
  phrasing_ops: 10
  slug: betteroff-finance-transactions-api
- baseURL: https://api.betteroff.finance
  baseurl_source: declared
  description: The ux API from betteroff-finance — 1 operation(s) for ux.
  name: betteroff-finance UX API
  phrasing_intents:
  - id: postUxEvents
    intent: Send a UX event for a user action
    question: How do I record a user's action or error in the product?
  phrasing_ops: 1
  slug: betteroff-finance-ux-api
artifact_total: 43
common:
- group: other
  href: https://artifacts.apis.io/betteroff-finance/capabilities/betteroff-finance-capability-edges.yml
  title: betteroff-finance Business Capability Map
  type: CapabilityMap
  url: capabilities/betteroff-finance-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/betteroff-finance/mcp/betteroff-finance-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/betteroff-finance-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/betteroff-finance/agentic-access/betteroff-finance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/betteroff-finance-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/betteroff-finance/rate-limits/betteroff-finance-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/betteroff-finance-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/betteroff-finance/plans/betteroff-finance-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/betteroff-finance-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/betteroff-finance/rules/betteroff-finance-rules.yml
  title: ''
  type: Spectral
  url: rules/betteroff-finance-rules.yml
- group: design
  href: https://artifacts.apis.io/betteroff-finance/json-ld/betteroff-finance-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/betteroff-finance-context.jsonld
- group: design
  href: https://artifacts.apis.io/betteroff-finance/vocabulary/betteroff-finance-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/betteroff-finance-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/betteroff-finance/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/betteroff-finance/data-model/betteroff-finance-data-model.yml
  title: ''
  type: DataModel
  url: data-model/betteroff-finance-data-model.yml
- group: design
  href: https://artifacts.apis.io/betteroff-finance/conventions/betteroff-finance-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/betteroff-finance-conventions.yml
- group: design
  href: https://artifacts.apis.io/betteroff-finance/conventions/betteroff-finance-conventions.yml
  title: ''
  type: Conventions
  url: conventions/betteroff-finance-conventions.yml
- group: auth
  href: https://artifacts.apis.io/betteroff-finance/authentication/betteroff-finance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/betteroff-finance-authentication.yml
- group: auth
  href: https://artifacts.apis.io/betteroff-finance/scopes/betteroff-finance-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/betteroff-finance-scopes.yml
- group: design
  href: https://artifacts.apis.io/betteroff-finance/lifecycle/betteroff-finance-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/betteroff-finance-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/betteroff-finance/errors/betteroff-finance-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/betteroff-finance-problem-types.yml
- group: design
  href: https://artifacts.apis.io/betteroff-finance/conformance/betteroff-finance-conformance.yml
  title: ''
  type: Conformance
  url: conformance/betteroff-finance-conformance.yml
- group: agent
  href: https://artifacts.apis.io/betteroff-finance/llms/betteroff-finance-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/betteroff-finance-llms.txt
- group: auth
  href: https://artifacts.apis.io/betteroff-finance/well-known/betteroff-finance-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/betteroff-finance-security.txt
- group: auth
  href: https://artifacts.apis.io/betteroff-finance/well-known/betteroff-finance-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/betteroff-finance-app-security.txt
- group: agent
  href: https://artifacts.apis.io/betteroff-finance/well-known/betteroff-finance-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/betteroff-finance-well-known.yml
- group: other
  href: https://artifacts.apis.io/betteroff-finance/hosts/betteroff-finance-hosts.yml
  title: ''
  type: Hosts
  url: hosts/betteroff-finance-hosts.yml
- group: other
  href: https://artifacts.apis.io/betteroff-finance/vendors/betteroff-finance-vendors.yml
  title: ''
  type: Vendors
  url: vendors/betteroff-finance-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://betteroff.finance/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://betteroff.finance/legal/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://betteroff.finance/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://betteroff.finance/press
- group: start
  title: ''
  type: DeveloperPortal
  url: https://betteroff.finance/developers
- group: auth
  href: https://artifacts.apis.io/betteroff-finance/security/betteroff-finance-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/betteroff-finance-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/betteroff-finance/security/betteroff-finance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/betteroff-finance-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://betteroff.finance/
- group: docs
  title: ''
  type: Documentation
  url: https://betteroff.finance/developers.md
- group: docs
  title: ''
  type: APIReference
  url: https://betteroff.finance/developers.md
- group: start
  title: ''
  type: GettingStarted
  url: https://betteroff.finance/agents.md
- group: commercial
  title: ''
  type: Pricing
  url: https://betteroff.finance/pricing.md
- group: company
  title: ''
  type: Blog
  url: https://betteroff.finance/updates.md
- group: commercial
  href: https://artifacts.apis.io/betteroff-finance/terms/betteroff-finance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/betteroff-finance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/betteroff-finance/privacy/betteroff-finance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/betteroff-finance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/betteroff-finance/eligibility/betteroff-finance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/betteroff-finance-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/betteroff-finance/ai-preferences/betteroff-finance-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/betteroff-finance-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/betteroff-finance/data-license/betteroff-finance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/betteroff-finance-data-license.yml
created: '2026-10-29'
description: BetterOff is a financial platform that aggregates data from banks, brokerages, wallets, and exchanges, providing users with a unified view of their net worth. It offers read‑only connections for data aggregation, AI‑driven personal finance insights, and a beta API for developers to access financial data securely. The service includes free and paid plans, supports crypto and traditional assets, and emphasizes security with signed webhooks and token‑scoped access.
finops:
- has_sources: true
  method: derived
  name: betteroff-finance Finops
  primary_unit: subscription
  service_category: ''
  slug: betteroff-finance-finops
  template: false
image: https://betteroff.finance/brandkit/favicon-512.png
jsonld:
- class_count: 2
  name: Betteroff Finance Context
  property_count: 14
  slug: betteroff-finance-context
layout: provider
modified: '2026-10-29'
name: betteroff-finance
nav: Providers
network: true
overview: 'betteroff-finance publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 32 APIs, including Accounting API, Accounts API, Action Requests API, and 29 more. Tagged areas include Company, Finance, Fintech, and Personal Finance.


  The betteroff-finance catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  betteroff-finance''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, engineering blog, and 35 more developer resources.'
plans:
- name: betteroff-finance Plans Pricing
  plan_count: 2
  slug: betteroff-finance-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 2
  name: betteroff-finance Rate Limits
  slug: betteroff-finance-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: betteroff-finance API Rules
  rule_count: 53
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 8
  slug: betteroff-finance-rules
scopes:
- name: betteroff-finance Scopes
  scope_count: 14
  slug: betteroff-finance-scopes
  summary_line: 14 scopes
score:
  band: developing
  composite: 54.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.1
      facet: regulatory
      mean: 15.1
      score: 42.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.96
  coverage:
    artifact_dirs: 42
    catalog_earned: 64.8
    catalog_earned_first_party: 16.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 55.0
    developer_ergonomics: 41.2
    discoverability: 78.3
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 32
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/betteroff-finance/betteroff-finance-2026-11-03T121707.png
security:
- kind: authentication
  name: betteroff-finance Authentication
  slug: betteroff-finance-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: betteroff-finance Domain Security
  slug: betteroff-finance-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: betteroff-finance Vulnerability Disclosure
  slug: betteroff-finance-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: get-overview
  slug: betteroff-finance-get-overview
  url: https://artifacts.apis.io/betteroff-finance/skills/betteroff-finance-get-overview.md
slug: betteroff-finance
tags:
- Company
- Finance
- Fintech
- Personal Finance
website: https://betteroff.finance/
---
