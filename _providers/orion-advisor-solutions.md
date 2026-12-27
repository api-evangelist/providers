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
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2425
  human_in_the_loop: 49
  name: Orion Advisor Solutions Agentic Access
  operation_count: 5460
  slug: orion-advisor-solutions-agentic-access
  summary_line: 5460 operations · 2425 acting · 49 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The AdvisorTrading/BuySell API from Orion Advisor Solutions — 1 operation(s) for advisortrading/buysell.
  name: Orion Advisor Solutions Advisor Trading/Buy Sell API
  phrasing_intents:
  - id: AdvisorTradingBuySell_GetBuySellDataAsync
    intent: Get buy and sell data for an entity
    question: Can I pull the buy and sell data for a client or account?
  phrasing_ops: 1
  slug: orion-advisor-solutions-advisortrading-buysell-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The AdvisorTrading/Core API from Orion Advisor Solutions — 1 operation(s) for advisortrading/core.
  name: Orion Advisor Solutions Advisor Trading/Core API
  phrasing_intents:
  - id: AdvisorTradingCore_GetEclipseFirmIdAsync
    intent: Get an Eclipse firm ID for a brokerage entity
    question: How do I find the Eclipse firm ID for a brokerage account?
  phrasing_ops: 1
  slug: orion-advisor-solutions-advisortrading-core-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The AdvisorTrading/Instances API from Orion Advisor Solutions — 2 operation(s) for advisortrading/instances.
  name: Orion Advisor Solutions Advisor Trading/Instances API
  phrasing_intents:
  - id: AdvisorTradingInstances_GetTradeInstancesByRepIdAsync
    intent: List a rep's trade instances
    question: Which trade instances have been created for a financial advisor?
  - id: AdvisorTradingInstances_GetTradeOrdersByInstanceAsync
    intent: List orders in a trade instance
    question: What orders were placed in a particular trade instance?
  phrasing_ops: 2
  slug: orion-advisor-solutions-advisortrading-instances-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The AdvisorTrading/SleeveAssignment API from Orion Advisor Solutions — 1 operation(s) for advisortrading/sleeveassignment.
  name: Orion Advisor Solutions Advisor Trading/Sleeve Assignment API
  phrasing_intents:
  - id: AdvisorTradingSleeveAssignment_GetSleeveAssignmentDataAsync
    intent: Get sleeve assignment data for an entity
    question: Which sleeve is assigned to a client's account?
  phrasing_ops: 1
  slug: orion-advisor-solutions-advisortrading-sleeveassignment-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Aggregator/AccessToken API from Orion Advisor Solutions — 1 operation(s) for aggregator/accesstoken.
  name: Orion Advisor Solutions Aggregator/Access Token API
  phrasing_intents:
  - id: ConfirmAggregator_GetTokenAsync
    intent: Get an access token from an ID token
    question: How do I exchange an ID token for an access token?
  phrasing_ops: 1
  slug: orion-advisor-solutions-aggregator-accesstoken-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Aggregator/Accounts API from Orion Advisor Solutions — 1 operation(s) for aggregator/accounts.
  name: Orion Advisor Solutions Aggregator/Accounts API
  phrasing_intents:
  - id: ConfirmAggregator_GetAllAccountsWithBalances
    intent: List aggregator accounts with balances
    question: Which accounts does an aggregator hold balances for?
  phrasing_ops: 1
  slug: orion-advisor-solutions-aggregator-accounts-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Aggregator API from Orion Advisor Solutions — 1 operation(s) for aggregator.
  name: Orion Advisor Solutions Aggregator API
  phrasing_intents:
  - id: ConfirmAggregator_GetAggregators
    intent: List all aggregators
    question: Which aggregators are available to connect to?
  phrasing_ops: 1
  slug: orion-advisor-solutions-aggregator-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Aggregator/Holdings API from Orion Advisor Solutions — 1 operation(s) for aggregator/holdings.
  name: Orion Advisor Solutions Aggregator/Holdings API
  phrasing_intents:
  - id: ConfirmAggregator_GetAllHoldings
    intent: Get all holdings from an aggregator account
    question: How do I pull every holding from an aggregator account?
  phrasing_ops: 1
  slug: orion-advisor-solutions-aggregator-holdings-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Aggregator/Token API from Orion Advisor Solutions — 1 operation(s) for aggregator/token.
  name: Orion Advisor Solutions Aggregator/Token API
  phrasing_intents:
  - id: ConfirmAggregator_GetIdToken
    intent: Get an aggregator ID token
    question: How do I get the ID token for a credential and aggregator?
  - id: ConfirmAggregator_UpdateTokenAsync
    intent: Update an aggregator refresh token
    question: How do I refresh an Akoya user's aggregator token?
  phrasing_ops: 2
  slug: orion-advisor-solutions-aggregator-token-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Aggregator/Transactions API from Orion Advisor Solutions — 1 operation(s) for aggregator/transactions.
  name: Orion Advisor Solutions Aggregator/Transactions API
  phrasing_intents:
  - id: ConfirmAggregator_GetAllTransactions
    intent: Get all transactions for an aggregator account
    question: How do I pull every transaction from a connected aggregator account?
  phrasing_ops: 1
  slug: orion-advisor-solutions-aggregator-transactions-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Authorization/Databases API from Orion Advisor Solutions — 1 operation(s) for authorization/databases.
  name: Orion Advisor Solutions Authorization/Databases API
  phrasing_intents:
  - id: Authorization_GetAvailableDatabases
    intent: List databases I can access
    question: Which databases does the logged-in user have access to?
  phrasing_ops: 1
  slug: orion-advisor-solutions-authorization-databases-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Authorization/Profiles API from Orion Advisor Solutions — 1 operation(s) for authorization/profiles.
  name: Orion Advisor Solutions Authorization/Profiles API
  phrasing_intents:
  - id: Authorization_GetProfiles
    intent: List my authorization profiles
    question: Which authorization profiles are available to me?
  phrasing_ops: 1
  slug: orion-advisor-solutions-authorization-profiles-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Authorization/User API from Orion Advisor Solutions — 20 operation(s) for authorization/user.
  name: Orion Advisor Solutions Authorization/User API
  phrasing_intents:
  - id: User_GetUserAsync
    intent: Get information about the signed-in user
    question: How do I get the currently logged-in user's information?
  - id: User_CreateUser
    intent: Create a new client-level user
    question: How do I add a new client-level user with a password?
  - id: User_AllowedToConnect
    intent: Find users I'm allowed to connect with
    question: Which users can I connect to from my account?
  - id: Databases_GetAvailableDatabasesAsync
    intent: List databases the user can access
    question: Which databases does the current user have access to?
  - id: Databases_GetByKeyAsync
    intent: Get a database by its key
    question: How do I look up a single database by its key?
  - id: Databases_UpdateDatabaseAsync
    intent: Update a database's details
    question: Can I change a database's advisor number or lock it down?
  - id: Databases_ReleaseLockDownAsync
    intent: Release the database lock down
    question: How do I lift the database lock down for everyone?
  - id: Databases_GetLockDownType
    intent: Check the database lock down type
    question: Is the database currently locked down?
  phrasing_ops: 27
  slug: orion-advisor-solutions-authorization-user-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/Accounts API from Orion Advisor Solutions — 21 operation(s) for billing/accounts.
  name: Orion Advisor Solutions Billing/Accounts API
  phrasing_intents:
  - id: BillingAccounts_GetAll
    intent: List billing accounts
    question: Which billing accounts exist in Orion Advisor Solutions?
  - id: BillingAccounts_GetEntityByKey
    intent: Get a billing account
    question: How do I look up one billing account by its key?
  - id: BillingAccounts_GetCreditCardNumberAsync
    intent: Get a billing account's credit card number
    question: Can I retrieve the credit card number on file for a billing account?
  - id: BillingAccounts_GetDefaultPercentsForGeneralAccount
    intent: Get default percentages for a billing account
    question: What default percentages apply to a general billing account?
  - id: BillingAccounts_GetRecurrentAdjustments
    intent: List recurring adjustments on a billing account
    question: Which recurring adjustments apply to a billing account?
  - id: BillingAccounts_GetAssetsValueAsOfDateAsync
    intent: Get a billing account's asset value as of a date
    question: What is the value of a billing account's assets as of a given date?
  - id: BillingAccounts_AccountSearchAsync
    intent: Search billing accounts
    question: How do I search billing accounts by name or ID?
  - id: BillingAccounts_GetV1BillingAccountsAccountSearchBySearch
    intent: Search billing accounts by keyword
    question: Can I search billing accounts by keyword in the path?
  phrasing_ops: 22
  slug: orion-advisor-solutions-billing-accounts-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/accountsPaidByFor API from Orion Advisor Solutions — 1 operation(s) for billing/accountspaidbyfor.
  name: Orion Advisor Solutions Billing/accounts Paid By For API
  phrasing_intents:
  - id: Billing_getAccountsPaidByFor
    intent: Get accounts paid by a given key
    question: Which accounts are paid by a particular key?
  phrasing_ops: 1
  slug: orion-advisor-solutions-billing-accountspaidbyfor-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/AccountStatusTypes API from Orion Advisor Solutions — 1 operation(s) for billing/accountstatustypes.
  name: Orion Advisor Solutions Billing/Account Status Types API
  phrasing_intents:
  - id: Billing_GetBillAccountStatusTypeList
    intent: List bill account status types
    question: What status types exist for bill accounts?
  phrasing_ops: 1
  slug: orion-advisor-solutions-billing-accountstatustypes-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/AdjustmentTypes API from Orion Advisor Solutions — 4 operation(s) for billing/adjustmenttypes.
  name: Orion Advisor Solutions Billing/Adjustment Types API
  phrasing_intents:
  - id: BillingAdjustmentTypes_GetAdjustmentType
    intent: List billing adjustment types
    question: What adjustment types are available for billing?
  - id: BillingAdjustmentTypes_CreateAdjustmentTypeAsync
    intent: Create a billing adjustment type
    question: How do I add a new adjustment type for billing?
  - id: BillingAdjustmentTypes_GetAdjustmentTypesByKey
    intent: Get a billing adjustment type
    question: What are the settings of one adjustment type?
  - id: BillingAdjustmentTypes_UpdateAdjustmentTypeAsync
    intent: Update a billing adjustment type
    question: How do I change an existing adjustment type?
  - id: BillingAdjustmentTypes_DeleteAdjustmentTypeAsync
    intent: Delete a billing adjustment type
    question: How do I remove an adjustment type?
  - id: BillingAdjustmentTypes_DeleteAdjustmentTypesAsync
    intent: Delete multiple adjustment types in bulk
    question: How do I delete several billing adjustment types in one request?
  - id: BillingAdjustmentTypes_GetAdjustmentTypeHistoryByKey
    intent: Get the history of an adjustment type
    question: What changes have been made to an adjustment type over time?
  phrasing_ops: 7
  slug: orion-advisor-solutions-billing-adjustmenttypes-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/Assets API from Orion Advisor Solutions — 8 operation(s) for billing/assets.
  name: Orion Advisor Solutions Billing/Assets API
  phrasing_intents:
  - id: BillingAsset_Get
    intent: List billable assets
    question: Which assets are billable to me?
  - id: BillingAsset_GetEntityByKey
    intent: Get a bill asset by key
    question: How do I look up one bill asset by its key?
  - id: BillingAsset_GetExcludandPartiallyExcluded
    intent: List excluded and partially excluded bill assets
    question: Which bill assets are excluded or partially excluded?
  - id: BillingAsset_GetHouseholdExcludedAssetsAsync
    intent: List household-level excluded assets
    question: Which assets were excluded at the household level?
  - id: BillingAsset_GetHouseholdExcludedAssetsAllAsync
    intent: List all household-level asset exclusions
    question: Which assets are excluded or disabled across every household?
  - id: BillingAsset_GetListById
    intent: Look up bill assets by key list
    question: How do I fetch several bill assets by their keys at once?
  - id: BillingAsset_PostV1BillingAssetsListId
    intent: Look up bill assets by key list (POST)
    question: Is there a POST endpoint that fetches bill assets by key list?
  - id: BillingAsset_GetSecurityClassificationExclusionsAsync
    intent: List security classification exclusions
    question: Which security class exclusions are set up?
  phrasing_ops: 8
  slug: orion-advisor-solutions-billing-assets-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/Audit API from Orion Advisor Solutions — 9 operation(s) for billing/audit.
  name: Orion Advisor Solutions Billing/Audit API
  phrasing_intents:
  - id: BillingAudit_GetBlobAsync
    intent: Download a billing audit file
    question: Can I download the audit file for a billing instance?
  - id: BillingAudit_DeleteBlobAsync
    intent: Delete a billing audit file
    question: Can I delete a billing audit file?
  - id: BillingAudit_GetBlobs
    intent: List billing audit files
    question: Which billing audit files exist for a bill instance?
  - id: BillingAudit_GetConsolidatedBlobs
    intent: List consolidated billing audit files
    question: Can I get a consolidated list of audit files for a date range?
  - id: BillingPayables_GetBlobsAsync
    intent: Get payables audit files for reps
    question: Can I get payables audit files for a set of reps?
  - id: BillingPayables_GetBlobAsync
    intent: Download a payables audit file
    question: Can I download a payables audit file by its key?
  - id: BillingPayables_DeleteBlobAsync
    intent: Delete a payables audit file
    question: Can I delete a payables audit file?
  - id: BillingPayables_StageForDownloadAsync
    intent: Stage payables files for download
    question: Can I stage payables files so they can be downloaded as a zip?
  phrasing_ops: 10
  slug: orion-advisor-solutions-billing-audit-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/BillAssetItem API from Orion Advisor Solutions — 2 operation(s) for billing/billassetitem.
  name: Orion Advisor Solutions Billing/Bill Asset Item API
  phrasing_intents:
  - id: BillAssetItem_GetBillAssetItemByBillAccountItemKey
    intent: Get a bill asset item
    question: How do I look up one asset item on a bill?
  - id: BillAssetItem_toExcelFile
    intent: Export a bill asset item to Excel
    question: Can I export a single bill asset item as an Excel file?
  phrasing_ops: 2
  slug: orion-advisor-solutions-billing-billassetitem-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/BillCompareDashboard API from Orion Advisor Solutions — 7 operation(s) for billing/billcomparedashboard.
  name: Orion Advisor Solutions Billing/Bill Compare Dashboard API
  phrasing_intents:
  - id: BillCompareDashboard_GetBillCompareInstances
    intent: List bill types for comparison
    question: Which bill types can I compare in the Bill Compare dashboard?
  - id: BillCompareDashboard_CreateNoteAsync
    intent: Create a bill comparison note
    question: How do I add a note to a bill comparison?
  - id: BillCompareDashboard_GetNoteByKeyAsync
    intent: Get a bill comparison note
    question: What does a specific bill comparison note say?
  - id: BillCompareDashboard_UpdateNoteAsync
    intent: Update a bill comparison note
    question: Can I edit an existing bill comparison note?
  - id: BillCompareDashboard_DeleteNoteAsync
    intent: Delete a bill comparison note
    question: How do I remove a bill comparison note?
  - id: BillCompareDashboard_GetNewNote
    intent: Get a new bill comparison note
    question: What is the most recently added bill comparison note?
  - id: BillCompareDashboard_GetNotesAsync
    intent: List bill comparison notes
    question: Which bill comparison notes exist for an account?
  - id: BillCompareDashboard_GetBillCompareDashboard
    intent: Get bill comparison results
    question: What does the bill comparison dashboard show for a date?
  phrasing_ops: 9
  slug: orion-advisor-solutions-billing-billcomparedashboard-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/BillDataExport API from Orion Advisor Solutions — 1 operation(s) for billing/billdataexport.
  name: Orion Advisor Solutions Billing/Bill Data Export API
  phrasing_intents:
  - id: Billing_GetBillDataExport
    intent: List unpaid bills
    question: Which bills are still unpaid?
  phrasing_ops: 1
  slug: orion-advisor-solutions-billing-billdataexport-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/BillGenerator API from Orion Advisor Solutions — 22 operation(s) for billing/billgenerator.
  name: Orion Advisor Solutions Billing/Bill Generator API
  phrasing_intents:
  - id: BillGenerator_CreateBillInstancesAsync
    intent: Create bill and client instances for a date range
    question: How do I generate bills and client instances for a date range?
  - id: BillGenerator_RecalculateBillsAsync
    intent: Recalculate existing bills
    question: Can I recalculate a set of bills that were already generated?
  - id: BillGenerator_RecalculatePayablesAsync
    intent: Recalculate payables for a bill instance
    question: Can I recalculate payables for a bill instance?
  - id: BillGenerator_RecalcPayeesAsync
    intent: Recalculate payees for a bill instance
    question: Can I recalculate payees for a bill instance?
  - id: BillGenerator_RecalculateRepSplitBillsAsync
    intent: Recalculate rep split bills by percentage
    question: How do I recalculate payments split between reps by a percentage setup?
  - id: BillGenerator_UpdateBillAccountDtoItemAsync
    intent: Update a bill account item
    question: Can I change the balance due on a bill account item?
  - id: BillGenerator_GetBillAccountItemAsync
    intent: Get a bill account item
    question: What is the balance due on a bill account item?
  - id: BillGenerator_GetBillAccountItemAdjByBillAccountItemKey
    intent: Get adjustments on a bill account item
    question: What adjustments have been made to a bill account item?
  phrasing_ops: 23
  slug: orion-advisor-solutions-billing-billgenerator-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/BillingCompare API from Orion Advisor Solutions — 4 operation(s) for billing/billingcompare.
  name: Orion Advisor Solutions Billing/Billing Compare API
  phrasing_intents:
  - id: BillCompareDashboard_GetBillingCompare
    intent: List billing compare records
    question: What billing compare records are in the database?
  - id: BillCompareDashboard_GetHouseholdBills
    intent: Get a client's household bills
    question: What bills does a household client have?
  - id: BillCompareDashboard_GetBillingCompareByInstance
    intent: Compare two bill instances
    question: How do I compare the items on two bill instances?
  - id: BillCompareDashboard_GetBillingCompareEnhancedByInstanceAsync
    intent: Compare two bill instances with receivables and payables
    question: Can I compare two bill instances and see both receivables and payables?
  phrasing_ops: 4
  slug: orion-advisor-solutions-billing-billingcompare-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/BillingEntities API from Orion Advisor Solutions — 1 operation(s) for billing/billingentities.
  name: Orion Advisor Solutions Billing/Billing Entities API
  phrasing_intents:
  - id: Billing_GetBillingEntities
    intent: List billing entities
    question: Which billing entities are set up in Orion?
  phrasing_ops: 1
  slug: orion-advisor-solutions-billing-billingentities-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/BillingSummary API from Orion Advisor Solutions — 1 operation(s) for billing/billingsummary.
  name: Orion Advisor Solutions Billing/Billing Summary API
  phrasing_intents:
  - id: Billing_GetBillingSummary
    intent: Get a billing summary
    question: What does the billing summary look like for a given date?
  phrasing_ops: 1
  slug: orion-advisor-solutions-billing-billingsummary-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/BillPayMethods API from Orion Advisor Solutions — 3 operation(s) for billing/billpaymethods.
  name: Orion Advisor Solutions Billing/Bill Pay Methods API
  phrasing_intents:
  - id: BillPayMethods_GetList
    intent: List bill pay methods
    question: Which bill pay methods are set up for my account?
  - id: BillPayMethods_GetByIdAsync
    intent: Get a bill pay method
    question: How do I look up one bill pay method by its key?
  - id: BillPayMethods_UpdateAsync
    intent: Update a bill pay method
    question: How do I change the payment instructions on a bill pay method?
  phrasing_ops: 3
  slug: orion-advisor-solutions-billing-billpaymethods-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/BillProductGroup API from Orion Advisor Solutions — 4 operation(s) for billing/billproductgroup.
  name: Orion Advisor Solutions Billing/Bill Product Group API
  phrasing_intents:
  - id: BillProductGroup_ListAsync
    intent: List bill product groups
    question: What bill product groups are set up for billing?
  - id: BillProductGroup_CreateAsync
    intent: Create a bill product group
    question: How do I group billable products together for billing?
  - id: BillProductGroup_DetailAsync
    intent: Get a bill product group
    question: What details are stored on one bill product group?
  - id: BillProductGroup_UpdateAsync
    intent: Update a bill product group
    question: How do I rename an existing bill product group?
  - id: BillProductGroup_DeleteAsync
    intent: Delete a bill product group
    question: How do I remove a bill product group?
  - id: BillProductGroup_GridDetailAsync
    intent: Get a bill product group for the grid
    question: What does a bill product group look like in the grid view?
  - id: BillProductGroup_GridListAsync
    intent: List bill product groups for a grid
    question: What bill product groups can I show in a grid listing for billing?
  phrasing_ops: 7
  slug: orion-advisor-solutions-billing-billproductgroup-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/Bills API from Orion Advisor Solutions — 14 operation(s) for billing/bills.
  name: Orion Advisor Solutions Billing/Bills API
  phrasing_intents:
  - id: BillingBill_Get
    intent: List bills I can see
    question: Which bills does the logged-in user have access to?
  - id: BillingBill_GetEntityByKey
    intent: Get a bill by key
    question: How do I fetch one bill when I know its key?
  - id: BillingBill_DeleteClientRelatedBills
    intent: Delete bills related to a client
    question: How do I remove all bills tied to a client?
  - id: BillingBill_ActionHoldAsync
    intent: Put a bill on hold
    question: How do I pause a bill so it isn't processed?
  - id: BillingBill_ActionRemoveHoldAsync
    intent: Remove a bill's hold
    question: How do I take a bill off hold?
  - id: BillingBill_GetBillLogByKey
    intent: Get a bill's log
    question: Where can I see the audit log for a bill?
  - id: BillingBill_GetBillLogMetadataByKeyAsync
    intent: Get structured bill log metadata
    question: Can I get structured metadata about a bill's log?
  - id: BillingBill_GetSimpleByKey
    intent: Get a simple bill
    question: Can I get a lightweight version of a bill?
  phrasing_ops: 15
  slug: orion-advisor-solutions-billing-bills-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/BillScheduleElementRestrictions API from Orion Advisor Solutions — 3 operation(s) for billing/billscheduleelementrestrictions.
  name: Orion Advisor Solutions Billing/Bill Schedule Element Restrictions API
  phrasing_intents:
  - id: BillScheduleElementBrokerDealerRestrictions_Get
    intent: List broker dealer fee restrictions
    question: Which broker dealers are restricted from certain bill schedule elements?
  - id: BillScheduleElementBrokerDealerRestrictions_AddEntity
    intent: Add a broker dealer fee restriction
    question: How do I block a broker dealer from a bill schedule element?
  - id: BillScheduleElementBrokerDealerRestrictions_DeleteEntities
    intent: Delete broker dealer fee restrictions
    question: How do I remove old broker dealer fee restrictions from a bill schedule?
  - id: BillScheduleElementBrokerDealerRestrictions_AddEntityList
    intent: Write broker dealer fee restrictions to the table
    question: How do I load a list of broker dealer fee restrictions into the bill schedule?
  phrasing_ops: 4
  slug: orion-advisor-solutions-billing-billscheduleelementrestrictions-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/BillTransmitMethods API from Orion Advisor Solutions — 3 operation(s) for billing/billtransmitmethods.
  name: Orion Advisor Solutions Billing/Bill Transmit Methods API
  phrasing_intents:
  - id: BillTransmitMethods_Get
    intent: List bill transmit methods
    question: Which ways can bills be sent to my customers?
  - id: BillTransmitMethods_GetEntityByKey
    intent: Get a bill transmit method
    question: How do I look up one bill transmit method by key?
  - id: BillTransmitMethods_GetSimple
    intent: List transmit methods as simple names
    question: Can I get a simple list of bill transmit method names?
  phrasing_ops: 3
  slug: orion-advisor-solutions-billing-billtransmitmethods-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/CancellationFeeAdjDefault API from Orion Advisor Solutions — 4 operation(s) for billing/cancellationfeeadjdefault.
  name: Orion Advisor Solutions Billing/Cancellation Fee Adj Default API
  phrasing_intents:
  - id: CancellationFeeAdjDefault_GetCancellationFeeAdjDefaults
    intent: List cancellation fee adjustment defaults
    question: Which custodians have a default cancellation fee adjustment set?
  - id: CancellationFeeAdjDefault_CreateCancellationFeeAdjDefaultAsync
    intent: Set a default cancellation fee adjustment
    question: How do I set a default cancellation fee adjustment for a custodian?
  - id: CancellationFeeAdjDefault_GetCancellationFeeAdjDefaultsByKeyAsync
    intent: Get a cancellation fee adjustment default
    question: What default adjustment is set for one custodian?
  - id: CancellationFeeAdjDefault_UpdateCancellationFeeAdjDefaultAsync
    intent: Update a cancellation fee adjustment default
    question: How do I change an existing default cancellation fee adjustment?
  - id: CancellationFeeAdjDefault_DeleteCancellationFeeAdjDefaultAsync
    intent: Delete a cancellation fee adjustment default
    question: How do I remove a default cancellation fee adjustment?
  - id: CancellationFeeAdjDefault_DeleteManyCancellationFeeAdjDefaultAsync
    intent: Delete default cancellation fee adjustment records
    question: How do I remove several default cancellation fee adjustment records at once?
  - id: CancellationFeeAdjDefault_GetAdjustmentTypeHistoryByKey
    intent: Get the history of an adjustment type
    question: Which adjustment types has a default entry had over time?
  phrasing_ops: 7
  slug: orion-advisor-solutions-billing-cancellationfeeadjdefault-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/CashFunding API from Orion Advisor Solutions — 1 operation(s) for billing/cashfunding.
  name: Orion Advisor Solutions Billing/Cash Funding API
  phrasing_intents:
  - id: Billing_GetCashFundingAsync
    intent: List cash funding accounts with balance due
    question: Which cash funding accounts have a balance due for a period?
  phrasing_ops: 1
  slug: orion-advisor-solutions-billing-cashfunding-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/Clients API from Orion Advisor Solutions — 7 operation(s) for billing/clients.
  name: Orion Advisor Solutions Billing/Clients API
  phrasing_intents:
  - id: BillingClients_Get
    intent: List billing clients
    question: Which billing clients can I see?
  - id: BillingClients_GetEntityByKey
    intent: Get a billing client
    question: What are the details of one billing client?
  - id: BillingClients_GetRelatedAccountsAsync
    intent: List a billing client's related accounts
    question: Which related accounts belong to a billing client?
  - id: BillingClients_GetAllAsync
    intent: List all billing clients
    question: Can I get every billing client I have access to?
  - id: BillingClients_GetAsync
    intent: Browse the billing clients grid
    question: What does the billing clients grid show for the clients I can access?
  - id: BillingClients_GetListById
    intent: Look up billing clients by key list
    question: Can I fetch several billing clients at once by their keys?
  - id: BillingClients_PostV1BillingClientsListId
    intent: Fetch billing clients by key list
    question: Is there a POST endpoint that resolves a list of billing client keys?
  phrasing_ops: 7
  slug: orion-advisor-solutions-billing-clients-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/ClientStatuses API from Orion Advisor Solutions — 1 operation(s) for billing/clientstatuses.
  name: Orion Advisor Solutions Billing/Client Statuses API
  phrasing_intents:
  - id: BillClientStatuses_GetAllSimpleEntities
    intent: List billing client statuses
    question: What billing statuses do Orion clients have?
  phrasing_ops: 1
  slug: orion-advisor-solutions-billing-clientstatuses-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/Consolidation API from Orion Advisor Solutions — 2 operation(s) for billing/consolidation.
  name: Orion Advisor Solutions Billing/Consolidation API
  phrasing_intents:
  - id: Billing_GenerateConsolidationBillingAuditFilesAsync
    intent: Generate billing consolidation audit files
    question: How do I generate audit files for consolidated billing?
  - id: Billing_GetV1BillingConsolidationReceiveableSummary
    intent: Get the consolidated billing summary (deprecated)
    question: Is the old consolidated billing receiveable summary still available?
  phrasing_ops: 2
  slug: orion-advisor-solutions-billing-consolidation-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/Counts API from Orion Advisor Solutions — 1 operation(s) for billing/counts.
  name: Orion Advisor Solutions Billing/Counts API
  phrasing_intents:
  - id: Billing_GetCounts
    intent: Get billing counts
    question: How many billing records exist for my account?
  phrasing_ops: 1
  slug: orion-advisor-solutions-billing-counts-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/CreateNewBillAccountItemAdj API from Orion Advisor Solutions — 1 operation(s) for billing/createnewbillaccountitemadj.
  name: Orion Advisor Solutions Billing/Create New Bill Account Item Adj API
  phrasing_intents:
  - id: BillGenerator_CreateBillAccountItemAdjAsync
    intent: Create a bill account item adjustment
    question: How do I add an adjustment to a bill account item?
  phrasing_ops: 1
  slug: orion-advisor-solutions-billing-createnewbillaccountitemadj-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/CreateNewPayableItemAdj API from Orion Advisor Solutions — 1 operation(s) for billing/createnewpayableitemadj.
  name: Orion Advisor Solutions Billing/Create New Payable Item Adj API
  phrasing_intents:
  - id: BillGenerator_CreatePayableItemAdjAsync
    intent: Create a payable item adjustment
    question: How do I record an adjustment to a payable item?
  phrasing_ops: 1
  slug: orion-advisor-solutions-billing-createnewpayableitemadj-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/DeleteNotes API from Orion Advisor Solutions — 1 operation(s) for billing/deletenotes.
  name: Orion Advisor Solutions Billing/Delete Notes API
  phrasing_intents:
  - id: BillPayment_DeleteNotes
    intent: Create confirm overview notes for billing
    question: How do I add notes to the billing confirm overview?
  phrasing_ops: 1
  slug: orion-advisor-solutions-billing-deletenotes-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/Entities API from Orion Advisor Solutions — 6 operation(s) for billing/entities.
  name: Orion Advisor Solutions Billing/Entities API
  phrasing_intents:
  - id: Entities_GetEntityByIdAsync
    intent: Get a bill entity by ID
    question: How do I look up a single bill entity by its ID?
  - id: Entities_Get
    intent: List bill entity audit histories
    question: How do I see the audit history of a bill entity?
  - id: Entities_DeleteEntityAsync
    intent: Delete a billing entity
    question: How do I delete a billing entity in Orion Connect?
  - id: Entities_GetPayeeEntityList
    intent: List bill entities
    question: Which payee entities are in the billing database?
  - id: Entities_CreateNewEntityAsync
    intent: Add a new bill entity
    question: How do I add a new payee entity to billing?
  - id: Entities_UpdateEntityAsync
    intent: Update a bill entity
    question: How do I deactivate a bill entity?
  phrasing_ops: 6
  slug: orion-advisor-solutions-billing-entities-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/Enums API from Orion Advisor Solutions — 1 operation(s) for billing/enums.
  name: Orion Advisor Solutions Billing/Enums API
  phrasing_intents:
  - id: Billing_GetEnums
    intent: List billing enums
    question: What billing enums are available for Orion billing?
  phrasing_ops: 1
  slug: orion-advisor-solutions-billing-enums-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/FeatureFlags API from Orion Advisor Solutions — 1 operation(s) for billing/featureflags.
  name: Orion Advisor Solutions Billing/Feature Flags API
  phrasing_intents:
  - id: Billing_GetFeatureFlags
    intent: Get feature flags for billing
    question: Which feature flags control bill generation processing?
  phrasing_ops: 1
  slug: orion-advisor-solutions-billing-featureflags-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/FeeCollection API from Orion Advisor Solutions — 10 operation(s) for billing/feecollection.
  name: Orion Advisor Solutions Billing/Fee Collection API
  phrasing_intents:
  - id: FeeCollection_DeleteFeeCollectionInstanceAsync
    intent: Delete a fee collection instance
    question: How do I delete a fee collection instance?
  - id: FeeCollection_SendPaymentsToBluePayAsync
    intent: Send payment info to BluePay
    question: How do I send collected payments to BluePay?
  - id: FeeCollection_GenerateFeeFilesAsync
    intent: Generate fee files for a collection
    question: How do I generate fee files for a fee collection?
  - id: FeeCollection_PostPaymentsAsync
    intent: Post payments for a fee collection
    question: How do I post payments to a fee collection?
  - id: FeeCollection_UpdateInstanceDetailsAsync
    intent: Refresh a fee collection instance
    question: How do I refresh the details of a fee collection instance?
  - id: FeeCollection_GetDetails
    intent: Get details of a fee collection
    question: What are the details of a fee collection instance?
  - id: FeeCollection_GetCounts
    intent: Count items in a fee collection
    question: How many items are in a fee collection?
  - id: FeeCollection_GetPaymethodCounts
    intent: Count payment methods in a collection
    question: How many payments were made by each payment method in a collection?
  phrasing_ops: 10
  slug: orion-advisor-solutions-billing-feecollection-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/FeeFile API from Orion Advisor Solutions — 2 operation(s) for billing/feefile.
  name: Orion Advisor Solutions Billing/Fee File API
  phrasing_intents:
  - id: BillingFeeFile_PostSchwabFeeFileAsync
    intent: Upload a Schwab fee file
    question: How do I upload a Schwab fee file to Orion?
  - id: BillingFeeFile_GetFeeFiles
    intent: Get a billing fee file
    question: What are the details of a billing fee file?
  phrasing_ops: 2
  slug: orion-advisor-solutions-billing-feefile-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/FeeType API from Orion Advisor Solutions — 3 operation(s) for billing/feetype.
  name: Orion Advisor Solutions Billing/Fee Type API
  phrasing_intents:
  - id: FeeType_AddFeeTypeAsync
    intent: Add a fee type
    question: How do I add a new fee type for billing?
  - id: FeeType_GetFeeTypeByIdAsync
    intent: Get a fee type
    question: What is the description of a particular fee type?
  - id: FeeType_UpdateFeeTypeAsync
    intent: Update a fee type
    question: Can I rename an existing fee type?
  - id: FeeType_DeleteFeeTypeInstanceAsync
    intent: Delete a fee type
    question: How do I remove a fee type I no longer charge?
  - id: FeeType_GetInstances
    intent: List all fee types
    question: Which fee types are set up for billing?
  phrasing_ops: 5
  slug: orion-advisor-solutions-billing-feetype-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/FinalBills API from Orion Advisor Solutions — 15 operation(s) for billing/finalbills.
  name: Orion Advisor Solutions Billing/Final Bills API
  phrasing_intents:
  - id: FinalBills_FinalBillInstanceItemGetResponsibleEntitiesByAccountKeyAsync
    intent: Get the responsible entity for an account
    question: Which entity is responsible for a given account's final bills?
  - id: FinalBills_FinalBillInstanceItemGetResponsibleEntitiesByHouseholdKeyAsync
    intent: Get accounts in a household's final bills
    question: Which accounts belong to a household's final bills?
  - id: FinalBills_FinalBillInstanceItemGetResponsibleEntitiesByRegistrationKeyAsync
    intent: Get accounts for a registration
    question: Which accounts are tied to a registration key?
  - id: FinalBills_CreateBillInstanceAsync
    intent: Create a final bill instance from a session
    question: How do I turn a final bill instance session into a real bill instance?
  - id: FinalBills_CreateFinalBillInstanceAsync
    intent: Create a final bill instance
    question: How do I create a new final bill instance?
  - id: FinalBills_CreateFinalBillInstanceItemAsync
    intent: Add an item to a final bill instance
    question: How do I add a disbursement item to a final bill instance?
  - id: FinalBills_DeleteFinalBillInstanceAsync
    intent: Delete a final bill instance
    question: How do I delete a final bill instance?
  - id: FinalBills_DeleteFinalBillInstanceItemAsync
    intent: Delete a final bill item
    question: How do I delete one item from a final bill instance?
  phrasing_ops: 15
  slug: orion-advisor-solutions-billing-finalbills-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/FinancialPlanningFee API from Orion Advisor Solutions — 3 operation(s) for billing/financialplanningfee.
  name: Orion Advisor Solutions Billing/Financial Planning Fee API
  phrasing_intents:
  - id: FinancialPlanningFee_GenerateNewFinancialPlanningBillAsync
    intent: Generate a financial planning fee bill
    question: How do I bill a client for financial planning fees?
  - id: FinancialPlanningFee_CreateBluePayPaymentAsync
    intent: Submit financial planning bills to BluePay
    question: How do I pay a batch of financial planning bills through BluePay?
  - id: FinancialPlanningFee_GetBills
    intent: List financial planning fees for a household
    question: What financial planning fees are owed by a household?
  phrasing_ops: 3
  slug: orion-advisor-solutions-billing-financialplanningfee-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/GenerateMockBills API from Orion Advisor Solutions — 1 operation(s) for billing/generatemockbills.
  name: Orion Advisor Solutions Billing/Generate Mock Bills API
  slug: orion-advisor-solutions-billing-generatemockbills-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/Hierarchy API from Orion Advisor Solutions — 24 operation(s) for billing/hierarchy.
  name: Orion Advisor Solutions Billing/Hierarchy API
  phrasing_intents:
  - id: FeeHierarchy_UpdateHierarchyAsync
    intent: Update a fee hierarchy record
    question: How do I change the fee hierarchy details for a custodian?
  - id: FeeHierarchy_CreateHierarchyAsync
    intent: Create a fee hierarchy record
    question: How do I set up a new fee hierarchy for a custodian?
  - id: FeeHierarchy_GetBillEntitySearch
    intent: Search fee hierarchies by bill entity name
    question: Which fee hierarchies are set up for a given bill entity name?
  - id: FeeHierarchy_GetV1BillingHierarchyBillEntitySearchBySearch
    intent: Find fee hierarchy records for a bill entity
    question: Which billing hierarchy records are tied to a particular bill entity?
  - id: FeeHierarchy_GetFeeHierarchyConsolidation
    intent: List all fee hierarchy records
    question: What fee hierarchy records exist across the system?
  - id: FeeHierarchy_GetV1BillingHierarchyConsolidationByEntitySearch
    intent: Search fee hierarchy consolidation records by entity
    question: Can I search the billing consolidation hierarchy by level or payout rate?
  - id: FeeHierarchy_GetV1BillingHierarchyConsolidationByEntitySearchBySearch
    intent: Search consolidated billing hierarchy by entity and text
    question: Can I drill into consolidated billing hierarchy entries that mention a term?
  - id: FeeHierarchy_GetFeeHierarchyAccountsAsync
    intent: List fee hierarchy consolidation accounts
    question: What accounts are included in the billing consolidation hierarchy?
  phrasing_ops: 25
  slug: orion-advisor-solutions-billing-hierarchy-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/HouseholdSummary API from Orion Advisor Solutions — 1 operation(s) for billing/householdsummary.
  name: Orion Advisor Solutions Billing/Household Summary API
  phrasing_intents:
  - id: Billing_HouseholdSummary
    intent: Get a household's billing summary
    question: What is the total billed and paid for a household?
  phrasing_ops: 1
  slug: orion-advisor-solutions-billing-householdsummary-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/IndirectScript API from Orion Advisor Solutions — 1 operation(s) for billing/indirectscript.
  name: Orion Advisor Solutions Billing/Indirect Script API
  phrasing_intents:
  - id: Billing_RunIndirectScript
    intent: Run an indirect script over a date range
    question: How do I run an indirect script for a date range?
  phrasing_ops: 1
  slug: orion-advisor-solutions-billing-indirectscript-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/Instances API from Orion Advisor Solutions — 33 operation(s) for billing/instances.
  name: Orion Advisor Solutions Billing/Instances API
  phrasing_intents:
  - id: BillingInstance_Get
    intent: List bill instances
    question: Which billing instances can I see?
  - id: BillingInstance_ActionCreateBillDataFilesAsync
    intent: Create bill data files for an instance
    question: How do I generate bill data files for a billing instance?
  - id: BillingInstance_ForceCompleteAsync
    intent: Force-complete a bill instance
    question: How do I force a billing instance to complete?
  - id: BillingInstance_InvalidateAsync
    intent: Invalidate a bill instance
    question: How do I invalidate a billing instance?
  - id: BillingInstance_ResetFeeFileAsync
    intent: Reset the fee file on a bill instance
    question: How do I reset the fee file on a billing instance?
  - id: BillingInstance_GetEntityByKeyAsync
    intent: Get a bill instance by key
    question: How do I look up a billing instance by its key?
  - id: BillingInstance_UpdateAync
    intent: Update a bill instance
    question: How do I change the status or period of a billing instance?
  - id: BillingInstance_ActionGenerateAsync
    intent: Generate a bill instance
    question: How do I generate a bill instance?
  phrasing_ops: 34
  slug: orion-advisor-solutions-billing-instances-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/Invoices API from Orion Advisor Solutions — 3 operation(s) for billing/invoices.
  name: Orion Advisor Solutions Billing/Invoices API
  phrasing_intents:
  - id: Invoices_Get
    intent: List invoices for a date range
    question: Which invoices were issued between two dates?
  - id: Invoices_GetEntityByKey
    intent: Get an invoice by key
    question: How do I look up one invoice by its key?
  - id: Invoices_GetV1BillingInvoicesSimple
    intent: List simple invoice summaries
    question: Can I get a quick list of invoice summaries?
  phrasing_ops: 3
  slug: orion-advisor-solutions-billing-invoices-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/ManagementFeesNotPosted API from Orion Advisor Solutions — 1 operation(s) for billing/managementfeesnotposted.
  name: Orion Advisor Solutions Billing/Management Fees Not Posted API
  phrasing_intents:
  - id: Billing_GetManagementFeeNotPosted
    intent: List management fees not posted
    question: Which management fees were not posted in a date range?
  phrasing_ops: 1
  slug: orion-advisor-solutions-billing-managementfeesnotposted-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/MasterPayoutSchedule API from Orion Advisor Solutions — 9 operation(s) for billing/masterpayoutschedule.
  name: Orion Advisor Solutions Billing/Master Payout Schedule API
  phrasing_intents:
  - id: MasterPayoutSchedules_GetAllAsync
    intent: List master payout schedules
    question: Which master payout schedules are set up for my accounts?
  - id: MasterPayoutSchedules_UpdateEntitiesAsync
    intent: Modify multiple master payout schedules at once
    question: Can I change several master payout schedules in a single bulk request?
  - id: MasterPayoutSchedules_CreateEntityAsync
    intent: Create a master payout schedule
    question: How do I create a new master payout schedule?
  - id: MasterPayoutSchedules_GetEntityByKeyAsync
    intent: Get one master payout schedule
    question: What are the details of a specific master payout schedule?
  - id: MasterPayoutSchedules_UpdateEntityAsync
    intent: Modify a master payout schedule
    question: How do I edit an existing master payout schedule?
  - id: MasterPayoutSchedules_getEntityList
    intent: List bill entities for an account
    question: Which bill entities are tied to a given account?
  - id: MasterPayoutSchedules_getEntityListbyClient
    intent: List bill entities for a client
    question: Which bill entities belong to a particular client?
  - id: MasterPayoutSchedules_DeleteItemAsync
    intent: Delete a master payout schedule
    question: How do I remove a master payout schedule I no longer need?
  phrasing_ops: 12
  slug: orion-advisor-solutions-billing-masterpayoutschedule-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/PayablesByRep API from Orion Advisor Solutions — 1 operation(s) for billing/payablesbyrep.
  name: Orion Advisor Solutions Billing/Payables By Rep API
  phrasing_intents:
  - id: Billing_GeneratePayablesByRepAsync
    intent: Generate payables data by rep
    question: How do I pull payable data for each rep in a date range?
  phrasing_ops: 1
  slug: orion-advisor-solutions-billing-payablesbyrep-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/PayablesSummary API from Orion Advisor Solutions — 1 operation(s) for billing/payablessummary.
  name: Orion Advisor Solutions Billing/Payables Summary API
  phrasing_intents:
  - id: BillingPayables_GetPayablesSummary
    intent: Summarize payables for a period
    question: How much do I owe in payables for a given period?
  phrasing_ops: 1
  slug: orion-advisor-solutions-billing-payablessummary-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/Payees API from Orion Advisor Solutions — 10 operation(s) for billing/payees.
  name: Orion Advisor Solutions Billing/Payees API
  phrasing_intents:
  - id: Payees_GetPayeeList
    intent: List payees in the billing database
    question: Which payees are set up in the billing database?
  - id: Payees_CreateAsync
    intent: Create a payee
    question: How do I add a new payee to the billing system?
  - id: Payees_GetEntityByKeyAsync
    intent: Get a payee by key
    question: What are the details of a payee with a given key?
  - id: Payees_UpdateAsync
    intent: Update a payee
    question: How do I change a payee's address or phone number?
  - id: Payees_DeletePayeeAsync
    intent: Delete a payee
    question: How do I remove a payee from the billing database?
  - id: Payees_GetBlobs
    intent: Get payee documents
    question: Where can I download a payee's supporting documents?
  - id: Payees_GetBlobDto
    intent: Get a payee document's metadata
    question: What is the name and size of a payee document?
  - id: Payees_GetBlobFile
    intent: Download a payee document
    question: How do I download the actual file attached to a payee?
  phrasing_ops: 13
  slug: orion-advisor-solutions-billing-payees-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/PayMethods API from Orion Advisor Solutions — 1 operation(s) for billing/paymethods.
  name: Orion Advisor Solutions Billing/Pay Methods API
  phrasing_intents:
  - id: Billing_GetBillPayMethods
    intent: List a customer's payment methods
    question: Which payment methods are on file for a customer?
  phrasing_ops: 1
  slug: orion-advisor-solutions-billing-paymethods-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/PayoutDashboard API from Orion Advisor Solutions — 21 operation(s) for billing/payoutdashboard.
  name: Orion Advisor Solutions Billing/Payout Dashboard API
  phrasing_intents:
  - id: PayoutDashboard_Get
    intent: List payout dashboard accounts
    question: Which accounts appear on the payout dashboard?
  - id: PayoutDashboard_ActionDeleteAsync
    intent: Delete a payout dashboard account
    question: How do I delete an account from the payout dashboard?
  - id: PayoutDashboard_CreateNewExpenseAsync
    intent: Create a new expense on the payout dashboard
    question: How do I record a new expense on the payout dashboard?
  - id: PayoutDashboardPayment_GetExcelPayeeReport
    intent: Download a payout dashboard payee report
    question: Can I export a payout dashboard payee report as Excel?
  - id: PayoutDashboardPayment_DeletePayablesAsync
    intent: Unflush payables for a payment
    question: How do I unflush payables for a payment?
  - id: PayoutDashboardPayment_CreateNewExpensesAndCreditsAsync
    intent: Record expenses or credits on a payment
    question: How do I adjust payables by recording expenses on a payout payment?
  - id: PayoutDashboardPayment_GenerateRepReportAsync
    intent: Generate a payout dashboard report for reps
    question: How do I generate a payout report for my reps?
  - id: PayoutDashboardPayment_GetHangFireProgressById
    intent: Check a payout report job's progress
    question: Is my payout report job finished?
  phrasing_ops: 23
  slug: orion-advisor-solutions-billing-payoutdashboard-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/Payouts API from Orion Advisor Solutions — 1 operation(s) for billing/payouts.
  name: Orion Advisor Solutions Billing/Payouts API
  phrasing_intents:
  - id: Payouts_GetSummaryHeaderAsync
    intent: Summarize payouts by status
    question: How much has been paid out to each payee this month?
  phrasing_ops: 1
  slug: orion-advisor-solutions-billing-payouts-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/PersonalizedPortfolio API from Orion Advisor Solutions — 1 operation(s) for billing/personalizedportfolio.
  name: Orion Advisor Solutions Billing/Personalized Portfolio API
  phrasing_intents:
  - id: PersonalizedPortfolio_UpdateRegistrations
    intent: Change fee and payout schedule for a registration
    question: How do I change the fee schedule and payout for every account in a registration?
  phrasing_ops: 1
  slug: orion-advisor-solutions-billing-personalizedportfolio-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/PostAuditFiles API from Orion Advisor Solutions — 1 operation(s) for billing/postauditfiles.
  name: Orion Advisor Solutions Billing/Post Audit Files API
  phrasing_intents:
  - id: Billing_GenerateBillingAuditFilesAsync
    intent: Generate billing audit files
    question: How do I generate audit files for Orion billing?
  phrasing_ops: 1
  slug: orion-advisor-solutions-billing-postauditfiles-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/PostedPayments API from Orion Advisor Solutions — 7 operation(s) for billing/postedpayments.
  name: Orion Advisor Solutions Billing/Posted Payments API
  phrasing_intents:
  - id: PostedPayments_GetPostedPayments
    intent: List posted payments
    question: Which payments were posted to an account in a date range?
  - id: PostedPayments_UndoPostedPaymentsAsync
    intent: Undo one posted payment
    question: How do I reverse a single posted payment?
  - id: PostedPayments_PostedPaymentsBatchDelete
    intent: Delete posted payments in bulk
    question: Can I delete a batch of posted payments at once?
  - id: PostedPayments_ReversePostedPayments
    intent: Reverse selected posted payments
    question: How do I reverse several posted payments by ID?
  - id: PostedPayments_UndoPostedPaymentsBatchAsync
    intent: Undo multiple posted bill payments in one request
    question: Can I reverse multiple posted payments in a single call?
  - id: PostedPayments_ConsolidationPostedPayments
    intent: Report posted payments for a date range
    question: Which payments were posted between two dates?
  - id: PostedPayments_ConsolidationPostedPaymentsByBatchAsync
    intent: Report posted payments by batch number
    question: How do I see all posted payments in one batch?
  phrasing_ops: 7
  slug: orion-advisor-solutions-billing-postedpayments-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/PostManagementFees API from Orion Advisor Solutions — 1 operation(s) for billing/postmanagementfees.
  name: Orion Advisor Solutions Billing/Post Management Fees API
  phrasing_intents:
  - id: Billing_PostPayments
    intent: Post management fees to a bill
    question: How do I post a management fee to a client's bill?
  phrasing_ops: 1
  slug: orion-advisor-solutions-billing-postmanagementfees-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/PostPayments API from Orion Advisor Solutions — 15 operation(s) for billing/postpayments.
  name: Orion Advisor Solutions Billing/Post Payments API
  phrasing_intents:
  - id: PostPayments_GetPostedPayments
    intent: List payments that can be unposted
    question: Which payments have already been posted and can be unposted?
  - id: PostPayments_PostPaymentsAsync
    intent: Generate a batch of post payments
    question: How do I generate a batch of payments for billing?
  - id: PostPayments_GetBillPaymentByAccountAsync
    intent: List bill payments by account
    question: How do I see bill payments for each account over a date range?
  - id: PostPayments_GetBillPaymentForBillInstanceAsync
    intent: List payments posted for a bill instance
    question: Which payments were posted against a particular bill instance?
  - id: PostPayments_GetBillPayments
    intent: List unpaid bills
    question: What bills are still unpaid?
  - id: PostPayments_GetCustodianAndDateAsync
    intent: List unpaid bills by custodian
    question: Which bills are unpaid for a given custodian?
  - id: PostPayments_GetV1BillingPostPaymentsFFandDate
    intent: List unpaid bills for a fund family
    question: What bills are still unpaid for a fund family?
  - id: PostPayments_GetBillPaymentForFFandDateAsync
    intent: List unpaid bills by fund family (grid view)
    question: Can I get the unpaid bills grid for a fund family?
  phrasing_ops: 17
  slug: orion-advisor-solutions-billing-postpayments-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/Products API from Orion Advisor Solutions — 2 operation(s) for billing/products.
  name: Orion Advisor Solutions Billing/Products API
  phrasing_intents:
  - id: BillingProduct_Get
    intent: List bill products
    question: Which billing products can I see?
  - id: BillingProduct_GetEntityByKeyAsync
    intent: Get a bill product by key
    question: How do I look up one billing product by its key?
  - id: BillingProduct_CreateEntityAsync
    intent: Create a bill product
    question: How do I create a new billing product?
  phrasing_ops: 3
  slug: orion-advisor-solutions-billing-products-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/RecalcProcess API from Orion Advisor Solutions — 1 operation(s) for billing/recalcprocess.
  name: Orion Advisor Solutions Billing/Recalc Process API
  phrasing_intents:
  - id: BillGenerator_GetHangFireProgressById
    intent: Get the progress of a recalculation job
    question: Has the billing recalculation job finished?
  phrasing_ops: 1
  slug: orion-advisor-solutions-billing-recalcprocess-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/ReceiveableSummary API from Orion Advisor Solutions — 1 operation(s) for billing/receiveablesummary.
  name: Orion Advisor Solutions Billing/Receiveable Summary API
  phrasing_intents:
  - id: Billing_GetRecievablesAsync
    intent: Summarize receivables
    question: What receivables are outstanding?
  phrasing_ops: 1
  slug: orion-advisor-solutions-billing-receiveablesummary-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/ReferralPayments API from Orion Advisor Solutions — 7 operation(s) for billing/referralpayments.
  name: Orion Advisor Solutions Billing/Referral Payments API
  phrasing_intents:
  - id: ReferralPayments_GetAllReferralPayments
    intent: List referral payments
    question: Which referral payments have been made to a given payee?
  - id: ReferralPayments_ActionTransfer
    intent: Calculate and create a referral batch
    question: How do I calculate referral payments and create a batch?
  - id: ReferralPayments_GetAllBatches
    intent: List referral payment batches
    question: What referral payment batches exist?
  - id: ReferralPayments_GetBatchById
    intent: Get a referral payment batch
    question: What is in a particular referral batch?
  - id: ReferralPayments_GetCounts
    intent: Get referral payment counts for the UI
    question: How many referral payments are there for a payee?
  - id: ReferralPayments_DeletePaymentsAsync
    intent: Delete referral payments asynchronously
    question: How do I delete referral payments in the background?
  - id: ReferralPayments_GetAllPayees
    intent: List payees with referral payments
    question: Which payees have received referral payments?
  phrasing_ops: 7
  slug: orion-advisor-solutions-billing-referralpayments-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/ReferralPayouts API from Orion Advisor Solutions — 2 operation(s) for billing/referralpayouts.
  name: Orion Advisor Solutions Billing/Referral Payouts API
  phrasing_intents:
  - id: ReferralPayouts_GetAll
    intent: List referral payouts
    question: Which referral payouts have I set up?
  - id: ReferralPayouts_CreateEntityAsync
    intent: Create a referral payout plan
    question: How do I set up a new payout plan for my referrals?
  - id: ReferralPayouts_GetByPayoutIdAsync
    intent: Get a referral payout plan
    question: What are the details of one referral payout plan?
  - id: ReferralPayouts_UpdateEntityAsync
    intent: Update a referral payout plan
    question: Can I change the amount on an existing referral payout?
  - id: ReferralPayouts_DeleteItemAsync
    intent: Delete a referral payout plan
    question: Can I delete a referral payout plan?
  phrasing_ops: 5
  slug: orion-advisor-solutions-billing-referralpayouts-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/RelatedBillingClient API from Orion Advisor Solutions — 2 operation(s) for billing/relatedbillingclient.
  name: Orion Advisor Solutions Billing/Related Billing Client API
  phrasing_intents:
  - id: Billing_GetRelatedBillingClients
    intent: List related billing clients
    question: Which billing clients are related to a client?
  - id: Billing_GetRelatedBillingClientsById
    intent: Get a related billing client
    question: Can I look up one related billing client by key?
  phrasing_ops: 2
  slug: orion-advisor-solutions-billing-relatedbillingclient-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/RevenuePayout API from Orion Advisor Solutions — 10 operation(s) for billing/revenuepayout.
  name: Orion Advisor Solutions Billing/Revenue Payout API
  phrasing_intents:
  - id: RevenuePayout_Get
    intent: List revenue payout reports
    question: Which revenue payout reports exist?
  - id: RevenuePayout_CreateAsync
    intent: Create a revenue payout report
    question: How do I create a revenue payout report for a date?
  - id: RevenuePayout_GetById
    intent: Get a revenue payout report
    question: How do I fetch one revenue payout report by id?
  - id: RevenuePayout_GetDetails
    intent: Get details of a revenue payout report
    question: What are the details of a revenue payout report?
  - id: RevenuePayout_GetDefaultPaymentAsync
    intent: Get a default payment for a payout report
    question: What default payment is proposed for a revenue payout report?
  - id: RevenuePayout_GetPaymentReportsAsync
    intent: List payment reports for a payout report
    question: Which payment reports exist for a revenue payout report?
  - id: RevenuePayout_GetPayments
    intent: List payments for a payout report
    question: What payments have been made for a revenue payout report?
  - id: RevenuePayout_CreatePaymentAsync
    intent: Record a payment against a payout report
    question: How do I record a payment against a revenue payout report?
  phrasing_ops: 11
  slug: orion-advisor-solutions-billing-revenuepayout-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/Run API from Orion Advisor Solutions — 1 operation(s) for billing/run.
  name: Orion Advisor Solutions Billing/Run API
  phrasing_intents:
  - id: Billing_RunIndirectManagementFeeAdjScript
    intent: Run the indirect management fee adjustment
    question: How do I adjust indirect management fees for a date range?
  phrasing_ops: 1
  slug: orion-advisor-solutions-billing-run-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/Schedules API from Orion Advisor Solutions — 12 operation(s) for billing/schedules.
  name: Orion Advisor Solutions Billing/Schedules API
  phrasing_intents:
  - id: BillSchedules_Get
    intent: List billing schedules
    question: Which billing schedules are set up for a given entity?
  - id: BillSchedules_CreateEntityAsync
    intent: Create a billing schedule
    question: How do I set up a new billing schedule for a sub-advisor?
  - id: BillSchedules_GetEntityByKeyAsync
    intent: Get a billing schedule
    question: What are the details of one billing schedule?
  - id: BillSchedules_UpdateEntityAsync
    intent: Update a billing schedule
    question: How do I change an existing billing schedule?
  - id: BillSchedules_DeleteAsync
    intent: Delete a billing schedule
    question: How do I remove a billing schedule?
  - id: BillSchedules_UpdateEntity
    intent: Calculate a fee breakdown
    question: How much would a client owe under a billing schedule for a given amount?
  - id: BillSchedules_GetAssignedSchedules
    intent: List billing schedules assigned to an entity
    question: Which billing schedules are assigned to a particular entity?
  - id: BillSchedules_GetV1BillingSchedulesBillScheduleDetailHistory
    intent: List billing schedule detail history
    question: What changes have been made to a billing schedule detail?
  phrasing_ops: 16
  slug: orion-advisor-solutions-billing-schedules-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/SyncCashtoEclipse API from Orion Advisor Solutions — 1 operation(s) for billing/synccashtoeclipse.
  name: Orion Advisor Solutions Billing/Sync Cashto Eclipse API
  phrasing_intents:
  - id: Billing_BillingSyncCashToEclipse
    intent: Sync cash balances between Orion and Eclipse
    question: How do I push a client's cash balance from Orion into Eclipse?
  phrasing_ops: 1
  slug: orion-advisor-solutions-billing-synccashtoeclipse-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/Transactions API from Orion Advisor Solutions — 13 operation(s) for billing/transactions.
  name: Orion Advisor Solutions Billing/Transactions API
  phrasing_intents:
  - id: BillTransaction_GetAll
    intent: List billing transactions
    question: How do I list every billing transaction?
  - id: BillTransaction_GetEntityByKeyAsync
    intent: Get one billing transaction
    question: How do I look up a single billing transaction by its key?
  - id: BillTransaction_AutomateCashflowsProcess
    intent: Process cashflow automation on demand
    question: How do I run cashflow automation for a date range?
  - id: BillTransaction_GetAutomateCashflowSettingsAsync
    intent: Get cashflow automation settings
    question: What cashflow automation settings are configured?
  - id: BillTransaction_UpdateAutomateCashflowSettingsAsync
    intent: Update cashflow automation settings
    question: How do I change the cashflow automation threshold?
  - id: BillTransaction_GetV1BillingTransactionsConsolidated
    intent: List consolidated billing transactions
    question: How do I get a consolidated list of billing transactions?
  - id: BillTransaction_GetFeeExcludedTransactionsAsync
    intent: List fee-excluded transactions
    question: Which transactions were done to or from fee-excluded assets?
  - id: BillTransaction_GetFeeExcludedAssetsTestAsync
    intent: Test the fee-excluded assets transaction
    question: Is there a test endpoint for the transaction sleeve cashflows?
  phrasing_ops: 14
  slug: orion-advisor-solutions-billing-transactions-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/UpdateBillaccountItem API from Orion Advisor Solutions — 1 operation(s) for billing/updatebillaccountitem.
  name: Orion Advisor Solutions Billing/Update Billaccount Item API
  phrasing_intents:
  - id: BillGenerator_UpdateBillaccountItemAsync
    intent: Update a bill account item
    question: Can I change the amount or status of a bill account item?
  phrasing_ops: 1
  slug: orion-advisor-solutions-billing-updatebillaccountitem-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/UpdateNotes API from Orion Advisor Solutions — 1 operation(s) for billing/updatenotes.
  name: Orion Advisor Solutions Billing/Update Notes API
  phrasing_intents:
  - id: BillPayment_CreateNewItemsAsync
    intent: Create confirm overview notes
    question: How do I add notes to a billing confirm overview?
  phrasing_ops: 1
  slug: orion-advisor-solutions-billing-updatenotes-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Billing/ValidateImport API from Orion Advisor Solutions — 19 operation(s) for billing/validateimport.
  name: Orion Advisor Solutions Billing/Validate Import API
  phrasing_intents:
  - id: ValidateImportAccountReferralSchedules_ImportAccountReferralSchedulesAsync
    intent: Validate an account referral schedule import
    question: Can I validate a file of account referral schedules before importing it?
  - id: BillingValidateImportFeeHierarchy_ImportFeeHierarchyAsync
    intent: Validate a fee hierarchy import
    question: Can I validate an Excel file of fee hierarchy data before importing it?
  - id: BillingValidateImportFeeHierarchy_ImportHierarchyAssignmentsAsync
    intent: Import fee hierarchy assignments
    question: How do I load processed fee hierarchy data into tblFeeHierarchy?
  - id: BillingValidateImportFeeHierarchy_GetCsvTemplate
    intent: Get the fee hierarchy import CSV template
    question: What does the CSV template for fee hierarchy imports look like?
  - id: BillingValidateImportFeeHierarchy_GetXlsTemplate
    intent: Get the fee hierarchy import XLS template
    question: Is there an XLS template for importing fee hierarchy data?
  - id: BillingValidateImportFeeHierarchy_GetXlsxTemplate
    intent: Get the fee hierarchy import XLSX template
    question: Can I download the fee hierarchy import template as an XLSX file?
  - id: BillingValidateImportPartialExclusion_ImportPayForAccountAsync
    intent: Validate a pay-for-account partial exclusion import
    question: Can I validate a file of pay-for-account exclusions before importing it?
  - id: BillingValidateImportPartialExclusion_ImportExclusionsAsync
    intent: Import validated partial exclusion data
    question: How do I insert the processed partial exclusion data into the database?
  phrasing_ops: 19
  slug: orion-advisor-solutions-billing-validateimport-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Blogging/Blogs API from Orion Advisor Solutions — 3 operation(s) for blogging/blogs.
  name: Orion Advisor Solutions Blogging/Blogs API
  phrasing_intents:
  - id: Blogs_GetAll
    intent: List all my blogs
    question: Which blogs have I written?
  - id: Blogs_UpdateItems
    intent: Mass update my blogs
    question: Can I update several of my blogs in one request?
  - id: Blogs_CreateBlog
    intent: Create a new blog
    question: How do I publish a new blog post?
  - id: Blogs_GetItemByKey
    intent: Get a blog by key
    question: How do I fetch one blog by its key?
  - id: Blogs_UpdateBlog
    intent: Update one blog
    question: Can I edit a single blog post?
  - id: Blogs_DeleteItem
    intent: Delete a blog
    question: How do I delete a blog?
  - id: Blogs_GetSimpleEntities
    intent: List simple blog entities
    question: Can I get just the titles and keys of my blogs?
  phrasing_ops: 7
  slug: orion-advisor-solutions-blogging-blogs-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Blogging/Emails API from Orion Advisor Solutions — 10 operation(s) for blogging/emails.
  name: Orion Advisor Solutions Blogging/Emails API
  phrasing_intents:
  - id: Emails_GetAttachmentBlobFile
    intent: Download an email attachment
    question: How do I download the raw file of an attachment on a received email?
  - id: Emails_GetAll
    intent: List emails in a folder
    question: How do I list all the emails in a particular folder?
  - id: Emails_GetItemByKey
    intent: Get an email by key
    question: How do I fetch a single email when I know its key?
  - id: Emails_DeleteItem
    intent: Delete an email
    question: How do I delete an email I no longer need?
  - id: Emails_GetMailBoxes
    intent: List email mailboxes
    question: What mailboxes are available for my email account?
  - id: Emails_CreateEmailAsync
    intent: Send a new email
    question: How do I send a new email to a list of recipients?
  - id: Emails_ActionDelete
    intent: Delete all received emails
    question: How do I delete every received email in one go?
  - id: Emails_ActionMarkRead
    intent: Mark all received emails as read
    question: How do I mark all my received emails as read at once?
  phrasing_ops: 11
  slug: orion-advisor-solutions-blogging-emails-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Blogging/Newsfeed API from Orion Advisor Solutions — 23 operation(s) for blogging/newsfeed.
  name: Orion Advisor Solutions Blogging/Newsfeed API
  phrasing_intents:
  - id: Newsfeed_GetAllAsync
    intent: List a user's newsfeed posts
    question: How do I see all the blog posts a client has published?
  - id: NewsfeedAdmin_GetAll
    intent: List all newsfeed items for an admin
    question: As an admin, how do I see every newsfeed item regardless of status?
  - id: NewsfeedAdmin_CreateNewsfeedAsync
    intent: Create a newsfeed item
    question: How do I add a new blog post to the newsfeed?
  - id: NewsfeedAdmin_GetItemByKey
    intent: Get a newsfeed item by key
    question: How do I fetch one newsfeed item by its key?
  - id: NewsfeedAdmin_UpdateNewsfeedAsync
    intent: Update a newsfeed item
    question: How do I edit an existing newsfeed item?
  - id: NewsfeedAdmin_ActionStatus
    intent: Activate or deactivate newsfeeds
    question: How do I turn on or off all newsfeeds at once?
  - id: NewsfeedAdmin_ActionDelete
    intent: Delete newsfeed items
    question: How do I delete newsfeed items?
  - id: NewsfeedAdmin_CreateAdvisorMaterialNewsfeedAsync
    intent: Create an advisor material newsfeed item
    question: How do I create a newsfeed item for advisor materials?
  phrasing_ops: 25
  slug: orion-advisor-solutions-blogging-newsfeed-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Compliance/Archive API from Orion Advisor Solutions — 5 operation(s) for compliance/archive.
  name: Orion Advisor Solutions Compliance/Archive API
  phrasing_intents:
  - id: ReportPdfArchive_GetAllAsync
    intent: List all report PDF archive items
    question: What report PDFs are currently stored in the compliance archive?
  - id: ReportPdfArchive_CreateEntityAsync
    intent: Create a report PDF archive configuration
    question: How do I add a new report PDF archive entry for compliance?
  - id: ReportPdfArchive_UpdateEntityAsync
    intent: Update a report PDF archive configuration
    question: Can I change the upload target of an existing report PDF archive?
  - id: ReportPdfArchive_DeleteEntityAsync
    intent: Delete a report PDF archive configuration
    question: How do I remove a report PDF archive configuration?
  - id: ReportPdfArchive_TestMetaDataAsync
    intent: Test a report PDF archive's metadata
    question: Can I test a report PDF archive's metadata download for a date range?
  - id: ReportPdfArchive_Test
    intent: Test an SFTP upload target for compliance archives
    question: Can I check that my compliance archive target accepts SFTP uploads?
  - id: ReportPdfArchive_GetTypes
    intent: List report PDF archive types
    question: What types of report PDF archives are available?
  phrasing_ops: 7
  slug: orion-advisor-solutions-compliance-archive-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Compliance/AuditRequests API from Orion Advisor Solutions — 16 operation(s) for compliance/auditrequests.
  name: Orion Advisor Solutions Compliance/Audit Requests API
  phrasing_intents:
  - id: AuditRequests_PostV1ComplianceAuditRequests
    intent: Create a compliance audit request
    question: How do I start a new compliance audit request for a client?
  - id: AuditRequests_GetAllAttachmentsZip
    intent: Download all attachments of an audit request
    question: How do I download every attachment on a compliance audit request as a zip?
  - id: AuditRequests_GetEntityByKey
    intent: Get a compliance audit request by key
    question: How do I look up a compliance audit request by its key?
  - id: AuditRequests_UpdateEntityAsync
    intent: Update a compliance audit request
    question: How do I change the due date or items on an existing audit request?
  - id: AuditRequests_ActionDelete
    intent: Delete a compliance audit request
    question: How do I delete a compliance audit request and all its attached records?
  - id: AuditRequests_GenerateDataQueryAsync
    intent: Generate a CSV report attachment for an audit request
    question: How do I generate a CSV report attachment for an audit request?
  - id: AuditRequests_GetList
    intent: List items on an audit request
    question: What items are on a particular compliance audit request?
  - id: AuditRequests_GetCategories
    intent: List default audit request categories
    question: What default categories are available for audit requests?
  phrasing_ops: 22
  slug: orion-advisor-solutions-compliance-auditrequests-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Compliance/AuditTests API from Orion Advisor Solutions — 27 operation(s) for compliance/audittests.
  name: Orion Advisor Solutions Compliance/Audit Tests API
  phrasing_intents:
  - id: AuditTest_GetResultRowsAsync
    intent: List rows of an audit test result
    question: How do I see every row in one audit test result?
  - id: AuditTest_GetResultRowsCached
    intent: Get cached grid rows for an audit test result
    question: Can I fetch the cached slick grid rows for an audit test result?
  - id: AuditTest_DownloadAllAttachments
    intent: Download all attachments of an audit test result
    question: How do I download every attachment attached to a compliance test result?
  - id: AuditTest_DownloadAttachments
    intent: Download a single attachment of a test result row
    question: How do I download one attachment from a compliance test result row?
  - id: AuditTest_ActiveScheduleAsync
    intent: End a compliance test schedule
    question: How do I end a compliance test schedule that is still running?
  - id: AuditTest_GetCategories
    intent: List compliance test categories
    question: What categories are available for compliance tests?
  - id: AuditTest_UpdateCategories
    intent: Rename a compliance test category
    question: How do I rename a category used for compliance tests?
  - id: AuditTest_DeleteCategory
    intent: Delete a compliance test category
    question: How do I delete a category used for compliance tests?
  phrasing_ops: 31
  slug: orion-advisor-solutions-compliance-audittests-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Compliance/Bcc API from Orion Advisor Solutions — 10 operation(s) for compliance/bcc.
  name: Orion Advisor Solutions Compliance/Bcc API
  phrasing_intents:
  - id: Bcc_GetAccountsAsync
    intent: List accounts with BCC access
    question: Which accounts can a given user access through BCC?
  - id: Bcc_GetConsultantsAsync
    intent: List consultants
    question: Who are the consultants in the BCC system?
  - id: Bcc_SendConsultantsEmailAsync
    intent: Email consultants
    question: How do I email a group of consultants?
  - id: Bcc_GetHoldingsAsync
    intent: List account holdings
    question: What holdings does a user have access to?
  - id: Bcc_GetRepresentativesAsync
    intent: List household representatives
    question: Who are the representatives of a household?
  - id: Bcc_RedirectAsync
    intent: Redirect to the Orion Connect web app
    question: How do I send a user to a page in Orion Connect?
  - id: Bcc_GetSimple
    intent: List platforms the user can access
    question: Which platforms can the logged-in user access?
  - id: Bcc_GetTransactionsAsync
    intent: List account transactions
    question: What transactions has a user accessed?
  phrasing_ops: 10
  slug: orion-advisor-solutions-compliance-bcc-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Compliance/Dashboard API from Orion Advisor Solutions — 4 operation(s) for compliance/dashboard.
  name: Orion Advisor Solutions Compliance/Dashboard API
  phrasing_intents:
  - id: CompassDashboard_GetCompassInform
    intent: Load the Inform widget on the compliance dashboard
    question: What does the Inform widget on the compliance dashboard show?
  - id: CompassDashboard_GetOpenAuditsAsync
    intent: Load open audits for the compliance dashboard
    question: What open audits are waiting on the compliance dashboard?
  - id: CompassDashboard_GetLexisNexisAsync
    intent: Load open LexisNexis checks for the compliance dashboard
    question: What open LexisNexis checks are on the compliance dashboard?
  - id: CompassDashboard_GetOpenTestsAsync
    intent: Load open tests for the compliance dashboard
    question: What open tests are waiting on the compliance dashboard?
  phrasing_ops: 4
  slug: orion-advisor-solutions-compliance-dashboard-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Compliance/Disclose API from Orion Advisor Solutions — 22 operation(s) for compliance/disclose.
  name: Orion Advisor Solutions Compliance/Disclose API
  phrasing_intents:
  - id: Disclose_GetAdvAumByTypeAsync
    intent: Populate ADV AUM tiles by type
    question: How do I get ADV AUM for a specific client category on a date?
  - id: Disclose_GetDetailAsync
    intent: Get the detail result for an ADV AUM type
    question: What does the detail grid show for an ADV AUM type?
  - id: Disclose_GetV1ComplianceDiscloseByTypeByAsOfDateDetailByCacheKey
    intent: Retrieve a cached ADV AUM detail grid
    question: How do I fetch a previously generated ADV AUM detail grid?
  - id: Disclose_Get13FSummaryReportTileAsync
    intent: Get the 13F summary report
    question: How do I get the 13F summary report for a date?
  - id: Disclose_GetAsync
    intent: Populate the 13F filing requirements tile
    question: How do I see the 13F filing requirements for a date?
  - id: Disclose_GetAdvAssetCategories
    intent: List ADV asset categories
    question: What asset categories are available for ADV AUM reporting?
  - id: Disclose_GetAdvClientCategories
    intent: List ADV client categories
    question: What client categories are used in ADV AUM reporting?
  - id: Disclose_UpdateAdvAssetCategoriesAsync
    intent: Reset ADV asset categories
    question: How do I reset the ADV asset categories to default?
  phrasing_ops: 22
  slug: orion-advisor-solutions-compliance-disclose-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Compliance/Filter API from Orion Advisor Solutions — 1 operation(s) for compliance/filter.
  name: Orion Advisor Solutions Compliance/Filter API
  phrasing_intents:
  - id: ComplianceFilter_GetFilterListAsync
    intent: List filter choices for a compliance type
    question: What filter options are available for a compliance type?
  phrasing_ops: 1
  slug: orion-advisor-solutions-compliance-filter-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Compliance/Inform API from Orion Advisor Solutions — 141 operation(s) for compliance/inform.
  name: Orion Advisor Solutions Compliance/Inform API
  phrasing_intents:
  - id: Inform_DeleteConnectionWithNoAccountsAsync
    intent: Delete an Inform connection
    question: How do I disconnect an account from Inform when it has no accounts?
  - id: Inform_AccessPersonsActive
    intent: Activate or deactivate an access person
    question: How do I activate an access person record?
  - id: Inform_NewAccessPersons
    intent: Create access person records
    question: How do I create new access person records with a status?
  - id: Inform_GetAccessPerson
    intent: Get an access person record
    question: What are the details of a specific access person?
  - id: Inform_UpdateAccessPerson
    intent: Update an access person record
    question: How do I change an access person's job title or email?
  - id: Inform_CloseAllAccessPersonAsync
    intent: Close all access persons at once
    question: How do I revoke all access for a person across the system in one call?
  - id: Inform_CloseAllAccessPersonPreclearancesAsync
    intent: Close all access person preclearances
    question: How do I close all preclearances for an access person?
  - id: Inform_InformBrokenConnectionEmailsAsync
    intent: Email broken connection notices
    question: How do I send email notices about broken connections?
  phrasing_ops: 162
  slug: orion-advisor-solutions-compliance-inform-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Compliance/InformEmail API from Orion Advisor Solutions — 3 operation(s) for compliance/informemail.
  name: Orion Advisor Solutions Compliance/Inform Email API
  phrasing_intents:
  - id: InformEmailTemplate_UpdateEmailTemplateAsync
    intent: Update an Inform email template
    question: How do I change the subject or body of an Inform email template?
  - id: InformEmailTemplate_GetInformEmailTemplates
    intent: List Inform email templates
    question: Which Inform email templates are available?
  - id: InformEmailTemplate_SendTestEmail
    intent: Send a test Inform email
    question: Can I send a test email to check an Inform template?
  phrasing_ops: 3
  slug: orion-advisor-solutions-compliance-informemail-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Compliance/RiskDashboard API from Orion Advisor Solutions — 6 operation(s) for compliance/riskdashboard.
  name: Orion Advisor Solutions Compliance/Risk Dashboard API
  phrasing_intents:
  - id: RiskDashboard_GetAccountAlertsAsync
    intent: List account alerts for a broker dealer
    question: Which account alerts are showing up on the risk dashboard for a broker dealer?
  - id: RiskDashboard_GetNonRegisteredStates
    intent: List states a broker dealer is not registered in
    question: Which states is a broker dealer not registered in?
  - id: RiskDashboard_GetOutOfToleranceAsync
    intent: List accounts out of tolerance for a number of days
    question: Which accounts are out of tolerance for a given number of days?
  - id: RiskDashboard_GetOutOfToleranceDaysAsync
    intent: Get the days-out-of-tolerance setting
    question: How many days out of tolerance does the risk dashboard use?
  - id: RiskDashboard_GetRiskTilesAsync
    intent: Get data for risk and suitability tiles
    question: What data populates the risk and suitability tiles on the dashboard?
  - id: RiskDashboard_GetRiskDashboardSettingsAsync
    intent: Get risk dashboard settings
    question: What are the current risk dashboard settings?
  - id: RiskDashboard_UpdateRiskDashboardSettingsAsync
    intent: Edit risk dashboard settings
    question: How do I change the settings for the risk dashboard?
  phrasing_ops: 7
  slug: orion-advisor-solutions-compliance-riskdashboard-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Configuration/{configuration} API from Orion Advisor Solutions — 1 operation(s) for configuration/{configuration}.
  name: Orion Advisor Solutions Configuration/{configuration} API
  phrasing_intents:
  - id: ConfigurationService_GetConfiguration
    intent: Get a configuration
    question: How do I read a configuration by name?
  phrasing_ops: 1
  slug: orion-advisor-solutions-configuration-configuration-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Configuration/raw API from Orion Advisor Solutions — 1 operation(s) for configuration/raw.
  name: Orion Advisor Solutions Configuration/raw API
  phrasing_intents:
  - id: ConfigurationService_GetRawConfiguration
    intent: Get a raw configuration value
    question: How do I read a raw configuration value by name?
  phrasing_ops: 1
  slug: orion-advisor-solutions-configuration-raw-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/ABCompare API from Orion Advisor Solutions — 1 operation(s) for confirm/abcompare.
  name: Orion Advisor Solutions Confirm/AB Compare API
  phrasing_intents:
  - id: ConfirmABFormatCompare_GetABFormatComparisonDifferencesAsync
    intent: Get AB format comparison differences
    question: What differences were found in the AB format comparison for a date range?
  - id: ConfirmABFormatCompare_UpdateSignOffOnDifferencesAsync
    intent: Sign off on AB format differences
    question: How do I confirm the AB format differences?
  phrasing_ops: 2
  slug: orion-advisor-solutions-confirm-abcompare-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/AccountMergeBatch API from Orion Advisor Solutions — 4 operation(s) for confirm/accountmergebatch.
  name: Orion Advisor Solutions Confirm/Account Merge Batch API
  phrasing_intents:
  - id: AccountMergeBatch_GetAccountMergeBatchSummaryListAsync
    intent: List account merge batches
    question: Which account merge batches have been run?
  - id: AccountMergeBatch_GetAccountMergeBatchByIdAsync
    intent: Get an account merge batch
    question: What is the status of a specific account merge batch?
  - id: AccountMergeBatch_CancelAccountMergeBatchAsync
    intent: Cancel an account merge batch
    question: Can I cancel all pending and errored rows in an account merge batch?
  - id: AccountMergeBatch_RetryAccountMergeBatchAsync
    intent: Retry errored rows in a merge batch
    question: Can I retry only the rows that errored in an account merge batch?
  phrasing_ops: 4
  slug: orion-advisor-solutions-confirm-accountmergebatch-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/AccountMergeBatchDetail API from Orion Advisor Solutions — 2 operation(s) for confirm/accountmergebatchdetail.
  name: Orion Advisor Solutions Confirm/Account Merge Batch Detail API
  phrasing_intents:
  - id: AccountMergeBatchDetail_GetAccountMergeBatchDetailsAsync
    intent: List account merge batch detail rows
    question: Which accounts are queued for merge in a batch?
  - id: AccountMergeBatchDetail_GetAccountMergeBatchDetailsByBatchIdAsync
    intent: Get account merge rows for a batch
    question: What accounts are in one specific merge batch?
  - id: AccountMergeBatchDetail_UpdateAccountMergeBatchDetailsAsync
    intent: Cancel or retry account merge rows
    question: How do I cancel all accounts in a merge batch?
  phrasing_ops: 3
  slug: orion-advisor-solutions-confirm-accountmergebatchdetail-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/AccountRestore API from Orion Advisor Solutions — 1 operation(s) for confirm/accountrestore.
  name: Orion Advisor Solutions Confirm/Account Restore API
  phrasing_intents:
  - id: AccountRestore_GetRestoreAccountSimpleAsync
    intent: Look up account restore data by account number
    question: How do I get account restore data for a list of account numbers in Orion Connect?
  phrasing_ops: 1
  slug: orion-advisor-solutions-confirm-accountrestore-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/AccountRestoreBatch API from Orion Advisor Solutions — 3 operation(s) for confirm/accountrestorebatch.
  name: Orion Advisor Solutions Confirm/Account Restore Batch API
  phrasing_intents:
  - id: AccountRestoreBatch_GetAccountRestoreBatchSummaryListAsync
    intent: List account restore batches
    question: Which account restore batches have been run?
  - id: AccountRestoreBatch_CreateAccountRestoreBatchesAsync
    intent: Create an account restore batch
    question: How do I start a batch of account restores?
  - id: AccountRestoreBatch_GetAccountRestoreBatchDetailsAsync
    intent: Get details of an account restore batch
    question: What accounts are in a particular restore batch?
  - id: AccountRestoreBatch_RetryBatchAsync
    intent: Retry a failed account restore batch
    question: How do I reprocess an account restore batch that failed?
  phrasing_ops: 4
  slug: orion-advisor-solutions-confirm-accountrestorebatch-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/Alternative API from Orion Advisor Solutions — 31 operation(s) for confirm/alternative.
  name: Orion Advisor Solutions Confirm/Alternative API
  phrasing_intents:
  - id: AIPAssetReview_GetAsync
    intent: Compare provider and Orion asset review rows
    question: How do I see the provider's alternative asset review rows versus Orion's calculation?
  - id: AIPAssetReview_PostAsync
    intent: Insert or replace alternative asset review rows
    question: How do I load alternative asset review rows from my provider into Orion?
  - id: ArchIntegration_PostAsync
    intent: Force on-demand Arch integration for assets
    question: How do I trigger Arch integration for specific assets on a date range?
  - id: AssetValuation_Get
    intent: Get alternative asset valuations
    question: What are the alternative valuations for an asset as of a date?
  - id: AssetValuation_UpdateValuationsAsync
    intent: Bulk update alternative valuations
    question: How do I bulk update alternative valuations in Orion?
  - id: AssetValuation_PostAsync
    intent: Insert or overwrite alternative valuations
    question: How do I load alternative valuations into Orion?
  - id: AssetValuation_UpdateValuationAsync
    intent: Update one alternative valuation
    question: How do I change the valuation of one asset on a specific date?
  - id: AssetValuation_DeleteAssetValuationAsync
    intent: Delete an alternative valuation
    question: How do I remove an alternative valuation from Orion?
  phrasing_ops: 47
  slug: orion-advisor-solutions-confirm-alternative-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/CorporateAction API from Orion Advisor Solutions — 12 operation(s) for confirm/corporateaction.
  name: Orion Advisor Solutions Confirm/Corporate Action API
  phrasing_intents:
  - id: CorporateActionProcessing_Get
    intent: List corporate action processing tasks
    question: Which corporate action processing tasks have an effective date between two dates?
  - id: CorporateActionProcessing_CreateEntityAsync
    intent: Add a corporate action processing task
    question: How do I add a new corporate action processing task to the database?
  - id: CorporateActionProcessing_GetEntityByKey
    intent: Get a corporate action processing task
    question: What are the details of one corporate action processing task?
  - id: CorporateActionProcessing_UpdateEntityAsync
    intent: Update a corporate action processing task
    question: How do I change the status of a corporate action processing task?
  - id: CorporateActionProcessing_DeleteEntityByKey
    intent: Delete a corporate action processing task
    question: How do I delete a corporate action processing task?
  - id: CorporateActionProcessing_ActionProcessTaskAsync
    intent: Process a corporate action task
    question: How do I perform a task on a corporate action processing task?
  - id: CorporateActionProcessing_GetDetail
    intent: List corporate action processing tasks with details
    question: Can I get corporate action processing tasks along with their details?
  - id: CorporateActionProcessing_UpdateEntityDetailAsync
    intent: Update a corporate action processing task with details
    question: How do I update a corporate action processing task with its details?
  phrasing_ops: 19
  slug: orion-advisor-solutions-confirm-corporateaction-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/CustomImportFiles API from Orion Advisor Solutions — 4 operation(s) for confirm/customimportfiles.
  name: Orion Advisor Solutions Confirm/Custom Import Files API
  phrasing_intents:
  - id: CustomImportFiles_Get
    intent: List custom import files
    question: Which custom import files have I access to for confirming?
  - id: CustomImportFiles_GetEntityByKey
    intent: Get a custom import file
    question: How do I look up one custom import file by its key?
  - id: CustomImportFiles_GetHistory
    intent: List custom import file history
    question: Can I see the history of custom import files I've worked with?
  - id: CustomImportFiles_GetProcessing
    intent: List custom import files in progress
    question: Which custom import files are still being processed?
  phrasing_ops: 4
  slug: orion-advisor-solutions-confirm-customimportfiles-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/CustomImports API from Orion Advisor Solutions — 2 operation(s) for confirm/customimports.
  name: Orion Advisor Solutions Confirm/Custom Imports API
  phrasing_intents:
  - id: CustomImports_Get
    intent: List custom imports I can confirm
    question: Which custom imports have I been given access to for confirmation?
  - id: CustomImports_GetEntityByKey
    intent: Get one custom import by key
    question: How do I look up a single custom import by its key?
  phrasing_ops: 2
  slug: orion-advisor-solutions-confirm-customimports-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/DatabaseBackupFileRestore API from Orion Advisor Solutions — 1 operation(s) for confirm/databasebackupfilerestore.
  name: Orion Advisor Solutions Confirm/Database Backup File Restore API
  phrasing_intents:
  - id: DatabaseBackupFileRestore_GetAllDatabaseBackupFileRestoreHistoryAsync
    intent: List database backup file restore history
    question: Has Orion tried to restore any database backup files recently?
  - id: DatabaseBackupFileRestore_ExecuteDatabaseBackupFileRestoreHistoryAsync
    intent: Restore a database from a backup file
    question: How do I restore a database from a backup file?
  phrasing_ops: 2
  slug: orion-advisor-solutions-confirm-databasebackupfilerestore-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/DataQueryEntityExcludes API from Orion Advisor Solutions — 3 operation(s) for confirm/dataqueryentityexcludes.
  name: Orion Advisor Solutions Confirm/Data Query Entity Excludes API
  phrasing_intents:
  - id: DataQueryEntityExcludes_Get
    intent: List data query entity excludes
    question: Which data queries are excluded for my client?
  - id: DataQueryEntityExcludes_Create
    intent: Exclude an entity from a data query
    question: How do I stop a data query from returning a particular entity?
  - id: DataQueryEntityExcludes_GetByKey
    intent: Get one data query entity exclude
    question: What are the details of a specific entity exclude?
  - id: DataQueryEntityExcludes_Update
    intent: Update a data query entity exclude
    question: Can I change the entity or expiration on an existing exclude?
  - id: DataQueryEntityExcludes_Delete
    intent: Delete a data query entity exclude
    question: How do I remove an entity exclude?
  - id: DataQueryEntityExcludes_ActionDelete
    intent: Bulk delete data query entity excludes
    question: Can I bulk delete several entity excludes at once?
  phrasing_ops: 6
  slug: orion-advisor-solutions-confirm-dataqueryentityexcludes-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/DownloadFiles API from Orion Advisor Solutions — 39 operation(s) for confirm/downloadfiles.
  name: Orion Advisor Solutions Confirm/Download Files API
  phrasing_intents:
  - id: DownloadFiles_GetAll
    intent: List files ready to confirm
    question: Which files are ready for confirmation in Orion?
  - id: DownloadFiles_GetFileDetails
    intent: Get details of a file ready to confirm
    question: What details are available for a file I'm about to confirm?
  - id: DownloadFiles_UpdateFileDetailsRoute
    intent: Update a file's confirm route
    question: Can I change the route a file takes through confirmation?
  - id: DownloadFiles_GetFileDetailByKey
    intent: Get one detail record of a file
    question: Can I fetch a single detail record from a file by its key?
  - id: DownloadFiles_UpdateFileDetail
    intent: Update a detail record of a file
    question: Can I edit a single detail record on a file I'm confirming?
  - id: DownloadFiles_FindReplace
    intent: Find and replace text in a file's details
    question: Can I bulk replace text in a file's detail records?
  - id: DownloadFiles_ActionPrefix
    intent: Add a prefix to a file's detail records
    question: Can I add a prefix to every detail record of a file?
  - id: DownloadFiles_ActionProper
    intent: Capitalize detail records properly
    question: Can I fix the capitalization of detail records in a file?
  phrasing_ops: 45
  slug: orion-advisor-solutions-confirm-downloadfiles-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/DownloadFormat API from Orion Advisor Solutions — 3 operation(s) for confirm/downloadformat.
  name: Orion Advisor Solutions Confirm/Download Format API
  phrasing_intents:
  - id: DownloadSubFormatSchedulerDefault_GetAllDownloadSubFormatSchedulerDefaultsByDownloadFormatIdAsync
    intent: Get a download format's scheduler defaults
    question: What schedule and folder does a download format use for its scheduler defaults?
  - id: DownloadSubFormatSchedulerDefault_BulkUpdateDownloadSubFormatSchedulerDefaultsAsync
    intent: Update scheduler defaults for all sub-types
    question: How do I change the schedule and folder for every sub-type of a download format?
  - id: DownloadSubFormatSchedulerDefault_RemoveCostBasisDownloadSubFormatSchedulerDefaultsByKeyAsync
    intent: Delete cost basis scheduler defaults
    question: How do I remove the cost basis rows from a download format's scheduler defaults?
  phrasing_ops: 3
  slug: orion-advisor-solutions-confirm-downloadformat-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/DownloadFormats API from Orion Advisor Solutions — 10 operation(s) for confirm/downloadformats.
  name: Orion Advisor Solutions Confirm/Download Formats API
  phrasing_intents:
  - id: DownloadFormats_Get
    intent: List download formats
    question: Which download formats can I access?
  - id: DownloadFormats_CreateAsync
    intent: Create a download format
    question: How do I create a new download format?
  - id: DownloadFormats_GetByKeyAsync
    intent: Get a download format
    question: How do I look up one download format by key?
  - id: DownloadFormats_UpdateAsync
    intent: Update a download format
    question: How do I change the name or cost basis of an existing download format?
  - id: DownloadFormats_GetMarkupByKeyAsync
    intent: Get a download format's XML markup
    question: Where do I get the XML that defines a download format?
  - id: DownloadFormats_UpdateMarkupAsync
    intent: Update a download format's XML markup
    question: How do I change the XML that defines a download format?
  - id: DownloadFormats_UpdateRectypeAsync
    intent: Update a download format's record type by version
    question: How do I change a download format's record type for a specific version?
  - id: DownloadFormats_PutV1ConfirmDownloadFormatsByKeyRectypeByVersionCode
    intent: Update a download format's record type by version
    question: How do I update a download format's record type for a version using the version path?
  phrasing_ops: 14
  slug: orion-advisor-solutions-confirm-downloadformats-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/DownloadFormatSourceDefault API from Orion Advisor Solutions — 7 operation(s) for confirm/downloadformatsourcedefault.
  name: Orion Advisor Solutions Confirm/Download Format Source Default API
  phrasing_intents:
  - id: DownloadFormatSourceDefault_Get
    intent: List download format source defaults
    question: Which download format source defaults are configured for my user?
  - id: DownloadFormatSourceDefault_CreateDownloadSourceDefaultAsync
    intent: Create a download format source default
    question: How do I set up a new download format source default for a file transmission?
  - id: DownloadFormatSourceDefault_GetByKeyAsync
    intent: Get a download format source default
    question: What transmit method and file pattern does a specific download format source default use?
  - id: DownloadFormatSourceDefault_UpdateDownloadFormatSourceDefaultAsync
    intent: Update a download format source default
    question: How do I change the transmit method of an existing download format source default?
  - id: DownloadFormatSourceDefault_PutV1ConfirmDownloadFormatSourceDefaultByKeyBySubtypeId
    intent: Update a source default for a sub-type
    question: Can I update a download format source default for one sub-type of a format?
  - id: DownloadFormatSourceDefault_BulkUpdateDownloadFormatSourceDefaultsAsync
    intent: Bulk update download format source defaults
    question: Is there a way to update many download format source defaults at once?
  - id: DownloadFormatSourceDefault_AddSftpKeyFileAsync
    intent: Add an SFTP key file to a source default
    question: How do I upload an SFTP key file to a download format source default?
  - id: DownloadFormatSourceDefault_PostV1ConfirmDownloadFormatSourceDefaultKeyFileByKeyBySubtypeId
    intent: Add an SFTP key file to a source default by sub-type
    question: Can I attach an SFTP key file to a source default for a specific sub-type?
  phrasing_ops: 9
  slug: orion-advisor-solutions-confirm-downloadformatsourcedefault-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/DownloadFormatVersion API from Orion Advisor Solutions — 2 operation(s) for confirm/downloadformatversion.
  name: Orion Advisor Solutions Confirm/Download Format Version API
  phrasing_intents:
  - id: DownloadFormatVersions_GetDownloadFormatVersionsAsync
    intent: List download formats for confirm
    question: Which download formats does the confirm step support?
  - id: DownloadFormatVersions_GetDownloadFormatVersionsForDatabasesAsync
    intent: List confirm versions per AL client
    question: What confirm format version is set for each AL client?
  - id: DownloadFormatVersions_SaveAllDownloadFormatVersionsForDatabasesAsync
    intent: Set confirm format versions for AL clients
    question: How do I set the confirm download format version for every AL client?
  phrasing_ops: 3
  slug: orion-advisor-solutions-confirm-downloadformatversion-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/DownloadMap API from Orion Advisor Solutions — 10 operation(s) for confirm/downloadmap.
  name: Orion Advisor Solutions Confirm/Download Map API
  phrasing_intents:
  - id: Confirm_UpdateDownloadMapAsync
    intent: Update a download mapping for an account
    question: How do I change the Orion table and external code on a download mapping for an account?
  - id: Confirm_DeletedownloadMapAsync
    intent: Delete a download mapping for an account
    question: How do I remove an account-level download mapping?
  - id: Confirm_GetDownloadMapAsync
    intent: List account-level download mappings
    question: Which Orion tables and external codes are mapped for an account?
  - id: Confirm_CreateDownloadMapAsync
    intent: Create a download mapping for an account
    question: How do I map an Orion table to an external code for an account?
  - id: DownloadMapCommon_Get
    intent: List common download mappings
    question: What common Orion-to-external mappings exist across all accounts?
  - id: DownloadMapCommon_CreateEntityAsync
    intent: Create a common download mapping
    question: How do I add a common Orion-to-external mapping for all accounts?
  - id: DownloadMapCommon_GetEntityByKeyAsync
    intent: Get a common download mapping
    question: What table and external code does a common download mapping use?
  - id: DownloadMapCommon_UpdateEntityAsync
    intent: Update a common download mapping
    question: How do I change the Orion key on a common download mapping?
  phrasing_ops: 19
  slug: orion-advisor-solutions-confirm-downloadmap-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/DownloadPositionProcess API from Orion Advisor Solutions — 2 operation(s) for confirm/downloadpositionprocess.
  name: Orion Advisor Solutions Confirm/Download Position Process API
  phrasing_intents:
  - id: DownloadPositionProcesses_GetPositionSettings
    intent: Get sleeve rules for position processes
    question: What sleeve rules are configured for position processes?
  - id: DownloadPositionProcesses_SavePositionProcesses
    intent: Save sleeve rules for position processes
    question: How do I save sleeve rules for position processes?
  phrasing_ops: 2
  slug: orion-advisor-solutions-confirm-downloadpositionprocess-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/DownloadProcess API from Orion Advisor Solutions — 6 operation(s) for confirm/downloadprocess.
  name: Orion Advisor Solutions Confirm/Download Process API
  phrasing_intents:
  - id: DownloadProcess_GetDownloadProcessesByTypeAsync
    intent: List confirm download processes for a type
    question: Which confirm download processes exist for a given download process type?
  - id: DownloadProcessAutoScrubAdHocBatch_GetAutoScrubAdHocBatchesAsync
    intent: List ad-hoc AutoScrub batches
    question: What ad-hoc AutoScrub batches have been created?
  - id: DownloadProcessAutoScrubAdHocBatch_CreateAutoScrubAdHocBatchAsync
    intent: Create an ad-hoc AutoScrub batch
    question: How do I queue a batch of transactions for AutoScrub?
  - id: DownloadProcessAutoScrubAdHocBatch_GetAutoScrubAdHocBatchByIdAsync
    intent: Get an ad-hoc AutoScrub batch
    question: What status is a particular ad-hoc AutoScrub batch in?
  - id: DownloadProcessAutoScrubAdHocBatch_UpdateAutoScrubAdHocBatchAsync
    intent: Cancel an ad-hoc AutoScrub batch
    question: How do I cancel an ad-hoc AutoScrub batch?
  - id: DownloadProcessAutoScrubAdHocBatch_StartAutoScrubAdHocBatchAsync
    intent: Start processing an ad-hoc AutoScrub batch
    question: How do I kick off processing of an ad-hoc AutoScrub batch?
  - id: DownloadProcess_GetConfigurationByTypeAsync
    intent: Get a download process type's configurations
    question: Which ALClient lists are configured for a download process type?
  - id: DownloadProcess_SaveConfigurationByTypeAsync
    intent: Replace a download process type's configurations
    question: How do I replace all download process configurations for a type?
  phrasing_ops: 10
  slug: orion-advisor-solutions-confirm-downloadprocess-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/DownloadScrubAutomation API from Orion Advisor Solutions — 2 operation(s) for confirm/downloadscrubautomation.
  name: Orion Advisor Solutions Confirm/Download Scrub Automation API
  phrasing_intents:
  - id: DownloadScrubAutomation_GetScrubAutomationSettings
    intent: Get sleeve scrub automation settings
    question: What sleeve rules are configured for download scrubbing?
  - id: DownloadScrubAutomation_SavePositionProcesses
    intent: Save sleeve scrub automation settings
    question: How do I save my sleeve scrub automation rules?
  phrasing_ops: 2
  slug: orion-advisor-solutions-confirm-downloadscrubautomation-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/DownloadSourceNote API from Orion Advisor Solutions — 2 operation(s) for confirm/downloadsourcenote.
  name: Orion Advisor Solutions Confirm/Download Source Note API
  phrasing_intents:
  - id: DownloadSourceNote_GetDownloadSourceNotesAsync
    intent: List all download source notes
    question: Where can I see the full list of download source notes in Orion Connect?
  - id: DownloadSourceNote_UpsertDownloadSourceNoteAsync
    intent: Create or update a download source note
    question: How do I add an analyst note to a download source?
  phrasing_ops: 2
  slug: orion-advisor-solutions-confirm-downloadsourcenote-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/DownloadSources API from Orion Advisor Solutions — 19 operation(s) for confirm/downloadsources.
  name: Orion Advisor Solutions Confirm/Download Sources API
  phrasing_intents:
  - id: DownloadSources_GetAll
    intent: List confirmed download sources
    question: Which download sources have been confirmed for the current portfolio?
  - id: DownloadSources_GetItem
    intent: Get one confirmed download source
    question: How do I look up a single confirmed download source by id?
  - id: DownloadSources_DeleteAsync
    intent: Delete a confirmed download source
    question: How do I remove a confirmed download source?
  - id: DownloadSourceHistoryReader_GetDownloadSourceHistoryUnencryptedAsync
    intent: View unencrypted download source history
    question: Can I see the unencrypted audit history of download sources?
  - id: DownloadSources_PutV1ConfirmDownloadSourcesListDelete
    intent: Confirm a download sources list for deletion
    question: How do I confirm a list of download sources for deletion?
  - id: DownloadSources_GetProperties
    intent: Get download source properties
    question: What properties can I set on a download source?
  - id: DownloadSources_GetReconAll
    intent: List all download source recon records
    question: How do I get every download source reconciliation record?
  - id: DownloadSourceSchedules_Get
    intent: List download source schedules
    question: Which download sources have schedules set up?
  phrasing_ops: 22
  slug: orion-advisor-solutions-confirm-downloadsources-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/DownloadTextModification API from Orion Advisor Solutions — 2 operation(s) for confirm/downloadtextmodification.
  name: Orion Advisor Solutions Confirm/Download Text Modification API
  phrasing_intents:
  - id: DownloadTextModification_GetAllAsync
    intent: Download text modifications for a format
    question: How do I download the text modifications Orion applies to a download format?
  - id: DownloadTextModification_UpdateAsync
    intent: Update text modifications for a format
    question: How do I change an existing text modification for a download format?
  - id: DownloadTextModification_AddAsync
    intent: Add a text modification for a format
    question: How do I add a new text modification to a download format?
  - id: DownloadTextModification_GetAllModificationTypes
    intent: List text modification types
    question: What kinds of text modifications can I apply to a download format?
  phrasing_ops: 4
  slug: orion-advisor-solutions-confirm-downloadtextmodification-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/DuplicateAccountMapping API from Orion Advisor Solutions — 2 operation(s) for confirm/duplicateaccountmapping.
  name: Orion Advisor Solutions Confirm/Duplicate Account Mapping API
  phrasing_intents:
  - id: ConfirmationDuplicateAccountMapping_GetDuplicateAccountMappings
    intent: List duplicate account mappings
    question: Which accounts in the advisor database have duplicate mappings?
  - id: ConfirmationDuplicateAccountMapping_SaveDuplicateAccountMappings
    intent: Confirm or update duplicate account mappings
    question: How do I confirm a duplicate account mapping?
  - id: ConfirmationDuplicateAccountMapping_DeleteDuplicateAccountMappings
    intent: Delete duplicate account mappings
    question: How do I remove duplicate account mappings?
  phrasing_ops: 3
  slug: orion-advisor-solutions-confirm-duplicateaccountmapping-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/Exclusions API from Orion Advisor Solutions — 10 operation(s) for confirm/exclusions.
  name: Orion Advisor Solutions Confirm/Exclusions API
  phrasing_intents:
  - id: DownloadExclusions_GetAsync
    intent: Get an account's confirm exclusions
    question: Which funds are excluded from download for a given account?
  - id: DownloadExclusions_CreateEntityAsync
    intent: Create a confirm exclusions record
    question: How do I add a fund exclusion for an account?
  - id: DownloadExclusions_GetEntityByKey
    intent: Get a confirm exclusions record by key
    question: What are the details of a specific confirm exclusion record?
  - id: DownloadExclusions_UpdateEntityAsync
    intent: Update a confirm exclusions record
    question: How do I change the notes on an existing exclusion record?
  - id: DownloadExclusions_DeleteAsync
    intent: Delete a confirm exclusions record
    question: How do I remove an exclusion record?
  - id: DownloadExclusions_ActionUpdateAdvisorNotesAsync
    intent: Update advisor notes on exclusions
    question: How do I add notes to several exclusion records at once?
  - id: DownloadExclusions_ActionDeleteAsync
    intent: Run the async delete action for download exclusions
    question: Can I trigger the bulk delete action for download exclusions with a cancellation token?
  - id: DownloadExclusions_GetAllCommonDownloadExclusions
    intent: List common download exclusions
    question: Which funds are excluded across all accounts by default?
  phrasing_ops: 13
  slug: orion-advisor-solutions-confirm-exclusions-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/ExclusionSync API from Orion Advisor Solutions — 3 operation(s) for confirm/exclusionsync.
  name: Orion Advisor Solutions Confirm/Exclusion Sync API
  phrasing_intents:
  - id: ExclusionSync_Get
    intent: List exclusion reconciliation job statuses
    question: Which exclusion reconciliation jobs have run this month?
  - id: ExclusionSync_GetByKey
    intent: Get one exclusion reconciliation job status
    question: What is the status of a specific exclusion reconciliation job?
  - id: ExclusionSync_ExclusionSyncSignOffAsync
    intent: Sign off exclusion reconciliation jobs
    question: How do I approve a batch of exclusion reconciliation jobs?
  phrasing_ops: 3
  slug: orion-advisor-solutions-confirm-exclusionsync-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/FileExports API from Orion Advisor Solutions — 3 operation(s) for confirm/fileexports.
  name: Orion Advisor Solutions Confirm/File Exports API
  phrasing_intents:
  - id: FileExport_GetAllFileExportsAsync
    intent: List Matrix B50 file exports
    question: Which Matrix B50 file exports have been prepared for upload?
  - id: FileExport_SendFileAsync
    intent: Send a Matrix B50 file export to its target
    question: How do I transmit a prepared Matrix B50 file to its upload target?
  - id: FileExport_GetFileByIdAsync
    intent: Download a Matrix B50 file export
    question: How do I download the actual Matrix B50 file for a file export?
  phrasing_ops: 3
  slug: orion-advisor-solutions-confirm-fileexports-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/Groups API from Orion Advisor Solutions — 11 operation(s) for confirm/groups.
  name: Orion Advisor Solutions Confirm/Groups API
  phrasing_intents:
  - id: ConfirmGroups_Get
    intent: List confirm groups
    question: Which confirm groups exist in Orion Confirm?
  - id: ConfirmGroups_CreateEntity
    intent: Create a confirm group
    question: How do I create a new confirm group for a user?
  - id: ConfirmGroups_GetDataQueryList
    intent: List data queries in a confirm group
    question: What data queries are in a given confirm group?
  - id: ConfirmGroups_GetDataQuery
    intent: Get one data query in a confirm group
    question: Can I fetch a single data query from a confirm group?
  - id: ConfirmGroups_UpsertDataQuery
    intent: Create or update a confirm group data query
    question: How do I save a new data query into a confirm group?
  - id: ConfirmGroups_DeleteConfirmGroupDataQuery
    intent: Delete a data query from a confirm group
    question: Can I remove a report from a confirm group?
  - id: ConfirmGroups_PutV1ConfirmGroupsByConfirmGroupKeyDataQueriesList
    intent: Replace all data queries in a confirm group
    question: How do I overwrite every data query in a confirm group at once?
  - id: ConfirmGroups_PostV1ConfirmGroupsByConfirmGroupKeyDataQueriesList
    intent: Add a data query to a confirm group
    question: How do I add a single report to a confirm group?
  phrasing_ops: 18
  slug: orion-advisor-solutions-confirm-groups-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/HeldAway API from Orion Advisor Solutions — 14 operation(s) for confirm/heldaway.
  name: Orion Advisor Solutions Confirm/Held Away API
  phrasing_intents:
  - id: HeldAway_GetAccountData
    intent: List accounts with held-away confirm errors
    question: Which accounts have held-away confirm errors in a date range?
  - id: HeldAway_GetAssetValueChangeWithErrors
    intent: List held-away asset value changes with errors
    question: Which held-away accounts have asset value changes that failed confirm?
  - id: HeldAway_GetTransactionsByAccounts
    intent: List held-away transactions for accounts
    question: What transactions are held away for certain accounts?
  - id: HeldAway_AcceptableConfirmErrorAsync
    intent: Mark held-away confirm errors as acceptable
    question: How do I accept held-away confirm errors so they stop showing?
  - id: HeldAway_RefreshConfirmErrorsAsync
    intent: Refresh held-away confirm error counts
    question: Can I refresh the held-away confirm error counts for my accounts?
  - id: HeldAway_UpdateExcludedFromPositionOnly
    intent: Set excluded-from-position-only on a held-away account
    question: How do I mark a held-away account as excluded from position-only?
  - id: HeldAway_GetAssetsByAccount
    intent: List held-away assets for an account
    question: Which held-away assets does an account have?
  - id: HeldAway_GetV1ConfirmHeldAwayAssetValueConfirmError
    intent: List held-away asset value confirm errors
    question: Which held-away assets have value confirm errors?
  phrasing_ops: 14
  slug: orion-advisor-solutions-confirm-heldaway-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/InterfaceReconciliations API from Orion Advisor Solutions — 6 operation(s) for confirm/interfacereconciliations.
  name: Orion Advisor Solutions Confirm/Interface Reconciliations API
  phrasing_intents:
  - id: InterfaceReconciliations_Get
    intent: List account reconciliations
    question: Which transactions are open on my reconciliations?
  - id: InterfaceReconciliations_GetByKey
    intent: Get one interface reconciliation
    question: How do I look up a single interface reconciliation by its key?
  - id: InterfaceReconciliations_GetDownloadSourceName
    intent: Get a download source's name
    question: What is the name of a download source?
  - id: InterfaceReconciliations_GetReconCompleteNotification
    intent: Get the recon complete notification
    question: What does the recon complete notification look like?
  - id: InterfaceReconciliations_SendReconCompleteNotificationAsync
    intent: Send a recon complete notification
    question: How do I email a recon complete notification to a list of recipients?
  - id: InterfaceReconciliations_GetCounts
    intent: Count unconfirmed records
    question: How many records are still unconfirmed?
  - id: InterfaceReconciliations_GetReconStatus
    intent: Get the reconciliation status
    question: What is the current reconciliation status?
  phrasing_ops: 7
  slug: orion-advisor-solutions-confirm-interfacereconciliations-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/InterfaceSyncs API from Orion Advisor Solutions — 4 operation(s) for confirm/interfacesyncs.
  name: Orion Advisor Solutions Confirm/Interface Syncs API
  phrasing_intents:
  - id: InterfaceSyncs_Get
    intent: List interface reconciliation syncs
    question: Which interface reconciliation syncs ran between two dates?
  - id: InterfaceSyncs_GetByKey
    intent: Get an interface sync
    question: What is the status of one interface reconciliation sync?
  - id: InterfaceSyncs_InterfaceSyncSignOffAsync
    intent: Sign off interface reconciliation syncs
    question: How do I approve a batch of interface reconciliation syncs?
  - id: InterfaceSyncs_GetInterfaceSyncsByFile
    intent: List interface syncs for a file
    question: Which interface syncs were processed for a file between two dates?
  phrasing_ops: 4
  slug: orion-advisor-solutions-confirm-interfacesyncs-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/localexclusion API from Orion Advisor Solutions — 4 operation(s) for confirm/localexclusion.
  name: Orion Advisor Solutions Confirm/localexclusion API
  phrasing_intents:
  - id: ConfirmDownloadLocalExclusion_Get
    intent: Confirm a local exclusion for a download
    question: How do I confirm whether a local exclusion was set for a download?
  - id: ConfirmDownloadLocalExclusion_ValidateAdvisorNumber
    intent: Validate an advisor number for local exclusions
    question: How do I confirm an advisor number against local exclusion rules?
  - id: ConfirmDownloadLocalExclusion_DeleteAsync
    intent: Delete local exclusion records
    question: How do I remove local exclusion records in bulk?
  - id: ConfirmDownloadLocalExclusion_BulkUpsertAsync
    intent: Bulk upsert local exclusion records
    question: How do I create or update many local exclusion records at once?
  phrasing_ops: 4
  slug: orion-advisor-solutions-confirm-localexclusion-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/MatrixCashActivityGemini API from Orion Advisor Solutions — 3 operation(s) for confirm/matrixcashactivitygemini.
  name: Orion Advisor Solutions Confirm/Matrix Cash Activity Gemini API
  phrasing_intents:
  - id: MatrixCashActivityGemini_ConvertAsync
    intent: Convert a Matrix cash activity file
    question: How do I convert a Matrix cash activity file into another format?
  - id: MatrixCashActivityGemini_InspectAsync
    intent: Inspect a Matrix cash activity file
    question: Can I preview a Matrix cash activity file before converting it?
  - id: MatrixCashActivityGemini_ValidateAsync
    intent: Validate a Matrix cash activity file
    question: How do I check a Matrix cash activity file for errors before converting it?
  phrasing_ops: 3
  slug: orion-advisor-solutions-confirm-matrixcashactivitygemini-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/MissingPriceSyncs API from Orion Advisor Solutions — 4 operation(s) for confirm/missingpricesyncs.
  name: Orion Advisor Solutions Confirm/Missing Price Syncs API
  phrasing_intents:
  - id: MissingPriceSyncs_Get
    intent: List price sync jobs with missing prices
    question: Which price sync jobs are still missing prices?
  - id: MissingPriceSyncs_GetByKey
    intent: Get a price sync job
    question: What is the status of one price sync job?
  - id: MissingPriceSyncs_UpdatePriceNoteAsync
    intent: Add a price note to price sync jobs
    question: Can I add a note explaining why prices are missing on sync jobs?
  - id: MissingPriceSyncs_SyncSignOffAsync
    intent: Sign off price sync jobs
    question: Can I sign off on price sync jobs that are missing prices?
  phrasing_ops: 4
  slug: orion-advisor-solutions-confirm-missingpricesyncs-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/Overview API from Orion Advisor Solutions — 52 operation(s) for confirm/overview.
  name: Orion Advisor Solutions Confirm/Overview API
  phrasing_intents:
  - id: ConfirmOverview_Get
    intent: List confirm overview records
    question: Which confirm overview records can I see?
  - id: ConfirmOverviewDashboardAccountsNotInFiles_GetAllItems
    intent: List accounts missing from files
    question: Which accounts are missing from the files I uploaded?
  - id: ConfirmOverviewDashboardAccountsNotInFiles_RefreshData
    intent: Refresh accounts not in file data
    question: How do I refresh the accounts not in file dashboard?
  - id: ConfirmOverviewDashboardAccountsNotInFiles_SignOff
    intent: Sign off the accounts-not-in-file dashboard
    question: How do I sign off the dashboard for accounts not in the files?
  - id: ConfirmOverview_ActionDeleteAsync
    intent: Delete confirm overview records
    question: How do I delete confirm overview records?
  - id: ConfirmOverview_FixShares005Async
    intent: Confirm the shares 005 fix for a date
    question: How do I fix the shares 005 rule for a specific date?
  - id: ConfirmOverview_ActionReConfirmAsync
    intent: Re-confirm the overview
    question: How do I re-confirm the overview after fixing errors?
  - id: ConfirmOverview_RefreshDataAsync
    intent: Refresh the overview data
    question: How do I refresh the Confirm overview data?
  phrasing_ops: 56
  slug: orion-advisor-solutions-confirm-overview-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/Pgp API from Orion Advisor Solutions — 3 operation(s) for confirm/pgp.
  name: Orion Advisor Solutions Confirm/Pgp API
  phrasing_intents:
  - id: ConfirmPgp_DecryptAsync
    intent: Decrypt a PGP-encrypted message
    question: How do I decrypt a signed PGP message from a confirm user?
  - id: ConfirmPgp_EncryptAsync
    intent: Encrypt a message for a PGP confirm user
    question: How do I send a message to a confirm user that only they can read?
  - id: ConfirmPgp_GetUserIdsAsync
    intent: List PGP user IDs for confirm users
    question: Which PGP user IDs are registered for confirm users?
  phrasing_ops: 3
  slug: orion-advisor-solutions-confirm-pgp-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/Recon API from Orion Advisor Solutions — 8 operation(s) for confirm/recon.
  name: Orion Advisor Solutions Confirm/Recon API
  phrasing_intents:
  - id: AgentActionReview_GetAsync
    intent: List agent action review items
    question: Which agent action review items were created for a client in a date range?
  - id: AgentActionReview_SaveAgentNextBestActionRatingsAsync
    intent: Rate agent next-best-action items
    question: How do I tell the agent whether its next-best-action suggestions were accurate?
  - id: AgentActionReview_RefreshDataAsync
    intent: Refresh agent action review data
    question: Can I reload the agent action review data for a client?
  - id: AgentActionReview_RefreshDataByDatabaseAsync
    intent: Refresh agent action review data from the database
    question: How do I force agent action review data to reload from the database?
  - id: AgentActionReview_GetReconCasesAsync
    intent: List recon cases
    question: What reconciliations are open for a client?
  - id: AgentActionReview_GetReconCaseAnalystReviewAsync
    intent: Get an analyst's review of a recon case
    question: What did the analyst say about a particular recon case?
  - id: AgentActionReview_SaveReconCaseAnalystReviewAsync
    intent: Save an analyst's review of a recon case
    question: How do I record an analyst's rating on a recon case?
  - id: AgentActionReview_CreateReconCaseSalesforceCaseAsync
    intent: Create a Salesforce case from a recon case
    question: Can I turn a recon case into a Salesforce case?
  phrasing_ops: 32
  slug: orion-advisor-solutions-confirm-recon-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/ReconJobStatuses API from Orion Advisor Solutions — 1 operation(s) for confirm/reconjobstatuses.
  name: Orion Advisor Solutions Confirm/Recon Job Statuses API
  phrasing_intents:
  - id: ReconJobStatuses_Get
    intent: List reconciliation job statuses
    question: Which reconciliation jobs ran between two dates?
  phrasing_ops: 1
  slug: orion-advisor-solutions-confirm-reconjobstatuses-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/RecordTypes API from Orion Advisor Solutions — 1 operation(s) for confirm/recordtypes.
  name: Orion Advisor Solutions Confirm/Record Types API
  phrasing_intents:
  - id: RecordTypes_GetSimpleAll
    intent: List file record types for import
    question: Which file record types can I import into Orion?
  phrasing_ops: 1
  slug: orion-advisor-solutions-confirm-recordtypes-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/Results API from Orion Advisor Solutions — 2 operation(s) for confirm/results.
  name: Orion Advisor Solutions Confirm/Results API
  phrasing_intents:
  - id: ConfirmGroupDataQueryResultsAccess_GetAllItems
    intent: List Confirm Group data query results
    question: Which Confirm Group data query results have been saved?
  - id: ConfirmGroupDataQueryResultsAccess_CreateEntity
    intent: Add a Confirm Group data query result
    question: How do I save a new Confirm Group data query result?
  - id: ConfirmGroupDataQueryResultsAccess_GetEntityByKey
    intent: Get a Confirm Group data query result
    question: How do I look up one Confirm Group data query result by key?
  - id: ConfirmGroupDataQueryResultsAccess_UpdateEntity
    intent: Update a Confirm Group data query result
    question: Can I correct the result count on a Confirm Group data query result?
  phrasing_ops: 4
  slug: orion-advisor-solutions-confirm-results-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/Rules API from Orion Advisor Solutions — 2 operation(s) for confirm/rules.
  name: Orion Advisor Solutions Confirm/Rules API
  phrasing_intents:
  - id: Rules_Get
    intent: List confirm rules
    question: Which rules are configured for confirm?
  - id: Rules_CreateRule
    intent: Create a confirm rule
    question: How do I add a new rule for confirm?
  - id: Rules_GetByKey
    intent: Get a confirm rule
    question: What are the settings of one confirm rule?
  - id: Rules_UpdateRule
    intent: Update a confirm rule
    question: How do I change the number of days a confirm rule allows?
  - id: Rules_Delete
    intent: Delete a confirm rule
    question: How do I remove a confirm rule?
  phrasing_ops: 5
  slug: orion-advisor-solutions-confirm-rules-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/SchedulerMaintenance API from Orion Advisor Solutions — 2 operation(s) for confirm/schedulermaintenance.
  name: Orion Advisor Solutions Confirm/Scheduler Maintenance API
  phrasing_intents:
  - id: SchedulerMaintenance_Get
    intent: List scheduler maintenance items
    question: Which scheduler maintenance items are configured?
  - id: SchedulerMaintenance_UpdateSchedulerMaintenanceAsync
    intent: Update a scheduler maintenance item
    question: How do I save changes to a scheduler maintenance item in Orion Connect?
  - id: SchedulerMaintenance_GetByKeyAsync
    intent: Get a scheduler maintenance item
    question: What does one scheduler maintenance item contain?
  - id: SchedulerMaintenance_PutV1ConfirmSchedulerMaintenanceByKey
    intent: Update a scheduler maintenance item
    question: How do I change a maintenance task's rule or run order?
  phrasing_ops: 4
  slug: orion-advisor-solutions-confirm-schedulermaintenance-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/SignOffs API from Orion Advisor Solutions — 4 operation(s) for confirm/signoffs.
  name: Orion Advisor Solutions Confirm/Sign Offs API
  phrasing_intents:
  - id: SignOffs_Get
    intent: List sign-offs I can access
    question: Which sign-offs have I been asked to approve?
  - id: SignOffs_GetByKey
    intent: Get one sign-off by key
    question: How do I fetch a single sign-off by its key?
  - id: SignOffs_SignOff
    intent: Sign off on a confirmation
    question: How do I approve a sign-off?
  - id: SignOffs_GetSimple
    intent: List sign-offs as simple items
    question: Can I get a short list of sign-offs without details?
  phrasing_ops: 4
  slug: orion-advisor-solutions-confirm-signoffs-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/SleeveSettings API from Orion Advisor Solutions — 2 operation(s) for confirm/sleevesettings.
  name: Orion Advisor Solutions Confirm/Sleeve Settings API
  phrasing_intents:
  - id: DownloadSleeveSettings_GetSleeveSettings
    intent: Get the sleeve rules
    question: What sleeve rules are currently set for confirm downloads?
  - id: DownloadSleeveSettings_SaveSleeveRules
    intent: Save sleeve rules
    question: How do I save custom sleeve rules for confirm downloads?
  phrasing_ops: 2
  slug: orion-advisor-solutions-confirm-sleevesettings-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/StatusTypes API from Orion Advisor Solutions — 1 operation(s) for confirm/statustypes.
  name: Orion Advisor Solutions Confirm/Status Types API
  phrasing_intents:
  - id: StatusTypes_Get
    intent: List confirmation status types
    question: Which status types can a confirmation be in?
  phrasing_ops: 1
  slug: orion-advisor-solutions-confirm-statustypes-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/SyncDashboard API from Orion Advisor Solutions — 2 operation(s) for confirm/syncdashboard.
  name: Orion Advisor Solutions Confirm/Sync Dashboard API
  phrasing_intents:
  - id: SyncDashboard_GetAsync
    intent: List sync types for the confirm dashboard
    question: Which sync types are available for the confirm dashboard?
  - id: SyncDashboard_GetCountsAsync
    intent: Get daily sync error counts for the confirm dashboard
    question: How many confirm sync errors happened each day?
  phrasing_ops: 2
  slug: orion-advisor-solutions-confirm-syncdashboard-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/SyncTypes API from Orion Advisor Solutions — 1 operation(s) for confirm/synctypes.
  name: Orion Advisor Solutions Confirm/Sync Types API
  phrasing_intents:
  - id: SyncTypes_Get
    intent: List sync types
    question: Which sync types can I confirm?
  phrasing_ops: 1
  slug: orion-advisor-solutions-confirm-synctypes-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/TaxCenter API from Orion Advisor Solutions — 6 operation(s) for confirm/taxcenter.
  name: Orion Advisor Solutions Confirm/Tax Center API
  phrasing_intents:
  - id: Confirm_ActionReviewedAsync
    intent: Set the reviewed flag on cost basis records
    question: How do I mark cost basis records as reviewed in the tax center?
  - id: Confirm_GetCountsAsync
    intent: Count records in the tax center
    question: How many records are in the tax center?
  - id: Confirm_GetDownloadSourceSummary
    intent: Summarize records by download source
    question: Which download sources have records in the tax center?
  - id: Confirm_GetErrorsAsync
    intent: List tax center errors by id
    question: What errors occurred during my tax center confirmations?
  - id: Confirm_GetTaxErrorAudit
    intent: Get a tax error audit
    question: What does the tax error audit show?
  - id: Confirm_UpdateTaxErrorAuditAsync
    intent: Update the tax error audit
    question: How do I update the tax error audit?
  phrasing_ops: 6
  slug: orion-advisor-solutions-confirm-taxcenter-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/TaxError API from Orion Advisor Solutions — 8 operation(s) for confirm/taxerror.
  name: Orion Advisor Solutions Confirm/Tax Error API
  phrasing_intents:
  - id: TaxError_GetAllAsync
    intent: List all tax errors
    question: What tax errors have been flagged across the whole portfolio?
  - id: TaxError_UpdateRealizedAcquiredDateAsync
    intent: Correct the acquired date of a realized asset
    question: How do I fix the acquisition date on a realized position?
  - id: TaxError_UpdateRealizedCostAmountAsync
    intent: Correct the cost amount of a realized asset
    question: How do I fix the cost basis amount on a realized position?
  - id: TaxError_GetRealizedErrorsAsync
    intent: List realized tax errors
    question: Which tax errors are on realized positions?
  - id: TaxError_UpdateUnrealizedAcquiredDateAsync
    intent: Correct the acquired date of an unrealized asset
    question: How do I fix the acquisition date on an unrealized position?
  - id: TaxError_UpdateUnrealizedCostAmountAsync
    intent: Correct the cost amount of an unrealized asset
    question: How do I fix the cost basis amount on an unrealized position?
  - id: TaxError_GetFilteredAsync
    intent: List unrealized tax errors
    question: Which tax errors are on unrealized positions?
  - id: TaxError_UpdateReviewedValueAsync
    intent: Mark tax errors as reviewed
    question: How do I mark tax errors as reviewed?
  phrasing_ops: 8
  slug: orion-advisor-solutions-confirm-taxerror-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/UploadFormats API from Orion Advisor Solutions — 2 operation(s) for confirm/uploadformats.
  name: Orion Advisor Solutions Confirm/Upload Formats API
  phrasing_intents:
  - id: UploadFormats_Get
    intent: List upload formats I can confirm
    question: Which upload formats can I confirm for my Orion account?
  - id: UploadFormats_GetByKey
    intent: Get one upload format by key
    question: How do I look up a single upload format by its key?
  phrasing_ops: 2
  slug: orion-advisor-solutions-confirm-uploadformats-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Confirm/UploadTarget API from Orion Advisor Solutions — 3 operation(s) for confirm/uploadtarget.
  name: Orion Advisor Solutions Confirm/Upload Target API
  phrasing_intents:
  - id: UploadTarget_GetAsync
    intent: Get the confirm upload target
    question: What is the target URL for confirming an uploaded file?
  - id: UploadTarget_CreateUploadTargetAsync
    intent: Create an upload target
    question: How do I add a new upload target for confirm files?
  - id: UploadTarget_GetByKeyAsync
    intent: Get an upload target by key
    question: How do I look up one upload target by its key?
  - id: UploadTarget_UpdateUploadTargetAsync
    intent: Update an upload target
    question: How do I change the transmit method of an existing upload target?
  - id: UploadTarget_Delete
    intent: Delete an upload target
    question: How do I remove an upload target?
  - id: UploadTarget_ActionDelete
    intent: Delete upload targets in bulk
    question: Can I delete several upload targets at once?
  phrasing_ops: 6
  slug: orion-advisor-solutions-confirm-uploadtarget-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Dashboards/Cards API from Orion Advisor Solutions — 3 operation(s) for dashboards/cards.
  name: Orion Advisor Solutions Dashboards/Cards API
  phrasing_intents:
  - id: Cards_GetCardByNameAsync
    intent: Get a dashboard card by type and name
    question: How do I fetch a dashboard card when I know its type and name?
  - id: Cards_UpdateCardSettingsAsync
    intent: Resize or rename a dashboard card
    question: How do I change the size of a dashboard card?
  - id: Cards_GetCardsSimpleAsync
    intent: List dashboard cards of a type
    question: What cards of a given type are on my dashboard?
  phrasing_ops: 3
  slug: orion-advisor-solutions-dashboards-cards-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The DataMaintenance/DataProvider API from Orion Advisor Solutions — 18 operation(s) for datamaintenance/dataprovider.
  name: Orion Advisor Solutions Data Maintenance/Data Provider API
  phrasing_intents:
  - id: DataProviderSetup_GetAllSetupsAsync
    intent: List all data provider setups
    question: Which data provider setups are registered?
  - id: DataProviderSetup_UpdateAndProcessDataProviderSetupStepAsync
    intent: Update a data provider setup step
    question: How do I update a step on an existing data provider setup?
  - id: DataProviderSetup_CreateDataProviderSetupAsync
    intent: Create a data provider setup
    question: How do I create a new data provider setup for a data source?
  - id: DataProviderSetup_GetSetupByIdAsync
    intent: Get a data provider setup
    question: What are the details of one data provider setup?
  - id: DataProviderSetup_AdminOverrideStepAsync
    intent: Override a data provider setup step
    question: How do I force a data provider setup step past a failure?
  - id: DataProviderSetup_DeleteDataProviderSetupAsync
    intent: Delete a data provider setup
    question: How do I delete a data provider setup?
  - id: DataProviderSetup_GetInputDatapointsAsync
    intent: List input datapoints of a setup
    question: What input datapoints does a data provider setup expect?
  - id: DataProviderSetup_SendHelpEmailAsync
    intent: Send a help email about a setup
    question: How do I send a help email about a data provider setup?
  phrasing_ops: 26
  slug: orion-advisor-solutions-datamaintenance-dataprovider-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Email/Clients API from Orion Advisor Solutions — 1 operation(s) for email/clients.
  name: Orion Advisor Solutions Email/Clients API
  phrasing_intents:
  - id: Email_SendEmailMessage
    intent: Email a message to a list of clients
    question: How do I email a letter to a group of clients?
  phrasing_ops: 1
  slug: orion-advisor-solutions-email-clients-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The FileImport/Instance API from Orion Advisor Solutions — 4 operation(s) for fileimport/instance.
  name: Orion Advisor Solutions File Import/Instance API
  phrasing_intents:
  - id: FileImportInstance_DeleteFileImportInstanceAsync
    intent: Delete a file import instance
    question: How do I remove a file import instance without deleting the blobs?
  - id: FileImportInstance_GetFileImportInstanceBlobs
    intent: List documents in an import instance
    question: Which documents are attached to a file import instance?
  - id: FileImportInstance_UpdateViewStatus
    intent: Hide or show import files for clients
    question: How do I hide files from clients after importing them?
  - id: FileImportInstance_GetFileImportInstances
    intent: List file import instances
    question: What file import instances exist?
  phrasing_ops: 4
  slug: orion-advisor-solutions-fileimport-instance-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The FileImport/{key} API from Orion Advisor Solutions — 1 operation(s) for fileimport/{key}.
  name: Orion Advisor Solutions File Import/{key} API
  phrasing_intents:
  - id: FileImport_GetBlob
    intent: Get a file import's file
    question: How do I download the file that was imported through a file import?
  phrasing_ops: 1
  slug: orion-advisor-solutions-fileimport-key-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The FileImport/Log API from Orion Advisor Solutions — 1 operation(s) for fileimport/log.
  name: Orion Advisor Solutions File Import/Log API
  phrasing_intents:
  - id: FileImport_RunReportAsync
    intent: Download a file import log
    question: How do I download the log file from a file import?
  phrasing_ops: 1
  slug: orion-advisor-solutions-fileimport-log-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The FileImport/Upload API from Orion Advisor Solutions — 6 operation(s) for fileimport/upload.
  name: Orion Advisor Solutions File Import/Upload API
  phrasing_intents:
  - id: FileImport_SetupUploadSessionAsync
    intent: Set up a file import upload session (legacy)
    question: How do I start a file import upload session with the older endpoint?
  - id: FileImport_UploadFileForSessionAsync
    intent: Upload a file to an import session (legacy)
    question: How do I upload a file to an import session using the older endpoint?
  - id: FileImport_GetUploadLogForSessionAsync
    intent: Get the upload log for a session (legacy)
    question: How do I see the upload log for an import session with the older endpoint?
  - id: FileImport_UploadFileForSessionNewAsync
    intent: Upload a file to an import session (new)
    question: How do I upload a file to an import session with the new endpoint?
  - id: FileImport_GenerateUploadLogForSessionAsync
    intent: Generate an upload log for files
    question: How do I generate an upload log for a batch of files?
  - id: FileImport_SetupUploadSessionNewAsync
    intent: Create an async file import upload session
    question: How do I start an async upload session for a file import?
  phrasing_ops: 6
  slug: orion-advisor-solutions-fileimport-upload-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Fuse/Config API from Orion Advisor Solutions — 10 operation(s) for fuse/config.
  name: Orion Advisor Solutions Fuse/Config API
  phrasing_intents:
  - id: FuseConfig_GetCategories
    intent: List Fuse configuration categories
    question: Which Fuse config categories are available for my integrations?
  - id: FuseConfig_GetCategory
    intent: Get one Fuse config category
    question: What does a specific Fuse config category contain?
  - id: FuseConfig_GetWebhookUrlRouteByEnvironmentAndPartnerAppId
    intent: Get a partner app's webhook URL route
    question: Which webhook URL route does a partner app use in a given environment?
  - id: FuseConfig_GetIntegrations
    intent: List my Fuse integrations
    question: Which integrations have I set up with Fuse?
  - id: FuseConfig_PostIntegration
    intent: Add a Fuse integration for a partner app
    question: How do I connect a partner app to Fuse with its own webhook?
  - id: FuseConfig_UpdateIntegration
    intent: Update a Fuse integration
    question: Can I rename an existing Fuse integration?
  - id: FuseConfig_DeleteIntegration
    intent: Delete a Fuse integration
    question: How do I disconnect a partner app by removing its integration?
  - id: FuseConfig_GetIntegrationCategories
    intent: List categories for one integration
    question: Which categories are available to a specific integration?
  phrasing_ops: 12
  slug: orion-advisor-solutions-fuse-config-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Fuse/Notifications API from Orion Advisor Solutions — 1 operation(s) for fuse/notifications.
  name: Orion Advisor Solutions Fuse/Notifications API
  phrasing_intents:
  - id: FusePublicNotification_TDACreate
    intent: Create a public notification for a TDA
    question: How do I send a public notification to a TDA?
  phrasing_ops: 1
  slug: orion-advisor-solutions-fuse-notifications-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Fuse/PartnerApps API from Orion Advisor Solutions — 1 operation(s) for fuse/partnerapps.
  name: Orion Advisor Solutions Fuse/Partner Apps API
  phrasing_intents:
  - id: FusePublicNotification_GetPartnerAppSmallImage
    intent: Get a partner app's small image
    question: How do I get the small logo image for a partner app?
  phrasing_ops: 1
  slug: orion-advisor-solutions-fuse-partnerapps-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Fuse/Slack API from Orion Advisor Solutions — 2 operation(s) for fuse/slack.
  name: Orion Advisor Solutions Fuse/Slack API
  phrasing_intents:
  - id: FusePublicNotification_SlackOutgoingWebhook
    intent: Send a public notification to a Slack channel
    question: How do I post a public message into a Slack channel through Fuse?
  - id: FusePublicNotification_SlackSlashNotifications
    intent: Respond to a Slack slash command
    question: How do I reply to a user's slash command in Slack?
  phrasing_ops: 2
  slug: orion-advisor-solutions-fuse-slack-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Fuse/Users API from Orion Advisor Solutions — 4 operation(s) for fuse/users.
  name: Orion Advisor Solutions Fuse/Users API
  phrasing_intents:
  - id: FusePublicNotification_GetNotifications
    intent: List a user's public notifications
    question: What notifications are waiting for a user in Fuse?
  - id: FusePublicNotification_UpsertNotification
    intent: Upsert a user's public notification
    question: How do I create or update a notification for a user?
  - id: FusePublicNotification_CreateNotification
    intent: Create a notification for a user
    question: How do I send a new notification to a user?
  - id: FusePublicNotification_GetNotification
    intent: Get a notification for a user integration
    question: What did a Fuse public notification say to a given user?
  - id: FusePublicNotification_PutV1FuseUsersByUserIntegrationGuidNotificationsByNotificationId
    intent: Update a user notification
    question: How do I change the status of a notification a user already has?
  - id: FusePublicNotification_RedtailCreate
    intent: Create a Redtail sync notification
    question: How do I create a notification about a Redtail event for a user?
  - id: FusePublicNotification_CreateShareFileNotification
    intent: Create a ShareFile webhook notification
    question: How do I create a notification from a ShareFile webhook callback?
  phrasing_ops: 7
  slug: orion-advisor-solutions-fuse-users-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Global/CorporateActions API from Orion Advisor Solutions — 12 operation(s) for global/corporateactions.
  name: Orion Advisor Solutions Global/Corporate Actions API
  phrasing_intents:
  - id: GlobalCorporateActions_Get
    intent: List global corporate actions
    question: What corporate actions are on the global corporate actions list?
  - id: GlobalCorporateActions_UpdateCorporateActionsAsync
    intent: Bulk update existing global corporate actions
    question: How do I update a batch of existing global corporate actions in a single request?
  - id: GlobalCorporateActions_CreateCorporateActionsAsync
    intent: Create a global corporate action
    question: How do I add a new corporate action to the global list?
  - id: GlobalCorporateActions_GetByKeyAsync
    intent: Get a global corporate action
    question: How do I look up one global corporate action by its key?
  - id: GlobalCorporateActions_UpdateCorporateActionAsync
    intent: Update a global corporate action
    question: How do I change an existing global corporate action?
  - id: GlobalCorporateActions_DeleteCorporateActionAsync
    intent: Delete a global corporate action
    question: How do I remove a global corporate action?
  - id: GlobalCorporateActions_ActionDeleteAsync
    intent: Delete corporate actions via the action endpoint
    question: How do I delete corporate actions through the Action/Delete endpoint?
  - id: GlobalCorporateActions_GetCorporateActionsProcessing
    intent: List global corporate action processing records
    question: Which global corporate actions are still being processed?
  phrasing_ops: 19
  slug: orion-advisor-solutions-global-corporateactions-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Global/Custodians API from Orion Advisor Solutions — 1 operation(s) for global/custodians.
  name: Orion Advisor Solutions Global/Custodians API
  phrasing_intents:
  - id: CommonCustodians_GetSimpleAll
    intent: List custodian accounts
    question: Which custodian accounts exist?
  phrasing_ops: 1
  slug: orion-advisor-solutions-global-custodians-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Global/Dividends API from Orion Advisor Solutions — 3 operation(s) for global/dividends.
  name: Orion Advisor Solutions Global/Dividends API
  phrasing_intents:
  - id: GlobalDividends_Get
    intent: List global dividends
    question: Which dividends have I been given access to?
  - id: GlobalDividends_UpdateDividends
    intent: Bulk update global dividends
    question: Can I update many dividends in one request?
  - id: GlobalDividends_CreateDividends
    intent: Create a global dividend
    question: How do I add a new dividend to global data?
  - id: GlobalDividends_GetByKey
    intent: Get a global dividend
    question: What are the details of one dividend?
  - id: GlobalDividends_UpdateDividend
    intent: Update a global dividend
    question: How do I change an existing dividend?
  - id: GlobalDividends_DeleteDividend
    intent: Delete a global dividend
    question: How do I remove a dividend from global data?
  - id: GlobalDividends_ActionDelete
    intent: Bulk delete global dividends
    question: Is there a bulk action to delete dividends?
  phrasing_ops: 7
  slug: orion-advisor-solutions-global-dividends-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Global/DownloadSymbols API from Orion Advisor Solutions — 5 operation(s) for global/downloadsymbols.
  name: Orion Advisor Solutions Global/Download Symbols API
  phrasing_intents:
  - id: GlobalDownloadSymbols_GetByKey
    intent: Get a global download symbol by key
    question: How do I fetch a single download symbol record by its key?
  - id: GlobalDownloadSymbols_GetAllFullForProduct
    intent: List full global download symbols for a product (legacy)
    question: Is there a legacy endpoint that returns full download symbol records for a product?
  - id: GlobalDownloadSymbols_GetV1GlobalDownloadSymbolsFullProductByProductId
    intent: Get full global download symbols for a product
    question: How do I get the full download symbol records for a product with the v1 path?
  - id: GlobalDownloadSymbols_GetAllForProduct
    intent: List global download symbols for a product (legacy)
    question: Is there a legacy endpoint that returns only download symbol keys for a product?
  - id: GlobalDownloadSymbols_GetV1GlobalDownloadSymbolsProductByProductId
    intent: Get download symbols for a product
    question: How do I get the symbols a product can be downloaded with?
  phrasing_ops: 5
  slug: orion-advisor-solutions-global-downloadsymbols-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Global/FundFamilies API from Orion Advisor Solutions — 6 operation(s) for global/fundfamilies.
  name: Orion Advisor Solutions Global/Fund Families API
  phrasing_intents:
  - id: GlobalFundFamilies_Get
    intent: List fund families I can access
    question: Which fund families can I see in Orion?
  - id: GlobalFundFamilies_GetByKey
    intent: Get a fund family by key
    question: How do I look up a fund family by its key?
  - id: GlobalFundFamilies_GetSimple
    intent: List fund families as simple records
    question: Can I get fund families as simple records?
  - id: GlobalFundFamilies_GetFundFamilySearch
    intent: Search fund families by name
    question: How do I find fund families by name?
  - id: GlobalFundFamilies_GetV1GlobalFundFamiliesSimpleSearchBySearch
    intent: Search fund families by name in a simple path
    question: Is there a simple path to search fund families by name?
  - id: GlobalFundFamilies_UpdateAsync
    intent: Update a fund family
    question: How do I change a fund family's name or settings?
  phrasing_ops: 6
  slug: orion-advisor-solutions-global-fundfamilies-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Global/Prices API from Orion Advisor Solutions — 2 operation(s) for global/prices.
  name: Orion Advisor Solutions Global/Prices API
  phrasing_intents:
  - id: GlobalProductsPricesReview_ListByProductAsync
    intent: Review global prices for a product
    question: What were the global prices for a product over a date range?
  - id: GlobalProductsPricesReview_PriceStatisticsByProductAsync
    intent: Get price statistics for a product
    question: What is the average price of a product globally?
  phrasing_ops: 2
  slug: orion-advisor-solutions-global-prices-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Global/Products API from Orion Advisor Solutions — 31 operation(s) for global/products.
  name: Orion Advisor Solutions Global/Products API
  phrasing_intents:
  - id: GlobalProducts_Get
    intent: List global products
    question: Which global products can I see?
  - id: GlobalProducts_GetByKey
    intent: Get a global product by key
    question: How do I look up one global product by its key?
  - id: GlobalProducts_GetProductSubholdings
    intent: Get a product's subholding information
    question: What are the subholdings of a global product?
  - id: GlobalProductsCombine_GetProductCombinesAsync
    intent: Check global product combine requests
    question: Are there any global product combine requests in progress?
  - id: GlobalProductsCombine_CreateEntity
    intent: Request a global product combine
    question: How do I request a new global product combine?
  - id: GlobalProducts_GetGlobalProductCoreAsync
    intent: Get a product's core global product
    question: What is the core global product behind a given product ID?
  - id: GlobalProducts_GetProductCurrenciesAsync
    intent: List currencies assignable to Bond or CD products
    question: Which currencies can I assign to a Bond or CD product?
  - id: GlobalDividendTypes_GetSimpleAll
    intent: List simple dividend types
    question: What simple dividend types are available?
  phrasing_ops: 43
  slug: orion-advisor-solutions-global-products-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Global/ServiceTeamMembers API from Orion Advisor Solutions — 5 operation(s) for global/serviceteammembers.
  name: Orion Advisor Solutions Global/Service Team Members API
  phrasing_intents:
  - id: GlobalServiceTeamMembers_GetAll
    intent: List service team members
    question: Which service team members are assigned to a given manager?
  - id: GlobalServiceTeamMembers_CreateServiceTeamMemberAsync
    intent: Add a service team member
    question: How do I add a new analyst or account manager to a service team?
  - id: GlobalServiceTeamMembers_GetEntityByKey
    intent: Get a service team member
    question: What role and manager does a specific service team member have?
  - id: GlobalServiceTeamMembers_UpdateEntityAsync
    intent: Update a service team member
    question: How do I change a service team member's role or manager?
  - id: GlobalServiceTeamMembers_Delete
    intent: Delete a service team member
    question: How do I remove a service team member from a service team?
  - id: GlobalServiceTeamMembers_ActionDelete
    intent: Bulk delete service team members
    question: Is there a bulk action to remove several service team members at once?
  - id: GlobalServiceTeamMembers_GetAllServiceTeamMemberAlClientsAsync
    intent: List analyst database assignments
    question: Which analysts are assigned to which analyst databases?
  - id: GlobalServiceTeamMembers_GetUserManagers
    intent: List user managers for service team members
    question: Who are the user managers available for service team members?
  phrasing_ops: 8
  slug: orion-advisor-solutions-global-serviceteammembers-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Global/ServiceTeams API from Orion Advisor Solutions — 12 operation(s) for global/serviceteams.
  name: Orion Advisor Solutions Global/Service Teams API
  phrasing_intents:
  - id: GlobalServiceTeams_GetAll
    intent: List global service teams
    question: Which global service teams exist across the firm?
  - id: GlobalServiceTeams_CreateServiceTeamAsync
    intent: Create a global service team
    question: How do I create a new global service team?
  - id: GlobalServiceTeams_GetByKeyAsync
    intent: Get a global service team by key
    question: How do I look up one global service team by its key?
  - id: GlobalServiceTeams_UpdateServiceTeamAsync
    intent: Update a global service team
    question: How do I change the phone number or chat route of an existing service team?
  - id: GlobalServiceTeams_DeleteServiceTeamAsync
    intent: Delete a global service team
    question: How do I delete a global service team?
  - id: GlobalServiceTeams_GetTeamMembersAsync
    intent: List members of a service team
    question: Who are the members of a particular service team?
  - id: GlobalServiceTeams_AddTeamMemberAsync
    intent: Add a member to a global service team
    question: How do I add a new person to a global service team?
  - id: GlobalServiceTeams_UpdateTeamMemberAsync
    intent: Update a service team member
    question: How do I change a team member's analyst or account manager status?
  phrasing_ops: 18
  slug: orion-advisor-solutions-global-serviceteams-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Global/StatesMunicipalBondTax API from Orion Advisor Solutions — 4 operation(s) for global/statesmunicipalbondtax.
  name: Orion Advisor Solutions Global/States Municipal Bond Tax API
  phrasing_intents:
  - id: GlobalStatesMunicipalBondTax_Get
    intent: List state municipal bond tax rules
    question: Which states exempt or tax municipal bond interest for a given addressee state?
  - id: GlobalStatesMunicipalBondTax_GetByKey
    intent: Get a municipal bond tax rule
    question: What is the municipal bond tax rule for a bond issued in one state and held by an addressee in another?
  - id: GlobalStatesMunicipalBondTax_Update
    intent: Update a municipal bond tax rule
    question: How do I change the taxable status of a municipal bond tax rule?
  - id: GlobalStatesMunicipalBondTax_ActionMakeTaxable
    intent: Make municipal bond interest taxable
    question: How do I make municipal bond interest taxable for a state?
  - id: GlobalStatesMunicipalBondTax_ActionMakeTaxExempt
    intent: Make a municipal bond tax exempt
    question: Can I make a municipal bond tax-exempt?
  phrasing_ops: 5
  slug: orion-advisor-solutions-global-statesmunicipalbondtax-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Global/StaticFiles API from Orion Advisor Solutions — 4 operation(s) for global/staticfiles.
  name: Orion Advisor Solutions Global/Static Files API
  phrasing_intents:
  - id: GlobalStaticFiles_PostV1GlobalStaticFiles
    intent: Upload a global static file
    question: How do I upload a static file to the global static files store?
  - id: GlobalStaticFiles_GetBlobs
    intent: List global static files
    question: Which global static files were uploaded in a date range?
  - id: GlobalStaticFiles_CreateBlobAsync
    intent: Add a new advisor static file
    question: How do I add a new client portal static file?
  - id: GlobalStaticFiles_GetBlob
    intent: Download a global static file
    question: How do I download the raw data of a global static file?
  - id: GlobalStaticFiles_DeleteBlob
    intent: Delete a global static file
    question: How do I delete a global static file?
  - id: GlobalStaticFiles_GetBlobDto
    intent: Get a global static file's metadata
    question: What metadata is stored for a global static file?
  phrasing_ops: 6
  slug: orion-advisor-solutions-global-staticfiles-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Global/SubHoldings API from Orion Advisor Solutions — 1 operation(s) for global/subholdings.
  name: Orion Advisor Solutions Global/Sub Holdings API
  phrasing_intents:
  - id: GlobalSubHoldings_GetSimpleAll
    intent: Get simple global sub holdings
    question: What are the simple global sub holdings across all accounts?
  phrasing_ops: 1
  slug: orion-advisor-solutions-global-subholdings-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Global/UserFeedback API from Orion Advisor Solutions — 1 operation(s) for global/userfeedback.
  name: Orion Advisor Solutions Global/User Feedback API
  phrasing_intents:
  - id: UserFeedback_CreateResponseAsync
    intent: Submit a user feedback response
    question: How do I record a user's NPS rating and notes?
  phrasing_ops: 1
  slug: orion-advisor-solutions-global-userfeedback-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Homepage/Action API from Orion Advisor Solutions — 1 operation(s) for homepage/action.
  name: Orion Advisor Solutions Homepage/Action API
  phrasing_intents:
  - id: Dashboard_GetDataForDataSourceAsync
    intent: Get homepage data for a data source
    question: How do I load the homepage data for a specific data source?
  phrasing_ops: 1
  slug: orion-advisor-solutions-homepage-action-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Homepage/Beneficiaries API from Orion Advisor Solutions — 1 operation(s) for homepage/beneficiaries.
  name: Orion Advisor Solutions Homepage/Beneficiaries API
  phrasing_intents:
  - id: Dashboard_GetBeneficiaries
    intent: List beneficiaries on the homepage
    question: Which beneficiaries are shown on the homepage for an entity?
  phrasing_ops: 1
  slug: orion-advisor-solutions-homepage-beneficiaries-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Homepage/Dashboards API from Orion Advisor Solutions — 11 operation(s) for homepage/dashboards.
  name: Orion Advisor Solutions Homepage/Dashboards API
  phrasing_intents:
  - id: Dashboard_GetDashboardByNameAsync
    intent: Get a dashboard by name
    question: How do I fetch a dashboard when I only know its name?
  - id: Dashboard_CreateDashboardAsync
    intent: Create a dashboard
    question: How do I create a new dashboard for a user?
  - id: Dashboard_UpdateDashboardAsync
    intent: Update a dashboard
    question: How do I rename an existing dashboard?
  - id: Dashboard_AddCardToDashboardAsync
    intent: Add a card to a dashboard
    question: How do I add an existing card to a dashboard?
  - id: Dashboard_RemoveCardFromDashboardAsync
    intent: Remove a card from a dashboard
    question: How do I remove a card from a dashboard?
  - id: Dashboard_CloneAndAddCardToDashboardAsync
    intent: Clone a card into a dashboard
    question: How do I duplicate an existing card inside a dashboard?
  - id: Dashboard_GetDashboardForLoginAsync
    intent: Get a user's dashboard at login
    question: What dashboard does a user see when they log in?
  - id: Dashboard_DeleteAsync
    intent: Delete a dashboard
    question: How do I delete a dashboard?
  phrasing_ops: 17
  slug: orion-advisor-solutions-homepage-dashboards-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Homepage/ODataQueries API from Orion Advisor Solutions — 3 operation(s) for homepage/odataqueries.
  name: Orion Advisor Solutions Homepage/O Data Queries API
  phrasing_intents:
  - id: ODataQueries_GetCountsAsync
    intent: Get counts and audit links for query slots
    question: How many saved queries are stored in each of my dashboard query slots?
  - id: ODataQueries_GetSlotsAsync
    intent: Get the OData query slots on a dashboard card
    question: What OData queries are stored on a dashboard card?
  - id: ODataQueries_UpdateSlotsAsync
    intent: Replace the OData query slots on a dashboard card
    question: How do I replace the saved queries on a dashboard card?
  - id: ODataQueries_GetEntityRoutes
    intent: List OData entity routes for saved-query tiles
    question: Which OData entity routes can I use for saved-query tiles?
  phrasing_ops: 4
  slug: orion-advisor-solutions-homepage-odataqueries-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Homepage/Performance API from Orion Advisor Solutions — 1 operation(s) for homepage/performance.
  name: Orion Advisor Solutions Homepage/Performance API
  phrasing_intents:
  - id: Dashboard_GetPerformanceAsync
    intent: Get homepage performance for entities
    question: How fast are my homepage pages loading for specific entities?
  phrasing_ops: 1
  slug: orion-advisor-solutions-homepage-performance-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Homepage/PortfolioTree API from Orion Advisor Solutions — 2 operation(s) for homepage/portfoliotree.
  name: Orion Advisor Solutions Homepage/Portfolio Tree API
  phrasing_intents:
  - id: Dashboard_GetPortfolioTreeAllocationAsync
    intent: Get a portfolio tree allocation
    question: How is each asset allocated across my portfolio?
  - id: Dashboard_GetPortfolioTreePortfolioGroups
    intent: Get portfolio groups for the tree
    question: Which portfolio groups make up the tree?
  phrasing_ops: 2
  slug: orion-advisor-solutions-homepage-portfoliotree-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Homepage/PortfolioView API from Orion Advisor Solutions — 6 operation(s) for homepage/portfolioview.
  name: Orion Advisor Solutions Homepage/Portfolio View API
  phrasing_intents:
  - id: Dashboard_UpdatePortfolioViewDashboardAsync
    intent: Update a portfolio view dashboard
    question: How do I change the cards on a portfolio view dashboard?
  - id: Dashboard_DeletePortfolioViewAsync
    intent: Delete a portfolio view dashboard
    question: How do I remove a portfolio view dashboard?
  - id: Dashboard_PostV1HomepagePortfolioViewCacheDataSource
    intent: Cache portfolio view data
    question: How do I cache portfolio view data for the homepage?
  - id: Dashboard_GetCachedDataSource
    intent: Get cached portfolio view data
    question: How do I read cached portfolio view data?
  - id: Dashboard_GetV1HomepagePortfolioViewMeetingAgendaByKeyString
    intent: Get a portfolio view meeting agenda
    question: How do I get the meeting agenda for a portfolio view?
  - id: Dashboard_GenerateCacheKey
    intent: Generate a cache key for a portfolio view agenda
    question: How do I generate a cache key for a portfolio view agenda?
  phrasing_ops: 6
  slug: orion-advisor-solutions-homepage-portfolioview-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Homepage/PortfolioViews API from Orion Advisor Solutions — 1 operation(s) for homepage/portfolioviews.
  name: Orion Advisor Solutions Homepage/Portfolio Views API
  phrasing_intents:
  - id: Dashboard_CreatePortfolioViewAsync
    intent: Create a portfolio view on the homepage
    question: How do I add a portfolio view to the homepage?
  phrasing_ops: 1
  slug: orion-advisor-solutions-homepage-portfolioviews-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Homepage/Roles API from Orion Advisor Solutions — 2 operation(s) for homepage/roles.
  name: Orion Advisor Solutions Homepage/Roles API
  phrasing_intents:
  - id: Dashboard_GetRoleDashboardsSimpleAsync
    intent: List simple role dashboards
    question: What simple dashboards does my role have access to in Orion Connect?
  - id: Dashboard_GetRolePortfolioViewsSimpleAsync
    intent: List simple role portfolio views
    question: Which portfolio views does my role see on the homepage?
  phrasing_ops: 2
  slug: orion-advisor-solutions-homepage-roles-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Homepage/Setting API from Orion Advisor Solutions — 1 operation(s) for homepage/setting.
  name: Orion Advisor Solutions Homepage/Setting API
  phrasing_intents:
  - id: PortfolioViewSetting_GetSettingsAsync
    intent: Get Portfolio View firm settings
    question: What settings does the Portfolio View homepage use for my firm?
  phrasing_ops: 1
  slug: orion-advisor-solutions-homepage-setting-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Homepage/UserDashboard API from Orion Advisor Solutions — 1 operation(s) for homepage/userdashboard.
  name: Orion Advisor Solutions Homepage/User Dashboard API
  phrasing_intents:
  - id: Dashboard_PutV1HomepageUserDashboardByDashboardId
    intent: Update a user dashboard
    question: How do I rename a dashboard I created?
  phrasing_ops: 1
  slug: orion-advisor-solutions-homepage-userdashboard-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Homepage/Users API from Orion Advisor Solutions — 3 operation(s) for homepage/users.
  name: Orion Advisor Solutions Homepage/Users API
  phrasing_intents:
  - id: Dashboard_CreateDefaultDashboardAsync
    intent: Create a default dashboard for a user
    question: How do I create a default dashboard for a user?
  - id: Dashboard_GetGlobalDashboardsAsync
    intent: List global dashboards
    question: What global dashboards are available?
  - id: Dashboard_GetDashboardForUserAsync
    intent: Get the user's simple dashboard
    question: How do I get the simple dashboard a user sees?
  phrasing_ops: 3
  slug: orion-advisor-solutions-homepage-users-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integration/Certs API from Orion Advisor Solutions — 1 operation(s) for integration/certs.
  name: Orion Advisor Solutions Integration/Certs API
  phrasing_intents:
  - id: Integration_TestCertsAsync
    intent: Get test certificates for integration
    question: Where can I fetch test certificates for integration testing?
  phrasing_ops: 1
  slug: orion-advisor-solutions-integration-certs-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integration/RolesForCode API from Orion Advisor Solutions — 1 operation(s) for integration/rolesforcode.
  name: Orion Advisor Solutions Integration/Roles For Code API
  phrasing_intents:
  - id: Integration_GetRolesForPrivilegeCodeAsync
    intent: Get roles for a privilege code
    question: Which roles are granted by a given privilege code?
  phrasing_ops: 1
  slug: orion-advisor-solutions-integration-rolesforcode-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integration/RolesForKey API from Orion Advisor Solutions — 1 operation(s) for integration/rolesforkey.
  name: Orion Advisor Solutions Integration/Roles For Key API
  phrasing_intents:
  - id: Integration_GetRolesForPrivilegeKeyAsync
    intent: Get roles for a privilege key
    question: Which roles grant a given privilege key?
  phrasing_ops: 1
  slug: orion-advisor-solutions-integration-rolesforkey-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integration/UpdateRoles API from Orion Advisor Solutions — 1 operation(s) for integration/updateroles.
  name: Orion Advisor Solutions Integration/Update Roles API
  phrasing_intents:
  - id: Integration_UpdateRolesForPrivilegeAsync
    intent: Update roles on an integration privilege
    question: How do I change the roles assigned to an integration privilege?
  phrasing_ops: 1
  slug: orion-advisor-solutions-integration-updateroles-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/AdviceWorks API from Orion Advisor Solutions — 8 operation(s) for integrations/adviceworks.
  name: Orion Advisor Solutions Integrations/Advice Works API
  phrasing_intents:
  - id: Cetera_CeteraAdvisorIdAsync
    intent: Get an Advice Works advisor ID
    question: How do I get the Advice Works advisor ID for a Cetera rep?
  - id: Cetera_GetV1IntegrationsAdviceWorksGetClientDetailByClientId
    intent: Get an Advice Works client record
    question: How do I get the Advice Works client record for a client ID?
  - id: Cetera_GetClientDetailRawAsync
    intent: Get an Advice Works client record as raw JSON
    question: How do I get an Advice Works client record as raw JSON?
  - id: Cetera_GetTokenAsync
    intent: Get an Advice Works API token
    question: How do I get an access token for Advice Works from Orion?
  - id: Cetera_ReserveAccountAsync
    intent: Reserve an Advice Works account
    question: How do I reserve an account in Advice Works for a client?
  - id: Cetera_ReserveAccountRawAsync
    intent: Reserve accounts through Advice Works
    question: How do I reserve accounts with Advice Works?
  - id: Cetera_GetClientSearchAsync
    intent: Search Advice Works clients
    question: How do I search Advice Works clients by name or Orion rep?
  - id: Cetera_GetClientSearchRawAsync
    intent: Search Advice Works clients as raw JSON
    question: How do I search Advice Works clients and get the raw JSON?
  phrasing_ops: 8
  slug: orion-advisor-solutions-integrations-adviceworks-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/AdvisorCloudStorage API from Orion Advisor Solutions — 7 operation(s) for integrations/advisorcloudstorage.
  name: Orion Advisor Solutions Integrations/Advisor Cloud Storage API
  phrasing_intents:
  - id: IntegrationsAdvisorCloudStorage_PutV1IntegrationsAdvisorCloudStorageByProviderCredentials
    intent: Save cloud storage credentials (PUT)
    question: How do I save cloud storage credentials with a PUT request?
  - id: IntegrationsAdvisorCloudStorage_SaveCredentialsAsync
    intent: Save cloud storage credentials for an advisor
    question: How do I connect a client's cloud storage account so it can be backed up?
  - id: IntegrationsAdvisorCloudStorage_GetRedirectUrlAsync
    intent: Redirect to a cloud storage provider
    question: How do I send the user to their cloud storage provider to connect?
  - id: IntegrationsAdvisorCloudStorage_ShareCloudStorageAsync
    intent: Generate a share link to a cloud file
    question: How do I generate a shareable link to a file in cloud storage?
  - id: IntegrationsAdvisorCloudStorage_BrowseCloudStorageAsync
    intent: Browse a folder in cloud storage
    question: How do I list the files in a cloud storage folder?
  - id: IntegrationsAdvisorCloudStorage_DeleteCredentials
    intent: Remove saved cloud storage credentials
    question: How do I clear the cloud storage credentials I saved?
  - id: IntegrationsAdvisorCloudStorage_DownloadCloudStorageAsync
    intent: Download a file from cloud storage
    question: How do I download a file from cloud storage?
  - id: IntegrationsAdvisorCloudStorage_UploadCloudStorageAsync
    intent: Upload a file to cloud storage
    question: How do I upload a file to cloud storage?
  phrasing_ops: 10
  slug: orion-advisor-solutions-integrations-advisorcloudstorage-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/AdvisoryWorld API from Orion Advisor Solutions — 33 operation(s) for integrations/advisoryworld.
  name: Orion Advisor Solutions Integrations/Advisory World API
  phrasing_intents:
  - id: AdvisoryWorld_GetIPSBuilderSectionModelAsync
    intent: Get an IPS builder section for a model
    question: How do I get the IPS builder section for a single model?
  - id: AdvisoryWorld_GetIPSBuilderSectionModegAggAsync
    intent: Get IPS builder section info for a model aggregate
    question: What does a specific IPS builder section look like for a category and model aggregate?
  - id: AdvisoryWorld_AcceptProposalAsync
    intent: Accept an AdvisoryWorld proposal
    question: How do I accept an AdvisoryWorld proposal to apply changes?
  - id: AdvisoryWorld_ModelAttributesByListAsync
    intent: Get proposal compatibility for model aggregates
    question: Which models are compatible with the models I list for a proposal?
  - id: AdvisoryWorld_ProposalGetPortfolio
    intent: Get accounts eligible to accept a proposal
    question: Which accounts are eligible to accept an AdvisoryWorld proposal?
  - id: AdvisoryWorld_RemoveServiceAsync
    intent: Remove the AdvisoryWorld integration
    question: How do I remove the AdvisoryWorld integration?
  - id: AdvisoryWorld_RunAdvisoryWorldReportAsync
    intent: Download a generated AdvisoryWorld report
    question: How do I download a previously generated AdvisoryWorld report?
  - id: AdvisoryWorld_SetupService
    intent: Set up the AdvisoryWorld integration
    question: How do I set up the AdvisoryWorld integration?
  phrasing_ops: 34
  slug: orion-advisor-solutions-integrations-advisoryworld-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Advizr API from Orion Advisor Solutions — 28 operation(s) for integrations/advizr.
  name: Orion Advisor Solutions Integrations/Advizr API
  phrasing_intents:
  - id: Advizr_StartSSOAsync
    intent: Start SSO to Advizr
    question: How do I start single sign-on for an Advizr client household?
  - id: Advizr_RemoveServiceAsync
    intent: Remove the Advizr integration
    question: How do I disconnect the Advizr integration from my Orion account?
  - id: Advizr_SetupServiceAsync
    intent: Set up the Advizr integration
    question: How do I connect Advizr to Orion for a product?
  - id: Advizr_GetApexAccountAsync
    intent: Get the Advizr Apex account
    question: What is the Advizr Apex account for this Orion household?
  - id: Advizr_PostApexAccountAsync
    intent: Create or update an Advizr account
    question: How do I send an account to Advizr for an Orion household?
  - id: Advizr_PostApexAccountsAsync
    intent: Create multiple Advizr accounts
    question: Can I create several Advizr accounts in one request?
  - id: Advizr_Get3DRiskProfileAsync
    intent: Get a client's 3D risk profile
    question: What is a client's 3D risk profile in Advizr?
  - id: Advizr_GetActionStepsAsync
    intent: Get action steps for a financial plan
    question: What action steps does Advizr recommend for a financial plan?
  phrasing_ops: 29
  slug: orion-advisor-solutions-integrations-advizr-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Akoya API from Orion Advisor Solutions — 20 operation(s) for integrations/akoya.
  name: Orion Advisor Solutions Integrations/Akoya API
  phrasing_intents:
  - id: AkoyaApp_RegisterApplicationAsync
    intent: Register an Akoya application
    question: How do I register an Akoya application for my advisor software?
  - id: Akoya_GetConfigurationAsync
    intent: Get Akoya integration details
    question: What Akoya integration details does my platform need to set up?
  - id: Akoya_UpdateConfigurationAsync
    intent: Save Akoya integration settings
    question: How do I save a new Akoya client ID and secret?
  - id: Akoya_RevealConfiguration
    intent: Reveal Akoya secrets
    question: Can I see the Akoya client secret as it is stored?
  - id: Akoya_RevokeAndDeleteTokensAsync
    intent: Revoke and delete Akoya tokens
    question: How do I revoke and delete all Akoya tokens for a household?
  - id: Akoya_EditTokenAsync
    intent: Edit an Akoya token
    question: How do I rename an existing Akoya token?
  - id: Akoya_GetAkoyaAsync
    intent: Get Akoya Institution ID
    question: How do I get an Akoya Institution ID for a linked account?
  - id: Akoya_GetAkoyaImageAsync
    intent: Get an Akoya institution's logo
    question: Can I get the logo of a specific Akoya institution?
  phrasing_ops: 22
  slug: orion-advisor-solutions-integrations-akoya-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Apex API from Orion Advisor Solutions — 25 operation(s) for integrations/apex.
  name: Orion Advisor Solutions Integrations/Apex API
  phrasing_intents:
  - id: Apex_AccountsAsync
    intent: List Apex accounts
    question: How do I pull all Apex accounts for a date range?
  - id: Apex_AccountAsync
    intent: Get one Apex account
    question: How do I look up a single Apex account by ID?
  - id: Apex_AccountsDispositionAsync
    intent: List Apex account dispositions
    question: How do I get the disposition status of all Apex accounts?
  - id: Apex_ACHRelationshipAsync
    intent: Get an Apex ACH relationship
    question: How do I look up an Apex ACH relationship by account, type and direction?
  - id: Apex_GetSamplePostRequestAsync
    intent: Get a sample Apex request template
    question: What fields does an automated account setup request need for Orion Apex?
  - id: Apex_PostApexAccountAsync
    intent: Create an Apex account
    question: How do I create a new account in Apex from Orion?
  - id: Apex_DownloadAsync
    intent: Download an Apex snapshot
    question: How do I download an Apex snapshot by snapshot ID?
  - id: Apex_GetFilesAsync
    intent: List files for an Apex account
    question: How do I list the files attached to an Apex account?
  phrasing_ops: 35
  slug: orion-advisor-solutions-integrations-apex-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Apps API from Orion Advisor Solutions — 4 operation(s) for integrations/apps.
  name: Orion Advisor Solutions Integrations/Apps API
  phrasing_intents:
  - id: AppManagement_GetPartnerAppsAsync
    intent: List partner apps in app management
    question: Which partner apps are registered in Orion App Management?
  - id: AppManagement_GetPartnerAppByIdAsync
    intent: Get a partner app
    question: How do I look up one partner app by ID?
  - id: AppManagement_GetWhitelistedUrlsByIdAsync
    intent: List a partner app's whitelisted URLs
    question: Which URLs are whitelisted for a partner app?
  - id: AppManagement_UpdateWhitelistedUrlAsync
    intent: Update a whitelisted URL
    question: How do I change a URL already on a partner app's whitelist?
  - id: AppManagement_CreateWhitelistUrlAsync
    intent: Add a URL to a partner app's whitelist
    question: How do I add a new allowed URL to a partner app?
  - id: AppManagement_DeleteWhitelistedUrlAsync
    intent: Remove a whitelisted URL
    question: How do I remove a URL from a partner app's whitelist?
  phrasing_ops: 6
  slug: orion-advisor-solutions-integrations-apps-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Ascent API from Orion Advisor Solutions — 1 operation(s) for integrations/ascent.
  name: Orion Advisor Solutions Integrations/Ascent API
  phrasing_intents:
  - id: Ascent_GetRedirectUrlAsync
    intent: Get the URL to the Ascent page
    question: How do I get a link to the Ascent web page for a client?
  phrasing_ops: 1
  slug: orion-advisor-solutions-integrations-ascent-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/AssetMap API from Orion Advisor Solutions — 8 operation(s) for integrations/assetmap.
  name: Orion Advisor Solutions Integrations/Asset Map API
  phrasing_intents:
  - id: AssetMap_RemoveServiceAsync
    intent: Remove the Asset-Map integration
    question: How do I disconnect Asset-Map from Orion for my firm?
  - id: AssetMap_SetupServiceAsync
    intent: Add the AssetMap integration
    question: How do I connect AssetMap to my firm?
  - id: AssetMap_GetConfigurationsAsync
    intent: Get Asset-Map connection settings
    question: What Asset-Map configurations are set on my account?
  - id: AssetMap_GetLoginTokenAsync
    intent: Get a token to log in to Asset-Map
    question: How do I get a token to authenticate with Asset-Map?
  - id: AssetMap_GetTokenAsync
    intent: Exchange an OAuth code for an AssetMap token
    question: How do I exchange an OAuth code for an AssetMap token?
  - id: AssetMap_OAuth2LoginAsync
    intent: Proxy an OAuth2 login to AssetMap
    question: How do I proxy an OAuth2 login to AssetMap to avoid CORS?
  - id: AssetMap_GetRedirectUrlAsync
    intent: Get the Asset-Map sign-in redirect URL
    question: Where should a user go to authenticate against Asset-Map?
  - id: AssetMap_SaveTokenAsync
    intent: Save an AssetMap OAuth token
    question: How do I save an AssetMap OAuth token?
  phrasing_ops: 8
  slug: orion-advisor-solutions-integrations-assetmap-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Astro API from Orion Advisor Solutions — 26 operation(s) for integrations/astro.
  name: Orion Advisor Solutions Integrations/Astro API
  phrasing_intents:
  - id: IntegrationsAstro_GetInvestStrategySettingAsync
    intent: Get an Astro investment strategy setting
    question: What is the current investment strategy setting for an Astro account?
  - id: IntegrationsAstro_SaveInvestorPreferenceAsync
    intent: Save an investor's Astro strategy preference
    question: How do I set an investor's tax and turnover limits for Astro strategy rebalancing?
  - id: IntegrationsAstro_GetHoldingsByAccount
    intent: Get Astro holdings for an account
    question: What does Astro hold for a given account?
  - id: IntegrationsAstro_SyncAccountToMars
    intent: Sync an Astro account to Mars
    question: How do I sync an Astro account to Mars?
  - id: IntegrationsAstro_GetAccountsByAccountId
    intent: Get Astro accounts for an account
    question: Which sub-accounts belong to an Astro account?
  - id: IntegrationsAstro_SyncHoldingsToMars
    intent: Sync Astro holdings to Mars
    question: How do I sync Astro holdings to Mars?
  - id: IntegrationsAstro_RunOptimizerForAccount
    intent: Run the Astro optimizer for an account
    question: How do I run the Astro optimizer on an account?
  - id: IntegrationsAstro_EnableOptimizerForAccount
    intent: Enable or disable the Astro optimizer
    question: How do I turn the Astro optimizer on or off for an account?
  phrasing_ops: 27
  slug: orion-advisor-solutions-integrations-astro-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Axos API from Orion Advisor Solutions — 6 operation(s) for integrations/axos.
  name: Orion Advisor Solutions Integrations/Axos API
  phrasing_intents:
  - id: Axos_PutV1IntegrationsAxosGetToken
    intent: Get an Axos access token (PUT)
    question: How do I get an Axos access token with a PUT request?
  - id: Axos_GetTokenAsync
    intent: Get an Axos access token (POST)
    question: Can I get an Axos token with a POST request instead of PUT?
  - id: Axos_RefreshTokenAsync
    intent: Refresh the Axos integration token
    question: Can I refresh the Axos bank integration token asynchronously?
  - id: Axos_DownloadStatementAsync
    intent: Download an Axos statement
    question: How do I download a specific Axos statement by document ID?
  - id: Axos_GetStatementsAsync
    intent: List Axos statements for an account
    question: What statements are available for an Axos account?
  - id: Axos_DownloadTaxFormsAsync
    intent: Download an Axos tax form
    question: How do I download a tax form from Axos by document ID?
  - id: Axos_GetTaxFormsAsync
    intent: List Axos tax forms for an account
    question: Which tax forms does Axos have for an account?
  phrasing_ops: 7
  slug: orion-advisor-solutions-integrations-axos-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/BasisCode API from Orion Advisor Solutions — 1 operation(s) for integrations/basiscode.
  name: Orion Advisor Solutions Integrations/Basis Code API
  phrasing_intents:
  - id: BasisCode_StartSSOAsync
    intent: Start a Basis Code SSO session
    question: How do I start a SAML single sign-on session with Basis Code?
  phrasing_ops: 1
  slug: orion-advisor-solutions-integrations-basiscode-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/BizEquity API from Orion Advisor Solutions — 5 operation(s) for integrations/bizequity.
  name: Orion Advisor Solutions Integrations/Biz Equity API
  phrasing_intents:
  - id: BizEquity_StartSSOAsync
    intent: Start a BizEquity SSO session
    question: How do I start a SAML single sign-on session for BizEquity?
  - id: BizEquity_RemoveServiceAsync
    intent: Remove the BizEquity integration
    question: How do I disconnect BizEquity from my firm?
  - id: BizEquity_SetupService
    intent: Add the BizEquity integration
    question: How do I connect BizEquity to my firm?
  - id: BizEquity_GetV1IntegrationsBizEquityBizUser
    intent: Get the BizEquity user record
    question: What BizEquity user record exists for my firm?
  - id: BizEquity_BizUser
    intent: Update the BizEquity user record
    question: How do I change the BizEquity user's subdomain?
  - id: BizEquity_GetRedirectUrl
    intent: Get the BizEquity redirect URL
    question: Where should I redirect to start BizEquity integration?
  phrasing_ops: 6
  slug: orion-advisor-solutions-integrations-bizequity-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/BlackRock API from Orion Advisor Solutions — 8 operation(s) for integrations/blackrock.
  name: Orion Advisor Solutions Integrations/Black Rock API
  phrasing_intents:
  - id: BlackRock_RemoveServiceAsync
    intent: Remove the BlackRock AssetMap integration
    question: How do I disconnect the BlackRock AssetMap integration from Orion?
  - id: BlackRock_SetupServiceAsync
    intent: Add the BlackRock AssetMap integration
    question: How do I connect Orion to BlackRock AssetMap?
  - id: BlackRock_BlackRockAnalyzerRedirectAsync
    intent: Open the BlackRock Analyzer for a model
    question: How do I open the BlackRock Analyzer for a retirement model?
  - id: BlackRock_AssignModelAsync
    intent: Assign a community model to a portfolio
    question: How do I assign a community model to an Orion household's portfolio?
  - id: BlackRock_GetCoriIncomeAsync
    intent: Get iRetire income projections
    question: What income will a client receive from BlackRock iRetire at retirement?
  - id: BlackRock_iRetireSSOAsync
    intent: Open the BlackRock iRetire login
    question: How do I sign in to BlackRock iRetire from Orion?
  - id: BlackRock_SetModelName
    intent: Name a BlackRock model
    question: How do I give a BlackRock model a name?
  - id: BlackRock_RedirectToBlackrockAsync
    intent: Redirect to BlackRock
    question: How do I redirect a client to BlackRock?
  phrasing_ops: 8
  slug: orion-advisor-solutions-integrations-blackrock-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Blaze API from Orion Advisor Solutions — 7 operation(s) for integrations/blaze.
  name: Orion Advisor Solutions Integrations/Blaze API
  phrasing_intents:
  - id: Blaze_GetConfigurationAsync
    intent: Get my Blaze integration configuration
    question: What is my current Blaze configuration?
  - id: Blaze_RemoveServiceAsync
    intent: Remove the Blaze integration
    question: How do I disconnect my account from Blaze?
  - id: Blaze_ChangeJobScheduleRunTimeAsync
    intent: Reschedule a Blaze job
    question: Can I change when a Blaze job runs?
  - id: Blaze_RunJobScheduleNowAsync
    intent: Run a Blaze job immediately
    question: Can I trigger a Blaze job schedule right now?
  - id: Blaze_CreateNewJobScheduleAsync
    intent: Schedule a Blaze job
    question: How do I schedule a job to run for a partner app?
  - id: Blaze_SetupServiceAsync
    intent: Set up the Blaze integration
    question: How do I connect my account to Blaze?
  - id: Blaze_RemoveJobScheduleAsync
    intent: Remove a Blaze job schedule
    question: Can I delete a scheduled Blaze job?
  phrasing_ops: 7
  slug: orion-advisor-solutions-integrations-blaze-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/BluePay API from Orion Advisor Solutions — 6 operation(s) for integrations/bluepay.
  name: Orion Advisor Solutions Integrations/Blue Pay API
  phrasing_intents:
  - id: BluePay_DeleteCreditCard
    intent: Delete a saved credit card
    question: How do I remove a saved credit card from BluePay for a client?
  - id: BluePay_StoreACHInfo
    intent: Save ACH bank account details
    question: How do I save a customer's bank account for ACH payments?
  - id: BluePay_StoreCreditCard
    intent: Save a credit card on file
    question: How do I save a customer's card details so I can charge them later?
  - id: BluePay_GetConfiguration
    intent: Get BluePay integration settings
    question: What mode and keys are configured for the BluePay integration?
  - id: BluePay_UpdateConfiguration
    intent: Update BluePay integration settings
    question: How do I change the BluePay account ID or secret key?
  - id: BluePay_ProcessBluePayBatchResponseAsync
    intent: Process a BluePay batch response
    question: How does Orion handle a batch of processed BluePay transactions?
  - id: BluePay_ProcessBluePayBatchResponseTestAsync
    intent: Test a BluePay batch response
    question: Can I send a test batch message to Orion to check BluePay integration?
  phrasing_ops: 7
  slug: orion-advisor-solutions-integrations-bluepay-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/ByAllAccounts API from Orion Advisor Solutions — 9 operation(s) for integrations/byallaccounts.
  name: Orion Advisor Solutions Integrations/By All Accounts API
  phrasing_intents:
  - id: ByAllAccounts_GetConfiguration
    intent: Get ByAllAccounts integration settings
    question: What ByAllAccounts integration settings are saved for my firm?
  - id: ByAllAccounts_UpdateConfiguration
    intent: Save ByAllAccounts integration settings
    question: How do I change the ByAllAccounts username and password for my firm?
  - id: ByAllAccounts_RevealConfiguration
    intent: Reveal ByAllAccounts credentials
    question: How do I see the ByAllAccounts username and password for my firm?
  - id: ByAllAccounts_CreateAdvisorCreds
    intent: Create advisor-level ByAllAccounts credentials
    question: How do I generate new advisor-level credentials for ByAllAccounts?
  - id: ByAllAccounts_CreateInvestorCreds
    intent: Create investor-level ByAllAccounts credentials
    question: How do I generate new investor-level credentials for ByAllAccounts?
  - id: ByAllAccounts_DeleteAccount
    intent: Delete an account from the UI
    question: How do I remove an account from the UI without the iframe?
  - id: ByAllAccounts_GetAccountsAndHoldings
    intent: Get account and holdings for the user
    question: What accounts and holdings does the user have?
  - id: ByAllAccounts_GetAggregatedAccountData
    intent: Get aggregated account data for the user
    question: How do I get aggregated account data for the user?
  phrasing_ops: 11
  slug: orion-advisor-solutions-integrations-byallaccounts-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/CAIS API from Orion Advisor Solutions — 1 operation(s) for integrations/cais.
  name: Orion Advisor Solutions Integrations/CAIS API
  phrasing_intents:
  - id: Cais_InsightUrl
    intent: Get the CAIS insight URL
    question: How do I get the CAIS insight URL for my account?
  phrasing_ops: 1
  slug: orion-advisor-solutions-integrations-cais-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/CapitalNetwork API from Orion Advisor Solutions — 1 operation(s) for integrations/capitalnetwork.
  name: Orion Advisor Solutions Integrations/Capital Network API
  phrasing_intents:
  - id: CapitalNetwork_iCapitalSAMLAsync
    intent: Get a SAML SSO link for Capital Network
    question: How do I get a SAML single sign-on link for Capital Network?
  phrasing_ops: 1
  slug: orion-advisor-solutions-integrations-capitalnetwork-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Cetera API from Orion Advisor Solutions — 2 operation(s) for integrations/cetera.
  name: Orion Advisor Solutions Integrations/Cetera API
  phrasing_intents:
  - id: Cetera_GetCRDBDAsync
    intent: Get a Cetera CRDBD record
    question: How do I fetch a Cetera CRDBD record by its case number?
  - id: Cetera_GetCeteraSalesforceCaseAsync
    intent: Get a Cetera Salesforce case
    question: How do I look up a Cetera Salesforce case by its case number?
  - id: Cetera_PostCeteraSalesforceCaseAsync
    intent: Create a Cetera Salesforce case
    question: How do I create a new Cetera Salesforce case?
  phrasing_ops: 3
  slug: orion-advisor-solutions-integrations-cetera-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Cheetah API from Orion Advisor Solutions — 1 operation(s) for integrations/cheetah.
  name: Orion Advisor Solutions Integrations/Cheetah API
  phrasing_intents:
  - id: Cheetah_GetConfiguration
    intent: Get Cheetah integration settings
    question: What Cheetah integration settings are saved in AppLinkDetails?
  - id: Cheetah_UpdateConfiguration
    intent: Save Cheetah integration settings
    question: How do I save Cheetah credentials so they sync to the Cheetah API?
  - id: Cheetah_RevealConfiguration
    intent: Reveal Cheetah secrets
    question: Can I see the Cheetah API key and password?
  phrasing_ops: 3
  slug: orion-advisor-solutions-integrations-cheetah-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/ChicagoClearing API from Orion Advisor Solutions — 7 operation(s) for integrations/chicagoclearing.
  name: Orion Advisor Solutions Integrations/Chicago Clearing API
  phrasing_intents:
  - id: ChicagoClearing_GetConfigurationAsync
    intent: Get Chicago Clearing configuration
    question: What Chicago Clearing settings are configured for my user?
  - id: ChicagoClearing_RemoveServiceAsync
    intent: Remove Chicago Clearing integration
    question: Can I remove the Chicago Clearing integration from my user?
  - id: ChicagoClearing_ChangeJobScheduleRunTimeAsync
    intent: Reschedule a Chicago Clearing job
    question: Can I change when a Chicago Clearing job runs?
  - id: ChicagoClearing_RunJobScheduleNowAsync
    intent: Run a Chicago Clearing job now
    question: Can I trigger a Chicago Clearing job immediately?
  - id: ChicagoClearing_CreateNewJobScheduleAsync
    intent: Schedule a Chicago Clearing job
    question: How do I schedule a Chicago Clearing job for a partner app?
  - id: ChicagoClearing_SetupServiceAsync
    intent: Set up the Chicago Clearing integration
    question: How do I connect Orion to Chicago Clearing?
  - id: ChicagoClearing_RemoveJobScheduleAsync
    intent: Remove a Chicago Clearing job schedule
    question: Can I unschedule a Chicago Clearing job?
  phrasing_ops: 7
  slug: orion-advisor-solutions-integrations-chicagoclearing-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/CleverDome API from Orion Advisor Solutions — 2 operation(s) for integrations/cleverdome.
  name: Orion Advisor Solutions Integrations/Clever Dome API
  phrasing_intents:
  - id: CleverDome_GetConfiguration
    intent: Get the CleverDome integration settings
    question: What CleverDome settings are configured for my database?
  - id: CleverDome_UpdateConfiguration
    intent: Save the CleverDome integration settings
    question: How do I change the CleverDome username Orion uses to connect?
  - id: CleverDome_CheckConfiguration
    intent: Test the CleverDome integration setup
    question: Has the CleverDome integration been set up for my database?
  phrasing_ops: 3
  slug: orion-advisor-solutions-integrations-cleverdome-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/ClientBoxFolder API from Orion Advisor Solutions — 4 operation(s) for integrations/clientboxfolder.
  name: Orion Advisor Solutions Integrations/Client Box Folder API
  phrasing_intents:
  - id: ClientBoxFolder_SetClientBoxFolderAsync
    intent: Set or clear a client's Box folder
    question: How do I point a client's Orion account at a Box folder?
  - id: ClientBoxFolder_GetClientBoxFolderAsync
    intent: Get a client's Box folder ID
    question: Which Box folder is a client linked to?
  - id: ClientBoxFolder_BulkSetClientBoxFoldersAsync
    intent: Bulk import Box folder IDs for clients
    question: How do I set Box folder IDs for many clients at once?
  - id: ClientBoxFolder_ValidateBoxFolderAsync
    intent: Validate a Box folder ID
    question: Is a given Box folder ID valid?
  phrasing_ops: 4
  slug: orion-advisor-solutions-integrations-clientboxfolder-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/CloudStorage API from Orion Advisor Solutions — 7 operation(s) for integrations/cloudstorage.
  name: Orion Advisor Solutions Integrations/Cloud Storage API
  phrasing_intents:
  - id: IntegrationsCloudStorage_ShareCloudStorageAsync
    intent: Generate a share link to a cloud file
    question: How do I get a shareable link to a file in a connected cloud storage account?
  - id: IntegrationsCloudStorage_BrowseCloudStorageAsync
    intent: Browse a cloud storage folder
    question: How do I list the files in a folder on my connected cloud storage?
  - id: IntegrationsCloudStorage_PutV1IntegrationsCloudStorageByProviderCredentials
    intent: Save cloud storage credentials (PUT)
    question: How do I store cloud storage credentials with a PUT request?
  - id: IntegrationsCloudStorage_SaveCredentialsAsync
    intent: Save cloud storage credentials (POST)
    question: How do I save cloud storage credentials with a POST request?
  - id: IntegrationsCloudStorage_DeleteCredentialsAsync
    intent: Remove saved cloud storage credentials
    question: How do I remove the credentials I saved for a cloud storage provider?
  - id: IntegrationsCloudStorage_DownloadCloudStorageAsync
    intent: Download a file from cloud storage
    question: How do I download a file from my connected cloud storage?
  - id: IntegrationsCloudStorage_UploadCloudStorageAsync
    intent: Upload a file to cloud storage
    question: How do I upload a file to my connected cloud storage?
  - id: IntegrationsCloudStorage_DeleteCloudStorageAsync
    intent: Delete a file from cloud storage
    question: How do I delete a file from my connected cloud storage?
  phrasing_ops: 11
  slug: orion-advisor-solutions-integrations-cloudstorage-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Communities API from Orion Advisor Solutions — 23 operation(s) for integrations/communities.
  name: Orion Advisor Solutions Integrations/Communities API
  phrasing_intents:
  - id: Communities_GetAllCommunitiesCustodiansAsync
    intent: List communities custodians
    question: Who are the custodians of the communities?
  - id: Communities_GetDailySyncLogDetails
    intent: Get one community sync log
    question: What happened in a single community sync process?
  - id: Communities_GetDailySyncLogs
    intent: List community sync logs
    question: What daily syncs have run for community models?
  - id: Communities_ManagerFactSheetAsync
    intent: Get a community model's fact sheet
    question: What is the fact sheet for a community model?
  - id: Communities_GetModelAllocationHistoryAsync
    intent: Get a community model's allocation history
    question: How has a community model's allocation changed over time?
  - id: Communities_Get
    intent: List community models
    question: Which community models exist?
  - id: Communities_GetByKeyAsync
    intent: Get a community model by key
    question: Can I fetch one community model by its key?
  - id: Communities_UpdateCommunityModelAsync
    intent: Update a community model
    question: Can I change the target risk or advisor fee of a community model?
  phrasing_ops: 24
  slug: orion-advisor-solutions-integrations-communities-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Configuration API from Orion Advisor Solutions — 6 operation(s) for integrations/configuration.
  name: Orion Advisor Solutions Integrations/Configuration API
  phrasing_intents:
  - id: Configuration_Client
    intent: Get a client's integration config
    question: What integration settings are configured for a specific client?
  - id: Configuration_UpdateClientConfig
    intent: Update a client's integration config
    question: How do I change the integration settings for a client?
  - id: Configuration_Firm
    intent: Get the firm's integration config
    question: What integration settings are configured for the firm I'm logged in to?
  - id: Configuration_UpdateFirmConfig
    intent: Update the firm's integration config
    question: How do I change the integration settings for the firm?
  - id: Configuration_Profile
    intent: Get a user's profile integration config
    question: What integration settings are configured for the logged-in user?
  - id: Configuration_UpdateProfileConfig
    intent: Update a user's profile integration config
    question: How do I change the integration settings for the logged-in user?
  - id: Configuration_System
    intent: Get the system integration config
    question: What integration settings are configured at the system level?
  - id: Configuration_UpdateSystemConfig
    intent: Update the system integration config
    question: How do I change the integration settings for all firms?
  phrasing_ops: 11
  slug: orion-advisor-solutions-integrations-configuration-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/CustodialIntegrator API from Orion Advisor Solutions — 38 operation(s) for integrations/custodialintegrator.
  name: Orion Advisor Solutions Integrations/Custodial Integrator API
  phrasing_intents:
  - id: AkoyaAccounts_GetAllItems
    intent: List Akoya accounts for a client
    question: Which Akoya accounts are linked to a client?
  - id: AkoyaAccounts_GetEntityByKey
    intent: Get one Akoya account by key
    question: How do I look up a single Akoya account by its key?
  - id: AkoyaAccounts_UpdateEntity
    intent: Update an Akoya account
    question: Can I change the display name of an Akoya account?
  - id: AkoyaAccounts_GetLogs
    intent: Get Akoya account change logs
    question: What changes have been logged for an Akoya account?
  - id: AkoyaAccounts_GetSimpleEntities
    intent: List Akoya accounts as simple objects
    question: Can I get a lightweight list of Akoya accounts?
  - id: AkoyaGlobalSymbol_GetAllItems
    intent: List Akoya global symbols
    question: Which Akoya global symbols are in the database?
  - id: AkoyaGlobalSymbol_UpsertAkoyaGlobalSymbolsAsync
    intent: Upsert Akoya global symbols
    question: How do I add or update Akoya global symbols in bulk?
  - id: AkoyaGlobalSymbol_DeleteAkoyaGlobalSymbolsAsync
    intent: Delete Akoya global symbols
    question: Can I delete Akoya global symbols with a token?
  phrasing_ops: 59
  slug: orion-advisor-solutions-integrations-custodialintegrator-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Custodian API from Orion Advisor Solutions — 9 operation(s) for integrations/custodian.
  name: Orion Advisor Solutions Integrations/Custodian API
  phrasing_intents:
  - id: Custodian_GetCustodianForClientAccountAsync
    intent: Get the custodian for a client account
    question: Which custodian holds a specific client account?
  - id: Custodian_GetFidelityTypeForClientAccountAsync
    intent: Get the fidelity type for a client account
    question: What fidelity type is set on a client account?
  - id: Custodian_GetCustodianForClientAsync
    intent: Get the custodian for a client
    question: Which custodian is a client mapped to?
  - id: Custodian_GetFolders
    intent: List custodian document folders
    question: What document folders exist in the custodian integration?
  - id: Custodian_GetV1IntegrationsCustodianDocumentByCustodianByDocumentType
    intent: Get a custodian document by type and ID
    question: How do I fetch a specific document from a custodian by its ID?
  - id: Custodian_GetDocumentAsync
    intent: Retrieve a document from a custodian
    question: Can I download a Form 1099 from my custodian?
  - id: Custodian_GetSetUpCustodianForClientAsync
    intent: Get the starting point for a client's custodian documents
    question: Where do I start to pull a client's custodian documents?
  - id: Custodian_TestBrinkerAsync
    intent: Test Brinker integration for a client
    question: Can I test the Brinker integration for a client?
  phrasing_ops: 9
  slug: orion-advisor-solutions-integrations-custodian-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/CustodianDashboard API from Orion Advisor Solutions — 15 operation(s) for integrations/custodiandashboard.
  name: Orion Advisor Solutions Integrations/Custodian Dashboard API
  phrasing_intents:
  - id: CustodianDashboard_GetInitAsync
    intent: Open the custodian dashboard for an account
    question: How do I open the custodian dashboard for a client's account?
  - id: CustodianDashboard_GetAccountBalanceAsync
    intent: Get an account's custodian balance
    question: What is the current balance in a client's custodian account?
  - id: CustodianDashboard_GetAlertsAsync
    intent: List custodian alerts for an account
    question: What alerts has the custodian dashboard raised for a client?
  - id: CustodianDashboard_GetAlertDetailsAsync
    intent: Get one custodian alert
    question: What does a specific custodian alert say?
  - id: CustodianDashboard_GetAuthAsync
    intent: Check custodian dashboard authentication
    question: Is my custodian dashboard connection still authenticated?
  - id: CustodianDashboard_GetCostbasisPositionAsync
    intent: Get cost basis positions for an account
    question: What are the cost basis positions in a client's account?
  - id: CustodianDashboard_GetCostbasisTransactionsAsync
    intent: Get cost basis transactions for an account
    question: Which transactions are included in a client's cost basis calculations?
  - id: CustodianDashboard_GetDocumentsAsync
    intent: List documents available in the custodian dashboard
    question: What documents are available in a client's custodian dashboard?
  phrasing_ops: 15
  slug: orion-advisor-solutions-integrations-custodiandashboard-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/CustodianDocuments API from Orion Advisor Solutions — 5 operation(s) for integrations/custodiandocuments.
  name: Orion Advisor Solutions Integrations/Custodian Documents API
  phrasing_intents:
  - id: CustodianDocumentsAdvisor_GetCustodianForAccountAsync
    intent: Find the custodian for an account
    question: Which custodian holds the documents for an advisor's account?
  - id: CustodianDocumentsAdvisor_GetCustodianForClientAsync
    intent: Find the custodian for a client
    question: Which custodian holds a client's documents?
  - id: CustodianDocumentsAdvisor_GetDocumentListForAccountAsync
    intent: List custodian documents for an account
    question: What documents are held for an advisor's account?
  - id: CustodianDocumentsAdvisor_GetDocumentListForClientAsync
    intent: List custodian documents for a client
    question: What documents are held for a client?
  - id: CustodianDocumentsAdvisor_AdvisorGetDocumentAsync
    intent: Download a custodian document
    question: How do I download a client's statement from a custodian?
  phrasing_ops: 5
  slug: orion-advisor-solutions-integrations-custodiandocuments-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/DataTransmissionService API from Orion Advisor Solutions — 12 operation(s) for integrations/datatransmissionservice.
  name: Orion Advisor Solutions Integrations/Data Transmission Service API
  phrasing_intents:
  - id: DataTransmissionService_GetMappedAssetValuationAsync
    intent: Get mapped asset valuations from DataTransmission
    question: How do I pull mapped asset valuations from a vendor's DataTransmission feed?
  - id: DataTransmissionService_PostMappedAssetValuationAsync
    intent: Send asset valuations to DataTransmission
    question: Can I POST thousands of asset IDs to DataTransmission in one call?
  - id: DataTransmissionService_GetMappedCommitmentLedgerAsync
    intent: Get mapped commitment ledger rows from DataTransmission
    question: How do I get mapped commitment ledger rows for a vendor?
  - id: DataTransmissionService_PostMappedCommitmentLedgerAsync
    intent: Send commitment ledger rows to DataTransmission
    question: Can I POST mapped commitment ledger rows for many assets at once?
  - id: DataTransmissionService_GetMappedNewAssetAsync
    intent: Get mapped new asset rows from DataTransmission
    question: How do I pull mapped new asset rows from a vendor's DataTransmission feed?
  - id: DataTransmissionService_PostMappedNewAssetAsync
    intent: Send new asset rows to DataTransmission
    question: Can I POST mapped new asset rows for many assets at once?
  - id: DataTransmissionService_GetMappedAlternativeTransactionAsync
    intent: Get Arch cash flows mapped to alternative assets
    question: How can I see cash allocation transactions for alternative assets from DataTransmission?
  - id: DataTransmissionService_PostMappedAlternativeTransactionAsync
    intent: Send alternative transaction rows to DataTransmission
    question: Can I POST mapped alternative transaction rows for many assets at once?
  phrasing_ops: 28
  slug: orion-advisor-solutions-integrations-datatransmissionservice-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Dimensional API from Orion Advisor Solutions — 1 operation(s) for integrations/dimensional.
  name: Orion Advisor Solutions Integrations/Dimensional API
  phrasing_intents:
  - id: Dimensional_StartSSOAsync
    intent: Start a Dimensional SSO session
    question: How do I start a SAML single sign-on session with Dimensional?
  phrasing_ops: 1
  slug: orion-advisor-solutions-integrations-dimensional-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Docusign API from Orion Advisor Solutions — 10 operation(s) for integrations/docusign.
  name: Orion Advisor Solutions Integrations/Docusign API
  phrasing_intents:
  - id: Docusign_Delete
    intent: Remove a DocuSign login
    question: How do I unlink a DocuSign account from Orion?
  - id: Docusign_GetEnvelope
    intent: Get a DocuSign envelope
    question: How do I fetch a signed envelope from DocuSign?
  - id: Docusign_GetToken
    intent: Exchange a DocuSign callback code for a token
    question: How do I connect a DocuSign account by its callback code?
  - id: Docusign_GetUserInfo
    intent: Get DocuSign user info for a login
    question: How do I see which DocuSign account a login belongs to?
  - id: Docusign_GetLogins
    intent: List DocuSign logins for the user
    question: Which DocuSign accounts are linked to my Orion user?
  - id: Docusign_GetRedirectUrl
    intent: Get the DocuSign authorization redirect URL
    question: Where do I send the user to authorize Orion's DocuSign integration?
  - id: Docusign_UseRefreshToken
    intent: Exchange a DocuSign refresh token for a new access token
    question: How do I renew my DocuSign access token with a refresh token?
  - id: Docusign_SaveEnvelope
    intent: Save a DocuSign envelope record
    question: How do I record a signed DocuSign envelope in Orion?
  phrasing_ops: 10
  slug: orion-advisor-solutions-integrations-docusign-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/DPL API from Orion Advisor Solutions — 4 operation(s) for integrations/dpl.
  name: Orion Advisor Solutions Integrations/DPL API
  phrasing_intents:
  - id: Dpl_UpdateTosStatusAsync
    intent: Accept DPL terms of service
    question: Can I accept the DPL terms of service through the API?
  - id: Dpl_IsDplEnabledAsync
    intent: Check if DPL integration is enabled
    question: Is the DPL integration currently enabled?
  - id: Dpl_GetTosStatusAsync
    intent: Get DPL terms of service status
    question: Which DPL terms of service have I accepted?
  - id: Dpl_GetWidgetConfigAsync
    intent: Get the DPL widget configuration
    question: What widget configuration does DPL use?
  phrasing_ops: 4
  slug: orion-advisor-solutions-integrations-dpl-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Eclipse API from Orion Advisor Solutions — 57 operation(s) for integrations/eclipse.
  name: Orion Advisor Solutions Integrations/Eclipse API
  phrasing_intents:
  - id: IntegrationsEclipse_GetHoldingsByAccount
    intent: List holdings for an Eclipse account
    question: What positions does a client hold in Eclipse?
  - id: IntegrationsEclipse_GetEclipseAccountByExternalId
    intent: Find an Eclipse account by Orion external ID
    question: How do I find the Eclipse account that maps to an Orion Connect account?
  - id: IntegrationsEclipse_InitiateV2ImportOnEclipse
    intent: Start an Eclipse V2 import
    question: How do I kick off the Eclipse V2 import process?
  - id: IntegrationsEclipse_StartExtract
    intent: Start the Eclipse V1 import
    question: How do I start the legacy Eclipse V1 import process?
  - id: IntegrationsEclipse_StartExtractV2
    intent: Start an Eclipse extract
    question: How do I start an Eclipse extract for specific firms?
  - id: IntegrationsEclipse_UpdateSleevePortfolio
    intent: Sync sleeve changes to Eclipse
    question: How do I push sleeve changes from Orion to Eclipse?
  - id: EclipseClientPortal_GetCashInfoForAccount
    intent: Get cash info for a client account
    question: How much cash does a client have in Eclipse?
  - id: EclipseClientPortal_GetAccountHasTradesForToday
    intent: Check if a client account traded today
    question: Did a client account have trades executed in Eclipse today?
  phrasing_ops: 62
  slug: orion-advisor-solutions-integrations-eclipse-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Element API from Orion Advisor Solutions — 9 operation(s) for integrations/element.
  name: Orion Advisor Solutions Integrations/Element API
  phrasing_intents:
  - id: Element_GetAccountIdAsync
    intent: Get an Element account ID
    question: How do I get the Element account ID for a client?
  - id: Element_GetHouseholdWorkflowsAsync
    intent: Get a household's Element workflows
    question: Which workflows are set up for a household in Element?
  - id: Element_GetRtqEmailAddressAsync
    intent: Get a client's risk tolerance questionnaire email
    question: Where do I send the risk tolerance questionnaire to a client?
  - id: Element_RetakeRiskToleranceQuestionnaireAsync
    intent: Retake a client's risk tolerance questionnaire
    question: How do I let a client retake their risk tolerance questionnaire?
  - id: Element_SSO_Brinker_InstanceAsync
    intent: Get the Element Brinker SSO instance
    question: Where is the Element Brinker instance I use for Single Sign-On?
  - id: Element_SSO_OPS_InstanceAsync
    intent: Get the Element OPS SSO instance
    question: What are the details of my Element OPS instance?
  - id: Element_SSOProspectsAsync
    intent: List prospects using Element Single Sign-On
    question: Which prospects have Single Sign-On set up through Element?
  - id: Element_SSO_Townsquare_InstanceAsync
    intent: Get the Element Townsquare SSO instance
    question: Where is the Element Townsquare instance I use for Single Sign-On?
  phrasing_ops: 9
  slug: orion-advisor-solutions-integrations-element-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/ElementTrading API from Orion Advisor Solutions — 8 operation(s) for integrations/elementtrading.
  name: Orion Advisor Solutions Integrations/Element Trading API
  phrasing_intents:
  - id: ElementTrading_RebalanceAccount
    intent: Rebalance an account's sleeves
    question: How do I rebalance a client's account sleeves?
  - id: ElementTrading_GetAllModelList
    intent: List Eclipse models for a rep
    question: Which Eclipse models are available to a rep?
  - id: ElementTrading_UpdateEclipseClientCache
    intent: Refresh the Eclipse client cache
    question: How do I force a refresh of the Eclipse client cache?
  - id: ElementTrading_GetEclipseAccountFromRegistration
    intent: Get the Eclipse account for a registration
    question: What is the Eclipse account number for a client registration?
  - id: ElementTrading_GetRiskScoreModel
    intent: Get a risk score model for an entity
    question: What risk score model is assigned to a client?
  - id: ElementTrading_GetRegistrationEclipsePreferences
    intent: Get Eclipse preferences for a registration
    question: What Eclipse preferences are set for a client registration?
  - id: ElementTrading_UpdateRegistrationEclipsePreferences
    intent: Update Eclipse preferences for a registration
    question: How do I change the Eclipse preferences for a client?
  - id: ElementTrading_GetRepModelAggsSimpleAsync
    intent: Get a rep's model aggregation summary
    question: What models does a rep manage, aggregated simply?
  phrasing_ops: 9
  slug: orion-advisor-solutions-integrations-elementtrading-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/eMoney API from Orion Advisor Solutions — 9 operation(s) for integrations/emoney.
  name: Orion Advisor Solutions Integrations/e Money API
  phrasing_intents:
  - id: eMoney_GetClientsAssetHoldingsAsync
    intent: Get a client's holding for a product
    question: How do I see a client's holding in a single product from eMoney?
  - id: eMoney_GetClientsPlanGoalAsync
    intent: Get the goals of a client's plan
    question: What are the goals set for a client's plan?
  - id: eMoney_GetClientsPlanGoalFundingAsync
    intent: Get goal funding for a client's plan
    question: How much is a client's goal funded?
  - id: eMoney_GetClientsNetWorthAsync
    intent: Get one client's net worth
    question: Can my integration pull one client's net worth from eMoney?
  - id: eMoney_GetClientsPlanAssetsAsync
    intent: Get a plan's assets for a client
    question: What assets are held in a client's financial plan?
  - id: eMoney_GetClientsAsync
    intent: List eMoney clients
    question: Which clients are connected to eMoney?
  - id: eMoney_SSOAsync
    intent: Sign in to eMoney as an advisor
    question: How do I sign into eMoney as an advisor to pull data?
  - id: eMoney_SsoAsync
    intent: Get an eMoney SSO link for a client
    question: How do I get a single sign-on link for a client?
  phrasing_ops: 9
  slug: orion-advisor-solutions-integrations-emoney-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/FCS API from Orion Advisor Solutions — 4 operation(s) for integrations/fcs.
  name: Orion Advisor Solutions Integrations/FCS API
  phrasing_intents:
  - id: FocusClientSolutions_StartFocusSSOAsync
    intent: Start a Focus SSO session for a household
    question: How do I start a Focus Single Sign-On session for a household?
  - id: FocusClientSolutions_GetSettings
    intent: Get Focus client solutions settings
    question: What settings does Focus client solutions use?
  - id: FocusClientSolutions_GetFocusUser
    intent: Get the Focus user for a household
    question: Who is the Focus user for my household?
  - id: FocusClientSolutions_FocusUser
    intent: Set a Focus user for FCS
    question: How does Orion connect a Focus user to a Focus client solution?
  - id: FocusClientSolutions_GetLoanRequest
    intent: Get a household's loan request
    question: What is the status of my household's loan request?
  phrasing_ops: 5
  slug: orion-advisor-solutions-integrations-fcs-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Fidelity API from Orion Advisor Solutions — 20 operation(s) for integrations/fidelity.
  name: Orion Advisor Solutions Integrations/Fidelity API
  phrasing_intents:
  - id: Fidelity_AccountPositionsAsync
    intent: Get a Fidelity account's positions
    question: What positions does a Fidelity account hold?
  - id: Fidelity_AccountTrxHistoryAsync
    intent: Get a Fidelity account's transaction history
    question: What trades and activity has a Fidelity account had?
  - id: Fidelity_AcctBalanceAsync
    intent: Get a Fidelity account's balance
    question: What is the current balance of a Fidelity account?
  - id: Fidelity_ClientDocuemtnsTracerouteAsync
    intent: Trace a client's document token setup
    question: How do I trace the document token setup for a client?
  - id: Fidelity_GetClientDocumentTokensAsync
    intent: List a client's document tokens
    question: Which document tokens exist for a client?
  - id: Fidelity_CreateClientDocumentTokenAsync
    intent: Add a client document token
    question: How do I add a document token for a client?
  - id: Fidelity_DeleteClientDocumentTokensAsync
    intent: Delete a client document token
    question: How do I remove a document token from a client?
  - id: Fidelity_RefreshClientDocumentTokensAsync
    intent: Refresh a client's document tokens
    question: How do I refresh the document tokens for a client?
  phrasing_ops: 21
  slug: orion-advisor-solutions-integrations-fidelity-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/FinaMetrica API from Orion Advisor Solutions — 1 operation(s) for integrations/finametrica.
  name: Orion Advisor Solutions Integrations/Fina Metrica API
  phrasing_intents:
  - id: FinaMetrica_GetSSO
    intent: Get a Finametrica SSO link
    question: How do I get a single sign-on link for Finametrica?
  phrasing_ops: 1
  slug: orion-advisor-solutions-integrations-finametrica-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/FinMason API from Orion Advisor Solutions — 4 operation(s) for integrations/finmason.
  name: Orion Advisor Solutions Integrations/Fin Mason API
  phrasing_intents:
  - id: FinMason_RemoveServiceAsync
    intent: Remove the Fin Mason integration
    question: How do I disconnect Fin Mason from my firm?
  - id: FinMason_SetupServiceAsync
    intent: Add the Fin Mason integration
    question: How do I connect Fin Mason to my firm?
  - id: FinMason_GetMonteCarloInputAsync
    intent: Get Fin Mason Monte Carlo data for a client
    question: What does Fin Mason need to build a Monte Carlo chart for a client?
  - id: FinMason_CalculateProxyPerformanceAsync
    intent: Calculate Fin Mason proxy performance
    question: How do I calculate proxy performance for a date?
  phrasing_ops: 4
  slug: orion-advisor-solutions-integrations-finmason-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Flourish API from Orion Advisor Solutions — 15 operation(s) for integrations/flourish.
  name: Orion Advisor Solutions Integrations/Flourish API
  phrasing_intents:
  - id: Flourish_PostuserAsync
    intent: Create a household with one or two users
    question: How do I create a household and its members in Flourish?
  - id: Flourish_GetMenuValuesAsync
    intent: Get menu values for a client
    question: What menu values does a client have in Flourish?
  - id: Flourish_GetTokenAsync
    intent: Complete the OAuth flow with a code
    question: How do I exchange an OAuth code for a token?
  - id: Flourish_ReInviteAsync
    intent: Resend an invitation to a user
    question: How do I resend the invitation to a client user who hasn't accepted yet?
  - id: Flourish_InviteApplyAsync
    intent: Create a household and invite users to apply
    question: How do I create a household and invite both users to apply at once?
  - id: Flourish_InviteClientAsync
    intent: Resend an invitation to a client user
    question: How do I resend the invitation to a client user?
  - id: Flourish_PostContactAsync
    intent: Create a contact to invite later
    question: How do I add a contact that can be invited to Flourish later?
  - id: Flourish_GetRatesAsync
    intent: Get interest rates paid by Flourish Cash
    question: What interest rates is Flourish Cash currently paying?
  phrasing_ops: 15
  slug: orion-advisor-solutions-integrations-flourish-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/FPAlpha API from Orion Advisor Solutions — 5 operation(s) for integrations/fpalpha.
  name: Orion Advisor Solutions Integrations/FP Alpha API
  phrasing_intents:
  - id: FPAlpha_GetTokenAsync
    intent: Exchange an OAuth code for a token
    question: How do I turn an OAuth authorization code into a token for FP Alpha?
  - id: FPAlpha_GetRedirectUrlAsync
    intent: Get the FP Alpha OAuth redirect URL
    question: Where do I send the user to start the FP Alpha OAuth login?
  - id: FPAlpha_RefreshTokenAsync
    intent: Refresh the FP Alpha access token
    question: How do I get a new access token for FP Alpha when mine expires?
  - id: FPAlpha_UpdateOrCreateClientAsync
    intent: Sync an FP Alpha client
    question: How do I add a new client to FP Alpha or update an existing one?
  - id: FPAlpha_UserTokenAsync
    intent: Get the current user's FP Alpha token
    question: Which user token is my current session using for FP Alpha?
  phrasing_ops: 5
  slug: orion-advisor-solutions-integrations-fpalpha-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/HiddenLevers API from Orion Advisor Solutions — 17 operation(s) for integrations/hiddenlevers.
  name: Orion Advisor Solutions Integrations/Hidden Levers API
  phrasing_intents:
  - id: OrionRiskIntelligence_AstroRepManagedPortfolioAsync
    intent: Send a rep-managed portfolio to Hidden Levers
    question: How do I send a managed portfolio from a rep to Hidden Levers for risk scoring?
  - id: OrionRiskIntelligence_PostV1IntegrationsHiddenLeversClient
    intent: Send a client to Hidden Levers for risk scoring
    question: Can I send a new client record to Hidden Levers for risk intelligence scoring?
  - id: OrionRiskIntelligence_UpdateClientAsync
    intent: Update a Hidden Levers client
    question: How do I change a client's details in Hidden Levers?
  - id: OrionRiskIntelligence_UpdateClientRiskScore
    intent: Update a client's risk score in Hidden Levers
    question: How do I change a client's risk score in Hidden Levers?
  - id: OrionRiskIntelligence_CreateClientAsync
    intent: Create a Hidden Levers client
    question: How do I create a Hidden Levers client from an external ID?
  - id: OrionRiskIntelligence_HiddenLeversInsertElementProposalAsync
    intent: Insert a proposal into Hidden Levers
    question: How do I insert a proposal into Hidden Levers?
  - id: OrionRiskIntelligence_GetSurveyResultsAsync
    intent: Get a client's Hidden Levers survey results
    question: What did a client score on their Hidden Levers survey?
  - id: OrionRiskIntelligence_GetRiskProfileURL
    intent: Get a client's Hidden Levers risk profile URL
    question: Where is a client's Hidden Levers risk profile?
  phrasing_ops: 17
  slug: orion-advisor-solutions-integrations-hiddenlevers-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Instream API from Orion Advisor Solutions — 8 operation(s) for integrations/instream.
  name: Orion Advisor Solutions Integrations/Instream API
  phrasing_intents:
  - id: Instream_GetPlansAsync
    intent: List a client's Instream plans
    question: Which plans are available for an Instream client?
  - id: Instream_GetPlanDetailAsync
    intent: Get one Instream plan
    question: What does a specific Instream plan include?
  - id: Instream_GetMatrixSummaryAsync
    intent: Get a plan's matrix summary
    question: How do I get the matrix summary for an Instream plan?
  - id: Instream_GetPrimaryPlanAsync
    intent: Get a client's primary Instream plan
    question: What is the primary plan for an Instream client?
  - id: Instream_GetStaticContentAsync
    intent: Get a client's static content
    question: Where do I get the static content for an Instream client?
  - id: Instream_GetPlanSummaryAsync
    intent: Get a plan summary for a client
    question: Can I get a summary of one plan for an Instream client?
  - id: Instream_GetProfileAsync
    intent: Get an Instream client's profile
    question: What profile information is stored for an Instream client?
  - id: Instream_GetClientTokenAsync
    intent: Get an Instream client token
    question: How do I get a client token for an Instream client?
  phrasing_ops: 8
  slug: orion-advisor-solutions-integrations-instream-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/IntegrationSync API from Orion Advisor Solutions — 1 operation(s) for integrations/integrationsync.
  name: Orion Advisor Solutions Integrations/Integration Sync API
  phrasing_intents:
  - id: IntegrationSync_Get
    intent: Get integration sync records
    question: Which integrations were synced between two dates?
  phrasing_ops: 1
  slug: orion-advisor-solutions-integrations-integrationsync-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Intuit API from Orion Advisor Solutions — 1 operation(s) for integrations/intuit.
  name: Orion Advisor Solutions Integrations/Intuit API
  phrasing_intents:
  - id: Intuit_GetEnrollments
    intent: List Intuit enrollments
    question: Which Intuit integrations are currently enrolled?
  phrasing_ops: 1
  slug: orion-advisor-solutions-integrations-intuit-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/iRebal API from Orion Advisor Solutions — 11 operation(s) for integrations/irebal.
  name: Orion Advisor Solutions Integrations/i Rebal API
  phrasing_intents:
  - id: iRebal_GetAllIRebalExports
    intent: List iRebal export files
    question: Which files have been exported to iRebal?
  - id: iRebal_ScheduleExportAsync
    intent: Schedule an iRebal export
    question: How do I schedule an iRebal export file for download?
  - id: iRebal_GetConfigurationAsync
    intent: Get the iRebal integration configuration
    question: What configuration does the iRebal integration use?
  - id: iRebal_GetFilesAsync
    intent: Download iRebal export files as a zip
    question: Where do I download the iRebal export files?
  - id: iRebal_RemoveServiceAsync
    intent: Remove the iRebal integration
    question: How do I remove the iRebal integration from my user?
  - id: iRebal_ChangeJobScheduleRunTimeAsync
    intent: Change when the iRebal job runs
    question: Can I change the time the iRebal job runs?
  - id: iRebal_RunJobScheduleNowAsync
    intent: Run the iRebal job now
    question: Can I run the iRebal job immediately instead of waiting for its schedule?
  - id: iRebal_CreateNewJobScheduleAsync
    intent: Schedule a new iRebal job
    question: How do I schedule a new iRebal job for my partner app?
  phrasing_ops: 11
  slug: orion-advisor-solutions-integrations-irebal-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Junxure API from Orion Advisor Solutions — 1 operation(s) for integrations/junxure.
  name: Orion Advisor Solutions Integrations/Junxure API
  phrasing_intents:
  - id: Junxure_SsoAsync
    intent: Get a Junxure SSO link
    question: How do I get a Junxure single sign-on link for my user?
  phrasing_ops: 1
  slug: orion-advisor-solutions-integrations-junxure-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/LaserApp API from Orion Advisor Solutions — 9 operation(s) for integrations/laserapp.
  name: Orion Advisor Solutions Integrations/Laser App API
  phrasing_intents:
  - id: LaserApp_GetFormsForAccount
    intent: List LaserApp forms for an account
    question: Which LaserApp forms are available for a particular account?
  - id: LaserApp_SubmitFormsForAccount
    intent: Submit LaserApp forms for an account
    question: How do I submit LaserApp forms for an account?
  - id: LaserApp_GetConfiguration
    intent: Get LaserApp integration settings
    question: What LaserApp integration settings are saved?
  - id: LaserApp_UpdateConfiguration
    intent: Save LaserApp integration settings
    question: How do I change the LaserApp forms service URL?
  - id: LaserApp_RevealConfiguration
    intent: Reveal LaserApp secrets
    question: How do I see the LaserApp integration secrets?
  - id: LaserApp_CheckConfiguration
    intent: Test the LaserApp integration setup
    question: Is the LaserApp integration set up for this database?
  - id: LaserApp_GetForms
    intent: List LaserApp forms
    question: What forms does LaserApp offer?
  - id: LaserApp_GetFormByKey
    intent: Get a LaserApp form by key
    question: How do I fetch one LaserApp form by its key?
  phrasing_ops: 12
  slug: orion-advisor-solutions-integrations-laserapp-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/LexisNexis API from Orion Advisor Solutions — 8 operation(s) for integrations/lexisnexis.
  name: Orion Advisor Solutions Integrations/Lexis Nexis API
  phrasing_intents:
  - id: LexisNexis_ApproveResultsAsync
    intent: Approve LexisNexis search results
    question: How do I approve several LexisNexis search results at once?
  - id: LexisNexis_RemoveServiceAsync
    intent: Disconnect the LexisNexis integration
    question: How do I disconnect LexisNexis from the firm?
  - id: LexisNexis_RunNowAsync
    intent: Run a one-off LexisNexis account query
    question: Can I run a LexisNexis search on all active accounts right now?
  - id: LexisNexis_SetupServiceAsync
    intent: Connect the LexisNexis integration
    question: How do I connect the LexisNexis integration to my firm?
  - id: LexisNexis_GetLexisNexisConfiguration
    intent: Get the LexisNexis integration configuration
    question: What configuration does the LexisNexis integration use?
  - id: LexisNexis_UpdateLexisNexisConfigurationAsync
    intent: Update the LexisNexis integration configuration
    question: How do I change the LexisNexis search frequency or detail level?
  - id: LexisNexis_GetAllSearchResultsAsync
    intent: List all LexisNexis search results
    question: Which LexisNexis search results have I approved?
  - id: LexisNexis_GetResultDetailsAsync
    intent: Get one LexisNexis search result
    question: What are the details of a single LexisNexis search result?
  phrasing_ops: 9
  slug: orion-advisor-solutions-integrations-lexisnexis-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Marketor API from Orion Advisor Solutions — 1 operation(s) for integrations/marketor.
  name: Orion Advisor Solutions Integrations/Marketor API
  phrasing_intents:
  - id: Marketor_Get_SSO_UrlAsync
    intent: Get a Marketor single sign-on URL
    question: How do I get a Marketor SSO link for a user?
  phrasing_ops: 1
  slug: orion-advisor-solutions-integrations-marketor-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/MFE API from Orion Advisor Solutions — 4 operation(s) for integrations/mfe.
  name: Orion Advisor Solutions Integrations/MFE API
  phrasing_intents:
  - id: ModelSearch_GetModelAggsByNameAsync
    intent: Search models by name
    question: Which models match a name I search for?
  - id: ModelSearch_GetModelAggCompareDataAsync
    intent: Compare model aggregation data
    question: How do I compare aggregation data across models?
  - id: ModelSearch_GetModelAggCompareStatDataAsync
    intent: Compare model statistics over time
    question: Can I compare model statistics over a time period?
  - id: ModelSearch_GetGridDataAsync
    intent: Get model search grid data
    question: How do I get the grid data for model search results?
  phrasing_ops: 4
  slug: orion-advisor-solutions-integrations-mfe-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Mindflash API from Orion Advisor Solutions — 1 operation(s) for integrations/mindflash.
  name: Orion Advisor Solutions Integrations/Mindflash API
  phrasing_intents:
  - id: Mindflash_RedirectAsync
    intent: Get the Mindflash redirect URL
    question: Where do I send the user to open the Mindflash app?
  phrasing_ops: 1
  slug: orion-advisor-solutions-integrations-mindflash-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/MindTouchCls API from Orion Advisor Solutions — 1 operation(s) for integrations/mindtouchcls.
  name: Orion Advisor Solutions Integrations/Mind Touch Cls API
  phrasing_intents:
  - id: MindTouch_Redirect
    intent: Redirect to MindTouch CLS
    question: How do I redirect a user to MindTouch CLS?
  phrasing_ops: 1
  slug: orion-advisor-solutions-integrations-mindtouchcls-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/MoneyGuidePro API from Orion Advisor Solutions — 12 operation(s) for integrations/moneyguidepro.
  name: Orion Advisor Solutions Integrations/Money Guide Pro API
  phrasing_intents:
  - id: MoneyGuidePro_GetConfigurationAsync
    intent: Get MoneyGuidePro integration settings
    question: What settings does MoneyGuidePro use for importing data?
  - id: MoneyGuidePro_UpdateConfigurationAsync
    intent: Save MoneyGuidePro integration settings
    question: How do I save MoneyGuidePro integration settings for my account?
  - id: MoneyGuidePro_GetClientConfigurationAsync
    intent: Get MoneyGuidePro client configuration details
    question: Which MoneyGuidePro integration details are configured for my client?
  - id: MoneyGuidePro_PutV1IntegrationsMoneyGuideProConfigurationClient
    intent: Enable MoneyGuidePro for a client
    question: How do I enable MoneyGuidePro for a specific client?
  - id: MoneyGuidePro_UpdateClientConfigurationAsync
    intent: Save MoneyGuidePro client-level settings
    question: How do I save MoneyGuidePro client-level settings?
  - id: MoneyGuidePro_RevealConfiguration
    intent: Reveal MoneyGuidePro integration secrets
    question: How do I see the MoneyGuidePro integration credentials?
  - id: MoneyGuidePro_GetPortfolioDataAsync
    intent: Get MoneyGuidePro portfolio data for a client
    question: How do I get the MoneyGuidePro portfolio data for a client?
  - id: MoneyGuidePro_DownloadInsurancePoliciesAsync
    intent: Download MoneyGuidePro insurance policies
    question: How do I download a client's MoneyGuidePro insurance policies?
  phrasing_ops: 18
  slug: orion-advisor-solutions-integrations-moneyguidepro-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/NewAccount API from Orion Advisor Solutions — 11 operation(s) for integrations/newaccount.
  name: Orion Advisor Solutions Integrations/New Account API
  phrasing_intents:
  - id: NewAccount_CustodianNewAccountAsync
    intent: Open a new account with a custodian
    question: How do I open a new account with a custodian through Orion?
  - id: NewAccount_StreetScapeNewAccountAsync
    intent: Get a new account from StreetScape
    question: How do I retrieve a new account record from StreetScape?
  - id: NewAccount_WealthScapeNewAccountAsync
    intent: Get the wealthscape for a new account
    question: Can I get the wealthscape report for a new account ID?
  - id: NewAccount_UploadDocumentsAsync
    intent: Upload documents for a custodian
    question: How do I upload documents for a new account with a custodian?
  - id: NewAccount_GetDocumentTypesAsync
    intent: List document types for new accounts
    question: Which document types can be attached when opening a new account?
  - id: NewAccount_FidelityNewAccountAsync
    intent: Get a new account from Fidelity
    question: How do I retrieve a new account record from Fidelity?
  - id: NewAccount_SubmitWorkflowDataAsync
    intent: Submit new account workflow data
    question: How do I submit new account workflow data for a household?
  - id: NewAccount_GetFlattenFormsDataAsync
    intent: Get flattened new account forms data
    question: How do I get the flattened forms data for a new account?
  phrasing_ops: 11
  slug: orion-advisor-solutions-integrations-newaccount-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Notifications API from Orion Advisor Solutions — 1 operation(s) for integrations/notifications.
  name: Orion Advisor Solutions Integrations/Notifications API
  phrasing_intents:
  - id: Notification_UpdateStatusAsync
    intent: Update a notification's status
    question: How do I mark a notification as read or dismissed?
  phrasing_ops: 1
  slug: orion-advisor-solutions-integrations-notifications-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Onboarding API from Orion Advisor Solutions — 5 operation(s) for integrations/onboarding.
  name: Orion Advisor Solutions Integrations/Onboarding API
  phrasing_intents:
  - id: ConversionSources_GetAllItems
    intent: List conversion sources
    question: What conversion sources are set up for onboarding?
  - id: ConversionSources_CreateEntity
    intent: Add a conversion source
    question: How do I add a new conversion source for onboarding?
  - id: ConversionSources_GetEntityByKey
    intent: Get a conversion source
    question: What type and status does a specific conversion source have?
  - id: ConversionSources_UpdateEntity
    intent: Update a conversion source
    question: How do I change the status of an existing conversion source?
  - id: ConversionSources_checkProgress
    intent: Check progress on a conversion source
    question: Is a conversion source still processing?
  - id: ConversionSources_mergeFilesAsync
    intent: Merge files into a conversion source
    question: How do I upload chunks of a file into a conversion source?
  - id: ConversionSources_GetAllConversionTypes
    intent: List conversion types
    question: What conversion types can I assign to a conversion source?
  phrasing_ops: 7
  slug: orion-advisor-solutions-integrations-onboarding-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The integrations/openai API from Orion Advisor Solutions — 2 operation(s) for integrations/openai.
  name: Orion Advisor Solutions Integrations/openai API
  phrasing_intents:
  - id: OpenAI_GetChatCompletionAsync
    intent: Get a chat completion from OpenAI
    question: How do I send a prompt to the OpenAI chat endpoint and get a completion back?
  - id: OpenAI_CreateMeetingAgendaAsync
    intent: Create a meeting agenda with OpenAI
    question: Can Orion generate a meeting agenda for a client using OpenAI?
  phrasing_ops: 2
  slug: orion-advisor-solutions-integrations-openai-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/OrionElement API from Orion Advisor Solutions — 2 operation(s) for integrations/orionelement.
  name: Orion Advisor Solutions Integrations/Orion Element API
  phrasing_intents:
  - id: OrionElement_AssetFactSheetAsync
    intent: Get a model's fact sheet
    question: Can I pull the fact sheet for a model from v2 communities?
  - id: OrionElement_BlendedAssetFactSheetAsync
    intent: Get a blended strategy fact sheet
    question: Where do I get a blended asset fact sheet for a strategy?
  phrasing_ops: 2
  slug: orion-advisor-solutions-integrations-orionelement-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/OutboxSync API from Orion Advisor Solutions — 1 operation(s) for integrations/outboxsync.
  name: Orion Advisor Solutions Integrations/Outbox Sync API
  phrasing_intents:
  - id: OutboxSync_SyncAccountsAsync
    intent: Re-queue account outbox data for sync
    question: How do I make Orion requeue the outbox data for specific accounts?
  phrasing_ops: 1
  slug: orion-advisor-solutions-integrations-outboxsync-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Paperwork API from Orion Advisor Solutions — 5 operation(s) for integrations/paperwork.
  name: Orion Advisor Solutions Integrations/Paperwork API
  phrasing_intents:
  - id: Paperwork_GetFormsForAccount
    intent: List forms available to an account
    question: Which paperwork forms are available to a client account?
  - id: Paperwork_GetFormByKey
    intent: Get a form by its key
    question: How do I fetch a paperwork form when I have its key?
  - id: Paperwork_UpdateForm
    intent: Update a paperwork form
    question: Can I change the selections or required status of a paperwork form?
  - id: Paperwork_GetFormsMapped
    intent: List forms assigned to a custodian, broker or fund
    question: Which forms are assigned to a particular custodian?
  - id: Paperwork_GetFormSearch
    intent: Search the paperwork forms library
    question: How do I find paperwork forms by name?
  - id: Paperwork_GetV1IntegrationsPaperworkFormsSearchBySearch
    intent: Search forms by keyword in the path
    question: Is there a path-based form search that takes the keyword in the URL?
  phrasing_ops: 6
  slug: orion-advisor-solutions-integrations-paperwork-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Pershing API from Orion Advisor Solutions — 11 operation(s) for integrations/pershing.
  name: Orion Advisor Solutions Integrations/Pershing API
  phrasing_intents:
  - id: Pershing_StartSSOAsync
    intent: Start a SAML single sign-on session
    question: How do I send a client to the Pershing SAML login page?
  - id: Pershing_GetHistoricalActivitiesAsync
    intent: Get a client's historical activity
    question: What has a client done in Pershing over the past few days?
  - id: Pershing_GetIntradayActivitiesAsync
    intent: Get a client's intraday activity
    question: What trades did a client make today?
  - id: Pershing_GetIntradayHoldingsAsync
    intent: Get a client's intraday holdings
    question: What does a client hold right now?
  - id: Pershing_GetV1IntegrationsPershingNetX360User
    intent: Get the NetX360 user for Pershing integration
    question: How do I get the NetX360 user on the Pershing integration?
  - id: Pershing_NetX360UserAsync
    intent: Set the NetX360 user for a client
    question: How do I switch the NetX360 user for a client?
  - id: Pershing_CheckForPershingClientPortalDocumentsAsync
    intent: Check for Pershing client portal documents
    question: Are there documents waiting in the Pershing client portal for my client?
  - id: Pershing_GetPriorDayBalancesAsync
    intent: Get a client's prior-day balances
    question: What were a client's balances yesterday?
  phrasing_ops: 12
  slug: orion-advisor-solutions-integrations-pershing-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Plaid API from Orion Advisor Solutions — 19 operation(s) for integrations/plaid.
  name: Orion Advisor Solutions Integrations/Plaid API
  phrasing_intents:
  - id: Plaid_AccountsAsync
    intent: List accounts for a Plaid item
    question: Which accounts belong to a particular Plaid item?
  - id: Plaid_GetPlaidAccountByUser
    intent: List unnumbered Plaid accounts for a client
    question: Which of a client's Plaid accounts don't have an account number yet?
  - id: Plaid_AccountsBalanceAsync
    intent: Get balances for a Plaid item
    question: What are the current balances of all accounts on a Plaid item?
  - id: Plaid_Auth
    intent: Check authentication status for a Plaid item
    question: Is the login for a Plaid item still authenticated?
  - id: Plaid_GetConfiguration
    intent: Get Plaid integration settings
    question: What Plaid client ID and environment are configured?
  - id: Plaid_UpdateConfiguration
    intent: Save Plaid integration settings
    question: Can I change the Plaid client ID or environment?
  - id: Plaid_RevealConfiguration
    intent: Show the Plaid client secret
    question: Can I see the actual Plaid client secret?
  - id: Plaid_DeleteItem
    intent: Delete a Plaid item
    question: How do I disconnect a bank from a Plaid item?
  phrasing_ops: 22
  slug: orion-advisor-solutions-integrations-plaid-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Quantum API from Orion Advisor Solutions — 1 operation(s) for integrations/quantum.
  name: Orion Advisor Solutions Integrations/Quantum API
  phrasing_intents:
  - id: Quantum_GetJobs
    intent: List quantum print jobs
    question: Which quantum print jobs are queued in Orion Quantum?
  - id: Quantum_UpdateCreateJobs
    intent: Create or update quantum print jobs
    question: How do I create or update a batch of quantum print jobs?
  phrasing_ops: 2
  slug: orion-advisor-solutions-integrations-quantum-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The integrations/querysmith API from Orion Advisor Solutions — 5 operation(s) for integrations/querysmith.
  name: Orion Advisor Solutions Integrations/querysmith API
  phrasing_intents:
  - id: QuerySmith_SearchColumnsAsync
    intent: Search QuerySmith columns by keyword
    question: Which columns in QuerySmith match a keyword?
  - id: QuerySmith_RegisterRecipeAsync
    intent: Register a QuerySmith recipe for a query
    question: How do I register a recipe for a saved QuerySmith query?
  - id: QuerySmith_SubmitFeedbackAsync
    intent: Rate a QuerySmith query response
    question: How do I rate the answer QuerySmith gave me?
  - id: QuerySmith_InterruptStreamAsync
    intent: Interrupt a running QuerySmith stream
    question: How do I stop a QuerySmith stream that's still running?
  - id: QuerySmith_SubmitSearchFeedbackAsync
    intent: Rate a QuerySmith search result
    question: How do I rate the results of a QuerySmith search?
  - id: QuerySmith_CreateSessionAsync
    intent: Start a QuerySmith query session
    question: How do I start a new QuerySmith session to write a query?
  - id: QuerySmith_StreamQueryAsync
    intent: Stream a QuerySmith query
    question: How do I stream a QuerySmith query step by step?
  - id: QuerySmith_GetQueryAsync
    intent: Get a saved QuerySmith query
    question: How do I retrieve a saved QuerySmith query?
  phrasing_ops: 10
  slug: orion-advisor-solutions-integrations-querysmith-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Quik API from Orion Advisor Solutions — 29 operation(s) for integrations/quik.
  name: Orion Advisor Solutions Integrations/Quik API
  phrasing_intents:
  - id: Quik_GetFormsViewer
    intent: Get the Quik forms viewer page for an account
    question: How do I open the Quik forms viewer for a client account?
  - id: Quik_SubmitCallbackFromViewer
    intent: Submit a form back from the Quik viewer
    question: How does the Quik viewer send a completed form back to Orion?
  - id: Quik_DocuSignCallbackFromViewer
    intent: Record a DocuSign envelope ID from the Quik viewer
    question: How does the Quik viewer pass a DocuSign envelope ID back?
  - id: Quik_SaveCallbackFromViewer
    intent: Save a form from the Quik viewer for later
    question: Can the Quik viewer save a form without submitting it?
  - id: Quik_GetConfiguration
    intent: Get the Quik integration settings
    question: What Quik integration settings are currently saved?
  - id: Quik_SaveConfiguration
    intent: Update the Quik integration settings
    question: How do I change the Quik integration settings?
  - id: Quik_PostV1IntegrationsQuikConfiguration
    intent: Save Quik integration settings (POST)
    question: Is there a POST endpoint for saving Quik integration settings?
  - id: Quik_DeleteConfiguration
    intent: Delete the Quik integration settings
    question: How do I remove the Quik integration settings?
  phrasing_ops: 38
  slug: orion-advisor-solutions-integrations-quik-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Redtail API from Orion Advisor Solutions — 5 operation(s) for integrations/redtail.
  name: Orion Advisor Solutions Integrations/Redtail API
  phrasing_intents:
  - id: Redtail_ConnectUserAsync
    intent: Connect or disconnect a Redtail user
    question: How do I turn on two-way sync between Orion and Redtail for a user?
  - id: Redtail_RemoveServiceAsync
    intent: Disconnect the Redtail integration
    question: How do I stop the Orion-Redtail sync for the firm?
  - id: Redtail_SetupServiceAsync
    intent: Connect Orion to Redtail for the firm
    question: How do I connect Orion to Redtail for my firm?
  - id: Redtail_GetFirmConfigurationAsync
    intent: Get the Redtail integration settings
    question: Which Redtail configuration is set for the firm right now?
  - id: Redtail_UpdateFirmConfigurationAsync
    intent: Save Redtail integration settings
    question: How do I change the email addresses used in Redtail sync emails?
  - id: Redtail_SsoAsync
    intent: Start a Redtail single sign-on session
    question: How do I sign in to a client's Redtail account through Orion?
  phrasing_ops: 6
  slug: orion-advisor-solutions-integrations-redtail-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/RightCapital API from Orion Advisor Solutions — 1 operation(s) for integrations/rightcapital.
  name: Orion Advisor Solutions Integrations/Right Capital API
  phrasing_intents:
  - id: RightCapital_Get_SSO_UrlAsync
    intent: Get a RightCapital SSO login link
    question: How do I send an advisor to RightCapital with a single sign-on link?
  phrasing_ops: 1
  slug: orion-advisor-solutions-integrations-rightcapital-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/RiskAlyze API from Orion Advisor Solutions — 18 operation(s) for integrations/riskalyze.
  name: Orion Advisor Solutions Integrations/Risk Alyze API
  phrasing_intents:
  - id: RiskAlyze_AccountRiskScoreUpdate
    intent: Set a RiskAlyze account risk score
    question: How do I set the risk score for a RiskAlyze account?
  - id: RiskAlyze_AccountUpsertAsync
    intent: Upsert a RiskAlyze account
    question: How do I create or update a RiskAlyze account?
  - id: RiskAlyze_GetScoreForAllocationsAsync
    intent: Get RiskAlyze scores for model allocations
    question: How do I get RiskAlyze scores while building a model?
  - id: RiskAlyze_GetAllClientsAsync
    intent: List all RiskAlyze clients
    question: Which clients exist in RiskAlyze?
  - id: RiskAlyze_GetClientInfoAsync
    intent: Get a RiskAlyze client's profile
    question: How do I look up one RiskAlyze client's profile?
  - id: RiskAlyze_ClientRiskScoreUpdateAsync
    intent: Update a RiskAlyze client's risk score
    question: How do I change a client's risk score in RiskAlyze?
  - id: RiskAlyze_GetClientAnalysisAsync
    intent: Get a RiskAlyze client's analysis
    question: How do I get a RiskAlyze client's analysis data?
  - id: RiskAlyze_GetClientTokenAsync
    intent: Get a RiskAlyze client's token
    question: How do I get the token for a RiskAlyze client?
  phrasing_ops: 21
  slug: orion-advisor-solutions-integrations-riskalyze-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/RiskAnalytics API from Orion Advisor Solutions — 1 operation(s) for integrations/riskanalytics.
  name: Orion Advisor Solutions Integrations/Risk Analytics API
  phrasing_intents:
  - id: RiskAnalytics_GetRiskScoresAsync
    intent: Get risk scores for a portfolio
    question: How do I get risk scores for a portfolio of entities?
  phrasing_ops: 1
  slug: orion-advisor-solutions-integrations-riskanalytics-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/RiskScores API from Orion Advisor Solutions — 10 operation(s) for integrations/riskscores.
  name: Orion Advisor Solutions Integrations/Risk Scores API
  phrasing_intents:
  - id: GenericRiskScore_AddAccountScoreAsync
    intent: Add a risk score for an account
    question: How do I add a current, target and portfolio risk score for a single account?
  - id: GenericRiskScore_AddAccountScoresAsync
    intent: Add risk scores for several accounts
    question: Can I bulk add risk scores for many accounts in one call?
  - id: GenericRiskScore_AddClientScoreAsync
    intent: Add a risk score for a client
    question: How do I add a risk score for a client?
  - id: GenericRiskScore_AddClientScoresAsync
    intent: Add risk scores for several clients
    question: Can I bulk add risk scores for many clients?
  - id: GenericRiskScore_GetCurrentAccountScoreAsync
    intent: Get the current account risk score
    question: What is the current risk score for an account?
  - id: GenericRiskScore_GetCurrentClientScoreAsync
    intent: Get the current client risk score
    question: What is the current risk score for a client?
  - id: GenericRiskScore_DeleteAccountScoreAsync
    intent: Delete an account risk score
    question: How do I remove an account's risk score?
  - id: GenericRiskScore_DeleteClientScoreAsync
    intent: Delete a client risk score
    question: How do I remove a client's risk score?
  phrasing_ops: 10
  slug: orion-advisor-solutions-integrations-riskscores-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/SaleMove API from Orion Advisor Solutions — 18 operation(s) for integrations/salemove.
  name: Orion Advisor Solutions Integrations/Sale Move API
  phrasing_intents:
  - id: SaleMove_GetCobrowseLaunchRedirectUrlAsync
    intent: Get a cobrowse session launch URL
    question: How do I get a link that opens a cobrowse session for a visitor?
  - id: SaleMove_GetVisitorOnlineAsync
    intent: Check if a cobrowse visitor is online
    question: Is the visitor in the cobrowse session online right now?
  - id: SaleMove_HasPrivilegeAsync
    intent: Check cobrowse privileges for the current user
    question: Does the current user have cobrowse privileges?
  - id: SaleMove_GetOperatorAsync
    intent: Get the current cobrowse operator
    question: Who is the current agent handling cobrowse sessions?
  - id: SaleMove_CreateOperator
    intent: Create a SaleMove operator
    question: How do I create a new operator for SaleMove cobrowsing?
  - id: SaleMove_HasRepPrivilegeAsync
    intent: Check cobrowse privileges for a sales rep
    question: Does a particular sales rep have cobrowse privileges?
  - id: SaleMove_GetSiteIdAsync
    intent: Get the cobrowse site ID
    question: What cobrowse site ID is configured for my account?
  - id: SaleMove_GliaRepChatSupportAsync
    intent: Check GLIA chat support for a rep
    question: Is GLIA chat support enabled for my sales rep?
  phrasing_ops: 20
  slug: orion-advisor-solutions-integrations-salemove-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Salesforce API from Orion Advisor Solutions — 43 operation(s) for integrations/salesforce.
  name: Orion Advisor Solutions Integrations/Salesforce API
  phrasing_intents:
  - id: SalesforceOrionConnect_StartCommunitySSOAsync
    intent: Start community SSO for a household
    question: How do I send a household to the Orion community app's SSO login?
  - id: SalesforceOrionConnect_StartCommunitySSOForElementAsync
    intent: Start Element SSO for a household
    question: How do I send a household to the Element chat SSO login?
  - id: SalesforceOrionConnect_StartInvoiceSsoAsync
    intent: Start the Orion invoicing SSO link
    question: How do I launch the Orion billing experience from Salesforce?
  - id: SalesforceOrionConnect_StartSSOAsync
    intent: Start custom SSO to another org
    question: How do I start a custom SSO to another Salesforce org?
  - id: SalesforceOrionConnect_ChatContextForOrionSalesforceAsync
    intent: Get chat context for Orion-Salesforce chat
    question: Can I get the chat context for the Orion-Salesforce chat integration?
  - id: SalesforceOrionConnect_CompareRecordAsync
    intent: Compare a record between Orion and Salesforce
    question: How do I compare a record's values between Orion and Salesforce?
  - id: SalesforceOrionConnect_UpdateCompareRecordAsync
    intent: Sync Orion with Salesforce values
    question: How do I sync Orion with the values from a Salesforce record?
  - id: SalesforceOrionConnect_GetConfigAsync
    intent: Get Orion Connect SSO config
    question: What SSO configuration does Orion Connect use for a client?
  phrasing_ops: 54
  slug: orion-advisor-solutions-integrations-salesforce-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/SalesforceSync API from Orion Advisor Solutions — 2 operation(s) for integrations/salesforcesync.
  name: Orion Advisor Solutions Integrations/Salesforce Sync API
  phrasing_intents:
  - id: SalesforceSync_GetSetupsAsync
    intent: List Salesforce sync configurations
    question: Which integrations are set up for syncing Orion with Salesforce?
  - id: SalesforceSync_PostSetupsAsync
    intent: Create a Salesforce sync setup
    question: How do I connect Orion to Salesforce for sync?
  - id: SalesforceSync_DeleteSetupsAsync
    intent: Delete a Salesforce sync setup
    question: How do I remove a Salesforce sync setup?
  phrasing_ops: 3
  slug: orion-advisor-solutions-integrations-salesforcesync-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/SAML API from Orion Advisor Solutions — 20 operation(s) for integrations/saml.
  name: Orion Advisor Solutions Integrations/SAML API
  phrasing_intents:
  - id: IntegrationSaml_CAIS_SamlAsync
    intent: Start a SAML login for CAIS
    question: How do I send a user to CAIS for SAML single sign-on?
  - id: IntegrationSaml_CAISWealthManagement_SamlAsync
    intent: Send a SAML login for CAIS Wealth Management
    question: How do I start a SAML login for a CAIS Wealth Management advisor?
  - id: IntegrationSaml_DPL_SamlAsync
    intent: Send a SAML login for DPL
    question: Can I begin a SAML login to DPL with a relay state?
  - id: IntegrationSaml_iCapital_SamlAsync
    intent: Send a SAML login for iCapital
    question: How do I log a client into iCapital using SAML?
  - id: IntegrationSaml_AddOrUpdateSamlPartnerInfoAsync
    intent: Add or update a SAML partner certificate
    question: How do I register a new SAML partner certificate?
  - id: IntegrationSaml_CheckSamlUpdatePrivilegeAsync
    intent: Check SAML update privileges
    question: Am I allowed to upload a new SAML certificate?
  - id: IntegrationSaml_GetClientGlobalIdAsync
    intent: Get a client's global ID from a household
    question: How do I get the client global ID for a household?
  - id: IntegrationSaml_GetExpiringCertificatesAsync
    intent: List SAML certificates expiring within a period
    question: Which SAML certificates are about to expire?
  phrasing_ops: 20
  slug: orion-advisor-solutions-integrations-saml-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/SchwabAlliance API from Orion Advisor Solutions — 14 operation(s) for integrations/schwaballiance.
  name: Orion Advisor Solutions Integrations/Schwab Alliance API
  phrasing_intents:
  - id: SchwabAlliance_StartSSOAsync
    intent: Start a Schwab SSO login
    question: How do I start a single sign-on login for a Schwab-integrated user?
  - id: SchwabAlliance_GetAccountBlockNumbersAsync
    intent: Get account block numbers for a firm
    question: Which account block numbers are reserved for my Schwab-integrated firm?
  - id: SchwabAlliance_GetTokenAsync
    intent: Exchange a Schwab SSO code for a token
    question: How do I turn a Schwab SSO authorization code into a token?
  - id: SchwabAlliance_GetIntegratedFirmUsersAsync
    intent: List users integrated with a firm
    question: Which users are integrated with a particular Schwab-integrated firm?
  - id: SchwabAlliance_GetIntegratedFirmsSummaryAsync
    intent: List all integrated firms with user counts
    question: Which firms are integrated with Schwab, and how many users does each have?
  - id: SchwabAlliance_ClearUserConnectionAsync
    intent: Disconnect a user from Schwab Alliance
    question: How do I disconnect a user from their Schwab Alliance connection?
  - id: SchwabAlliance_GetFirmIntegratedUsersAsync
    intent: List users integrated with my firm
    question: Which users are integrated with the firm I belong to?
  - id: SchwabAlliance_GetRedirectUrlAsync
    intent: Get the redirect URL for a Schwab SSO login
    question: What redirect URL should I send a user to for a Schwab SSO login?
  phrasing_ops: 15
  slug: orion-advisor-solutions-integrations-schwaballiance-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/SchwabBatch API from Orion Advisor Solutions — 5 operation(s) for integrations/schwabbatch.
  name: Orion Advisor Solutions Integrations/Schwab Batch API
  phrasing_intents:
  - id: SchwabBatch_GetBeneficiariesAsync
    intent: Get beneficiaries from a batch
    question: How do I retrieve the beneficiaries from a Schwab batch?
  - id: SchwabBatch_GetRmdEnrollmentAsync
    intent: Check Schwab RMD enrollment status
    question: Is my Schwab batch integration currently enrolled in RMD tracking?
  - id: SchwabBatch_GetRMDAsucnAsync
    intent: Get RMD ASUCN for a batch
    question: How do I get the ASUCN for RMDs in a batch?
  - id: SchwabBatch_RmdEnrollAsync
    intent: Enroll accounts in Schwab RMD processing
    question: How do I start RMD enrollment through the Schwab batch integration?
  - id: SchwabBatch_RmdUnEnrollAsync
    intent: Unenroll accounts from Schwab RMD processing
    question: How do I stop RMD enrollment in the Schwab batch integration?
  phrasing_ops: 5
  slug: orion-advisor-solutions-integrations-schwabbatch-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/SchwabServiceRequest API from Orion Advisor Solutions — 6 operation(s) for integrations/schwabservicerequest.
  name: Orion Advisor Solutions Integrations/Schwab Service Request API
  phrasing_intents:
  - id: SchwabServiceRequest_UpdateAddressAsync
    intent: Update a household's address in Schwab
    question: How do I update a household's address through Orion Connect?
  - id: SchwabServiceRequest_CreateRequestCenterTicketAsync
    intent: Open a Request Center ticket
    question: How do I open a new ticket in the Schwab Request Center?
  - id: SchwabServiceRequest_CreateSchwabServiceRequestAsync
    intent: Create a Schwab service request
    question: How do I create a service request for a Schwab account?
  - id: SchwabServiceRequest_TestGetAsync
    intent: Run a test call on the Schwab service request integration
    question: Can I check that the Orion Schwab service request integration is reachable?
  - id: SchwabServiceRequest_GetSchwabRequestCenterTopicsAsync
    intent: List Request Center topics
    question: What topics and subtopics can I use when opening a Request Center ticket?
  - id: SchwabServiceRequest_GetSchwabRequestCenterTopicsV2Async
    intent: List Request Center topics (V2)
    question: Can I get the Request Center topic list from the V2 endpoint?
  phrasing_ops: 6
  slug: orion-advisor-solutions-integrations-schwabservicerequest-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/SchwabSII API from Orion Advisor Solutions — 24 operation(s) for integrations/schwabsii.
  name: Orion Advisor Solutions Integrations/Schwab SII API
  phrasing_intents:
  - id: SchwabSii_RemoveServiceAsync
    intent: Remove the Schwab integration
    question: How do I disconnect the Schwab integration from Orion?
  - id: SchwabSii_SetupServiceAsync
    intent: Set up the Schwab integration
    question: How do I connect Orion to Schwab SII?
  - id: SchwabSii_Ssov2ConnectionAsync
    intent: Start the modernized Schwab SSO v2 flow
    question: How do I log in to Schwab with the modern SSO v2 flow?
  - id: SchwabSii_UserAuthorizationGetAsync
    intent: Get user authorization for Schwab SII
    question: How do I retrieve the user authorization token from Schwab SII?
  - id: SchwabSii_GetCostBasisPreferencesAsync
    intent: Get an account's cost basis preferences
    question: What cost basis method does a Schwab account use?
  - id: SchwabSii_GetRestAccountRealizedGainLossAsync
    intent: Get an account's realized gain and loss
    question: How much realized gain or loss has an account made?
  - id: SchwabSii_GetRestAccountReportsPdfAsync
    intent: Get an account report as a PDF
    question: How do I download a Schwab account report as a PDF?
  - id: SchwabSii_GetV1IntegrationsSchwabSIIAccountsByAccountIdReportPDFBySessionId
    intent: Get an account report PDF by session
    question: How do I fetch a Schwab report PDF using a session ID?
  phrasing_ops: 24
  slug: orion-advisor-solutions-integrations-schwabsii-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/SchwabStatus API from Orion Advisor Solutions — 11 operation(s) for integrations/schwabstatus.
  name: Orion Advisor Solutions Integrations/Schwab Status API
  phrasing_intents:
  - id: SchwabStatus_GetV2AlertsAsync
    intent: Get Schwab alert status for a date range
    question: What alerts has Schwab sent for a given date range?
  - id: SchwabStatus_PostV2AlertsAsync
    intent: Submit details for a Schwab alert
    question: How do I send alert details back to Schwab?
  - id: SchwabStatus_GetV1IntegrationsSchwabStatusAlertsV2DetailsByDetailId
    intent: Get one Schwab alert detail
    question: What are the details of a single Schwab alert?
  - id: SchwabStatus_ForceRefreshAsync
    intent: Refresh a Schwab user's status asynchronously
    question: How do I force a Schwab connection status refresh for a user?
  - id: SchwabStatus_AccountsAsync
    intent: List Schwab accounts
    question: Which Schwab accounts are connected?
  - id: SchwabStatus_OPSAsync
    intent: List Schwab OPS records
    question: What Schwab OPS records exist for a date range?
  - id: SchwabStatus_OtpAsync
    intent: Submit a one-time password for Schwab
    question: How do I submit a one-time password for Schwab authentication?
  - id: SchwabStatus_GetStatusV2OpsAsync
    intent: Get Schwab status feed records
    question: What status feed records does Schwab have?
  phrasing_ops: 11
  slug: orion-advisor-solutions-integrations-schwabstatus-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/ShareFile API from Orion Advisor Solutions — 3 operation(s) for integrations/sharefile.
  name: Orion Advisor Solutions Integrations/Share File API
  phrasing_intents:
  - id: ShareFile_GetConfiguration
    intent: Get ShareFile integration settings
    question: What ShareFile integration settings does Orion have for me?
  - id: ShareFile_RemoveServiceAsync
    intent: Remove the ShareFile integration
    question: How do I disconnect ShareFile from Orion?
  - id: ShareFile_SetupServiceAsync
    intent: Set up the ShareFile integration
    question: How do I connect ShareFile to Orion?
  phrasing_ops: 3
  slug: orion-advisor-solutions-integrations-sharefile-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/SmartIQ API from Orion Advisor Solutions — 2 operation(s) for integrations/smartiq.
  name: Orion Advisor Solutions Integrations/Smart IQ API
  phrasing_intents:
  - id: SmartIQ_SmartIqSamlAsync
    intent: Start a Smart IQ single sign-on SSO flow
    question: How do I kick off a Smart IQ SSO login flow?
  - id: SmartIQ_GetUserInfoByPrivilegeAsync
    intent: Sync user info from Smart IQ by privilege
    question: Can I pull user records from Smart IQ filtered by privilege?
  phrasing_ops: 2
  slug: orion-advisor-solutions-integrations-smartiq-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Support API from Orion Advisor Solutions — 6 operation(s) for integrations/support.
  name: Orion Advisor Solutions Integrations/Support API
  phrasing_intents:
  - id: Support_UpsertIPRestriction
    intent: Upsert an integrations support IP restriction
    question: How do I add or update the IP restriction for integrations support in Orion Connect?
  - id: Support_PostV1IntegrationsSupportIpRestrictions
    intent: Create an integrations support IP restriction
    question: How do I create a new IP restriction for integrations support?
  - id: Support_GetIPRestrictionAsync
    intent: Get a client's IP restriction
    question: What IP ranges are allowed for a client's app?
  - id: Support_DeleteIPRestriction
    intent: Remove a client's IP restriction
    question: How do I remove an IP restriction for a client?
  - id: Support_IsContactUsV2EnabledAsync
    intent: Check if Contact Us V2 is enabled
    question: Is the integrations support Contact Us V2 form available?
  - id: Support_CreatePartnerapp
    intent: Create a partner app
    question: How do I register a new partner app with Orion?
  - id: Support_PostV1IntegrationsSupportPartnerApp
    intent: Create a partner app (v1 endpoint)
    question: Can I create a partner app using the v1 integrations endpoint?
  - id: Support_GetPartnerapp
    intent: Get a partner app
    question: What are the settings of a partner app?
  phrasing_ops: 9
  slug: orion-advisor-solutions-integrations-support-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/SyncHistory API from Orion Advisor Solutions — 1 operation(s) for integrations/synchistory.
  name: Orion Advisor Solutions Integrations/Sync History API
  phrasing_intents:
  - id: IntegrationSyncHistory_Get
    intent: Get integration sync history
    question: Which integrations synced successfully over a date range?
  phrasing_ops: 1
  slug: orion-advisor-solutions-integrations-synchistory-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/TDAmeritrade API from Orion Advisor Solutions — 12 operation(s) for integrations/tdameritrade.
  name: Orion Advisor Solutions Integrations/TD Ameritrade API
  phrasing_intents:
  - id: TDAmeritrade_GetAccounts
    intent: List linked TD Ameritrade accounts
    question: Which TD Ameritrade accounts are linked to my Orion Advisor Solutions user?
  - id: TDAmeritrade_GetV1IntegrationsTDAmeritradeAccountsByAccountId
    intent: Get one TD Ameritrade account
    question: What is the account number and type of a single linked TD Ameritrade account?
  - id: TDAmeritrade_GetAccountAlerts
    intent: Get alerts for a TD Ameritrade account
    question: What alerts have been raised on my TD Ameritrade account?
  - id: TDAmeritrade_GetAccountBalances
    intent: Get balances for a TD Ameritrade account
    question: What are the current balances in my TD Ameritrade account?
  - id: TDAmeritrade_GetAccountExtendeds
    intent: Get extended account data
    question: Can I get account balances, positions and transactions in one call?
  - id: TDAmeritrade_GetAccountPositions
    intent: Get positions in a TD Ameritrade account
    question: Which stocks and options are held in my TD Ameritrade account?
  - id: TDAmeritrade_GetAccountTransactions
    intent: Get transactions for a TD Ameritrade account
    question: What trades and deposits have happened in my TD Ameritrade account?
  - id: TDAmeritrade_StartSSOAsync
    intent: Start a TD Ameritrade SSO session
    question: How do I start a single sign-on session to TD Ameritrade?
  phrasing_ops: 15
  slug: orion-advisor-solutions-integrations-tdameritrade-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Tolerisk API from Orion Advisor Solutions — 3 operation(s) for integrations/tolerisk.
  name: Orion Advisor Solutions Integrations/Tolerisk API
  phrasing_intents:
  - id: Tolerisk_GetTokenAsync
    intent: Exchange a Tolerisk authorization code for a token
    question: How do I turn a Tolerisk authorization code into a token?
  - id: Tolerisk_GetRedirectUrlAsync
    intent: Get the Tolerisk redirect URL
    question: Where do I send the user to authorize Tolerisk?
  - id: Tolerisk_CallSaveOrionTokenAsync
    intent: Save a Tolerisk token for an Orion ID
    question: How do I save a Tolerisk token for an Orion account?
  phrasing_ops: 3
  slug: orion-advisor-solutions-integrations-tolerisk-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/TRX API from Orion Advisor Solutions — 5 operation(s) for integrations/trx.
  name: Orion Advisor Solutions Integrations/TRX API
  phrasing_intents:
  - id: Trx_ScheduleTrxExportAsync
    intent: Schedule a TRX export
    question: How do I schedule a TRX export for my database?
  - id: Trx_GetConfiguration
    intent: Get TRX integration settings
    question: What TRX integration settings are saved for my database?
  - id: Trx_UpdateConfiguration
    intent: Update TRX integration settings
    question: How do I change the TRX integration settings?
  - id: Trx_RevealConfiguration
    intent: Reveal TRX integration secrets
    question: How do I see the TRX password that is stored for my integration?
  - id: Trx_CheckConfiguration
    intent: Test TRX integration setup
    question: Has the TRX integration been set up for my database?
  - id: Trx_GetModelComplianceClass
    intent: Get a TRX asset category
    question: What TRX asset category does a given model key belong to?
  - id: Trx_GetModelComplianceSubClass
    intent: Look up asset class model compliance
    question: What model compliance class is an asset class mapped to in TRX?
  phrasing_ops: 7
  slug: orion-advisor-solutions-integrations-trx-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Vanilla API from Orion Advisor Solutions — 4 operation(s) for integrations/vanilla.
  name: Orion Advisor Solutions Integrations/Vanilla API
  phrasing_intents:
  - id: Vanilla_StartSSOAsync
    intent: Start a SAML single sign-on session
    question: How do I kick off a SAML single sign-on session for a user?
  - id: Vanilla_GetTokenAsync
    intent: Exchange a SAML code for a token
    question: How do I turn a SAML authorization code into an access token?
  - id: Vanilla_GetRedirectUrlAsync
    intent: Get the redirect URL for a SAML session
    question: Where should I send a user after they finish SAML login?
  - id: Vanilla_RefreshTokenAsync
    intent: Refresh a SAML session token
    question: How do I refresh an expired SAML session token?
  phrasing_ops: 4
  slug: orion-advisor-solutions-integrations-vanilla-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/Vision API from Orion Advisor Solutions — 3 operation(s) for integrations/vision.
  name: Orion Advisor Solutions Integrations/Vision API
  phrasing_intents:
  - id: Vision_HealthAsync
    intent: Check Vision integration health
    question: Is the Vision integration up and running?
  - id: Vision_TransactionSourceDestinationAsync
    intent: Get Vision transaction sources and destinations
    question: Which sources and destinations does Vision use for transactions?
  - id: Vision_SSOAsync
    intent: List Vision SSO connections
    question: Which Vision SSO connections exist?
  phrasing_ops: 3
  slug: orion-advisor-solutions-integrations-vision-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/WealthAccess API from Orion Advisor Solutions — 4 operation(s) for integrations/wealthaccess.
  name: Orion Advisor Solutions Integrations/Wealth Access API
  phrasing_intents:
  - id: WealthAccess_GetWealthAccessRedirectUrlAsync
    intent: Get a Wealth Access iframe URL
    question: How do I get the Wealth Access iframe URL for a client?
  - id: WealthAccess_GetConfiguration
    intent: Get the Wealth Access integration configuration
    question: What Wealth Access configuration is set up for my integration?
  - id: WealthAccess_UpdateConfiguration
    intent: Update the Wealth Access integration configuration
    question: How do I change the Wealth Access configuration?
  - id: WealthAccess_RemoveServiceAsync
    intent: Remove the Wealth Access integration
    question: How do I disconnect Wealth Access from Orion?
  - id: WealthAccess_SetupServiceAsync
    intent: Set up the Wealth Access integration
    question: How do I connect Wealth Access to Orion?
  phrasing_ops: 5
  slug: orion-advisor-solutions-integrations-wealthaccess-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/WealthSite API from Orion Advisor Solutions — 24 operation(s) for integrations/wealthsite.
  name: Orion Advisor Solutions Integrations/Wealth Site API
  phrasing_intents:
  - id: WealthSite_GetAllocationByManagerForAccountAsync
    intent: Get an account's allocation by manager
    question: How is each manager allocating a single account's assets?
  - id: WealthSite_GetAllocationByManagerForClientAsync
    intent: Get a client's allocation by manager
    question: Which managers hold a client's assets?
  - id: WealthSite_GetAllocationByManagerForRegistrationAsync
    intent: Get a registration's allocation by manager
    question: How are the managers allocating a registration's assets?
  - id: WealthSite_GetAllocationByPropertyTypeForAccountAsync
    intent: Get an account's allocation by property type
    question: How much of an account's assets are in stocks versus bonds?
  - id: WealthSite_GetAllocationByPropertyTypeForClientAsync
    intent: Get a client's allocation by property type
    question: What share of a client's assets are in each property type?
  - id: WealthSite_GetAllocationByPropertyTypeForRegistrationAsync
    intent: Get a registration's allocation by property type
    question: How are the property types allocated across a registration?
  - id: WealthSite_GetAllocationByRegionForAccountAsync
    intent: Get an account's allocation by region
    question: How is an account's portfolio allocated by geographic region?
  - id: WealthSite_GetAllocationByRegionForClientAsync
    intent: Get a client's allocation by region
    question: Which regions hold a client's assets?
  phrasing_ops: 24
  slug: orion-advisor-solutions-integrations-wealthsite-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Integrations/YahooFinance API from Orion Advisor Solutions — 2 operation(s) for integrations/yahoofinance.
  name: Orion Advisor Solutions Integrations/Yahoo Finance API
  phrasing_intents:
  - id: IntegrationsYahooFinance_GetTickerOptionsAsync
    intent: Get options for a stock
    question: What options are available for a stock, like calls and puts?
  - id: IntegrationsYahooFinance_GetTickerQuoteAsync
    intent: Get a stock's quote
    question: What is the current price of a stock?
  phrasing_ops: 2
  slug: orion-advisor-solutions-integrations-yahoofinance-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The MarketProperties/BullBearDates API from Orion Advisor Solutions — 2 operation(s) for marketproperties/bullbeardates.
  name: Orion Advisor Solutions Market Properties/Bull Bear Dates API
  phrasing_intents:
  - id: BullBearDates_GetAll
    intent: List bull and bear dates for a market
    question: What bull and bear dates are available for a market type?
  - id: BullBearDates_GetById
    intent: Get one bull or bear date
    question: What does a single bull or bear date contain?
  phrasing_ops: 2
  slug: orion-advisor-solutions-marketproperties-bullbeardates-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Mobile/Clients API from Orion Advisor Solutions — 12 operation(s) for mobile/clients.
  name: Orion Advisor Solutions Mobile/Clients API
  phrasing_intents:
  - id: MobileClients_GetAccountsMenuAsync
    intent: Get a client's account menu
    question: What accounts does a client have access to?
  - id: MobileClients_GetAllocation
    intent: Get a client's allocation groups
    question: Which allocation groups are assigned to a client?
  - id: MobileClients_GetAumOverTimeAsync
    intent: Get a client's AUM over time
    question: How has a client's assets under management changed over the last year?
  - id: MobileClients_GetRepByClientId
    intent: Get a client's assigned representative
    question: Who is the financial rep assigned to a client?
  - id: MobileClients_GetRepPhotoByClientId
    intent: Get a client's representative photo
    question: Can I display the photo of the rep assigned to a client?
  - id: MobileClients_GetV1MobileClientsByKeyRepresentative
    intent: Get a client's representative (legacy)
    question: Is there an older endpoint for a client's assigned rep?
  - id: MobileClients_GetV1MobileClientsByKeyRepresentativePhoto
    intent: Get a client representative's photo
    question: Does a client have a photo on file for their assigned representative?
  - id: MobileClients_GetSnapshotClient
    intent: Get a client's account snapshot
    question: What does a client's account snapshot look like?
  phrasing_ops: 12
  slug: orion-advisor-solutions-mobile-clients-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Mobile/Register API from Orion Advisor Solutions — 1 operation(s) for mobile/register.
  name: Orion Advisor Solutions Mobile/Register API
  phrasing_intents:
  - id: Mobile_RegisterPushNotification
    intent: Register a mobile push notification token
    question: How do I register a device's push token so it can receive Orion mobile notifications?
  phrasing_ops: 1
  slug: orion-advisor-solutions-mobile-register-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: Primary controller for public information.
  name: Orion Advisor Solutions Monitor API
  phrasing_intents:
  - id: Monitor_Echo
    intent: Ping the Orion Monitor endpoint
    question: Is the Orion Advisor Solutions Monitor up and responding?
  phrasing_ops: 1
  slug: orion-advisor-solutions-monitor-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The OrionStored/Compare API from Orion Advisor Solutions — 3 operation(s) for orionstored/compare.
  name: Orion Advisor Solutions Orion Stored/Compare API
  phrasing_intents:
  - id: OrionStoredCostBasisCompare_PostCompareAssetsAsync
    intent: Compare stored vs new cost basis for assets
    question: How do I compare the stored cost basis of my assets against new calculations?
  - id: OrionStoredCostBasisCompare_GetCompareAssetsResultAsync
    intent: Get cost basis compare results
    question: What were the results of a stored cost basis compare?
  - id: OrionStoredCostBasisCompare_StartCompareAssetsAsync
    intent: Start a stored cost basis compare
    question: How do I kick off a stored cost basis compare for my assets?
  phrasing_ops: 3
  slug: orion-advisor-solutions-orionstored-compare-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The OrionStored/RunAsset API from Orion Advisor Solutions — 1 operation(s) for orionstored/runasset.
  name: Orion Advisor Solutions Orion Stored/Run Asset API
  phrasing_intents:
  - id: OrionStoredCostBasis_RunAssetAsync
    intent: Run a stored cost basis calculation
    question: How do I calculate cost basis for a stored asset?
  phrasing_ops: 1
  slug: orion-advisor-solutions-orionstored-runasset-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Performance/AttributionAssignment API from Orion Advisor Solutions — 1 operation(s) for performance/attributionassignment.
  name: Orion Advisor Solutions Performance/Attribution Assignment API
  phrasing_intents:
  - id: AttributionAssignment_GetAttributionAssignmentsAsync
    intent: List attribution assignments
    question: Which attributions are assigned to each entity level?
  - id: AttributionAssignment_UpdateAssignmentsAsync
    intent: Update attribution assignments
    question: How do I change the attributions assigned to an entity level?
  phrasing_ops: 2
  slug: orion-advisor-solutions-performance-attributionassignment-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Performance/AttributionDetails API from Orion Advisor Solutions — 5 operation(s) for performance/attributiondetails.
  name: Orion Advisor Solutions Performance/Attribution Details API
  phrasing_intents:
  - id: AttributionDetails_Get
    intent: List performance attribution details
    question: Which attribution details can I see for performance attribution?
  - id: AttributionDetails_CreateAsync
    intent: Create a performance attribution detail
    question: How do I create a new attribution detail for performance attribution?
  - id: AttributionDetails_GetByKeyAsync
    intent: Get a performance attribution detail
    question: How do I fetch one attribution detail by its key?
  - id: AttributionDetails_UpdateAsync
    intent: Update a performance attribution detail
    question: How do I change the timeframes or grouping of an existing attribution detail?
  - id: AttributionDetails_DeleteAsync
    intent: Delete a performance attribution detail
    question: How do I delete an attribution detail?
  - id: AttributionDetails_GetByBenchmarkKeyAsync
    intent: Get an attribution detail by benchmark key
    question: How do I find the attribution detail tied to a benchmark?
  - id: AttributionDetails_GetNewVerbose
    intent: Get a verbose attribution detail
    question: Can I get a detailed attribution detail with full details?
  - id: AttributionDetails_GetSimple
    intent: List simple attribution details
    question: Can I get a simple list of attribution details?
  phrasing_ops: 8
  slug: orion-advisor-solutions-performance-attributiondetails-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Performance/Batch API from Orion Advisor Solutions — 16 operation(s) for performance/batch.
  name: Orion Advisor Solutions Performance/Batch API
  phrasing_intents:
  - id: PerformanceBatch_GetAll
    intent: List performance batches
    question: Which performance batches have I run?
  - id: PerformanceBatch_GetByKey
    intent: Get a performance batch by key
    question: How do I look up one performance batch by its key?
  - id: PerformanceBatch_DeletePerformanceBatch
    intent: Delete a performance batch
    question: Can I delete a performance batch I no longer need?
  - id: PerformanceBatchEntities_GetAllPivottedByTimeframeAsync
    intent: Get pivotted performance details
    question: Can I get performance details pivotted by timeframe?
  - id: PerformanceBatchEntities_GetDetailsByEntitiesAsync
    intent: Get performance details for specific entities
    question: Can I pull performance details for just certain entities?
  - id: PerformanceBatchEntities_GetAllAsync
    intent: List performance entities in a batch
    question: Which entities are in a performance batch?
  - id: PerformanceBatchEntities_GenerateComparisonsAsync
    intent: Generate performance comparisons
    question: Can I generate performance comparisons for a batch?
  - id: PerformanceBatchEntities_CancelGenerateComparisonsAsync
    intent: Stop performance comparison generation
    question: Can I stop comparison generation on a performance batch?
  phrasing_ops: 19
  slug: orion-advisor-solutions-performance-batch-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Performance/Compare API from Orion Advisor Solutions — 13 operation(s) for performance/compare.
  name: Orion Advisor Solutions Performance/Compare API
  phrasing_intents:
  - id: PerformanceCompare_GetAll
    intent: List performance compares I can access
    question: Which performance compares have I been given access to?
  - id: PerformanceCompare_CreateNewCompareAsync
    intent: Create a performance comparison
    question: How do I create a new performance comparison?
  - id: PerformanceCompare_GetByKey
    intent: Get a performance comparison by key
    question: What are the details of one performance comparison?
  - id: PerformanceCompare_DeletePerformanceCompare
    intent: Delete a performance comparison
    question: How do I delete a performance comparison?
  - id: PerformanceCompareDetails_GetAll
    intent: List performance comparison details
    question: Which details are included in a performance comparison?
  - id: PerformanceCompareDetails_GetByKey
    intent: Get one performance comparison detail
    question: What does a single detail in a performance comparison say?
  - id: PerformanceCompareDetails_ChangeActionStatus
    intent: Change action status on comparison details
    question: How do I mark several comparison details as done?
  - id: PerformanceCompareDetails_GenerateComparisonsAsync
    intent: Generate comparison details
    question: How do I kick off comparison generation for a performance comparison?
  phrasing_ops: 16
  slug: orion-advisor-solutions-performance-compare-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Performance/Maintenance API from Orion Advisor Solutions — 6 operation(s) for performance/maintenance.
  name: Orion Advisor Solutions Performance/Maintenance API
  phrasing_intents:
  - id: Maintenance_RunCompositePortfolioGroupAutomationJob
    intent: Run the composite portfolio group automation
    question: How do I kick off the composite portfolio group automation job?
  - id: Maintenance_RunEclipseInfoJob
    intent: Run the eclipse info maintenance job
    question: How do I run the eclipse info job for a date range?
  - id: Maintenance_RunInvalidAssetValueChangeCheck
    intent: Run the invalid asset value change check
    question: How do I check for invalid asset value changes?
  - id: Maintenance_DeleteProxyBenchmarksAsync
    intent: Delete proxy benchmarks asynchronously
    question: How do I delete proxy benchmarks without blocking?
  - id: Maintenance_RunPriceDifferenceCheckJob
    intent: Run the price difference check
    question: How do I run the price difference check job?
  - id: Maintenance_RunMaintenanceStatusJob
    intent: Run the maintenance status job
    question: How do I run the maintenance status job?
  phrasing_ops: 6
  slug: orion-advisor-solutions-performance-maintenance-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Performance/Overview API from Orion Advisor Solutions — 3 operation(s) for performance/overview.
  name: Orion Advisor Solutions Performance/Overview API
  phrasing_intents:
  - id: PerformanceOverview_GetOverviewPerformanceAsync
    intent: Get a performance overview
    question: How do I get a performance overview for an entity?
  - id: PerformanceOverview_PostV1PerformanceOverview
    intent: Store a performance overview
    question: How do I save a performance overview for an entity?
  - id: PerformanceOverview_RunPerformanceOverview
    intent: Run a performance overview
    question: How do I trigger a performance overview run?
  - id: PerformanceOverview_PostV1PerformanceOverviewMultipleActionRun
    intent: Run performance overview actions in bulk
    question: How do I run several performance overview actions at once?
  phrasing_ops: 4
  slug: orion-advisor-solutions-performance-overview-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Performance/StoredPerformanceImport API from Orion Advisor Solutions — 10 operation(s) for performance/storedperformanceimport.
  name: Orion Advisor Solutions Performance/Stored Performance Import API
  phrasing_intents:
  - id: StoredPerformanceImports_GetStoredPerformanceImportsAsync
    intent: List all stored performance imports
    question: Which stored performance imports exist in my Orion account?
  - id: StoredPerformanceImports_CreateStoredPerformanceImportAsync
    intent: Import stored performance data
    question: How do I import a stored performance file into the system?
  - id: StoredPerformanceImports_GetStoredPerformanceImportAsync
    intent: Get a stored performance import
    question: What are the details of one performance import?
  - id: StoredPerformanceImports_UpdateStoredPerformanceImportAsync
    intent: Update a stored performance import
    question: Can I rename or change the notes on a performance import?
  - id: StoredPerformanceImports_DeleteStoredPerformanceImportAsync
    intent: Delete a stored performance import
    question: How do I delete a performance import I no longer need?
  - id: StoredPerformanceImportEntity_UpdateStoredPerformanceImportEntitiesAsync
    intent: Update stored performance import entities in bulk
    question: How do I update stored performance import entities in one call?
  - id: StoredPerformanceImportEntity_ResetGenerationStatusAsync
    intent: Reset generation status of import entities
    question: Can I reset the generation status across stored performance import entities?
  - id: StoredPerformanceImportEntity_PostV1PerformanceStoredPerformanceImportEntitiesActionsGenerationStatusResetAllByStoredPerformanceImportId
    intent: Reset generation status for one import
    question: Can I reset generation status for just one performance import?
  phrasing_ops: 13
  slug: orion-advisor-solutions-performance-storedperformanceimport-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/AccountCancellationSubjects API from Orion Advisor Solutions — 1 operation(s) for portfolio/accountcancellationsubjects.
  name: Orion Advisor Solutions Portfolio/Account Cancellation Subjects API
  phrasing_intents:
  - id: AccountCancellationSubjects_Get
    intent: List account cancellation types
    question: Which account cancellation types can I choose from when cancelling a portfolio account?
  - id: AccountCancellationSubjects_Create
    intent: Create an account cancellation type
    question: How do I add a new cancellation reason for portfolio accounts?
  phrasing_ops: 2
  slug: orion-advisor-solutions-portfolio-accountcancellationsubjects-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/AccountCustodialInfo API from Orion Advisor Solutions — 2 operation(s) for portfolio/accountcustodialinfo.
  name: Orion Advisor Solutions Portfolio/Account Custodial Info API
  phrasing_intents:
  - id: AccountCustodialInfo_Get
    intent: List custodial name changes
    question: How do I see the custodian name changes Orion received?
  - id: AccountCustodialInfo_UpdateEntitiesToStateAsync
    intent: Apply custodial name changes
    question: How do I apply the custodian name changes Orion sent?
  - id: AccountCustodialInfo_GetActive
    intent: List active custodial name changes
    question: Which custodial name changes are still active?
  phrasing_ops: 3
  slug: orion-advisor-solutions-portfolio-accountcustodialinfo-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/Accounts API from Orion Advisor Solutions — 139 operation(s) for portfolio/accounts.
  name: Orion Advisor Solutions Portfolio/Accounts API
  phrasing_intents:
  - id: Accounts_GetAccountsAsync
    intent: List portfolio accounts
    question: Which accounts does a client hold across Orion?
  - id: Accounts_DeleteAccountChanges
    intent: Delete pending changes to an account
    question: How do I clear pending changes on an account before saving?
  - id: Accounts_GetDailyAnnuityValue
    intent: Get an account's annuity value
    question: What is the annuity value of an account on a given date?
  - id: Accounts_AssignAggregateModelToAccountAsync
    intent: Assign a model aggregate to an account
    question: How do I assign a model aggregate to a client account?
  - id: Accounts_ModelTolerance
    intent: Compare an account to its model targets
    question: How much is an account drifting from its assigned model targets?
  - id: Accounts_UpdateSystematicBeneficiarySSN
    intent: Update a systematic's beneficiary SSN
    question: How do I correct a beneficiary's Social Security number on a systematic?
  - id: Accounts_GetTaxLotExportByAccount
    intent: Export tax lots for an account
    question: Can I export the tax lot history for an account?
  - id: Accounts_GetEntityByAccountNumberAsync
    intent: Look up an account by custodial account number
    question: How do I find an account when I only have its custodial account number?
  phrasing_ops: 150
  slug: orion-advisor-solutions-portfolio-accounts-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/AccountStatuses API from Orion Advisor Solutions — 1 operation(s) for portfolio/accountstatuses.
  name: Orion Advisor Solutions Portfolio/Account Statuses API
  phrasing_intents:
  - id: AccountStatuses_GetAll
    intent: Get account statuses across portfolios
    question: What is the status of every account across my portfolios?
  phrasing_ops: 1
  slug: orion-advisor-solutions-portfolio-accountstatuses-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/ALClientOps API from Orion Advisor Solutions — 3 operation(s) for portfolio/alclientops.
  name: Orion Advisor Solutions Portfolio/AL Client Ops API
  phrasing_intents:
  - id: AlClientOps_Get
    intent: List all client OPS records
    question: Which clients have an OPS record in the portfolio?
  - id: AlClientOps_UpdateClientsAsync
    intent: Update multiple client OPS records at once
    question: How do I bulk update several client OPS records in one call?
  - id: AlClientOps_CreateEntityAsync
    intent: Create an OPS record for a client
    question: How do I add an OPS record for a new client?
  - id: AlClientOps_GetByKeyAsync
    intent: Get a client's OPS record
    question: What does one client's OPS record show?
  - id: AlClientOps_UpdateAsync
    intent: Update a client's OPS record
    question: How do I change the trading or audited date on a client's OPS record?
  - id: AlClientOps_DeleteAsync
    intent: Delete a client's OPS record
    question: How do I remove a client's OPS record?
  - id: AlClientOps_DeleteClientsAsync
    intent: Delete multiple client OPS records at once
    question: Can I bulk delete several client OPS records at once?
  phrasing_ops: 7
  slug: orion-advisor-solutions-portfolio-alclientops-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/AssetLevelStrategies API from Orion Advisor Solutions — 4 operation(s) for portfolio/assetlevelstrategies.
  name: Orion Advisor Solutions Portfolio/Asset Level Strategies API
  phrasing_intents:
  - id: AssetLevelStrategies_Get
    intent: List asset level strategies
    question: What asset level strategies do I have access to?
  - id: AssetLevelStrategies_UpdateItems
    intent: Replace the asset level strategy list
    question: Can I overwrite the whole asset level strategy list at once?
  - id: AssetLevelStrategies_CreateItem
    intent: Create an asset level strategy
    question: How do I add a new asset level strategy?
  - id: AssetLevelStrategies_GetItemByKey
    intent: Get one asset level strategy
    question: What are the settings of a specific asset level strategy?
  - id: AssetLevelStrategies_UpdateItem
    intent: Update an asset level strategy
    question: Can I change the name or color of an existing asset level strategy?
  - id: AssetLevelStrategies_DeleteItem
    intent: Delete an asset level strategy
    question: How do I remove an asset level strategy?
  - id: AssetLevelStrategies_AutoAssignStrategies
    intent: Auto-assign asset level strategies
    question: Can Orion auto-assign asset level strategies to accounts?
  - id: AssetLevelStrategies_GetSimple
    intent: List asset level strategy names
    question: Can I get just the names of my asset level strategies?
  phrasing_ops: 8
  slug: orion-advisor-solutions-portfolio-assetlevelstrategies-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/Assets API from Orion Advisor Solutions — 36 operation(s) for portfolio/assets.
  name: Orion Advisor Solutions Portfolio/Assets API
  phrasing_intents:
  - id: Assets_GetAsync
    intent: List portfolio assets
    question: What holdings are in a client's portfolio?
  - id: Assets_GetByKeyAsync
    intent: Get a portfolio asset by key
    question: How do I look up one asset by its key?
  - id: Assets_UpdateAssetAsync
    intent: Update a portfolio asset
    question: How do I change the cost basis of an asset?
  - id: Assets_MoveAssetAsync
    intent: Move an asset to another account
    question: How do I transfer an asset to a different account?
  - id: Assets_GetAlternativeByKeyAsync
    intent: Get alternative asset details
    question: What are the alternative asset details for a holding?
  - id: Assets_UpsertAlternativeProviderAsync
    intent: Map an alternative asset to a provider
    question: How do I link an alternative holding to its external provider?
  - id: Assets_GetPrice
    intent: Get an asset's current price
    question: What is the current price of an asset?
  - id: Assets_GetV1PortfolioAssetsByKeyPriceByAsOfDate
    intent: Get an asset's price as of a date
    question: What was the price of an asset on a past date?
  phrasing_ops: 43
  slug: orion-advisor-solutions-portfolio-assets-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/AvailableAccountNumbers API from Orion Advisor Solutions — 1 operation(s) for portfolio/availableaccountnumbers.
  name: Orion Advisor Solutions Portfolio/Available Account Numbers API
  phrasing_intents:
  - id: AvailableAccountNumbers_GetNextAvailableAccountNumber
    intent: Get the next available account number
    question: What is the next unused account number I can assign?
  phrasing_ops: 1
  slug: orion-advisor-solutions-portfolio-availableaccountnumbers-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/Benchmarks API from Orion Advisor Solutions — 5 operation(s) for portfolio/benchmarks.
  name: Orion Advisor Solutions Portfolio/Benchmarks API
  phrasing_intents:
  - id: Benchmarks_Get
    intent: List benchmarks I can access
    question: Which benchmarks can I see in my portfolio?
  - id: Benchmarks_GetByKey
    intent: Get a benchmark by key and type
    question: How do I fetch a benchmark using its key?
  - id: Benchmarks_GetSimple
    intent: Get a simple list of benchmarks
    question: Can I get a simple list of benchmarks?
  - id: Benchmarks_GetBenchmarkSearch
    intent: Search benchmarks by keyword
    question: How do I search benchmarks by name or ID?
  - id: Benchmarks_GetV1PortfolioBenchmarksSimpleSearchBySearch
    intent: Search benchmarks by keyword (simple search)
    question: Can I search benchmarks by keyword with the simple search?
  phrasing_ops: 5
  slug: orion-advisor-solutions-portfolio-benchmarks-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/BondRatings API from Orion Advisor Solutions — 3 operation(s) for portfolio/bondratings.
  name: Orion Advisor Solutions Portfolio/Bond Ratings API
  phrasing_intents:
  - id: BondRatings_Get
    intent: List bond ratings I can access
    question: Which bond ratings can I see in my portfolio?
  - id: BondRatings_Create
    intent: Create a bond rating
    question: How do I add a new bond rating to the portfolio?
  - id: BondRatings_GetEntityByKey
    intent: Get a bond rating by key
    question: What does a particular bond rating look like?
  - id: BondRatings_Update
    intent: Update a bond rating
    question: How do I change an existing bond rating?
  - id: BondRatings_Delete
    intent: Delete a bond rating
    question: How do I remove a bond rating from the portfolio?
  - id: BondRatings_GetSimple
    intent: List simple bond ratings
    question: Is there a simpler list of bond ratings without extra fields?
  phrasing_ops: 6
  slug: orion-advisor-solutions-portfolio-bondratings-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/BrokerDealers API from Orion Advisor Solutions — 24 operation(s) for portfolio/brokerdealers.
  name: Orion Advisor Solutions Portfolio/Broker Dealers API
  phrasing_intents:
  - id: BrokerDealers_Get
    intent: List broker dealers I can access
    question: Which broker dealers can I see in Orion?
  - id: BrokerDealers_UpdateSSNTaxId
    intent: Update or retrieve a broker dealer's SSN
    question: How do I update a broker dealer's SSN?
  - id: BrokerDealers_GetEntityByKey
    intent: Get a broker dealer by key
    question: How do I look up a broker dealer by its key?
  - id: BrokerDealers_GetBlobs
    intent: List documents attached to a broker dealer
    question: What documents are attached to a broker dealer?
  - id: BrokerDealers_CreateBlobAsync
    intent: Upload a document to a broker dealer
    question: How do I upload a new document to a broker dealer?
  - id: BrokerDealers_GetBlobDto
    intent: Get a document's metadata for a broker dealer
    question: What are the details of a document attached to a broker dealer?
  - id: BrokerDealers_UpdateBlobAsync
    intent: Update a document on a broker dealer
    question: How do I change the file on a document already attached to a broker dealer?
  - id: BrokerDealers_DeleteBlob
    intent: Delete a document from a broker dealer
    question: How do I remove a document from a broker dealer?
  phrasing_ops: 30
  slug: orion-advisor-solutions-portfolio-brokerdealers-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/BusinessLines API from Orion Advisor Solutions — 4 operation(s) for portfolio/businesslines.
  name: Orion Advisor Solutions Portfolio/Business Lines API
  phrasing_intents:
  - id: BusinessLines_Get
    intent: List my business lines
    question: Which business lines do I have access to in Orion Advisor?
  - id: BusinessLines_Create
    intent: Create a business line
    question: How do I add a new business line for a client?
  - id: BusinessLines_GetByKey
    intent: Get a business line by key
    question: What details are stored for one business line?
  - id: BusinessLines_Update
    intent: Update a business line
    question: How do I change the address or phone number of a business line?
  - id: BusinessLines_Delete
    intent: Delete a business line
    question: How do I remove a business line I no longer need?
  - id: BusinessLines_ActionDelete
    intent: Bulk delete business lines
    question: Can I delete several business lines at once?
  - id: BusinessLines_GetSimple
    intent: List business line keys
    question: Can I get just the keys of my business lines?
  phrasing_ops: 7
  slug: orion-advisor-solutions-portfolio-businesslines-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/ClientCategories API from Orion Advisor Solutions — 2 operation(s) for portfolio/clientcategories.
  name: Orion Advisor Solutions Portfolio/Client Categories API
  phrasing_intents:
  - id: ClientCategories_GetCategories
    intent: List client categories (v1)
    question: Which client categories can I see in the v1 Portfolio endpoint?
  - id: ClientCategories_GetV1PortfolioClientCategoriesSimple
    intent: List client categories (simple)
    question: Can I get a simple list of client categories?
  phrasing_ops: 2
  slug: orion-advisor-solutions-portfolio-clientcategories-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/ClientChanges API from Orion Advisor Solutions — 1 operation(s) for portfolio/clientchanges.
  name: Orion Advisor Solutions Portfolio/Client Changes API
  phrasing_intents:
  - id: ClientChanges_GetClientChangesAsync
    intent: List a client's portfolio changes
    question: What changes have been made to a client's portfolio?
  - id: ClientChanges_UpdateClientChangesAsync
    intent: Update a client's portfolio changes
    question: How do I save a client's portfolio changes?
  phrasing_ops: 2
  slug: orion-advisor-solutions-portfolio-clientchanges-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/Clients API from Orion Advisor Solutions — 98 operation(s) for portfolio/clients.
  name: Orion Advisor Solutions Portfolio/Clients API
  slug: orion-advisor-solutions-portfolio-clients-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/CompareTool API from Orion Advisor Solutions — 2 operation(s) for portfolio/comparetool.
  name: Orion Advisor Solutions Portfolio/Compare Tool API
  phrasing_intents:
  - id: CompareTool_GetCompareToolViewModelAsync
    intent: Open the portfolio compare tool
    question: How do I open the portfolio compare tool for an account?
  - id: CompareTool_GetAccountIdsAsync
    intent: List account IDs for the compare tool
    question: Which account IDs does the compare tool use?
  phrasing_ops: 2
  slug: orion-advisor-solutions-portfolio-comparetool-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/CorporateActionNotifications API from Orion Advisor Solutions — 2 operation(s) for portfolio/corporateactionnotifications.
  name: Orion Advisor Solutions Portfolio/Corporate Action Notifications API
  phrasing_intents:
  - id: CorporateActionsNotifications_GetListAsync
    intent: List corporate action notifications
    question: What corporate actions have been announced for my portfolio?
  - id: CorporateActionsNotifications_GetAccountsAsync
    intent: List accounts affected by a corporate action
    question: Which accounts were affected by a particular corporate action?
  phrasing_ops: 2
  slug: orion-advisor-solutions-portfolio-corporateactionnotifications-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/CostBasis API from Orion Advisor Solutions — 3 operation(s) for portfolio/costbasis.
  name: Orion Advisor Solutions Portfolio/Cost Basis API
  phrasing_intents:
  - id: OrionStoredCostBasisQueue_AccountListCreateManyAsync
    intent: Queue cost basis for all assets in accounts
    question: How do I queue stored cost basis for every asset in a list of accounts?
  - id: OrionStoredCostBasisQueue_AssetListCreateManyAsync
    intent: Queue cost basis for a list of assets
    question: How do I queue stored cost basis calculations for a specific list of assets in Orion?
  - id: OrionStoredCostBasisQueue_GetListAsync
    intent: List cost basis queues
    question: Which cost basis queues do I have access to?
  phrasing_ops: 3
  slug: orion-advisor-solutions-portfolio-costbasis-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/Counts API from Orion Advisor Solutions — 1 operation(s) for portfolio/counts.
  name: Orion Advisor Solutions Portfolio/Counts API
  phrasing_intents:
  - id: Portfolio_GetCounts
    intent: Get counts for all portfolio filters
    question: How do I get counts for all portfolio filters?
  phrasing_ops: 1
  slug: orion-advisor-solutions-portfolio-counts-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/CrmDocuments API from Orion Advisor Solutions — 1 operation(s) for portfolio/crmdocuments.
  name: Orion Advisor Solutions Portfolio/Crm Documents API
  phrasing_intents:
  - id: CrmDocuments_GetCategories
    intent: List CRM document categories
    question: What categories are used for CRM documents?
  phrasing_ops: 1
  slug: orion-advisor-solutions-portfolio-crmdocuments-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/CustodianRealized API from Orion Advisor Solutions — 3 operation(s) for portfolio/custodianrealized.
  name: Orion Advisor Solutions Portfolio/Custodian Realized API
  phrasing_intents:
  - id: CustodianRealized_GetListFiltered
    intent: List custodian realized lots
    question: How do I pull the realized gains and losses a custodian sent over?
  - id: CustodianRealized_CreateEntity
    intent: Record a custodian realized lot
    question: How do I import a realized gain or loss from my custodian into Orion?
  - id: CustodianRealized_GetByKey
    intent: Get one custodian realized lot
    question: What are the details of a single custodian realized lot?
  - id: CustodianRealized_UpdateEntity
    intent: Update a custodian realized lot
    question: Can I correct the cost basis on a custodian realized lot?
  - id: CustodianRealized_ActionDelete
    intent: Delete custodian realized lots
    question: How do I remove several custodian realized lots at once?
  phrasing_ops: 5
  slug: orion-advisor-solutions-portfolio-custodianrealized-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/Custodians API from Orion Advisor Solutions — 17 operation(s) for portfolio/custodians.
  name: Orion Advisor Solutions Portfolio/Custodians API
  phrasing_intents:
  - id: Custodians_Get
    intent: List custodians I have access to
    question: Which custodians can I see in Orion Advisor Solutions?
  - id: Custodians_GetEntityByKey
    intent: Get a custodian by key
    question: How do I look up one custodian by its key?
  - id: Custodians_GetAccountsAsync
    intent: List accounts under a custodian
    question: What accounts sit under a given custodian?
  - id: Custodians_GetAccountsValue
    intent: List a custodian's accounts with AUM
    question: What is the current AUM of each account under a custodian?
  - id: Custodians_GetAccountsValueAsOfDate
    intent: List a custodian's accounts with AUM as of a date
    question: What was the AUM of each account under a custodian on a past date?
  - id: Custodians_CheckCutoffTimesAsync
    intent: Check custodian cut-off times
    question: Has the market cutoff for my custodian already passed?
  - id: Custodians_GetGlobalCustodians
    intent: List global custodians
    question: Which global custodians are available?
  - id: Custodians_GetSimple
    intent: List custodians I can access
    question: Which custodians does my Orion user have access to?
  phrasing_ops: 21
  slug: orion-advisor-solutions-portfolio-custodians-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/CustodianUnRealized API from Orion Advisor Solutions — 5 operation(s) for portfolio/custodianunrealized.
  name: Orion Advisor Solutions Portfolio/Custodian Un Realized API
  phrasing_intents:
  - id: CustodianUnrealized_GetListFiltered
    intent: List custodian unrealized lots
    question: How do I see unrealized gains on holdings a custodian sent?
  - id: CustodianUnrealized_CreateEntity
    intent: Add a custodian unrealized lot
    question: How do I add a custodian unrealized lot from a custodian file?
  - id: CustodianUnrealized_GetByKey
    intent: Get one custodian unrealized lot
    question: How do I look up a single custodian unrealized lot by key?
  - id: CustodianUnrealized_UpdateEntity
    intent: Update a custodian unrealized lot
    question: How do I correct a custodian unrealized lot after importing it?
  - id: CustodianUnrealized_ActionDelete
    intent: Delete custodian unrealized lots in bulk
    question: How do I bulk delete custodian unrealized lots?
  - id: CustodianUnrealized_GetVerbose
    intent: Get custodian unrealized gains and losses
    question: What are my unrealized gains and losses by custodian?
  - id: CustodianUnrealized_CreateVerboseCustodianUnrealized
    intent: Add a verbose custodian unrealized lot
    question: How do I create a custodian unrealized lot with full details?
  - id: CustodianUnrealized_GetVerboseByKey
    intent: Get one verbose custodian unrealized lot
    question: How do I fetch a single detailed custodian unrealized lot?
  phrasing_ops: 10
  slug: orion-advisor-solutions-portfolio-custodianunrealized-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/Element API from Orion Advisor Solutions — 4 operation(s) for portfolio/element.
  name: Orion Advisor Solutions Portfolio/Element API
  phrasing_intents:
  - id: NewAccounts_CreateNewAccountNewPortfolioAsync
    intent: Create a new portfolio for a new account
    question: How do I create a new portfolio for an account that is just being onboarded?
  - id: NewAccounts_CreateNewAccountRegistrationAsync
    intent: Register a new account
    question: How do I register a new account for onboarding?
  - id: NewHouseholds_AddBlob
    intent: Add a document blob to a new household
    question: How do I attach a document to a new household's portfolio?
  - id: NewHouseholds_GetBlob
    intent: Get a document blob from a new household
    question: How do I retrieve a document blob from a new household?
  phrasing_ops: 4
  slug: orion-advisor-solutions-portfolio-element-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/Esg API from Orion Advisor Solutions — 2 operation(s) for portfolio/esg.
  name: Orion Advisor Solutions Portfolio/Esg API
  phrasing_intents:
  - id: Esg_GetEsgRestrictionMappingsAsync
    intent: List ESG restriction mappings
    question: What ESG restriction mappings are available?
  - id: Esg_GetEsgSecuritiesAsync
    intent: List securities restricted by an ESG category
    question: Which securities are restricted by a given ESG category?
  phrasing_ops: 2
  slug: orion-advisor-solutions-portfolio-esg-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/FundFamilies API from Orion Advisor Solutions — 19 operation(s) for portfolio/fundfamilies.
  name: Orion Advisor Solutions Portfolio/Fund Families API
  phrasing_intents:
  - id: FundFamilies_Get
    intent: List fund families I have access to
    question: Which fund families can I see in Orion Advisor Solutions?
  - id: FundFamilies_AddFundFamilies
    intent: Add fund families to the database
    question: How do I add new fund families to the database?
  - id: FundFamilies_DeleteFundFamilies
    intent: Remove fund families from the database
    question: Can I remove several fund families from the database at once?
  - id: FundFamilies_GetByKeyAsync
    intent: Get a fund family by key
    question: How do I look up a fund family by its key?
  - id: FundFamilies_DeleteByKey
    intent: Delete a fund family by key
    question: Can I delete one fund family from the database?
  - id: FundFamilies_GetAccountsAsync
    intent: List accounts under a fund family
    question: Which accounts fall under a given fund family?
  - id: FundFamilies_GetAccountsValue
    intent: List accounts under a fund family with today's AUM
    question: What is the current asset value of accounts under a fund family?
  - id: FundFamilies_GetAccountsValueAsOfDate
    intent: List accounts under a fund family as of a date
    question: What were fund family accounts worth on a specific date?
  phrasing_ops: 22
  slug: orion-advisor-solutions-portfolio-fundfamilies-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/Genders API from Orion Advisor Solutions — 2 operation(s) for portfolio/genders.
  name: Orion Advisor Solutions Portfolio/Genders API
  phrasing_intents:
  - id: Genders_GetGenders
    intent: List accessible gender options
    question: Which gender options can I choose from in the portfolio?
  - id: Genders_GetV1PortfolioGendersSimple
    intent: List simple gender options
    question: Can I get a plain list of gender options?
  phrasing_ops: 2
  slug: orion-advisor-solutions-portfolio-genders-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/Goals API from Orion Advisor Solutions — 3 operation(s) for portfolio/goals.
  name: Orion Advisor Solutions Portfolio/Goals API
  phrasing_intents:
  - id: Goal_GetAllAsync
    intent: List investment goals
    question: What investment goals have I set up?
  - id: Goal_CreateGoalAsync
    intent: Create an investment goal
    question: How do I add a new savings goal with a target value?
  - id: Goal_FindAsync
    intent: Get an investment goal
    question: What are the details of one specific goal?
  - id: Goal_UpdateGoalAsync
    intent: Update an investment goal
    question: Can I change the target value of a goal I already created?
  - id: Goal_DeleteGoalAsync
    intent: Delete an investment goal
    question: How do I remove a goal I no longer need?
  - id: Goal_GetGoalTypesAsync
    intent: List goal types
    question: What types of investment goals can I create?
  phrasing_ops: 6
  slug: orion-advisor-solutions-portfolio-goals-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/HouseholdMemberTypes API from Orion Advisor Solutions — 1 operation(s) for portfolio/householdmembertypes.
  name: Orion Advisor Solutions Portfolio/Household Member Types API
  phrasing_intents:
  - id: HouseholdMemberTypes_GetHouseholdMemberTypes
    intent: List household member types
    question: What are the household member types available for portfolios?
  phrasing_ops: 1
  slug: orion-advisor-solutions-portfolio-householdmembertypes-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/IndexBlends API from Orion Advisor Solutions — 5 operation(s) for portfolio/indexblends.
  name: Orion Advisor Solutions Portfolio/Index Blends API
  phrasing_intents:
  - id: IndexBlends_Get
    intent: List index blends I can access
    question: Which index blends can I see on the portfolio page?
  - id: IndexBlends_Create
    intent: Create an index blend
    question: How do I add a new index blend to my portfolio?
  - id: IndexBlends_GetByKey
    intent: Get an index blend by key
    question: How do I look up one index blend by its key?
  - id: IndexBlends_UpdateAsync
    intent: Update an index blend
    question: How do I change the representatives in an existing index blend?
  - id: IndexBlends_DeleteAsync
    intent: Delete an index blend
    question: How do I remove an index blend I no longer use?
  - id: IndexBlends_GetDateRangesByKey
    intent: Get date ranges for an index blend
    question: What date ranges does a given index blend cover?
  - id: IndexBlends_GetIntervalsByKey
    intent: Get intervals for an index blend
    question: Which intervals are set on an index blend?
  - id: IndexBlends_GetSimple
    intent: List simple index blend names
    question: Can I get just the names of my index blends without details?
  phrasing_ops: 8
  slug: orion-advisor-solutions-portfolio-indexblends-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/InvestmentObjectives API from Orion Advisor Solutions — 6 operation(s) for portfolio/investmentobjectives.
  name: Orion Advisor Solutions Portfolio/Investment Objectives API
  phrasing_intents:
  - id: InvestmentObjectives_GetAll
    intent: List investment objectives
    question: What investment objectives are set on a portfolio?
  - id: InvestmentObjectives_UpdateObjectives
    intent: Replace all investment objectives
    question: How do I reset a portfolio's investment objectives?
  - id: InvestmentObjectives_DeleteObjective
    intent: Delete an investment objective
    question: How do I remove one investment objective?
  - id: InvestmentObjectives_GetAllSimple
    intent: List investment objectives (simple)
    question: Can I get a simple list of investment objectives?
  - id: InvestmentObjectives_GetVerbose
    intent: Get investment objectives with details
    question: Can I see investment objectives with their full details?
  - id: InvestmentObjectives_UpdateVerboseInvestmentObjectives
    intent: Replace investment objectives with verbose data
    question: How do I update investment objectives using the verbose format?
  - id: InvestmentObjectives_CreateVerboseInvestmentObjective
    intent: Create an investment objective with verbose data
    question: Can I create an investment objective with its hypothetical monthly performance values?
  - id: InvestmentObjectives_GetVerboseByKey
    intent: Get one investment objective by key
    question: Can I fetch a single investment objective by its key?
  phrasing_ops: 10
  slug: orion-advisor-solutions-portfolio-investmentobjectives-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/Locale API from Orion Advisor Solutions — 3 operation(s) for portfolio/locale.
  name: Orion Advisor Solutions Portfolio/Locale API
  phrasing_intents:
  - id: Locale_GetAllItemsAsync
    intent: List all portfolio locales
    question: Which locales are defined for portfolios in Orion Connect?
  - id: Locale_GetLocaleInformationAsync
    intent: Get available locale information
    question: What locale information is currently available for portfolios?
  - id: Locale_GetAllLocaleInformationAsync
    intent: List locale information in simple form
    question: Is there a simplified view of all locale information?
  phrasing_ops: 3
  slug: orion-advisor-solutions-portfolio-locale-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/Managers API from Orion Advisor Solutions — 3 operation(s) for portfolio/managers.
  name: Orion Advisor Solutions Portfolio/Managers API
  phrasing_intents:
  - id: Managers_GetAllItems
    intent: List portfolio managers
    question: Which portfolio managers are in the database?
  - id: Managers_CreateEntity
    intent: Add a portfolio manager
    question: How do I add a new portfolio manager?
  - id: Managers_GetEntityByKey
    intent: Get a portfolio manager
    question: How do I look up one portfolio manager by key?
  - id: Managers_UpdateEntity
    intent: Update a portfolio manager
    question: Can I change a manager's name or audit date?
  - id: Managers_DeleteEntity
    intent: Delete a portfolio manager
    question: How do I remove a portfolio manager?
  - id: Managers_GetAllSimpleItems
    intent: List simple manager records
    question: Is there a simpler list of managers without extra fields?
  phrasing_ops: 6
  slug: orion-advisor-solutions-portfolio-managers-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/MatrixB50 API from Orion Advisor Solutions — 3 operation(s) for portfolio/matrixb50.
  name: Orion Advisor Solutions Portfolio/Matrix B50 API
  phrasing_intents:
  - id: MatrixB50_GetData
    intent: Get Matrix B50 portfolio data
    question: What does Matrix B50 hold for my portfolio?
  - id: MatrixB50_UpdateStatusAsync
    intent: Update Matrix B50 status
    question: How do I change the status of a Matrix B50 record?
  - id: MatrixB50_Status
    intent: Check Matrix B50 status
    question: Is Matrix B50 ready to use?
  phrasing_ops: 3
  slug: orion-advisor-solutions-portfolio-matrixb50-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/NoteCategories API from Orion Advisor Solutions — 1 operation(s) for portfolio/notecategories.
  name: Orion Advisor Solutions Portfolio/Note Categories API
  phrasing_intents:
  - id: NoteCategories_GetNoteCategories
    intent: List note categories for an entity
    question: What note categories are available for a portfolio entity?
  phrasing_ops: 1
  slug: orion-advisor-solutions-portfolio-notecategories-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/OfacChecks API from Orion Advisor Solutions — 3 operation(s) for portfolio/ofacchecks.
  name: Orion Advisor Solutions Portfolio/Ofac Checks API
  phrasing_intents:
  - id: OfacChecks_Get
    intent: List OFAC check records
    question: Which OFAC checks has the logged-in user access to?
  - id: OfacChecks_GetEntityByKeyAsync
    intent: Get an OFAC check record
    question: What is the result of a specific OFAC check?
  - id: OfacChecks_SetStatusAsync
    intent: Set the status of an OFAC check
    question: How do I update the status of an OFAC check?
  phrasing_ops: 3
  slug: orion-advisor-solutions-portfolio-ofacchecks-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/OfacFiles API from Orion Advisor Solutions — 1 operation(s) for portfolio/ofacfiles.
  name: Orion Advisor Solutions Portfolio/Ofac Files API
  phrasing_intents:
  - id: Ofacs_DownloadOfacFilesAsync
    intent: Download OFAC sanctions files
    question: Can I download the current OFAC sanctions list files through Orion?
  phrasing_ops: 1
  slug: orion-advisor-solutions-portfolio-ofacfiles-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/OrionRealized API from Orion Advisor Solutions — 3 operation(s) for portfolio/orionrealized.
  name: Orion Advisor Solutions Portfolio/Orion Realized API
  phrasing_intents:
  - id: OrionRealized_GetListFiltered
    intent: List realized lots
    question: Which lots have been realized in a client's portfolio?
  - id: OrionRealized_CreateEntity
    intent: Record a realized lot
    question: How do I record a realized lot from a client's trade?
  - id: OrionRealized_GetByKey
    intent: Get a realized lot
    question: What are the details of one realized lot?
  - id: OrionRealized_UpdateEntity
    intent: Update a realized lot
    question: Can I correct the cost or proceeds on a realized lot?
  - id: OrionRealized_ActionDelete
    intent: Delete realized lots in bulk
    question: How do I remove several realized lots at once?
  phrasing_ops: 5
  slug: orion-advisor-solutions-portfolio-orionrealized-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/OrionUnrealized API from Orion Advisor Solutions — 3 operation(s) for portfolio/orionunrealized.
  name: Orion Advisor Solutions Portfolio/Orion Unrealized API
  phrasing_intents:
  - id: OrionUnrealized_GetListFiltered
    intent: List unrealized lots
    question: Which unrealized lots are in my portfolio?
  - id: OrionUnrealized_CreateEntity
    intent: Add an unrealized lot
    question: How do I add a new unrealized lot to a portfolio?
  - id: OrionUnrealized_GetByKey
    intent: Get an unrealized lot
    question: What are the details of one unrealized lot?
  - id: OrionUnrealized_UpdateEntity
    intent: Update an unrealized lot
    question: How do I correct the cost on an unrealized lot?
  - id: OrionUnrealized_ActionDelete
    intent: Delete unrealized lots in bulk
    question: Can I delete several unrealized lots at once?
  phrasing_ops: 5
  slug: orion-advisor-solutions-portfolio-orionunrealized-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/ParentCategories API from Orion Advisor Solutions — 2 operation(s) for portfolio/parentcategories.
  name: Orion Advisor Solutions Portfolio/Parent Categories API
  phrasing_intents:
  - id: ParentCategories_Get
    intent: List portfolio parent categories
    question: Which portfolio parent categories can I see?
  - id: ParentCategories_CreateAsync
    intent: Create a portfolio parent category
    question: How do I add a new top-level category to the portfolio?
  - id: ParentCategories_GetByKeyAsync
    intent: Get a portfolio parent category
    question: How do I look up one portfolio parent category by key?
  - id: ParentCategories_UpdateAsync
    intent: Update a portfolio parent category
    question: How do I rename or re-sort an existing parent category?
  - id: ParentCategories_DeleteAsync
    intent: Delete a portfolio parent category
    question: How do I remove a top-level category from the portfolio?
  phrasing_ops: 5
  slug: orion-advisor-solutions-portfolio-parentcategories-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/Participants API from Orion Advisor Solutions — 1 operation(s) for portfolio/participants.
  name: Orion Advisor Solutions Portfolio/Participants API
  phrasing_intents:
  - id: Participants_GetSimple
    intent: List portfolio participants
    question: Who are the participants in my portfolio?
  phrasing_ops: 1
  slug: orion-advisor-solutions-portfolio-participants-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/PlanAdministrators API from Orion Advisor Solutions — 4 operation(s) for portfolio/planadministrators.
  name: Orion Advisor Solutions Portfolio/Plan Administrators API
  phrasing_intents:
  - id: PlanAdministrators_Get
    intent: List plan administrators
    question: Which plan administrators are set up for a portfolio?
  - id: PlanAdministrators_Create
    intent: Add a plan administrator
    question: How do I add a new plan administrator to a portfolio?
  - id: PlanAdministrators_GetEntityByKey
    intent: Get a plan administrator
    question: What details are stored for one plan administrator?
  - id: PlanAdministrators_Update
    intent: Update a plan administrator
    question: How do I change a plan administrator's email or phone number?
  - id: PlanAdministrators_Delete
    intent: Delete a plan administrator
    question: How do I remove a plan administrator from a portfolio?
  - id: PlanAdministrators_PutV1PortfolioPlanAdministratorsActionDelete
    intent: Bulk delete plan administrators
    question: Can I delete several plan administrators in one action?
  - id: PlanAdministrators_GetSimple
    intent: List plans a user can access
    question: Which plans can the logged-in user administer?
  phrasing_ops: 7
  slug: orion-advisor-solutions-portfolio-planadministrators-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/Plans API from Orion Advisor Solutions — 14 operation(s) for portfolio/plans.
  name: Orion Advisor Solutions Portfolio/Plans API
  phrasing_intents:
  - id: Plans_Get
    intent: List plans I have access to
    question: Which retirement plans can I see in Orion Advisor Solutions?
  - id: Plans_GetEntityByKey
    intent: Get a plan by key
    question: How do I look up one plan by its key?
  - id: Plans_CreateParticipantAsync
    intent: Add a participant to a plan
    question: How do I add a new participant to an existing plan?
  - id: Plans_ValidateParticipantAsync
    intent: Validate a participant before adding
    question: Can I check a participant's details against the plan before enrolling them?
  - id: Plans_UpdatePlanSummarySSNTaxId
    intent: Update a plan's sponsor SSN or tax ID
    question: How do I change the sponsor's SSN on a plan?
  - id: Plans_GetQualified
    intent: List plans qualified for a registration type
    question: Which plans qualify for a given registration type?
  - id: Plans_GetSearch
    intent: Search plans by name
    question: How do I find plans whose name contains a word?
  - id: Plans_GetV1PortfolioPlansSearchBySearch
    intent: Search plans by name (legacy path)
    question: Is there an older endpoint that searches plans by name?
  phrasing_ops: 18
  slug: orion-advisor-solutions-portfolio-plans-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/PlanSponsors API from Orion Advisor Solutions — 1 operation(s) for portfolio/plansponsors.
  name: Orion Advisor Solutions Portfolio/Plan Sponsors API
  phrasing_intents:
  - id: PlanSponsors_GetSimple
    intent: List simple plan sponsors
    question: Which plan sponsors are available to my portfolio?
  phrasing_ops: 1
  slug: orion-advisor-solutions-portfolio-plansponsors-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/Platforms API from Orion Advisor Solutions — 10 operation(s) for portfolio/platforms.
  name: Orion Advisor Solutions Portfolio/Platforms API
  phrasing_intents:
  - id: Platforms_Get
    intent: List product platforms
    question: Which product platforms do I have access to?
  - id: Platforms_CreateAsync
    intent: Create a product platform
    question: How do I add a new product platform?
  - id: Platforms_GetEntityByKey
    intent: Get a product platform
    question: What are the details of one product platform?
  - id: Platforms_UpdateAsync
    intent: Update a product platform
    question: How do I rename an existing product platform?
  - id: Platforms_DeleteAsync
    intent: Delete a product platform
    question: How do I remove a product platform?
  - id: Platforms_GetAccountsAsync
    intent: List accounts under a platform
    question: Which accounts fall under a given product platform?
  - id: Platforms_GetAccountsValue
    intent: List platform accounts with today's AUM
    question: What is the current AUM of each account under a platform?
  - id: Platforms_GetAccountsValueAsOfDate
    intent: List platform accounts with AUM as of a date
    question: What were the account values under a platform at the end of a past date?
  phrasing_ops: 13
  slug: orion-advisor-solutions-portfolio-platforms-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/PlatformTypes API from Orion Advisor Solutions — 2 operation(s) for portfolio/platformtypes.
  name: Orion Advisor Solutions Portfolio/Platform Types API
  phrasing_intents:
  - id: PlatformTypes_Get
    intent: List portfolio platform types
    question: Which portfolio platform types can I access?
  - id: PlatformTypes_GetSimpleAll
    intent: Get a simple list of platform types
    question: Can I get just the names of platform types without extra details?
  phrasing_ops: 2
  slug: orion-advisor-solutions-portfolio-platformtypes-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/PortfolioAudit API from Orion Advisor Solutions — 1 operation(s) for portfolio/portfolioaudit.
  name: Orion Advisor Solutions Portfolio/Portfolio Audit API
  phrasing_intents:
  - id: Portfolio_GetLastRefreshedDate
    intent: Get when a portfolio audit cache was last refreshed
    question: When was the portfolio audit cache last refreshed?
  phrasing_ops: 1
  slug: orion-advisor-solutions-portfolio-portfolioaudit-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/PortfolioGroupAutomation API from Orion Advisor Solutions — 3 operation(s) for portfolio/portfoliogroupautomation.
  name: Orion Advisor Solutions Portfolio/Portfolio Group Automation API
  phrasing_intents:
  - id: PortfolioGroupAutomation_GetPortfolioAutomationConfigAsync
    intent: View portfolio group automation settings
    question: What portfolio group automation settings are currently configured for my identity?
  - id: PortfolioGroupAutomation_UpdatePortfolioAutomationConfigAsync
    intent: Update the portfolio group automation config
    question: How do I change which business lines portfolio group automation runs for?
  - id: PortfolioGroupAutomation_RunPortfolioGroupAutomationProcess
    intent: Run the portfolio group assignment job
    question: How do I kick off the portfolio group assignment automation for everyone?
  - id: PortfolioGroupAutomation_RunPortfolioGroupAutomationProcessForHouseholdAsync
    intent: Run portfolio group assignment for one household
    question: Can I run portfolio group assignment just for one household?
  phrasing_ops: 4
  slug: orion-advisor-solutions-portfolio-portfoliogroupautomation-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/PortfolioGroups API from Orion Advisor Solutions — 21 operation(s) for portfolio/portfoliogroups.
  name: Orion Advisor Solutions Portfolio/Portfolio Groups API
  phrasing_intents:
  - id: PortfolioGroups_GetAsync
    intent: List portfolio groups
    question: Which portfolio groups do I have access to?
  - id: PortfolioGroups_CreateAsync
    intent: Create a portfolio group
    question: How do I create a new portfolio group?
  - id: PortfolioGroups_GetByKey
    intent: Get a portfolio group by key
    question: What are the details of one portfolio group?
  - id: PortfolioGroups_UpdateAsync
    intent: Update a portfolio group
    question: How do I change the target allocations of a portfolio group?
  - id: PortfolioGroups_Delete
    intent: Delete a portfolio group
    question: How do I delete a portfolio group?
  - id: PortfolioGroups_GetAccountsPortfolioKey
    intent: List accounts in a portfolio group
    question: Which accounts belong to a portfolio group?
  - id: PortfolioGroups_GetAssetsPortfolioKey
    intent: List assets in a portfolio group
    question: What assets are held by a portfolio group?
  - id: PortfolioGroups_CalculateInceptionDateAsync
    intent: Calculate the inception date of a portfolio group
    question: When did a portfolio group start, as of a certain date?
  phrasing_ops: 26
  slug: orion-advisor-solutions-portfolio-portfoliogroups-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/ProductCategories API from Orion Advisor Solutions — 10 operation(s) for portfolio/productcategories.
  name: Orion Advisor Solutions Portfolio/Product Categories API
  phrasing_intents:
  - id: ProductCategories_Get
    intent: List product categories I can access
    question: Which product categories does my portfolio contain?
  - id: ProductCategories_Create
    intent: Create a product category
    question: How do I add a new product category to my portfolio?
  - id: ProductCategories_GetEntityByKey
    intent: Get a product category by key
    question: What are the details of one product category?
  - id: ProductCategories_Update
    intent: Update a product category
    question: How do I change the name or color of an existing product category?
  - id: ProductCategories_Delete
    intent: Delete a product category
    question: How do I remove a product category from my portfolio?
  - id: ProductCategories_ActionEstablishColors
    intent: Generate colors for uncategorized product categories
    question: Can Orion automatically give every product category without a color a random color?
  - id: ProductCategories_GetSimple
    intent: List simple product categories
    question: Can I get a simple list of product categories without extra fields?
  - id: ProductCategories_GetSimpleSearch
    intent: Search simple product categories
    question: How do I find a product category by name or description?
  phrasing_ops: 17
  slug: orion-advisor-solutions-portfolio-productcategories-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/ProductClassAutoAssignOverride API from Orion Advisor Solutions — 5 operation(s) for portfolio/productclassautoassignoverride.
  name: Orion Advisor Solutions Portfolio/Product Class Auto Assign Override API
  phrasing_intents:
  - id: ProductClassAutoAssignOverride_Get
    intent: List product class auto assign overrides
    question: Which product class auto assign overrides exist for a provider?
  - id: ProductClassAutoAssignOverride_Upsert
    intent: Override a product class auto assign rule
    question: How do I set a product class auto assign override for a provider?
  - id: ProductClassAutoAssignOverride_GetEntityByKey
    intent: Get one product class auto assign override
    question: What product class auto assign override exists for a provider and abbreviation?
  - id: ProductClassAutoAssignOverride_GetListById
    intent: Look up several product class auto assign overrides
    question: Can I fetch multiple product class auto assign overrides by key in one call?
  - id: ProductClassAutoAssignOverride_PostV1PortfolioProductClassAutoAssignOverrideListId
    intent: Look up auto assign overrides by id list
    question: Is there a POST endpoint that fetches auto assign overrides by id?
  - id: ProductClassAutoAssignOverride_GetSimple
    intent: Get a simple list of product class auto assign overrides
    question: Can I get a lightweight list of product class auto assign overrides?
  phrasing_ops: 6
  slug: orion-advisor-solutions-portfolio-productclassautoassignoverride-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/ProductClasses API from Orion Advisor Solutions — 18 operation(s) for portfolio/productclasses.
  name: Orion Advisor Solutions Portfolio/Product Classes API
  phrasing_intents:
  - id: ProductClasses_Get
    intent: List product classes
    question: Which product classes can I see in the portfolio?
  - id: ProductClasses_GetEntityByKey
    intent: Get a product class by key
    question: How do I look up one product class by its key?
  - id: ProductClasses_GetSimpleByKey
    intent: Get a simple product class by key
    question: Can I get just the basic product class details for one key?
  - id: ProductClasses_ActionEstablishColors
    intent: Generate colors for uncolored product classes
    question: How do I give every product class without a color a random color?
  - id: ProductClasses_ResetAsync
    intent: Reset product classes asynchronously
    question: How do I reset all product classes in the background?
  - id: ProductClasses_GetSimple
    intent: List simple product classes
    question: Can I get a short list of product classes I can see?
  - id: ProductClasses_GetSimpleSearch
    intent: Search simple product classes
    question: How do I search product classes by name, id or description?
  - id: ProductClasses_GetV1PortfolioProductClassesSimpleSearchBySearch
    intent: Search simple product classes by path
    question: Can I search simple product classes by passing the search term in the path?
  phrasing_ops: 26
  slug: orion-advisor-solutions-portfolio-productclasses-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/ProductDescriptionProvider API from Orion Advisor Solutions — 4 operation(s) for portfolio/productdescriptionprovider.
  name: Orion Advisor Solutions Portfolio/Product Description Provider API
  phrasing_intents:
  - id: ProductDescriptionProviderControllerAssignment_GetAllItems
    intent: List product description provider assignments
    question: Which product description providers are assigned to my portfolio?
  - id: ProductDescriptionProviderControllerAssignment_UpdateAssignments
    intent: Replace all product description provider assignments
    question: How do I replace every product description provider assignment in one call?
  - id: ProductDescriptionProviderControllerAssignment_GetByKey
    intent: Get a product description provider assignment
    question: Which provider is assigned to a specific product type?
  - id: ProductDescriptionProviderControllerAssignment_UpdateAssignment
    intent: Update a product description provider assignment
    question: How do I change the provider assigned to one product type?
  - id: ProductDescriptionProviderControllerAssignment_RunAutoAssignments
    intent: Run auto-assignment of product description providers
    question: How do I trigger auto-assignment of product description providers?
  - id: ProductDescriptionProvider_GetSimpleAll
    intent: List simple product description providers
    question: What simple product description providers are available?
  phrasing_ops: 6
  slug: orion-advisor-solutions-portfolio-productdescriptionprovider-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/ProductExpenseRatio API from Orion Advisor Solutions — 1 operation(s) for portfolio/productexpenseratio.
  name: Orion Advisor Solutions Portfolio/Product Expense Ratio API
  phrasing_intents:
  - id: ProductExpenseRatio_GetAllItems
    intent: List product expense ratios
    question: What is the expense ratio of a fund or product?
  phrasing_ops: 1
  slug: orion-advisor-solutions-portfolio-productexpenseratio-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/Products API from Orion Advisor Solutions — 40 operation(s) for portfolio/products.
  name: Orion Advisor Solutions Portfolio/Products API
  phrasing_intents:
  - id: Products_GetAsync
    intent: List local portfolio products
    question: Which local products does my portfolio hold?
  - id: Products_GetByKeyAsync
    intent: Get a local product by key
    question: How do I look up one local product by its key?
  - id: ProductAssetClassificationData_GetAssetDataByTicker
    intent: Get asset classification data for a ticker
    question: Can I get asset classification data for a security by its ticker?
  - id: ProductsBondCalls_Get
    intent: List bond call prices
    question: What bond call prices are on file for a product?
  - id: ProductsBondCalls_UpdateBondCalls
    intent: Update many bond call prices at once
    question: Can I bulk update several bond call prices in one request?
  - id: ProductsBondCalls_CreateBondCall
    intent: Create a bond call price
    question: How do I record a bond call price for a product?
  - id: ProductsBondCalls_GetByKey
    intent: Get a bond call price
    question: What call price was recorded for a bond on a given date?
  - id: ProductsBondCalls_UpdateBondCall
    intent: Update a bond call price
    question: Can I change the price on a bond call I already recorded?
  phrasing_ops: 57
  slug: orion-advisor-solutions-portfolio-products-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/ProductTypes API from Orion Advisor Solutions — 1 operation(s) for portfolio/producttypes.
  name: Orion Advisor Solutions Portfolio/Product Types API
  phrasing_intents:
  - id: ProductTypes_GetSimple
    intent: List simple product types
    question: What simple product types are available for portfolios?
  phrasing_ops: 1
  slug: orion-advisor-solutions-portfolio-producttypes-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/PropertyTypes API from Orion Advisor Solutions — 7 operation(s) for portfolio/propertytypes.
  name: Orion Advisor Solutions Portfolio/Property Types API
  phrasing_intents:
  - id: PropertyTypes_GetAllItems
    intent: List all property types
    question: What property types are available in the portfolio?
  - id: PropertyTypes_CreateEntity
    intent: Add a property type
    question: How do I add a new property type to the portfolio?
  - id: PropertyTypes_GetEntityByKey
    intent: Get a property type by key
    question: How do I look up one property type by its key?
  - id: PropertyTypes_UpdateEntity
    intent: Update a property type
    question: How do I change the name of an existing property type?
  - id: PropertyTypes_DeleteEntity
    intent: Delete a property type
    question: How do I remove a property type from the portfolio?
  - id: PropertyTypes_GetAllSimpleItems
    intent: List simple property types
    question: Is there a simple list of property types without extra details?
  - id: PropertyTypeWeighteds_GetAllItems
    intent: List weighted property types
    question: Which property types have weighted asset values?
  - id: PropertyTypeWeighteds_UpdateProductPropertyTypeWeights
    intent: Mass update weighted property type weights
    question: How do I change the weights of many weighted property types at once?
  phrasing_ops: 14
  slug: orion-advisor-solutions-portfolio-propertytypes-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/QPENonManaged API from Orion Advisor Solutions — 3 operation(s) for portfolio/qpenonmanaged.
  name: Orion Advisor Solutions Portfolio/QPE Non Managed API
  phrasing_intents:
  - id: QpeNonManaged_Get
    intent: List non-managed portfolio holdings
    question: Which non-managed holdings does the logged-in user have access to?
  - id: QpeNonManaged_CreateEntity
    intent: Add a non-managed holding to a portfolio
    question: How do I add a non-managed security to a client's portfolio?
  - id: QpeNonManaged_GetEntityByKey
    intent: Get one non-managed holding
    question: What are the details of one non-managed holding?
  - id: QpeNonManaged_UpdateEntity
    intent: Update a non-managed holding
    question: How do I change the market value of a non-managed holding?
  - id: QpeNonManaged_Delete
    intent: Delete a non-managed holding
    question: How do I remove a non-managed holding from a portfolio?
  - id: QpeNonManaged_ActionDelete
    intent: Delete non-managed holdings in bulk
    question: Can I bulk delete non-managed holdings?
  phrasing_ops: 6
  slug: orion-advisor-solutions-portfolio-qpenonmanaged-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/Regions API from Orion Advisor Solutions — 7 operation(s) for portfolio/regions.
  name: Orion Advisor Solutions Portfolio/Regions API
  phrasing_intents:
  - id: Regions_GetAllItems
    intent: List all portfolio regions
    question: What regions are in the portfolio database?
  - id: Regions_CreateEntity
    intent: Add a portfolio region
    question: How do I add a new region to the portfolio?
  - id: Regions_GetEntityByKey
    intent: Get a portfolio region
    question: How do I look up one region by its key?
  - id: Regions_UpdateEntity
    intent: Update a portfolio region
    question: Can I rename an existing region?
  - id: Regions_DeleteEntity
    intent: Delete a portfolio region
    question: How do I remove a region from the portfolio?
  - id: Regions_GetAllSimpleItems
    intent: List simple portfolio regions
    question: Is there a simpler list of portfolio regions without extra fields?
  - id: RegionWeighteds_GetAllItems
    intent: List weighted asset regions
    question: Which regions have weighted asset allocations?
  - id: RegionWeighteds_UpdateProductRegionWeights
    intent: Mass update weighted product regions
    question: Can I update many weighted product regions in one call?
  phrasing_ops: 14
  slug: orion-advisor-solutions-portfolio-regions-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/RegistrationChanges API from Orion Advisor Solutions — 1 operation(s) for portfolio/registrationchanges.
  name: Orion Advisor Solutions Portfolio/Registration Changes API
  phrasing_intents:
  - id: RegistrationChanges_GetRegistrationChangesAsync
    intent: List registration changes for a portfolio
    question: What changes have been made to a portfolio's registration?
  - id: RegistrationChanges_UpdateRegistrationChangesAsync
    intent: Update registration changes for a portfolio
    question: How do I record new registration changes for a portfolio?
  phrasing_ops: 2
  slug: orion-advisor-solutions-portfolio-registrationchanges-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/Registrations API from Orion Advisor Solutions — 76 operation(s) for portfolio/registrations.
  name: Orion Advisor Solutions Portfolio/Registrations API
  phrasing_intents:
  - id: Registrations_GetAsync
    intent: List portfolio registrations
    question: Which client accounts are registered in Orion Advisor Solutions?
  - id: Registrations_GetClientPayoutsForRegistrationAsync
    intent: Get a client's payouts
    question: What payouts are owed to a client on a registration?
  - id: Registrations_GetEntityByKeyAsync
    intent: Get a portfolio registration
    question: How do I look up one registration by its key?
  - id: Registrations_UpdateRegistrationAsync
    intent: Update a portfolio registration
    question: How do I change a client's name or account type on a registration?
  - id: Registrations_GetAccountsAsync
    intent: List a registration's accounts (obsolete)
    question: Is the old endpoint for a registration's accounts still available?
  - id: Registrations_GetAccountsValue
    intent: List a registration's account values
    question: What is the current value of each account on a registration?
  - id: Registrations_GetAccountsValueAsOfDate
    intent: Get a registration's account values as of a date
    question: What were the account values on a registration at the end of a past date?
  - id: Registrations_PutV1PortfolioRegistrationsByKeyActionMoveToClientByClientId
    intent: Move a registration to another client
    question: How do I move a registration into a different household?
  phrasing_ops: 82
  slug: orion-advisor-solutions-portfolio-registrations-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/ReportGroup API from Orion Advisor Solutions — 3 operation(s) for portfolio/reportgroup.
  name: Orion Advisor Solutions Portfolio/Report Group API
  phrasing_intents:
  - id: ReportGroupClients_GetEntityByKey
    intent: Get a report group client
    question: How do I look up a report group client by key?
  - id: ReportGroupClients_UpdateReportGroupClient
    intent: Update a report group client
    question: Can I change the email or address of a report group client?
  - id: ReportGroupClients_DeleteReportGroupClient
    intent: Delete a report group client
    question: How do I remove a report group client?
  - id: ReportGroupClients_Get
    intent: List report group clients
    question: Which report group clients have additional accounts?
  - id: ReportGroupClients_CreateReportGroupClient
    intent: Create a report group client
    question: How do I add a new report group client?
  phrasing_ops: 5
  slug: orion-advisor-solutions-portfolio-reportgroup-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/RepresentativeChanges API from Orion Advisor Solutions — 1 operation(s) for portfolio/representativechanges.
  name: Orion Advisor Solutions Portfolio/Representative Changes API
  phrasing_intents:
  - id: RepresentativeChanges_GetRepresentativeChangesAsync
    intent: List representative changes for a rep
    question: Which representative changes have been made for a given representative?
  - id: RepresentativeChanges_UpdateRepresentativeChangesAsync
    intent: Update representative changes for a rep
    question: How do I record a change for a representative?
  phrasing_ops: 2
  slug: orion-advisor-solutions-portfolio-representativechanges-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/Representatives API from Orion Advisor Solutions — 33 operation(s) for portfolio/representatives.
  name: Orion Advisor Solutions Portfolio/Representatives API
  phrasing_intents:
  - id: Representatives_Get
    intent: List representatives I can access
    question: Which registered representatives can I see in my Orion account?
  - id: Representatives_GetEntityByKey
    intent: Get one representative by key
    question: How do I look up a single representative's details from their key?
  - id: Representatives_GetAccountsAsync
    intent: List accounts under a representative
    question: Which client accounts fall under a given representative?
  - id: Representatives_GetAccountsValue
    intent: List a rep's accounts with today's AUM
    question: What is the current account value for each account a representative manages?
  - id: Representatives_GetAccountsValueAsOfDate
    intent: List a rep's accounts with AUM as of a date
    question: What was the account value for a representative's accounts at the end of a past date?
  - id: Representatives_GetSimpleClientSearch
    intent: Search a representative's clients
    question: How do I find a client's account by name under a representative?
  - id: Representatives_GetBlobs
    intent: List documents attached to a representative
    question: What documents are attached to a representative's record?
  - id: Representatives_CreateBlobAsync
    intent: Upload a document to a representative
    question: How do I attach a new document to a representative's record?
  phrasing_ops: 40
  slug: orion-advisor-solutions-portfolio-representatives-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/ReturnObjectives API from Orion Advisor Solutions — 2 operation(s) for portfolio/returnobjectives.
  name: Orion Advisor Solutions Portfolio/Return Objectives API
  phrasing_intents:
  - id: ReturnObjectives_GetAll
    intent: Get return objectives for all portfolios
    question: What return objectives are set across all portfolios?
  - id: ReturnObjectives_UpdateObjectives
    intent: Update return objectives for all portfolios
    question: How do I set return objectives across all portfolios in one call?
  - id: ReturnObjectives_GetAllSimple
    intent: Get simplified return objectives
    question: Can I get a lightweight list of return objectives without the full details?
  phrasing_ops: 3
  slug: orion-advisor-solutions-portfolio-returnobjectives-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/Rias API from Orion Advisor Solutions — 8 operation(s) for portfolio/rias.
  name: Orion Advisor Solutions Portfolio/Rias API
  phrasing_intents:
  - id: Rias_Get
    intent: List all RIAs
    question: Which registered investment advisors are set up in Orion?
  - id: Rias_Create
    intent: Create a RIA
    question: How do I add a new registered investment advisor?
  - id: Rias_GetEntityByKey
    intent: Get a RIA by key
    question: How do I look up one RIA by its key?
  - id: Rias_Update
    intent: Update a RIA
    question: Can I change an existing RIA's name or billing style?
  - id: Rias_Delete
    intent: Delete a RIA
    question: How do I remove a registered investment advisor?
  - id: Rias_PutV1PortfolioRiasActionDelete
    intent: Bulk delete RIAs
    question: Can I delete several RIAs in one action?
  - id: Rias_GetSimpleAll
    intent: List RIAs (simple)
    question: Can I get a simple list of all RIAs?
  - id: Rias_GetSimpleListById
    intent: List RIAs by ID (simple)
    question: Can I fetch several RIAs by ID in simple form?
  phrasing_ops: 11
  slug: orion-advisor-solutions-portfolio-rias-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/RiskCategories API from Orion Advisor Solutions — 14 operation(s) for portfolio/riskcategories.
  name: Orion Advisor Solutions Portfolio/Risk Categories API
  phrasing_intents:
  - id: RiskCategories_Get
    intent: List risk categories
    question: Which risk categories can I see in my portfolio?
  - id: RiskCategories_GetEntityByKey
    intent: Get a risk category by key
    question: How do I look up one risk category by its key?
  - id: RiskCategories_ActionEstablishColors
    intent: Generate colors for risk categories
    question: Can I get a random color assigned to every risk category without one?
  - id: RiskCategories_GetExcluded
    intent: List risk categories excluded from a portfolio
    question: Which risk categories are excluded from my portfolio?
  - id: RiskCategories_GetSimple
    intent: List risk categories simply
    question: Can I get a short list of risk categories?
  - id: RiskCategories_GetSimpleSearch
    intent: Search risk categories simply
    question: Can I search risk categories by name or abbreviation?
  - id: RiskCategories_GetV1PortfolioRiskCategoriesSimpleSearchBySearch
    intent: Search risk categories by path parameter
    question: Can I search risk categories using a path parameter?
  - id: RiskCategories_GetValue
    intent: Get cached values of risk categories
    question: What are the most recently cached values of risk categories?
  phrasing_ops: 18
  slug: orion-advisor-solutions-portfolio-riskcategories-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/RiskCategoryAutoAssignOverride API from Orion Advisor Solutions — 5 operation(s) for portfolio/riskcategoryautoassignoverride.
  name: Orion Advisor Solutions Portfolio/Risk Category Auto Assign Override API
  phrasing_intents:
  - id: RiskCategoryAutoAssignOverride_Get
    intent: List risk category auto assign overrides
    question: Which risk category auto assign overrides are set for my provider?
  - id: RiskCategoryAutoAssignOverride_Upsert
    intent: Set a risk category auto assign override
    question: How do I override the auto-assigned risk category for a provider?
  - id: RiskCategoryAutoAssignOverride_GetEntityByKey
    intent: Get a risk category auto assign override by key
    question: What risk category auto assign override is set for a provider and abbreviation?
  - id: RiskCategoryAutoAssignOverride_GetListById
    intent: Get several risk category auto assign overrides by key
    question: Can I fetch multiple risk category auto assign overrides at once by key?
  - id: RiskCategoryAutoAssignOverride_PostV1PortfolioRiskCategoryAutoAssignOverrideListId
    intent: Get risk category auto assign overrides by key (POST)
    question: Is there a POST endpoint that returns risk category auto assign overrides for a list of keys?
  - id: RiskCategoryAutoAssignOverride_GetSimple
    intent: Get a simple list of risk category auto assign overrides
    question: Can I get a quick, simple list of risk category auto assign overrides?
  phrasing_ops: 6
  slug: orion-advisor-solutions-portfolio-riskcategoryautoassignoverride-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/SecurityClassification API from Orion Advisor Solutions — 64 operation(s) for portfolio/securityclassification.
  name: Orion Advisor Solutions Portfolio/Security Classification API
  phrasing_intents:
  - id: SecurityClassificationAssignmentGlobal_GetListAsync
    intent: List global security class assignments
    question: Which securities are assigned a global security classification method?
  - id: SecurityClassificationAssignmentGlobal_GetListBySymbolAsync
    intent: Get global class assignments for a download symbol
    question: How do I see which global security classes a download symbol is assigned to?
  - id: DerivationsGlobal_GetAllAsync
    intent: List global security class derivations
    question: What global security class derivations exist?
  - id: DerivationsGlobal_CreateAsync
    intent: Create a global security class derivation
    question: How do I derive a new security class from an existing one?
  - id: DerivationsGlobal_GetByKeyAsync
    intent: Get one global security class derivation
    question: What derivation rule links a specific base class to a derived class?
  - id: DerivationsGlobal_DeleteAsync
    intent: Delete a global security class derivation
    question: How do I remove a derivation rule between two security classes?
  - id: MethodAlClientsGlobal_GetAllAsync
    intent: List global method-to-client mappings
    question: Which advisors have access to a given security classification method globally?
  - id: MethodAlClientsGlobal_CreateAsync
    intent: Add a global method-to-client mapping
    question: How do I give an advisor access to a security classification method globally?
  phrasing_ops: 97
  slug: orion-advisor-solutions-portfolio-securityclassification-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/ShareClasses API from Orion Advisor Solutions — 3 operation(s) for portfolio/shareclasses.
  name: Orion Advisor Solutions Portfolio/Share Classes API
  phrasing_intents:
  - id: ShareClasses_Get
    intent: List share classes I can access
    question: Which share classes can I see in Orion Advisor Solutions?
  - id: ShareClasses_GetEntityByKey
    intent: Get one share class by key
    question: How do I look up a single share class by its key?
  - id: ShareClasses_GetSimple
    intent: List share class keys only
    question: Can I get just the share class keys without full records?
  phrasing_ops: 3
  slug: orion-advisor-solutions-portfolio-shareclasses-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/SleeveTransfer API from Orion Advisor Solutions — 6 operation(s) for portfolio/sleevetransfer.
  name: Orion Advisor Solutions Portfolio/Sleeve Transfer API
  phrasing_intents:
  - id: PortfolioSleeveTransfer_GetSleeveTransferDataAsync
    intent: Get sleeve transfer data for an entity session
    question: What assets are scheduled to transfer for a given entity session?
  - id: PortfolioSleeveTransfer_ExecuteSleeveTransferAsync
    intent: Execute sleeve transfers for an entity session
    question: How do I move assets between sleeves for a session?
  - id: PortfolioSleeveTransfer_GetSleeveTransferBatchAsync
    intent: List sleeve transfer batches
    question: Which sleeve transfer batches have been run?
  - id: PortfolioSleeveTransfer_GetSleeveTransferBatchTransactionAsync
    intent: List transactions in a sleeve transfer batch
    question: What transactions made up a sleeve transfer batch?
  - id: PortfolioSleeveTransfer_CreateSleeveTransferEntitySessionAsync
    intent: Create an entity session for sleeve transfers
    question: How do I start a sleeve transfer by selecting accounts or assets?
  - id: PortfolioSleeveTransfer_GetAllSleeveModelsAsync
    intent: List all models for a sleeve transfer session
    question: Which account sleeves are available for a transfer session?
  phrasing_ops: 6
  slug: orion-advisor-solutions-portfolio-sleevetransfer-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/States API from Orion Advisor Solutions — 3 operation(s) for portfolio/states.
  name: Orion Advisor Solutions Portfolio/States API
  phrasing_intents:
  - id: States_Get
    intent: List states the user can access
    question: Which states can I see in my portfolio?
  - id: States_GetByKey
    intent: Get a state by key
    question: What are the details of a state with a given key?
  - id: States_GetSimple
    intent: Get a simple list of states
    question: Can I get just state abbreviations instead of full names?
  phrasing_ops: 3
  slug: orion-advisor-solutions-portfolio-states-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/SubAdvisors API from Orion Advisor Solutions — 17 operation(s) for portfolio/subadvisors.
  name: Orion Advisor Solutions Portfolio/Sub Advisors API
  phrasing_intents:
  - id: SubAdvisors_Get
    intent: List sub-advisors I can access
    question: Which sub-advisors does the logged-in user have access to?
  - id: SubAdvisors_GetEntityByKey
    intent: Get one sub-advisor by key
    question: How do I look up a single sub-advisor by its key?
  - id: SubAdvisors_GetAccountsAsync
    intent: List accounts under a sub-advisor
    question: What accounts fall under a given sub-advisor?
  - id: SubAdvisors_GetAccountsValue
    intent: List a sub-advisor's accounts with today's AUM
    question: What are the account values for a sub-advisor today?
  - id: SubAdvisors_GetAccountsValueAsOfDate
    intent: List a sub-advisor's accounts as of a date
    question: What were the account values for a sub-advisor at the end of a past date?
  - id: SubAdvisors_CreateBlobAsync
    intent: Upload a document to a sub-advisor
    question: How do I upload a file to a sub-advisor's documents?
  - id: SubAdvisors_GetBlobDto
    intent: Get a sub-advisor document
    question: How do I look up a document stored for a sub-advisor?
  - id: SubAdvisors_UpdateBlobAsync
    intent: Update a sub-advisor document
    question: How do I replace a document already stored for a sub-advisor?
  phrasing_ops: 21
  slug: orion-advisor-solutions-portfolio-subadvisors-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/SystematicAccount API from Orion Advisor Solutions — 1 operation(s) for portfolio/systematicaccount.
  name: Orion Advisor Solutions Portfolio/Systematic Account API
  phrasing_intents:
  - id: SystematicAccountAudits_Get
    intent: Get audit history for a systematic account
    question: Can I see the audit trail for a systematic account?
  phrasing_ops: 1
  slug: orion-advisor-solutions-portfolio-systematicaccount-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/TaxLotAssignments API from Orion Advisor Solutions — 6 operation(s) for portfolio/taxlotassignments.
  name: Orion Advisor Solutions Portfolio/Tax Lot Assignments API
  phrasing_intents:
  - id: TranTaxLots_GetAllTaxLot
    intent: List tax lot assignments
    question: Which tax lots are assigned to a given asset?
  - id: TranTaxLots_UpdateTaxLot
    intent: Update a tax lot assignment
    question: How do I change an existing tax lot assignment?
  - id: TranTaxLots_CreateEntity
    intent: Create a tax lot assignment
    question: How do I assign a tax lot to a sale?
  - id: TranTaxLots_GetTaxLotByKey
    intent: Get one tax lot assignment
    question: What are the details of a specific tax lot assignment?
  - id: TranTaxLots_Delete
    intent: Delete a tax lot assignment
    question: How do I remove a tax lot assignment?
  - id: TranTaxLots_GetAssetBuyTransactions
    intent: List buy transactions before a sale
    question: Which purchase transactions can I use to offset a sale?
  - id: TranTaxLots_GetTaxLotByAsset
    intent: Get tax lots for an asset
    question: What tax lots are assigned to a particular asset?
  - id: TranTaxLots_GetTaxLotByKeys
    intent: Look up tax lots by key
    question: Can I fetch several tax lot assignments by their keys at once?
  phrasing_ops: 9
  slug: orion-advisor-solutions-portfolio-taxlotassignments-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/ThirdPartyAdministrators API from Orion Advisor Solutions — 1 operation(s) for portfolio/thirdpartyadministrators.
  name: Orion Advisor Solutions Portfolio/Third Party Administrators API
  phrasing_intents:
  - id: ThirdPartyAdministrators_GetSimple
    intent: List third-party administrators
    question: Which third-party administrators manage my portfolio?
  phrasing_ops: 1
  slug: orion-advisor-solutions-portfolio-thirdpartyadministrators-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/TimeHorizons API from Orion Advisor Solutions — 2 operation(s) for portfolio/timehorizons.
  name: Orion Advisor Solutions Portfolio/Time Horizons API
  phrasing_intents:
  - id: TimeHorizons_GetAll
    intent: Get all time horizons
    question: What time horizons are configured on the account?
  - id: TimeHorizons_UpdateHorizons
    intent: Update time horizons
    question: How do I change the time horizons on the account?
  - id: TimeHorizons_GetAllSimple
    intent: Get time horizons as simple values
    question: Can I get time horizons as a flat list of values?
  phrasing_ops: 3
  slug: orion-advisor-solutions-portfolio-timehorizons-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/Transactions API from Orion Advisor Solutions — 23 operation(s) for portfolio/transactions.
  name: Orion Advisor Solutions Portfolio/Transactions API
  phrasing_intents:
  - id: Transactions_GetAsync
    intent: List portfolio transactions
    question: How do I pull all transactions in a portfolio?
  - id: Transactions_UpdateTransactionsAsync
    intent: Update simple transaction records
    question: How do I update the simple transaction records in Orion?
  - id: Transactions_GetByKey
    intent: Get one portfolio transaction
    question: How do I fetch a single transaction by its key?
  - id: Transactions_UpdateTransactionAsync
    intent: Update a portfolio transaction
    question: How do I change the amount or description on one transaction?
  - id: Transactions_MoveRegistrationAsync
    intent: Move a transaction to another asset
    question: How do I reassign a transaction to a different asset?
  - id: Transactions_GetUserDefinedFields
    intent: Get a transaction's user-defined fields
    question: What custom fields are set on a transaction?
  - id: Transactions_ActionTransactionDAZLOverride
    intent: Override DAZL on transactions
    question: How do I override DAZL on transactions?
  - id: Transactions_ActionDeleteAsync
    intent: Delete transactions by action
    question: How do I delete transactions using the action delete method?
  phrasing_ops: 29
  slug: orion-advisor-solutions-portfolio-transactions-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/TRInterfaceFormats API from Orion Advisor Solutions — 1 operation(s) for portfolio/trinterfaceformats.
  name: Orion Advisor Solutions Portfolio/TR Interface Formats API
  phrasing_intents:
  - id: TRInterfaceFormats_GetSimple
    intent: Get simple TR interface formats
    question: What simple TR interface formats does Orion Advisor Solutions support?
  phrasing_ops: 1
  slug: orion-advisor-solutions-portfolio-trinterfaceformats-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/ValidateImport API from Orion Advisor Solutions — 76 operation(s) for portfolio/validateimport.
  name: Orion Advisor Solutions Portfolio/Validate Import API
  phrasing_intents:
  - id: PortfolioValidateImportClients_ImportInviteClients
    intent: Import client records from a file
    question: How do I import a list of clients into Orion Advisor Solutions from a file?
  - id: PortfolioValidateImportFinancialPlanningFee_ImportClientFPFAsync
    intent: Import financial planning fee data
    question: How do I import financial planning fee data for clients?
  - id: PortfolioValidateImportFinancialPlanningFee_CreateListAsync
    intent: Create composite accounts for planning fees
    question: How do I create composite accounts for financial planning fees?
  - id: PortfolioValidateImportFinancialPlanningFee_GetCsvTemplate
    intent: Download a CSV template for fee imports
    question: Where do I get a CSV template for financial planning fee imports?
  - id: PortfolioValidateImportFinancialPlanningFee_GetXlsTemplate
    intent: Download an XLS template for fee imports
    question: Is there an XLS template for importing financial planning fees?
  - id: PortfolioValidateImportFinancialPlanningFee_GetXlsxTemplate
    intent: Download an XLSX template for fee imports
    question: Can I download an XLSX template for financial planning fee imports?
  - id: PortfolioValidateImportHypotheticalMonthlyPerformanceValue_PostAsMultipartStreamAsync
    intent: Import hypothetical monthly performance data
    question: How do I import hypothetical monthly performance values for portfolios?
  - id: PortfolioValidateImportHypotheticalMonthlyPerformanceValue_GetCsvTemplate
    intent: Download a CSV template for performance imports
    question: Where do I get a CSV template for hypothetical monthly performance imports?
  phrasing_ops: 88
  slug: orion-advisor-solutions-portfolio-validateimport-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Portfolio/Wholesalers API from Orion Advisor Solutions — 14 operation(s) for portfolio/wholesalers.
  name: Orion Advisor Solutions Portfolio/Wholesalers API
  phrasing_intents:
  - id: Wholesalers_Get
    intent: List the wholesaler accounts I can access
    question: Which wholesaler accounts does my Orion Connect user have access to?
  - id: Wholesalers_GetEntityByKey
    intent: Get one wholesaler by key
    question: How do I look up a single wholesaler by its key?
  - id: Wholesalers_GetBlobs
    intent: List documents attached to a wholesaler
    question: What documents are attached to a wholesaler account?
  - id: Wholesalers_CreateBlobAsync
    intent: Upload a document to a wholesaler
    question: How do I attach a new document to a wholesaler account?
  - id: Wholesalers_GetBlobDto
    intent: Get a wholesaler document's metadata
    question: What metadata is stored for a document on a wholesaler account?
  - id: Wholesalers_UpdateBlobAsync
    intent: Replace a wholesaler document
    question: How do I replace an existing document on a wholesaler account?
  - id: Wholesalers_DeleteBlob
    intent: Delete a wholesaler document
    question: How do I remove a file from a wholesaler's portfolio?
  - id: Wholesalers_GetBlobFile
    intent: Download a wholesaler document
    question: How do I download the actual file behind a wholesaler document?
  phrasing_ops: 20
  slug: orion-advisor-solutions-portfolio-wholesalers-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The PortfolioDataSync/DataSharing API from Orion Advisor Solutions — 17 operation(s) for portfoliodatasync/datasharing.
  name: Orion Advisor Solutions Portfolio Data Sync/Data Sharing API
  phrasing_intents:
  - id: DataSharing_GetAllByCurrentIdentityAsync
    intent: List data sharing sources for my identity
    question: Which data sharing sources have I set up?
  - id: DataSharing_AddRowAsync
    intent: Add a data sharing source
    question: How do I add a new data sharing source?
  - id: DataSharing_GetByKeyAsync
    intent: Get a data sharing source by ID
    question: What are the details of one data sharing source?
  - id: DataSharing_DeactivateSourceAsync
    intent: Deactivate a data sharing source
    question: How do I stop a data sharing source from syncing?
  - id: DataSharing_UpdateDescriptionAsync
    intent: Change a data sharing source's description
    question: Can I rename a data sharing source?
  - id: DataSharing_ReactivateSourceAsync
    intent: Reactivate a deactivated data sharing source
    question: How do I turn a deactivated data sharing source back on?
  - id: DataSharing_UpdateFromSourceKeyAsync
    intent: Update a data sharing source from a source key
    question: Can I refresh a data sharing source's settings from its source key?
  - id: DataSharing_GetAllEntitiesForCurrentIdentityAsync
    intent: List entities for a data sharing source
    question: What entities are in a data sharing source?
  phrasing_ops: 22
  slug: orion-advisor-solutions-portfoliodatasync-datasharing-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Product/CreateProducts API from Orion Advisor Solutions — 1 operation(s) for product/createproducts.
  name: Orion Advisor Solutions Product/Create Products API
  phrasing_intents:
  - id: Product_SyncProductToEclipseAsync
    intent: Sync a product to Eclipse
    question: How do I push a product into Eclipse from Orion?
  phrasing_ops: 1
  slug: orion-advisor-solutions-product-createproducts-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Public/Database API from Orion Advisor Solutions — 2 operation(s) for public/database.
  name: Orion Advisor Solutions Public/Database API
  phrasing_intents:
  - id: Public_GetReportImageAsync
    intent: Get a public report image
    question: How do I download a public report image by its key?
  - id: Public_GetReportPdfAsync
    intent: Get a public report PDF
    question: How do I download a public report PDF by its key?
  phrasing_ops: 2
  slug: orion-advisor-solutions-public-database-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Public/Databases API from Orion Advisor Solutions — 7 operation(s) for public/databases.
  name: Orion Advisor Solutions Public/Databases API
  phrasing_intents:
  - id: Public_GetAdvisorImage
    intent: Get a database's advisor headshot
    question: Can I get the headshot photo of the advisor behind a database?
  - id: Public_GetCustomEntityColorsAsync
    intent: Get custom entity colors for a database
    question: What colors are set for custom entities in a database?
  - id: Public_GetDeliverS3ImageAsync
    intent: Download a deliver session image from S3
    question: How do I download an image from a deliver session?
  - id: Public_GetV1PublicDatabasesByDbKeyReportImage
    intent: Get a database's report image
    question: Can I get the report image for a public database?
  - id: Public_Get
    intent: Get public information for a database
    question: What public information is available for a database?
  - id: Public_GetImage
    intent: Get a database's logo image
    question: Can I get the logo image of a database?
  - id: Public_GetSimpleAsync
    intent: Get a database's name
    question: What is the name of a public database?
  phrasing_ops: 7
  slug: orion-advisor-solutions-public-databases-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Public/Partners API from Orion Advisor Solutions — 3 operation(s) for public/partners.
  name: Orion Advisor Solutions Public/Partners API
  phrasing_intents:
  - id: Public_GetPartnerInfoAsync
    intent: Get a partner application's public info
    question: What name and details are published for a partner app?
  - id: Public_GetPartnerImageAsync
    intent: Get a partner application's full image
    question: Where do I get the full-size image of a partner app?
  - id: Public_GetPartnerSmallImageAsync
    intent: Get a partner application's small image
    question: Is there a smaller version of a partner app's image?
  phrasing_ops: 3
  slug: orion-advisor-solutions-public-partners-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Public/RequestForgotPassword API from Orion Advisor Solutions — 1 operation(s) for public/requestforgotpassword.
  name: Orion Advisor Solutions Public/Request Forgot Password API
  phrasing_intents:
  - id: Public_PostRequestForgotPasswordByUserId
    intent: Request a password reset by user ID
    question: How do I trigger a password reset for a user by their user ID?
  - id: Public_PostRequestForgotPassword
    intent: Request a password reset email
    question: How do I trigger a password reset request for a user?
  phrasing_ops: 2
  slug: orion-advisor-solutions-public-requestforgotpassword-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Public/SecurityQuestion API from Orion Advisor Solutions — 1 operation(s) for public/securityquestion.
  name: Orion Advisor Solutions Public/Security Question API
  phrasing_intents:
  - id: Public_GetSecurityQuestion
    intent: Look up a security question by code
    question: What is the security question for a given code?
  phrasing_ops: 1
  slug: orion-advisor-solutions-public-securityquestion-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Public/SMS API from Orion Advisor Solutions — 1 operation(s) for public/sms.
  name: Orion Advisor Solutions Public/SMS API
  phrasing_intents:
  - id: Public_ProcessSMS
    intent: Process an inbound SMS message
    question: How does Orion process an inbound text message from a customer?
  phrasing_ops: 1
  slug: orion-advisor-solutions-public-sms-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Public/UrlShortener API from Orion Advisor Solutions — 1 operation(s) for public/urlshortener.
  name: Orion Advisor Solutions Public/Url Shortener API
  phrasing_intents:
  - id: Public_GetUrlShortenerAsync
    intent: Resolve a short URL to its original
    question: How do I expand a short URL like short.orion.link/abc123?
  phrasing_ops: 1
  slug: orion-advisor-solutions-public-urlshortener-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Public/User API from Orion Advisor Solutions — 1 operation(s) for public/user.
  name: Orion Advisor Solutions Public/User API
  phrasing_intents:
  - id: Public_CreateUserAsync
    intent: Create a user login
    question: How do I create a login for a new user?
  phrasing_ops: 1
  slug: orion-advisor-solutions-public-user-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The QueryStudio/NaturalLanguage API from Orion Advisor Solutions — 6 operation(s) for querystudio/naturallanguage.
  name: Orion Advisor Solutions Query Studio/Natural Language API
  phrasing_intents:
  - id: QueryTagNaturalLanguage_UploadCustomFieldsS3BucketAsync
    intent: Upload custom fields to the S3 bucket
    question: How do I load custom field definitions into S3 for Query Studio natural language queries?
  - id: QueryTagNaturalLanguage_StartKnowledgeBaseSyncJobAsync
    intent: Start a knowledge base sync job
    question: How do I sync my knowledge base so Query Studio picks up changes?
  - id: QueryTagNaturalLanguage_PostV1QueryStudioNaturalLanguageAWSKnowledgeBaseSyncStatusByJobId
    intent: Check a knowledge base sync job status
    question: Has my Query Studio knowledge base sync finished?
  - id: QueryTagNaturalLanguage_UploadQueryTagsS3BucketAsync
    intent: Upload query tags to the S3 bucket
    question: How do I load query tags into the S3 bucket for Query Studio natural language search?
  - id: QueryTagNaturalLanguage_PostV1QueryStudioNaturalLanguageAWSQueryTagsSourceBySourceId
    intent: Add a query tag source for Query Studio
    question: How do I add a new source of query tags for Query Studio?
  - id: QueryTagNaturalLanguage_GetQueryTagsAsync
    intent: Get query tags for Query Studio natural language
    question: What query tags does Query Studio have for a firm?
  phrasing_ops: 6
  slug: orion-advisor-solutions-querystudio-naturallanguage-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The QueryStudio/Queries API from Orion Advisor Solutions — 8 operation(s) for querystudio/queries.
  name: Orion Advisor Solutions Query Studio/Queries API
  phrasing_intents:
  - id: Queries_GetQueriesAsync
    intent: List queries in Query Studio
    question: What queries are available in Query Studio?
  - id: Queries_UpdateQueryAsync
    intent: Update a saved query
    question: How do I rename or edit a saved query?
  - id: Queries_CreateQueryAsync
    intent: Save a new query
    question: How do I save a new query with filters and sorting?
  - id: Queries_GetAccessRulesAsync
    intent: Get a query's access rules
    question: Who has access to a particular saved query?
  - id: Queries_UpdateAccessRulesAsync
    intent: Update a query's access rules
    question: How do I change who can run a saved query?
  - id: Queries_GetQueryAsync
    intent: Get a saved query
    question: How do I view the filters and parameters of one saved query?
  - id: Queries_DeleteQueryAsync
    intent: Delete a saved query
    question: How do I delete a query I no longer use?
  - id: Queries_RunQueryToFileAsync
    intent: Export a query's results to a file
    question: How do I export a query's results to a CSV or Excel file?
  phrasing_ops: 12
  slug: orion-advisor-solutions-querystudio-queries-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The QueryStudio/QueryTags API from Orion Advisor Solutions — 5 operation(s) for querystudio/querytags.
  name: Orion Advisor Solutions Query Studio/Query Tags API
  phrasing_intents:
  - id: QueryTag_GetQueryTagsAsync
    intent: List query tags
    question: Which query tags are defined in Query Studio?
  - id: QueryTag_UpdateQueryTagAsync
    intent: Update a query tag
    question: How do I rename an existing query tag?
  - id: QueryTag_CreateQueryTagAsync
    intent: Create a query tag
    question: How do I create a new query tag for a column?
  - id: QueryTag_GetQueryTagByIdAsync
    intent: Get a query tag
    question: What source and data type does a specific query tag have?
  - id: QueryTag_UpdateCategoryForTagsAsync
    intent: Move several query tags to a category
    question: How do I move a batch of query tags into a category?
  - id: QueryTag_UpdateIsActiveForTagsAsync
    intent: Activate or deactivate several query tags
    question: How do I deactivate a batch of query tags?
  - id: QueryTag_CreateQueryTagsFromTableAsync
    intent: Create query tags from a table
    question: How do I generate query tags for every column of a table?
  phrasing_ops: 7
  slug: orion-advisor-solutions-querystudio-querytags-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The QueryStudio/QueryTagSources API from Orion Advisor Solutions — 2 operation(s) for querystudio/querytagsources.
  name: Orion Advisor Solutions Query Studio/Query Tag Sources API
  phrasing_intents:
  - id: QueryTagSource_GetQueryTagSourcesAsync
    intent: List all query tag sources
    question: Where do I find the full list of sources a query tag can pull from?
  - id: QueryTagSource_UpdateQueryTagSourceAsync
    intent: Update a query tag source
    question: How do I change the source type of an existing query tag source?
  - id: QueryTagSource_CreateQueryTagSourceAsync
    intent: Create a query tag source
    question: How do I add a new source for tagging queries?
  - id: QueryTagSource_GetQueryTagSourceAsync
    intent: Get a query tag source
    question: What type and audited date does one query tag source have?
  - id: QueryTagSource_DeleteQueryTagSourceAsync
    intent: Delete a query tag source
    question: How do I remove a source from tagging queries?
  phrasing_ops: 5
  slug: orion-advisor-solutions-querystudio-querytagsources-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The QueryStudio/RelatedColumns API from Orion Advisor Solutions — 3 operation(s) for querystudio/relatedcolumns.
  name: Orion Advisor Solutions Query Studio/Related Columns API
  phrasing_intents:
  - id: RelatedColumn_GetRelatedColumnsAsync
    intent: List related columns in Query Studio
    question: Which columns in Query Studio are related to each other?
  - id: RelatedColumn_CreateRelatedColumnAsync
    intent: Create a related column mapping
    question: How do I map two columns as related?
  - id: RelatedColumn_DeleteRelatedColumnAsync
    intent: Delete a related column mapping
    question: How do I remove a column relationship?
  - id: RelatedColumn_GetColumnsForSourceNameAsync
    intent: List columns of a source
    question: What columns exist in a given source?
  phrasing_ops: 4
  slug: orion-advisor-solutions-querystudio-relatedcolumns-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Remove API from Orion Advisor Solutions — 1 operation(s) for remove.
  name: Orion Advisor Solutions Remove API
  phrasing_intents:
  - id: Supernova_RemoveServiceAsync
    intent: Remove the Schwab integration
    question: How do I disconnect my Schwab account from Orion?
  phrasing_ops: 1
  slug: orion-advisor-solutions-remove-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The RepExpTrading/{entity} API from Orion Advisor Solutions — 1 operation(s) for repexptrading/{entity}.
  name: Orion Advisor Solutions Rep Exp Trading/{entity} API
  phrasing_intents:
  - id: PortfolioCompareModelDeviation_CalculateModelDeviationAsync
    intent: Calculate model deviation for a portfolio
    question: How do I measure how much a portfolio's holdings deviate from its model?
  phrasing_ops: 1
  slug: orion-advisor-solutions-repexptrading-entity-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The RepExpTrading/{entityEnum} API from Orion Advisor Solutions — 61 operation(s) for repexptrading/{entityenum}.
  name: Orion Advisor Solutions Rep Exp Trading/{entity Enum} API
  phrasing_intents:
  - id: Audit_GetNonsleevedHistoryAsync
    intent: List non-sleeved trades for an account
    question: Which trades were not sleeved for an account over a date range?
  - id: Audit_Get
    intent: Get the sleeve audit for an account
    question: What trades were sleeved for an account?
  - id: CustomIndexing_GetCustomIndexingConfigurationAsync
    intent: Get a client's custom indexing configuration
    question: What custom indexing configuration does a client have?
  - id: CustomIndexing_GetProposalForHashKeyAsync
    intent: Get a proposal for a custom index hash
    question: Can I see what a custom index hash resolves to before saving?
  - id: CustomIndexing_GetAstroTemplateAsync
    intent: Get an Astro template for custom indexing
    question: What Astro template is used for custom indexing on a client?
  - id: CustomIndexing_UpdateAstroSettingsAsync
    intent: Update Astro settings for custom indexing
    question: Can I change the Astro settings on a client's custom indexing?
  - id: CustomIndexing_GetModelAggByAstroTemplate
    intent: Get model aggregations for an Astro template
    question: Which model aggregations use a given Astro template?
  - id: EclipseFirmToken_GetEclipseFirmTokenAsync
    intent: Get an Eclipse firm token for an account
    question: What Eclipse firm token is issued to a client account?
  phrasing_ops: 70
  slug: orion-advisor-solutions-repexptrading-entityenum-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The ReportAdministration/Reports API from Orion Advisor Solutions — 1 operation(s) for reportadministration/reports.
  name: Orion Advisor Solutions Report Administration/Reports API
  phrasing_intents:
  - id: ReportsAdmin_GetFullReportByKey
    intent: Get a report by key
    question: How do I fetch the full report definition when I know its key?
  - id: ReportsAdmin_UpdateEntity
    intent: Update a report's settings
    question: How do I change the sections or layout of an existing report?
  phrasing_ops: 2
  slug: orion-advisor-solutions-reportadministration-reports-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The ReportBuilder/CoverPages API from Orion Advisor Solutions — 5 operation(s) for reportbuilder/coverpages.
  name: Orion Advisor Solutions Report Builder/Cover Pages API
  phrasing_intents:
  - id: CoverPages_GetCoverPages
    intent: List cover pages for a width
    question: What cover pages are available for a given width?
  - id: CoverPages_GetEntityByKey
    intent: Get a cover page by key
    question: How do I fetch one cover page by its key?
  - id: CoverPages_GetImage
    intent: Get the image of a cover page
    question: Can I download the image of a cover page?
  - id: CoverPages_GetLandscapeCoverPages
    intent: List landscape cover pages
    question: Which cover pages are landscape oriented?
  - id: CoverPages_GetPortraitCoverPages
    intent: List portrait cover pages
    question: Which cover pages are portrait oriented?
  phrasing_ops: 5
  slug: orion-advisor-solutions-reportbuilder-coverpages-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The ReportBuilder/Reports API from Orion Advisor Solutions — 8 operation(s) for reportbuilder/reports.
  name: Orion Advisor Solutions Report Builder/Reports API
  phrasing_intents:
  - id: Reports_CreateEntity
    intent: Create a report builder report
    question: How do I create a new report builder report for my clients?
  - id: Reports_GetFullReportByKey
    intent: Get a full report builder report
    question: How do I fetch the complete report builder report behind a key?
  - id: Reports_UpdateEntity
    intent: Update a report builder report
    question: How do I change the sections or layout of an existing report builder report?
  - id: Reports_Delete
    intent: Delete a report builder report
    question: How do I delete a report builder report I no longer need?
  - id: Reports_GetSimple
    intent: List my report builder reports
    question: Which report builder reports do I have access to?
  - id: Reports_GetSimpleByKey
    intent: Get a simple report builder report
    question: How do I pull a report builder report by its key?
  - id: Reports_GetReportSimpleSearch
    intent: Search report builder reports
    question: How do I search my report builder reports by name?
  - id: Reports_GetV1ReportBuilderReportsSimpleSearchBySearch
    intent: Search report builder reports by name (path version)
    question: Is there a path-based search for report builder reports by name?
  phrasing_ops: 10
  slug: orion-advisor-solutions-reportbuilder-reports-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The ReportBuilder/Sections API from Orion Advisor Solutions — 8 operation(s) for reportbuilder/sections.
  name: Orion Advisor Solutions Report Builder/Sections API
  phrasing_intents:
  - id: Sections_Get
    intent: List report builder sections
    question: Which report builder sections can I use?
  - id: Sections_GetEntityByKey
    intent: Get one report builder section
    question: How do I fetch a single report builder section by its key?
  - id: Sections_GetImage
    intent: Get the image of a report builder section
    question: Can I get the image preview of a report builder section?
  - id: Sections_GetLandscape
    intent: List landscape report builder sections
    question: Which report builder sections are landscape oriented?
  - id: Sections_GetLandscapeGrouped
    intent: List landscape sections grouped
    question: Can report builder landscape sections be grouped?
  - id: Sections_GetParameter
    intent: List all report builder section parameters
    question: What parameters are used across all report builder sections?
  - id: Sections_GetPortrait
    intent: List portrait report builder sections
    question: Which report builder sections are portrait oriented?
  - id: Sections_GetPortraitGrouped
    intent: List portrait sections grouped
    question: Can report builder portrait sections be grouped?
  phrasing_ops: 8
  slug: orion-advisor-solutions-reportbuilder-sections-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The ReportBuilder/Themes API from Orion Advisor Solutions — 5 operation(s) for reportbuilder/themes.
  name: Orion Advisor Solutions Report Builder/Themes API
  phrasing_intents:
  - id: Themes_Get
    intent: List report builder themes
    question: Which report builder themes can I use?
  - id: Themes_CreateEntity
    intent: Create a report builder theme
    question: How do I create a new theme for report builder?
  - id: Themes_GetV1ReportBuilderThemesByKey
    intent: Get a report builder theme
    question: How do I fetch one report builder theme by key?
  - id: Themes_UpdateEntity
    intent: Update a report builder theme
    question: Can I edit an existing report builder theme?
  - id: Themes_Delete
    intent: Delete a report builder theme
    question: How do I delete a report builder theme?
  - id: Themes_GetDefault
    intent: Get the default report builder theme
    question: What is the default report builder theme?
  - id: Themes_GetSimple
    intent: List simple report builder themes
    question: Can I get a simple list of report themes?
  - id: Themes_GetV1ReportBuilderThemesSimpleByKey
    intent: Get a simple report builder theme
    question: How do I fetch one simple report theme by key?
  phrasing_ops: 8
  slug: orion-advisor-solutions-reportbuilder-themes-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The ReportBuilder/WebMenuOptions API from Orion Advisor Solutions — 1 operation(s) for reportbuilder/webmenuoptions.
  name: Orion Advisor Solutions Report Builder/Web Menu Options API
  phrasing_intents:
  - id: ReportBuilder_OptionGroups_GetWebMenuOptions
    intent: List web menu options for the report builder
    question: Which menu options are available in the report builder web menu?
  phrasing_ops: 1
  slug: orion-advisor-solutions-reportbuilder-webmenuoptions-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/Activity API from Orion Advisor Solutions — 12 operation(s) for reporting/activity.
  name: Orion Advisor Solutions Reporting/Activity API
  phrasing_intents:
  - id: Activity_GetValueByKeyAsync
    intent: Get a value for an entity
    question: How do I pull a value for one entity, like a household or account?
  - id: Activity_GetValueAsOfDateByKeyAsync
    intent: Get an account's value as of a date
    question: What was a client's account value at the end of a past date?
  - id: Activity_GetCostBasisForAssetsAsync
    intent: Get cost basis for assets
    question: How do I calculate the cost basis of assets as of a date?
  - id: Activity_GetActivityDrillDownSummaryAsync
    intent: Summarize activity for an account
    question: Can I get a drill-down summary of activity for a client account?
  - id: Activity_GetIncomeDataAsync
    intent: Get estimated income yields
    question: How do I estimate income yields for retirement or investment accounts?
  - id: Activity_GetFixedIncomeDataAsync
    intent: Get fixed income yields
    question: What are the fixed income yields on an account?
  - id: Activity_GetFixedIncomeDetailedDataAsync
    intent: Get detailed fixed income yields
    question: Can I see the detailed fixed income breakdown for an account?
  - id: Activity_GetHoldingsAsync
    intent: Get a client's holdings
    question: What holdings does a client own?
  phrasing_ops: 12
  slug: orion-advisor-solutions-reporting-activity-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/Admin API from Orion Advisor Solutions — 6 operation(s) for reporting/admin.
  name: Orion Advisor Solutions Reporting/Admin API
  phrasing_intents:
  - id: AdminCompares_GetListAsync
    intent: List admin comparison reports
    question: Which comparison reports are available to me as an admin?
  - id: AdminCompares_GetSessionDetailsAsync
    intent: Get a comparison session's details
    question: What is the status of a specific comparison session?
  - id: AdminCompares_AssignReportsAsync
    intent: Assign reports to a comparison session
    question: How do I assign reports to a comparison session?
  - id: AdminCompares_GetDataFileAsync
    intent: Download a comparison data file
    question: How do I download the data file for a comparison instance?
  - id: AdminCompares_UpdateInstanceAsync
    intent: Update a comparison instance
    question: How do I update a comparison instance for a category?
  - id: AdminCompares_GetVisualDifferenceOutputAsync
    intent: Get the visual difference output
    question: How do I see the visual difference between two comparison instances?
  phrasing_ops: 6
  slug: orion-advisor-solutions-reporting-admin-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/Assistant API from Orion Advisor Solutions — 5 operation(s) for reporting/assistant.
  name: Orion Advisor Solutions Reporting/Assistant API
  phrasing_intents:
  - id: ReportAssistant_GetControlListAsync
    intent: List controls available to the report assistant
    question: Which controls can the report assistant use for a given report category?
  - id: ReportAssistant_RunReportAssistantDataDefinitionsSyncJob
    intent: Sync report assistant data definitions
    question: How do I refresh the report assistant's data definitions?
  - id: ReportAssistant_RunReportAssistantReferenceSyncJob
    intent: Sync report assistant reference data
    question: How do I update the report assistant's reference index?
  - id: ReportAssistant_AnalyzePdfAsync
    intent: Analyze a PDF with the report assistant
    question: How do I get the report assistant to analyze a PDF and return its data definitions?
  - id: ReportAssistant_SendPromptAsync
    intent: Send a prompt to the report assistant
    question: How do I ask the report assistant to summarize a report?
  - id: ReportAssistant_SendPromptStreamAsyc
    intent: Stream a prompt to the report assistant
    question: Can the report assistant stream its response to a prompt?
  - id: ReportAssistant_PromptSystemListAsync
    intent: List report assistant prompt systems
    question: What prompt systems does the report assistant support?
  phrasing_ops: 7
  slug: orion-advisor-solutions-reporting-assistant-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/AutomatedCompares API from Orion Advisor Solutions — 4 operation(s) for reporting/automatedcompares.
  name: Orion Advisor Solutions Reporting/Automated Compares API
  phrasing_intents:
  - id: AutomatedCompares_TestBaseline
    intent: Start a baseline automated compare
    question: How do I kick off an automated compare test for a baseline?
  - id: AutomatedCompares_TestClone
    intent: Clone an automated compare test
    question: Can I clone a previous automated compare regression?
  - id: AutomatedCompares_TestBaselineReportAsync
    intent: Get an automated compare baseline report
    question: How do I fetch the baseline report for an automated compare?
  - id: AutomatedCompares_TestVisualAsync
    intent: Start a visual automated compare test
    question: How do I run a visual automated compare between a baseline and clone?
  phrasing_ops: 4
  slug: orion-advisor-solutions-reporting-automatedcompares-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/Batch API from Orion Advisor Solutions — 31 operation(s) for reporting/batch.
  name: Orion Advisor Solutions Reporting/Batch API
  phrasing_intents:
  - id: ReportBatch_GetAllAsync
    intent: List report batches
    question: Which report batches have I been given access to?
  - id: ReportBatch_SendTestBatchEmailAsync
    intent: Send a test email for a report batch
    question: How do I send a test email to the recipients of a report batch?
  - id: ReportBatch_ToggleBatchLockdown
    intent: Lock or unlock a report batch
    question: How do I lock a report batch so no one edits it?
  - id: ReportBatchEntities_GetAll
    intent: List entities in a report batch
    question: What entities are in a report batch?
  - id: ReportBatchEntities_GetByKeyAsync
    intent: Get one entity in a report batch
    question: How do I fetch a single entity from a report batch by its key?
  - id: ReportBatchEntities_DownloadReportAsync
    intent: Download a stored PDF for one entity
    question: How do I download the stored PDF for one entity in a report batch?
  - id: ReportBatchEntities_DetectErrorsAsync
    intent: Detect errors in report batch entities
    question: How do I check a batch's entities for errors before sending?
  - id: ReportBatchEntities_PrepareDownloadReportsAsync
    intent: Prepare a batch for report downloads
    question: How do I prepare a batch's reports for download?
  phrasing_ops: 36
  slug: orion-advisor-solutions-reporting-batch-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/BI API from Orion Advisor Solutions — 10 operation(s) for reporting/bi.
  name: Orion Advisor Solutions Reporting/BI API
  phrasing_intents:
  - id: BI_AccountHistory
    intent: Get account history for a date range
    question: Can I pull account history for a specific period?
  - id: BI_AccountTable
    intent: Get the account table
    question: What accounts are in the account table?
  - id: BI_AssetTable
    intent: Get the asset table
    question: What assets are in the asset table?
  - id: BI_HouseholdTable
    intent: Get the household table
    question: What households are in the household table?
  - id: BI_GetPerformanceAsync
    intent: Get performance for a group entity
    question: How do I get performance for a group entity?
  - id: BI_GetProductHistory
    intent: Get product history for a date range
    question: Can I pull product history for a specific period?
  - id: BI_ProuctTable
    intent: Get the product table
    question: What products are in the product table?
  - id: BI_RepTable
    intent: Get the rep table
    question: What reps are in the rep table?
  phrasing_ops: 10
  slug: orion-advisor-solutions-reporting-bi-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/Billing API from Orion Advisor Solutions — 17 operation(s) for reporting/billing.
  name: Orion Advisor Solutions Reporting/Billing API
  phrasing_intents:
  - id: AdvisoryFeeNotificationReport_RunReport
    intent: Run the advisory fee notification report
    question: How do I generate the advisory fee notification report for a date range?
  - id: AdvisoryFeeNotificationReport_GetGeneratedReportPdfAsync
    intent: Download a generated advisory fee report PDF
    question: How do I download the PDF of an advisory fee notification report I already generated?
  - id: AdvisoryFeeNotificationReport_GenerateAsync
    intent: Generate an advisory fee notification report
    question: How do I generate an advisory fee notification report for a bill?
  - id: PayeePayableReport_RunReport
    intent: Run the bill cancellation by payee payable report
    question: How do I generate the bill cancellation by payee payable report?
  - id: PayeePayableReport_GetGeneratedReportPdfAsync
    intent: Download a generated payee payable report PDF
    question: How do I download the PDF of a payee payable bill cancellation report?
  - id: PayeePayableReport_GenerateAsync
    intent: Generate a Bill Cancellation by Payee Payable report
    question: How do I generate a Bill Cancellation By Payee Payable report?
  - id: BillCancellationByAccountReport_RunReport
    intent: Run the bill cancellation by account report
    question: How do I generate the bill cancellation by account report?
  - id: BillCancellationByAccountReport_GetGeneratedReportPdfAsync
    intent: Download a generated account cancellation report PDF
    question: How do I download the PDF of an account cancellation report I already generated?
  phrasing_ops: 17
  slug: orion-advisor-solutions-reporting-billing-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/Calculate API from Orion Advisor Solutions — 4 operation(s) for reporting/calculate.
  name: Orion Advisor Solutions Reporting/Calculate API
  phrasing_intents:
  - id: Calculate_GetDateRangesForToday
    intent: Get date ranges for today
    question: What date ranges are available for today's calculations?
  - id: Calculate_GetDateRangesForDate
    intent: Get date ranges for a date
    question: What date ranges are available for a specific date?
  - id: Calculate_CreateCalculationVeboseAsync
    intent: Create a verbose asset calculation
    question: How do I create a verbose asset calculation for a prospect?
  - id: Calculate_CreateEmptyVerboseCalculationSettingsDtoAsync
    intent: Get blank verbose calculation settings
    question: What default settings come back for a new verbose calculation?
  phrasing_ops: 4
  slug: orion-advisor-solutions-reporting-calculate-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/Compares API from Orion Advisor Solutions — 2 operation(s) for reporting/compares.
  name: Orion Advisor Solutions Reporting/Compares API
  phrasing_intents:
  - id: ReportingCompares_CreateComparesRun
    intent: Compare two runs of a report
    question: How do I compare two runs of a report side by side?
  - id: ReportingCompares_CreateExcelReportComparesRun
    intent: Export a report comparison as Excel
    question: Can I export a report comparison as an Excel file?
  phrasing_ops: 2
  slug: orion-advisor-solutions-reporting-compares-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/Composite API from Orion Advisor Solutions — 93 operation(s) for reporting/composite.
  name: Orion Advisor Solutions Reporting/Composite API
  slug: orion-advisor-solutions-reporting-composite-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/Custom API from Orion Advisor Solutions — 46 operation(s) for reporting/custom.
  name: Orion Advisor Solutions Reporting/Custom API
  phrasing_intents:
  - id: CustomReports_GetFullByKeyAsync
    intent: Get a custom report by key
    question: How do I fetch a custom report by its key?
  - id: CustomReports_GetFullByKeyForConfirmGroupAsync
    intent: Get a custom report for a confirm group
    question: How do I get a custom report with its confirm group prompts filled in?
  - id: CustomReports_GetCustomImportTypesAsync
    intent: List custom import types for a report
    question: Which custom import types can I use with a custom report?
  - id: CustomReports_UpdateCustomReportDescription
    intent: Update a custom report's description
    question: How do I change the description of a custom report?
  - id: CustomReports_GenerateReportAsync
    intent: Generate a custom report
    question: How do I generate a custom report to a file or email?
  - id: CustomReports_GenerateReportCsvAsync
    intent: Generate a custom report as CSV
    question: How do I export a custom report as a CSV file?
  - id: CustomReports_GenerateReportCustomImportAsync
    intent: Generate a custom import from a report
    question: How do I create a custom import file from a custom report?
  - id: CustomReports_GenerateReportSlickGridAsync
    intent: Generate a custom report as Slick Grid
    question: How do I generate a custom report as a Slick Grid result?
  phrasing_ops: 58
  slug: orion-advisor-solutions-reporting-custom-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/Dashboards API from Orion Advisor Solutions — 4 operation(s) for reporting/dashboards.
  name: Orion Advisor Solutions Reporting/Dashboards API
  phrasing_intents:
  - id: Dashboards_Get
    intent: List user dashboards
    question: Which dashboards are available to me?
  - id: Dashboards_Create
    intent: Create a dashboard
    question: How do I create a new dashboard for a user?
  - id: Dashboards_GetEntityByKey
    intent: Get a dashboard by key
    question: How do I fetch one dashboard by its key?
  - id: Dashboards_Update
    intent: Update a dashboard
    question: How do I change the widgets on an existing dashboard?
  - id: Dashboards_Delete
    intent: Delete a dashboard
    question: How do I delete a dashboard?
  - id: Dashboards_GetByDashboardSystemType
    intent: List dashboards by system type
    question: Which dashboards exist for a given system type?
  - id: Dashboards_GetByDashboardSystemType2
    intent: Get a system-type dashboard for a date range
    question: How do I get a dashboard for a system type over a date range?
  phrasing_ops: 7
  slug: orion-advisor-solutions-reporting-dashboards-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/Data API from Orion Advisor Solutions — 2 operation(s) for reporting/data.
  name: Orion Advisor Solutions Reporting/Data API
  phrasing_intents:
  - id: ScopeCache_GetScopeCacheResultAsync
    intent: Get a scope cache result
    question: How do I read the cached data for a scope?
  - id: ScopeCache_RunScopeCacheJob
    intent: Refresh the Orion reporting data cache
    question: How do I force a refresh of the Orion reporting cache?
  phrasing_ops: 2
  slug: orion-advisor-solutions-reporting-data-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/Deliver API from Orion Advisor Solutions — 41 operation(s) for reporting/deliver.
  name: Orion Advisor Solutions Reporting/Deliver API
  phrasing_intents:
  - id: DeliverInstanceEmails_GetAsync
    intent: List delivered report emails
    question: Which report emails have been sent out?
  - id: DeliverInstanceEmails_GetEntityByKeyAsync
    intent: Get one delivered email
    question: What happened with a specific delivered email?
  - id: DeliverInstanceEmails_DownloadEmailHtmlAsync
    intent: Download the HTML of a delivered email
    question: Can I get the HTML version of a sent report email?
  - id: DeliverInstanceEmails_DownloadEmailPdfAsync
    intent: Download the PDF of a delivered email
    question: Can I download a delivered report email as a PDF?
  - id: DeliverInstanceEmails_PrepareDownloadSentsAsync
    intent: Prepare a download of sent emails
    question: How do I download all the emails that were sent out?
  - id: DeliverInstanceEmails_DownloadReportsAsync
    intent: Download a sent email download session
    question: How do I download the ZIP of emails I prepared to send?
  - id: DeliverInstanceEmails_RegenerateAsync
    intent: Regenerate reporting emails that failed to generate
    question: Can I regenerate reporting emails that errored or never generated?
  - id: DeliverInstanceEmails_ResendAsync
    intent: Resend reporting emails that failed to send
    question: How do I resend a reporting email that failed to send?
  phrasing_ops: 50
  slug: orion-advisor-solutions-reporting-deliver-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/Element API from Orion Advisor Solutions — 23 operation(s) for reporting/element.
  name: Orion Advisor Solutions Reporting/Element API
  phrasing_intents:
  - id: FactSheets_GetAnalyticalFactSheetAsync
    intent: Get an analytical fact sheet for a rep
    question: How do I get the analytical fact sheet for an Orion rep?
  - id: FactSheets_GetAnalyticalFactSheetForModelAggAsync
    intent: Get an analytical fact sheet for a model aggregation
    question: Can I get an analytical fact sheet for one model aggregation of a rep?
  - id: FactSheets_GetBlendedFactsheetAsync
    intent: Get a blended fact sheet for an account
    question: How do I get a blended fact sheet for a prospect's account?
  - id: CloudFactSheets_GenerateProposalAsync
    intent: Generate a cloud blended fact sheet proposal
    question: Can I generate a cloud fact sheet proposal for a prospect's account?
  - id: CloudFactSheets_GenerateFactSheetAsync
    intent: Generate a Model Aggregation fact sheet
    question: How do I generate a Model Aggregation fact sheet for a wealth advisory account?
  - id: CloudFactSheets_GenerateFactSheetByModelAggIdAsync
    intent: Generate a cloud fact sheet from a model aggregation ID
    question: Can I generate a cloud fact sheet using only a model aggregation ID?
  - id: Proposals_CreateNewProposalAsync
    intent: Create a new proposal for a household
    question: How do I create a new proposal for a household?
  - id: CloudProposals_GenerateProposal
    intent: Generate a proposal from fragments
    question: Can I generate a proposal from a list of fragment GUIDs?
  phrasing_ops: 23
  slug: orion-advisor-solutions-reporting-element-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/Envision API from Orion Advisor Solutions — 97 operation(s) for reporting/envision.
  name: Orion Advisor Solutions Reporting/Envision API
  phrasing_intents:
  - id: EnvisionCoverPage_GetCoverPagesAsync
    intent: List Envision cover pages
    question: Which Envision cover pages can I edit or delete?
  - id: EnvisionCoverPage_GetByKeyAsync
    intent: Get an Envision cover page
    question: How do I fetch one Envision cover page by its key?
  - id: EnvisionCoverPage_GetSimple
    intent: List Envision cover pages
    question: What Envision cover pages does my user have access to?
  - id: EnvisionCoverPage_GetVerboseAsync
    intent: Get Envision cover pages with expanded details
    question: Can I get Envision cover pages with their related items expanded?
  - id: EnvisionCoverPage_CreateAsync
    intent: Create an Envision cover page
    question: How do I create a new Envision cover page?
  - id: EnvisionCoverPage_GetV1ReportingEnvisionCoverPagesVerboseByKey
    intent: Get an Envision cover page with expanded details
    question: Can I fetch one Envision cover page with its related items expanded?
  - id: EnvisionCoverPage_UpdateAsync
    intent: Update an Envision cover page
    question: How do I rename an existing Envision cover page?
  - id: EnvisionCoverPage_DeleteAsync
    intent: Delete an Envision cover page
    question: How do I delete an Envision cover page?
  phrasing_ops: 124
  slug: orion-advisor-solutions-reporting-envision-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/Extracts API from Orion Advisor Solutions — 4 operation(s) for reporting/extracts.
  name: Orion Advisor Solutions Reporting/Extracts API
  phrasing_intents:
  - id: Extracts_GetPerformanceData
    intent: Extract performance data for accounts or assets
    question: How do I pull performance data for a client's account as of a date?
  - id: Extracts_GetUnrealizedTaxLots
    intent: Extract unrealized tax lots for accounts or assets
    question: How do I get unrealized tax lots for a client's account?
  - id: Extracts_GetUnrealizedTaxLotsByAccountIds
    intent: Extract unrealized tax lots for a list of account IDs
    question: Can I pass a list of account IDs to get unrealized tax lots for each?
  - id: Extracts_GetUnrealizedTaxLotsByAssetIds
    intent: List unrealized tax lots by asset ID
    question: Which unrealized tax lots sit on specific assets?
  phrasing_ops: 4
  slug: orion-advisor-solutions-reporting-extracts-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/FundPerformance API from Orion Advisor Solutions — 46 operation(s) for reporting/fundperformance.
  name: Orion Advisor Solutions Reporting/Fund Performance API
  phrasing_intents:
  - id: GeminiFunds_GetFunds
    intent: List Gemini funds
    question: Which funds are tracked in Gemini?
  - id: GeminiFunds_CreateNewFund
    intent: Create a Gemini fund
    question: How do I add a new fund to Gemini?
  - id: GeminiFunds_GetEntityByKey
    intent: Get a Gemini fund
    question: What are the details of a Gemini fund?
  - id: GeminiFunds_UpdateFund
    intent: Update a Gemini fund
    question: Can I change a Gemini fund's back load or fiscal year end?
  - id: GeminiFunds_Delete
    intent: Delete a Gemini fund
    question: Can I delete a Gemini fund?
  - id: GeminiFunds_CreateNewLoad
    intent: Add a back load to a Gemini fund
    question: How do I record a back load for a Gemini fund?
  - id: GeminiFunds_GetFundBackLoadByKey
    intent: Get a Gemini fund's back load
    question: What back load is set on a Gemini fund for a given year?
  - id: GeminiFunds_UpdateBackLoad
    intent: Update a Gemini fund's back load
    question: Can I change a Gemini fund's back load for a year?
  phrasing_ops: 65
  slug: orion-advisor-solutions-reporting-fundperformance-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/Fuse API from Orion Advisor Solutions — 4 operation(s) for reporting/fuse.
  name: Orion Advisor Solutions Reporting/Fuse API
  phrasing_intents:
  - id: FuseNotification_GetNotificationsAsync
    intent: List Fuse notifications
    question: Which Fuse notifications are waiting for my attention?
  - id: FuseNotification_GetNotificationByIdAsync
    intent: Get one Fuse notification
    question: What does a specific Fuse notification say?
  - id: FuseNotification_GetSubscriptionsAsync
    intent: List Fuse notification subscriptions
    question: Which Fuse notifications am I subscribed to?
  - id: FuseNotification_UpdateSubscriptionsAsync
    intent: Update Fuse notification subscriptions
    question: How do I change which Fuse notifications I receive?
  - id: FuseNotification_GetSummaryCountAsync
    intent: Get Fuse notification summary count
    question: How many Fuse notifications do I have in total?
  phrasing_ops: 5
  slug: orion-advisor-solutions-reporting-fuse-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/GainLoss API from Orion Advisor Solutions — 2 operation(s) for reporting/gainloss.
  name: Orion Advisor Solutions Reporting/Gain Loss API
  phrasing_intents:
  - id: GainLoss_GetRealizedDrillDownAsync
    intent: Get realized gain or loss per asset
    question: What were my realized gains and losses on each asset over a period?
  - id: GainLoss_GetUnrealizedDrillDownAsync
    intent: Get unrealized gain or loss per asset
    question: What are my unrealized gains and losses on each asset as of a date?
  phrasing_ops: 2
  slug: orion-advisor-solutions-reporting-gainloss-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/Implementation API from Orion Advisor Solutions — 3 operation(s) for reporting/implementation.
  name: Orion Advisor Solutions Reporting/Implementation API
  phrasing_intents:
  - id: ImplementationPlan_Get
    intent: Get the implementation plan
    question: What is the current implementation plan for Orion Connect?
  - id: ImplementationPlan_UpdateEntity
    intent: Update an implementation plan
    question: How do I extend the end date of an implementation plan?
  - id: ImplementationPlan_GenerateNew
    intent: Generate a new implementation plan
    question: How do I generate a fresh implementation plan for a project?
  phrasing_ops: 3
  slug: orion-advisor-solutions-reporting-implementation-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/InterfaceSetup API from Orion Advisor Solutions — 5 operation(s) for reporting/interfacesetup.
  name: Orion Advisor Solutions Reporting/Interface Setup API
  phrasing_intents:
  - id: InterfaceSetup_GetAll
    intent: List reporting interface setups
    question: Which reporting interface setups are configured?
  - id: InterfaceSetup_DownloadNewsletter
    intent: Download a dashboard newsletter
    question: How do I download the dashboard newsletter for an interface setup?
  - id: InterfaceSetup_UploadDashboardNewsletterAsync
    intent: Upload a dashboard newsletter
    question: How do I upload a newsletter to a dashboard?
  - id: InterfaceSetup_GetItemDetails
    intent: Get an interface setup item
    question: What are the details of a reporting interface item?
  - id: InterfaceSetup_GetDashboardDetails
    intent: Get dashboard details for an interface setup
    question: How do I read the dashboard for a reporting interface item?
  - id: InterfaceSetup_GetQpeDashboardDtlDrillDown
    intent: Drill down into dashboard data
    question: How do I drill down into dashboard data for a link code?
  phrasing_ops: 6
  slug: orion-advisor-solutions-reporting-interfacesetup-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/NotificationGroups API from Orion Advisor Solutions — 5 operation(s) for reporting/notificationgroups.
  name: Orion Advisor Solutions Reporting/Notification Groups API
  phrasing_intents:
  - id: ReportingNotificationGroups_Get
    intent: List reporting notification groups
    question: Which reporting notification groups exist?
  - id: ReportingNotificationGroups_CreateNewGroup
    intent: Create a reporting notification group
    question: How do I create a new notification group for reporting?
  - id: ReportingNotificationGroups_GetGroupByKey
    intent: Get a reporting notification group
    question: How do I look up one notification group by its key?
  - id: ReportingNotificationGroups_UpdateEntity
    intent: Update a reporting notification group
    question: How do I change the members of an existing notification group?
  - id: ReportingNotificationGroups_Delete
    intent: Delete a reporting notification group
    question: How do I delete a notification group?
  - id: ReportingNotificationGroups_GetAvailableUsers
    intent: List users available for a notification group
    question: Which users can be added to a notification group?
  - id: ReportingNotificationGroups_GetSimple
    intent: List notification groups the user can access
    question: Which notification groups can I see?
  - id: ReportingNotificationGroups_GetUserTypes
    intent: List user types for notification groups
    question: What user types can I set up notification groups for?
  phrasing_ops: 8
  slug: orion-advisor-solutions-reporting-notificationgroups-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/Notifications API from Orion Advisor Solutions — 8 operation(s) for reporting/notifications.
  name: Orion Advisor Solutions Reporting/Notifications API
  phrasing_intents:
  - id: ReportingNotifications_GetForDestination
    intent: List reporting notifications for a destination
    question: Which reporting notifications have been sent to a particular destination?
  - id: ReportingNotifications_GetEntityByKey
    intent: Get one reporting notification
    question: How do I look up a single reporting notification by its key?
  - id: ReportingNotifications_UpdateState
    intent: Change the state of reporting notifications
    question: Can I change the state of reporting notifications in bulk?
  - id: NotificationDestinations_GetAllItems
    intent: List notification destinations for a type
    question: What destinations can a given notification type be sent to?
  - id: NotificationSubscriptionWithDestinations_GetAllItems
    intent: List notification subscriptions with destinations
    question: Which users are subscribed to reporting notifications and where do they get them?
  - id: NotificationSubscriptionWithDestinations_CreateItem
    intent: Create a notification subscription with destinations
    question: How do I subscribe a user to reporting notifications and choose where they go?
  - id: NotificationSubscriptionWithDestinations_GetItemByKey
    intent: Get a notification subscription by key
    question: How do I look up one notification subscription by its key?
  - id: NotificationSubscriptionWithDestinations_UpdateItem
    intent: Update a notification subscription
    question: Can I change the destinations on an existing notification subscription?
  phrasing_ops: 12
  slug: orion-advisor-solutions-reporting-notifications-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/NotificationTypes API from Orion Advisor Solutions — 1 operation(s) for reporting/notificationtypes.
  name: Orion Advisor Solutions Reporting/Notification Types API
  phrasing_intents:
  - id: ReportingNotificationTypes_GetSimple
    intent: List notification types I can use
    question: Which notification types can I send reports with?
  phrasing_ops: 1
  slug: orion-advisor-solutions-reporting-notificationtypes-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/Performance API from Orion Advisor Solutions — 10 operation(s) for reporting/performance.
  name: Orion Advisor Solutions Reporting/Performance API
  phrasing_intents:
  - id: Performance_RunSpecificUpdateAstroTaxData
    intent: Update astro tax data for a performance run
    question: How do I trigger a specific update of astro tax data for a performance run?
  - id: Performance_RunUpdateAstroTaxData
    intent: Update astro tax data for all entities
    question: How do I refresh astro tax data for every entity at once?
  - id: Performance_GetPerformanceDrillDownSummaryAsync
    intent: Summarize performance by entity
    question: How do I get a drill-down performance summary for one entity?
  - id: Performance_DrillDownFilters
    intent: List filters for a performance drill-down
    question: What filters can I apply to a performance drill-down?
  - id: Performance_GetOverviewPerformanceAsync
    intent: Get stored performance overview
    question: How do I get the stored performance overview for a client?
  - id: Performance_RunProductStatistics
    intent: Run product statistics
    question: How do I run product statistics for performance reporting?
  - id: Performance_RunReportAsync
    intent: Download a generated performance export
    question: How do I download a performance export I already generated?
  - id: Performance_GetPerformanceVerboseAsync
    intent: Get verbose performance for products
    question: How do I get verbose performance breakdowns for products?
  phrasing_ops: 10
  slug: orion-advisor-solutions-reporting-performance-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/PortalProtoType API from Orion Advisor Solutions — 4 operation(s) for reporting/portalprototype.
  name: Orion Advisor Solutions Reporting/Portal Proto Type API
  phrasing_intents:
  - id: Portal_GetActivity
    intent: Get a client's activity summary
    question: How do I get a summary of a client's activity for a date range?
  - id: Portal_GetAllocation
    intent: Get asset allocation for a client
    question: What is the allocation of a client's assets as of a date?
  - id: Portal_GetClientNetAmountInvested
    intent: Get a client's net amount invested
    question: How much has a client invested net of redemptions?
  - id: Portal_GetDisplayNames
    intent: List display names for a household
    question: Which account display names belong to a household?
  phrasing_ops: 4
  slug: orion-advisor-solutions-reporting-portalprototype-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/PortalTask API from Orion Advisor Solutions — 4 operation(s) for reporting/portaltask.
  name: Orion Advisor Solutions Reporting/Portal Task API
  phrasing_intents:
  - id: PortalTask_GetAll
    intent: List reporting portal tasks
    question: Which reporting tasks are open for my clients?
  - id: PortalTask_UpdatePortalTasks
    intent: Bulk update reporting portal tasks
    question: Can I update many reporting tasks in one call?
  - id: PortalTask_CreateItem
    intent: Create a reporting portal task
    question: How do I add a new task to a client's reporting portal?
  - id: PortalTask_GetItemByKey
    intent: Get a reporting portal task
    question: What is the status of a specific portal task?
  - id: PortalTask_UpdatePortalTask
    intent: Update a reporting portal task
    question: How do I mark a portal task done or change its due date?
  - id: PortalTask_DeletePortalTask
    intent: Delete a reporting portal task
    question: Can I remove a portal task from the reporting portal?
  - id: PortalTask_EmailToClient
    intent: Email a portal task to a client
    question: How do I email a client a portal task?
  - id: PortalTask_GetAllSimpleEntities
    intent: List simple portal tasks
    question: Can I get a quick list of portal tasks I can access?
  phrasing_ops: 8
  slug: orion-advisor-solutions-reporting-portaltask-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/Preview API from Orion Advisor Solutions — 2 operation(s) for reporting/preview.
  name: Orion Advisor Solutions Reporting/Preview API
  phrasing_intents:
  - id: Preview_GeneratePreview
    intent: Preview a report for an entity
    question: Can I generate a preview of a report for a customer or policy?
  - id: Preview_GetPreviewInceptionDate
    intent: Get the inception date for a preview
    question: When did a preview start for a customer or policy?
  phrasing_ops: 2
  slug: orion-advisor-solutions-reporting-preview-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/ProcessManager API from Orion Advisor Solutions — 11 operation(s) for reporting/processmanager.
  name: Orion Advisor Solutions Reporting/Process Manager API
  phrasing_intents:
  - id: ProcessManagers_GetActionTypes
    intent: List action types for a workflow type
    question: What action types can be assigned to a workflow type?
  - id: ProcessManagers_GetAllDashboardsOfType
    intent: List dashboards of a workflow type
    question: Which dashboards belong to a particular workflow type?
  - id: ProcessManagers_CreateNewDashboardAsync
    intent: Create a new dashboard
    question: How do I create a new dashboard for a workflow type?
  - id: ProcessManagers_GetDashboardAsync
    intent: Get a dashboard
    question: How do I view one dashboard by its key?
  - id: ProcessManagers_UpdateWorkflowAsync
    intent: Update a dashboard
    question: How do I change the title or target date of an existing dashboard?
  - id: ProcessManagers_Delete
    intent: Delete a dashboard
    question: How do I delete a dashboard?
  - id: ProcessManagers_LockdownDashboardAsync
    intent: Lock down a dashboard
    question: How do I lock a dashboard so no further changes can be made?
  - id: ProcessManagers_Signoff
    intent: Sign off on a workflow action
    question: How do I sign off on a workflow action?
  phrasing_ops: 14
  slug: orion-advisor-solutions-reporting-processmanager-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/Proto API from Orion Advisor Solutions — 1 operation(s) for reporting/proto.
  name: Orion Advisor Solutions Reporting/Proto API
  phrasing_intents:
  - id: ReportProto_GetReportControls
    intent: Get report controls for proto reports
    question: What report controls are available for proto reports?
  phrasing_ops: 1
  slug: orion-advisor-solutions-reporting-proto-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/Qpe API from Orion Advisor Solutions — 5 operation(s) for reporting/qpe.
  name: Orion Advisor Solutions Reporting/Qpe API
  phrasing_intents:
  - id: Qpe_GetAll
    intent: List all QPE items
    question: Which QPE items are available for reporting?
  - id: Qpe_DownloadNewsletter
    intent: Download a QPE dashboard newsletter
    question: How do I download the newsletter for a QPE item?
  - id: Qpe_UploadDashboardNewsletterAsync
    intent: Upload a QPE dashboard newsletter
    question: How do I upload a newsletter for a QPE item?
  - id: Qpe_GetItemDetails
    intent: Get details of a QPE item
    question: What are the details of a QPE item?
  - id: Qpe_GetDashboardDetails
    intent: Get a QPE item's dashboard
    question: How do I view the dashboard for a QPE item?
  - id: Qpe_GetQpeDashboardDtlDrillDown
    intent: Drill down into a QPE dashboard link
    question: How do I drill down into a QPE dashboard link?
  phrasing_ops: 6
  slug: orion-advisor-solutions-reporting-qpe-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/ReportGroups API from Orion Advisor Solutions — 3 operation(s) for reporting/reportgroups.
  name: Orion Advisor Solutions Reporting/Report Groups API
  phrasing_intents:
  - id: ReportGroups_GetReportGroupsForUser
    intent: List report groups I can access
    question: Which report groups can I see as the current user?
  - id: ReportGroups_CreateReportGroup
    intent: Create a report group
    question: How do I create a new report group for a user?
  - id: ReportGroups_GetByKey
    intent: Get a report group by id
    question: What are the details of one report group?
  - id: ReportGroups_UpdateReportGroup
    intent: Update a report group
    question: How do I rename an existing report group?
  - id: ReportGroups_DeleteReportGroup
    intent: Delete a report group
    question: How do I delete a report group I no longer need?
  - id: ReportGroups_GetSimple
    intent: List accessible report groups simply
    question: Can I get a quick list of report groups I have access to?
  phrasing_ops: 6
  slug: orion-advisor-solutions-reporting-reportgroups-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/ReportInbox API from Orion Advisor Solutions — 3 operation(s) for reporting/reportinbox.
  name: Orion Advisor Solutions Reporting/Report Inbox API
  phrasing_intents:
  - id: ReportInbox_GetAll
    intent: List report inbox items
    question: Which report inbox items can I see?
  - id: ReportInbox_GetItemByKey
    intent: Get a report inbox item
    question: How do I look up one report inbox item by its key?
  - id: ReportInbox_Delete
    intent: Delete a report inbox item
    question: How do I remove a report inbox item?
  - id: ReportInbox_DownloadReportInbox
    intent: Download a report inbox file
    question: How do I download the file from a report inbox item?
  phrasing_ops: 4
  slug: orion-advisor-solutions-reporting-reportinbox-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/ReportPackages API from Orion Advisor Solutions — 9 operation(s) for reporting/reportpackages.
  name: Orion Advisor Solutions Reporting/Report Packages API
  phrasing_intents:
  - id: ReportPackages_GetReportPackagesAsync
    intent: List all report packages
    question: Which report packages are available in Orion Connect?
  - id: ReportPackages_GetV1ReportingReportPackagesByReportPackageId
    intent: Get a report package
    question: Can I fetch one report package by its ID?
  - id: ReportPackages_UpdateFavoriteAsync
    intent: Mark a report package as favorite
    question: Can I mark a report package as a favorite?
  - id: ReportPackages_GetAdHocSettingsAsync
    intent: Get ad hoc report settings
    question: What settings would an ad hoc report run use?
  - id: ReportPackages_PostReportPackageAsync
    intent: Run a report package
    question: How do I run a report package for a date range?
  - id: ReportPackages_DownloadPdfAsync
    intent: Download a report package run as PDF
    question: Can I download a report package run I already ran as a PDF?
  - id: ReportPackagesVerbose_GetReportPackagesForUserAsync
    intent: List report packages with full details
    question: Can I see every report package with its full details expanded?
  - id: ReportPackagesVerbose_AddReportPackageAsync
    intent: Create a report package
    question: How do I create a new report package?
  phrasing_ops: 12
  slug: orion-advisor-solutions-reporting-reportpackages-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/Reports API from Orion Advisor Solutions — 20 operation(s) for reporting/reports.
  name: Orion Advisor Solutions Reporting/Reports API
  phrasing_intents:
  - id: RunReports_GetAsync
    intent: List reporting reports
    question: Which reports are available in Orion Reporting?
  - id: RunReports_PostV1ReportingReportsByKeyCalculateInceptionDate
    intent: Calculate a report's inception date
    question: What date should a report start from?
  - id: RunReports_GenerateRb2ReportAsync
    intent: Generate a report PDF
    question: How do I generate a PDF of a report?
  - id: RunReports_GenerateStatus
    intent: Check a report generation session
    question: Has my report finished generating?
  - id: RunReports_PutV1ReportingReportsByKeyParametersEntityDefaults
    intent: Save entity defaults for a report
    question: How do I save default parameters for a report at the entity level?
  - id: RunReports_SaveEntityDefaultParametersAsync
    intent: Save a report's entity-level defaults
    question: How do I set default parameters for a report on every entity?
  - id: RunReports_DeleteEntityDefaultParametersAsync
    intent: Delete entity defaults for a report
    question: How do I clear the entity-level defaults for a report?
  - id: RunReports_PutV1ReportingReportsByKeyParametersReportDefaults
    intent: Replace a report's report-level defaults
    question: Can I overwrite a report's report-level defaults with a PUT?
  phrasing_ops: 29
  slug: orion-advisor-solutions-reporting-reports-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/ReportTemplates API from Orion Advisor Solutions — 12 operation(s) for reporting/reporttemplates.
  name: Orion Advisor Solutions Reporting/Report Templates API
  phrasing_intents:
  - id: ReportTemplates_GetReportTemplatesAsync
    intent: List report templates
    question: Which report templates do I have access to?
  - id: ReportTemplates_GetReportTemplateAsync
    intent: Get a report template
    question: What does a specific report template contain?
  - id: ReportTemplates_UpdateFavoriteAsync
    intent: Set a favorite report template
    question: How do I mark a report template as a favorite?
  - id: ReportTemplates_HasThumbnailAsync
    intent: Check whether a report template has a thumbnail
    question: Does a report template already have a thumbnail?
  - id: ReportTemplates_GetReportTemplateOutlineAsync
    intent: Get a report template's outline
    question: What sections does a report template include?
  - id: ReportTemplates_GetTemplateThumbnailAsync
    intent: Get a report template's thumbnail
    question: Can I download the thumbnail image of a report template?
  - id: ReportTemplates_DeleteTemplateThumbnailAsync
    intent: Delete a report template's thumbnail
    question: How do I remove the thumbnail from a report template?
  - id: ReportTemplates_UploadThumbnailAsync
    intent: Upload a thumbnail for a report template
    question: How do I upload a preview image for a report template?
  phrasing_ops: 16
  slug: orion-advisor-solutions-reporting-reporttemplates-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/RequiredMinimumDistribution API from Orion Advisor Solutions — 14 operation(s) for reporting/requiredminimumdistribution.
  name: Orion Advisor Solutions Reporting/Required Minimum Distribution API
  phrasing_intents:
  - id: RequiredMinimumDistribution_GetRmdAccountCalculationsAsync
    intent: Get RMD account calculations
    question: What RMD account calculations are available for a client?
  - id: RequiredMinimumDistribution_UpdateRmdAccountRMDNotesAsync
    intent: Add notes to an RMD account
    question: How do I annotate an RMD account with notes?
  - id: RequiredMinimumDistribution_UpdateRmdAccountRmdAmountOverrideAsync
    intent: Override an RMD account's calculated amount
    question: Can I override the RMD amount calculated for an account?
  - id: RequiredMinimumDistribution_UpdateRmdAccountIsSatisfiedAsync
    intent: Mark an RMD account as satisfied
    question: How do I mark an RMD account as satisfied?
  - id: RequiredMinimumDistribution_UpdateRmdAccountYearEndValueAsync
    intent: Set an RMD account's year-end value
    question: How do I set the year-end value for an RMD account?
  - id: RequiredMinimumDistribution_GetRmdAccountCustomFieldsAsync
    intent: Get RMD custom fields for accounts
    question: Which custom fields are configured on my RMD accounts?
  - id: RequiredMinimumDistribution_RunSchwabRmdDataRetrievalProcess
    intent: Run the Schwab RMD data retrieval
    question: How do I pull required minimum distribution data from Schwab?
  - id: RequiredMinimumDistribution_CalculateAsync
    intent: Calculate RMDs for a date
    question: How do I calculate RMDs up to a given end date?
  phrasing_ops: 14
  slug: orion-advisor-solutions-reporting-requiredminimumdistribution-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/Scope API from Orion Advisor Solutions — 1 operation(s) for reporting/scope.
  name: Orion Advisor Solutions Reporting/Scope API
  phrasing_intents:
  - id: Scope_CreateScopeAsync
    intent: Create a reporting scope
    question: How do I create a reporting scope for a prospect?
  phrasing_ops: 1
  slug: orion-advisor-solutions-reporting-scope-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/ScrubSchedules API from Orion Advisor Solutions — 3 operation(s) for reporting/scrubschedules.
  name: Orion Advisor Solutions Reporting/Scrub Schedules API
  phrasing_intents:
  - id: ScrubSchedules_Get
    intent: List scrub schedules
    question: Which scrub schedules can I run?
  - id: ScrubSchedules_Create
    intent: Create a scrub schedule
    question: How do I schedule a scrub to run on a frequency?
  - id: ScrubSchedules_GetByKey
    intent: Get a scrub schedule
    question: What frequency and prompts does one scrub schedule have?
  - id: ScrubSchedules_Update
    intent: Update a scrub schedule
    question: How do I change the frequency of an existing scrub schedule?
  - id: ScrubSchedules_Delete
    intent: Delete a scrub schedule
    question: How do I remove a scrub schedule I no longer need?
  - id: ScrubSchedules_GetSimple
    intent: List scrub schedule keys
    question: Can I get just the keys of my scrub schedules?
  phrasing_ops: 6
  slug: orion-advisor-solutions-reporting-scrubschedules-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/StaticFiles API from Orion Advisor Solutions — 4 operation(s) for reporting/staticfiles.
  name: Orion Advisor Solutions Reporting/Static Files API
  phrasing_intents:
  - id: StaticFiles_PostV1ReportingStaticFiles
    intent: Upload a static file for reporting
    question: How do I upload a static file for reporting?
  - id: StaticFiles_GetBlobs
    intent: List static files of a type
    question: Which static files are available for a given type?
  - id: StaticFiles_CreateBlobAsync
    intent: Add a new advisor static file
    question: How do I add a new advisor file to the static files?
  - id: StaticFiles_GetBlob
    intent: Download a static file's raw data
    question: How do I download the raw data of a static file?
  - id: StaticFiles_DeleteBlob
    intent: Delete a static file
    question: How do I delete a static file?
  - id: StaticFiles_GetBlobDto
    intent: Get a static file's metadata
    question: What metadata is stored for a static file?
  phrasing_ops: 6
  slug: orion-advisor-solutions-reporting-staticfiles-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/VideoStatements API from Orion Advisor Solutions — 6 operation(s) for reporting/videostatements.
  name: Orion Advisor Solutions Reporting/Video Statements API
  phrasing_intents:
  - id: VideoStatements_GetAll
    intent: List video statements
    question: Which video statements have been generated?
  - id: VideoStatements_UpdateVideoStatement
    intent: Create or update a video statement
    question: How do I create a new video statement?
  - id: VideoStatements_GetByKey
    intent: Get a video statement
    question: What are the details of one video statement?
  - id: VideoStatements_UpdateVideoStatementAsync
    intent: Update a video statement asynchronously
    question: Can I update a video statement and get a callback when it's done?
  - id: VideoStatements_GetVideoStatementClients
    intent: List clients of a video statement
    question: Which clients are included in a video statement?
  - id: VideoStatements_GetVideoStatementData
    intent: Get a client's data in a video statement
    question: What data does one client have in a video statement?
  - id: VideoStatements_RedirectToVideo
    intent: Redirect to the video behind a statement
    question: How do I send a user straight to the video in a video statement?
  - id: VideoStatements_GetMockData
    intent: Get mock data for a video statement entity
    question: Can I get sample data for a video statement entity?
  phrasing_ops: 8
  slug: orion-advisor-solutions-reporting-videostatements-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Reporting/Widgets API from Orion Advisor Solutions — 40 operation(s) for reporting/widgets.
  name: Orion Advisor Solutions Reporting/Widgets API
  phrasing_intents:
  - id: Widgets_Get
    intent: List reporting widgets
    question: Which reporting widgets are available for my dashboard?
  - id: DashboardDataEngine_DownloadPdfAsync
    intent: Download a dashboard data engine PDF
    question: How do I download a PDF of a dashboard's data engine report?
  - id: DashboardDataEngine_GetAccountBeneficiaries
    intent: List an account's registration beneficiaries
    question: Who are the beneficiaries registered on an account?
  - id: DashboardDataEngine_GetAccountIndexedAnnuitiesAsync
    intent: Get indexed annuity values for an account
    question: What indexed annuity values does an account hold as of a date?
  - id: DashboardDataEngine_GetAccountInsightDocuments
    intent: List an account's insight documents
    question: What insight documents are attached to an account?
  - id: DashboardDataEngine_UploadAccountInsightDocumentAsync
    intent: Upload an insight document to an account
    question: How do I attach a new insight document to a client account?
  - id: DashboardDataEngine_DownloadAccountInsightDocuments
    intent: Download an account insight document
    question: How do I download one insight document from an account?
  - id: DashboardDataEngine_PutV1ReportingWidgetsDataEngineAccountsByAccountIdInsightDocumentsByFileId
    intent: Update an account insight document
    question: Can I edit an insight document already attached to an account?
  phrasing_ops: 52
  slug: orion-advisor-solutions-reporting-widgets-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Rollups/AssetValueDaily API from Orion Advisor Solutions — 1 operation(s) for rollups/assetvaluedaily.
  name: Orion Advisor Solutions Rollups/Asset Value Daily API
  phrasing_intents:
  - id: Rollups_ProcessAssetValueDaily
    intent: Run the daily asset value rollup
    question: How do I kick off the daily asset value rollup?
  phrasing_ops: 1
  slug: orion-advisor-solutions-rollups-assetvaluedaily-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Rollups/InvalidateTodaysStoredPerformanceCheck API from Orion Advisor Solutions — 1 operation(s) for rollups/invalidatetodaysstoredperformancecheck.
  name: Orion Advisor Solutions Rollups/Invalidate Todays Stored Performance Check API
  phrasing_intents:
  - id: Rollups_RunInvalidateTodaysStoredPerformanceCheck
    intent: Invalidate today's stored performance check
    question: Can I clear the stored performance check for today?
  phrasing_ops: 1
  slug: orion-advisor-solutions-rollups-invalidatetodaysstoredperformancecheck-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Rollups/RollupCompares API from Orion Advisor Solutions — 9 operation(s) for rollups/rollupcompares.
  name: Orion Advisor Solutions Rollups/Rollup Compares API
  phrasing_intents:
  - id: RollupCompare_GetRollupComparesAsync
    intent: List all rollup compares
    question: What rollup compares are on my account?
  - id: RollupCompare_UpdateRollupCompareAsync
    intent: Update a rollup comparison job
    question: Can I change the status of a rollup comparison job?
  - id: RollupCompare_CreateRollupCompareAsync
    intent: Create a rollup comparison job
    question: How do I create a new rollup comparison job?
  - id: RollupCompare_GetRollupCompareAsync
    intent: Get a rollup comparison job
    question: What status is a particular rollup comparison job in?
  - id: RollupCompare_DeleteRollupCompareAsync
    intent: Delete a rollup comparison job
    question: Can I delete a rollup comparison job?
  - id: RollupCompare_GetRollupCompareAssetValueChangeDifferencesAsync
    intent: Get asset value change differences for a rollup compare
    question: Which assets changed most between two pricing dates in a rollup compare?
  - id: RollupCompare_GetRollupCompareAssetValueDifferencesAsync
    intent: Get asset value differences for a rollup compare
    question: What is the asset value difference between two rollup comparisons?
  - id: RollupCompare_CheckPendingComparesAsync
    intent: Check for pending rollup compares
    question: Are any rollup compares still pending?
  phrasing_ops: 12
  slug: orion-advisor-solutions-rollups-rollupcompares-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Scheduler/Jobs API from Orion Advisor Solutions — 2 operation(s) for scheduler/jobs.
  name: Orion Advisor Solutions Scheduler/Jobs API
  phrasing_intents:
  - id: Job_Get
    intent: List my scheduled jobs
    question: Which scheduled jobs can I see?
  - id: Job_GetEntityByKey
    intent: Get a scheduled job by key
    question: How do I look up one scheduled job by its key?
  phrasing_ops: 2
  slug: orion-advisor-solutions-scheduler-jobs-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Scheduler/JobSchedules API from Orion Advisor Solutions — 4 operation(s) for scheduler/jobschedules.
  name: Orion Advisor Solutions Scheduler/Job Schedules API
  phrasing_intents:
  - id: JobSchedules_Get
    intent: List job schedules
    question: Which job schedules can I see in Orion Scheduler?
  - id: JobSchedules_GetEntityByKey
    intent: Get a job schedule by key
    question: How do I look up one job schedule by its key?
  - id: JobSchedules_GetLastResultMessageByKey
    intent: Get the last result message of a job schedule
    question: What was the last result message of a job schedule?
  - id: JobSchedules_CreateBlocks
    intent: Reschedule job schedules
    question: How do I reschedule a bunch of job schedules at once?
  phrasing_ops: 4
  slug: orion-advisor-solutions-scheduler-jobschedules-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Scheduler/NotificationGroup API from Orion Advisor Solutions — 2 operation(s) for scheduler/notificationgroup.
  name: Orion Advisor Solutions Scheduler/Notification Group API
  phrasing_intents:
  - id: NotificationGroup_Get
    intent: List my notification groups
    question: Which notification groups can I see in Orion Scheduler?
  - id: NotificationGroup_GetEntityByKey
    intent: Get a notification group by key
    question: How do I look up one notification group by its key?
  phrasing_ops: 2
  slug: orion-advisor-solutions-scheduler-notificationgroup-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Security/Databases API from Orion Advisor Solutions — 4 operation(s) for security/databases.
  name: Orion Advisor Solutions Security/Databases API
  phrasing_intents:
  - id: ObsoleteDatabases_GetAvailableDatabasesAsync
    intent: List databases I can access
    question: Which databases can I see as a logged-in user?
  - id: ObsoleteDatabases_GetByKeyAsync
    intent: Look up a database by key
    question: How do I fetch one database when I know its key?
  - id: ObsoleteDatabases_UpdateDatabaseAsync
    intent: Update a database's settings
    question: How do I change the advisor number on a database?
  - id: DatabaseLockdowns_GetFirmTypes
    intent: List firm types for database lockdowns
    question: What firm types can I choose when locking down a database?
  - id: DatabaseLockdowns_GetLockdownTypes
    intent: List lockdown types for databases
    question: Which lockdown types are available for databases?
  phrasing_ops: 5
  slug: orion-advisor-solutions-security-databases-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Security/EndpointDetails API from Orion Advisor Solutions — 1 operation(s) for security/endpointdetails.
  name: Orion Advisor Solutions Security/Endpoint Details API
  phrasing_intents:
  - id: Endpoints_GetDetails
    intent: List endpoints with details
    question: Which endpoints has the security API exposed with their details?
  phrasing_ops: 1
  slug: orion-advisor-solutions-security-endpointdetails-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Security/Endpoints API from Orion Advisor Solutions — 1 operation(s) for security/endpoints.
  name: Orion Advisor Solutions Security/Endpoints API
  phrasing_intents:
  - id: Endpoints_Get
    intent: List exposed security endpoints
    question: Which endpoints has the security API exposed?
  phrasing_ops: 1
  slug: orion-advisor-solutions-security-endpoints-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Security/Endpoints2 API from Orion Advisor Solutions — 1 operation(s) for security/endpoints2.
  name: Orion Advisor Solutions Security/Endpoints2 API
  phrasing_intents:
  - id: Endpoints_Get2
    intent: List endpoints exposed by the API
    question: Which endpoints does the Orion Advisor Solutions API expose?
  phrasing_ops: 1
  slug: orion-advisor-solutions-security-endpoints2-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Security/FirmContacts API from Orion Advisor Solutions — 1 operation(s) for security/firmcontacts.
  name: Orion Advisor Solutions Security/Firm Contacts API
  phrasing_intents:
  - id: FirmContact_GetAsync
    intent: List the firm's security contacts
    question: What security contacts are on file for my firm in Orion Connect?
  - id: FirmContact_UpdateAsync
    intent: Update the firm's security contacts
    question: How do I change the security firm contacts in Orion Connect?
  phrasing_ops: 2
  slug: orion-advisor-solutions-security-firmcontacts-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Security/Formatters API from Orion Advisor Solutions — 1 operation(s) for security/formatters.
  name: Orion Advisor Solutions Security/Formatters API
  phrasing_intents:
  - id: Endpoints_GetFormatters
    intent: List accepted security formatters
    question: Which security formatters does the API accept?
  phrasing_ops: 1
  slug: orion-advisor-solutions-security-formatters-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Security/Login API from Orion Advisor Solutions — 1 operation(s) for security/login.
  name: Orion Advisor Solutions Security/Login API
  phrasing_intents:
  - id: Login_GetPersonalData
    intent: Get personal login data for a level
    question: Can I fetch the personal data for a login level?
  phrasing_ops: 1
  slug: orion-advisor-solutions-security-login-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Security/LoginEntities API from Orion Advisor Solutions — 2 operation(s) for security/loginentities.
  name: Orion Advisor Solutions Security/Login Entities API
  phrasing_intents:
  - id: LoginEntities_GetLoginEntities
    intent: List all login entities
    question: Which login entities exist in Orion?
  - id: LoginEntities_GetLoginEntitiesUpdatableByUser
    intent: List login entities a user can update
    question: Which login entities can I update?
  phrasing_ops: 2
  slug: orion-advisor-solutions-security-loginentities-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Security/PartnerAppAdvisors API from Orion Advisor Solutions — 5 operation(s) for security/partnerappadvisors.
  name: Orion Advisor Solutions Security/Partner App Advisors API
  phrasing_intents:
  - id: PartnerAppAdvisors_CreateAsync
    intent: Create a partner app advisor
    question: How do I create a partner app advisor for an AL client?
  - id: PartnerAppAdvisors_UpdateAsync
    intent: Update a partner app advisor
    question: How do I change the service credentials of an existing partner app advisor?
  - id: PartnerAppAdvisors_GetByPartnerAppIdAndAlClientId
    intent: Get a partner app advisor
    question: Which AL client is a partner app advisor assigned to?
  - id: PartnerAppAdvisors_GetClientAccessByPartnerIdAsync
    intent: List AL clients a partner can access
    question: Which AL clients is a partner allowed to access?
  - id: PartnerAppAdvisors_GetPartnerAccessByAlCientIdAsync
    intent: List partners an AL client can access
    question: Which partner apps can an AL client access?
  phrasing_ops: 5
  slug: orion-advisor-solutions-security-partnerappadvisors-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Security/PartnerApps API from Orion Advisor Solutions — 10 operation(s) for security/partnerapps.
  name: Orion Advisor Solutions Security/Partner Apps API
  phrasing_intents:
  - id: PartnerApps_Get
    intent: List partner apps I have access to
    question: Which partner apps can I access in Orion?
  - id: PartnerApps_CreatePartnerapp
    intent: Create a partner app
    question: How do I register a new partner app?
  - id: PartnerApps_UpdateEntityAsync
    intent: Update a partner app
    question: How do I change the redirect URL or scopes of an existing partner app?
  - id: PartnerApps_GetByKeyAsync
    intent: Get a partner app's full details
    question: What are the full details of a partner app by its key?
  - id: PartnerApps_GetSimpleByKeyAsync
    intent: Get a partner app's simple details
    question: Can I get just the name and status of a partner app?
  - id: PartnerApps_GetSimplePlusByKeyAsync
    intent: Get a partner app with simple+ details
    question: Is there a simple+ view of a partner app that includes more than the simple version?
  - id: PartnerApps_UpdateTermsOfServiceAsync
    intent: Accept terms of service for a partner app
    question: How do I record that I accepted the terms of service for a partner app?
  - id: PartnerApps_GetPartnerapp
    intent: Get a partner app by its ID
    question: Can I fetch a partner app using its partner app ID?
  phrasing_ops: 13
  slug: orion-advisor-solutions-security-partnerapps-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Security/Privileges API from Orion Advisor Solutions — 8 operation(s) for security/privileges.
  name: Orion Advisor Solutions Security/Privileges API
  phrasing_intents:
  - id: Privileges_GetPrivileges
    intent: List security privileges
    question: Which security privileges exist in Orion Advisor Solutions?
  - id: Privileges_CreatePrivlegeAsync
    intent: Create a security privilege
    question: How do I create a new security privilege for certain login entities?
  - id: Privileges_GetByCodeAsync
    intent: Get a security privilege by code
    question: What are the details of the privilege with a given code?
  - id: Privileges_UpdatePrivlegeAsync
    intent: Update a security privilege
    question: How do I change the description or allowed access of an existing privilege?
  - id: Privileges_GetByCodeWithFirmRoles
    intent: Get a privilege and the roles that use it
    question: Which roles are assigned the privilege with a given code?
  - id: Privileges_GetPrivilege
    intent: Get a security privilege by key
    question: How do I fetch one privilege by its key?
  - id: Privileges_GetPrivilegeAllowedEntitiesHistory
    intent: Get a privilege's allowed entities history
    question: Who has been granted a privilege over time?
  - id: Privileges_GetPrivilegeHistory
    intent: Get a privilege's change history
    question: What changes have been made to a privilege over time?
  phrasing_ops: 10
  slug: orion-advisor-solutions-security-privileges-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Security/Profiles API from Orion Advisor Solutions — 3 operation(s) for security/profiles.
  name: Orion Advisor Solutions Security/Profiles API
  phrasing_intents:
  - id: Profiles_GetAsync
    intent: List security profiles
    question: Which security profiles can the current user see?
  - id: Profiles_SearchAsync
    intent: Search security profiles
    question: How do I find a security profile by username, user ID or entity name?
  - id: Profiles_GetV1SecurityProfilesSearchBySearch
    intent: Search profiles by path search term
    question: Is there a path-based search for security profiles?
  phrasing_ops: 3
  slug: orion-advisor-solutions-security-profiles-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Security/Rights API from Orion Advisor Solutions — 4 operation(s) for security/rights.
  name: Orion Advisor Solutions Security/Rights API
  phrasing_intents:
  - id: ObsoleteRights_GetRights
    intent: List the rights my user has
    question: Which security rights does the logged-in user hold?
  - id: ObsoleteRights_GetRight
    intent: Get one right by its code
    question: What does a particular security right code grant me?
  - id: ObsoleteRights_GetGroups
    intent: List the security groups my user has access to
    question: Which security groups can the logged-in user access?
  - id: ObsoleteRights_GetRightsByObjectTypeCode
    intent: List rights for an object type
    question: Which rights does my user have for a given object type?
  phrasing_ops: 4
  slug: orion-advisor-solutions-security-rights-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Security/Roles API from Orion Advisor Solutions — 8 operation(s) for security/roles.
  name: Orion Advisor Solutions Security/Roles API
  phrasing_intents:
  - id: Roles_GetRoles
    intent: List security roles
    question: Which security roles exist in Orion Advisor Solutions?
  - id: Roles_UpdateRoles
    intent: Update security roles in bulk
    question: How do I bulk update several security roles at once?
  - id: Roles_AddRole
    intent: Create a security role
    question: How do I create a new security role?
  - id: Roles_GetRoleByKey
    intent: Get a security role by key
    question: What privileges does a role with a given key have?
  - id: Roles_UpdateRole
    intent: Update a security role
    question: How do I change the privileges of an existing role?
  - id: Roles_DeleteRole
    intent: Delete a security role
    question: How do I delete a security role?
  - id: Roles_AssignUsersAsync
    intent: Assign users to a role asynchronously
    question: How do I assign users to a role without waiting?
  - id: Roles_GetUsersForRole
    intent: List users assigned to a role
    question: Who has a given security role?
  phrasing_ops: 12
  slug: orion-advisor-solutions-security-roles-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Security/Token API from Orion Advisor Solutions — 4 operation(s) for security/token.
  name: Orion Advisor Solutions Security/Token API
  phrasing_intents:
  - id: Token_GetTokenAsync
    intent: Get a security token
    question: How do I get a security token for Orion Advisor Solutions?
  - id: Token_GetTokenForOAuthAsync
    intent: Get an OAuth security token
    question: How do I exchange an OAuth authorization code for a security token?
  - id: Token_Delete
    intent: Delete the security token
    question: How do I revoke my current security token?
  - id: Token_CheckPasswordAsync
    intent: Check if a password is compromised
    question: Is this password known to be compromised?
  - id: Token_GetElementTokenAsync
    intent: Get an element security token
    question: How do I get an element token for a connected account?
  - id: Token_SendTwoFactorCode
    intent: Send a two-factor registration code
    question: How do I send a two-factor code to a user's email or SMS?
  phrasing_ops: 6
  slug: orion-advisor-solutions-security-token-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Security/Users API from Orion Advisor Solutions — 16 operation(s) for security/users.
  name: Orion Advisor Solutions Security/Users API
  phrasing_intents:
  - id: Users_GetUsersForEntity
    intent: List users in an entity
    question: Which users exist in a particular Orion entity?
  - id: Users_CreateUserAsync
    intent: Create a user
    question: How do I add a new user to Orion?
  - id: Users_NewUser
    intent: Get a blank user template
    question: What does a new user record look like before I fill it in?
  - id: Users_GetAvailableContactTypesForEntity
    intent: List contact types for an entity
    question: Which contact types can users have in an entity?
  - id: Users_GetUser
    intent: Get a user
    question: How do I look up one user by key?
  - id: Users_UpdateUserAsync
    intent: Update a user
    question: How do I change a user's phone number or job title?
  - id: Users_DeleteUserAsync
    intent: Delete a user
    question: How do I remove a user from Orion?
  - id: Users_ResetUserPassword
    intent: Reset a user's password
    question: How do I force a user to change their password on next login?
  phrasing_ops: 21
  slug: orion-advisor-solutions-security-users-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Security/ValidateImport API from Orion Advisor Solutions — 1 operation(s) for security/validateimport.
  name: Orion Advisor Solutions Security/Validate Import API
  phrasing_intents:
  - id: SecurityValidateImportUsers_ProcessFileAsync
    intent: Validate a user import file
    question: Can Orion check a CSV of users for security issues before importing?
  phrasing_ops: 1
  slug: orion-advisor-solutions-security-validateimport-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Settings/Apps API from Orion Advisor Solutions — 9 operation(s) for settings/apps.
  name: Orion Advisor Solutions Settings/Apps API
  phrasing_intents:
  - id: Apps_Get
    intent: List apps the user can access
    question: Which apps does the logged-in user have access to?
  - id: Apps_CreateApp
    intent: Create a new app
    question: How do I register a new app with Orion Advisor Solutions?
  - id: Apps_GetV1SettingsAppsByAppCode
    intent: Get an app by its code
    question: What are the details of the app with a given app code?
  - id: Apps_UpdateApp
    intent: Update an existing app
    question: How do I change an app's route URL or security code?
  - id: Apps_DeleteApp
    intent: Delete an app
    question: How do I remove an app I no longer use?
  - id: AppOptions_GetOptions
    intent: List an app's options
    question: What options are configured for an app?
  - id: AppOptions_UpdateList
    intent: Update an app's option list
    question: How do I save a batch of new app options?
  - id: AppOptions_GetByOptionName
    intent: Get one app option
    question: What value does a specific app option hold?
  phrasing_ops: 16
  slug: orion-advisor-solutions-settings-apps-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Settings/CustomSettings API from Orion Advisor Solutions — 4 operation(s) for settings/customsettings.
  name: Orion Advisor Solutions Settings/Custom Settings API
  phrasing_intents:
  - id: CustomSettings_GetAsync
    intent: List custom settings
    question: Which custom settings can I see?
  - id: CustomSettings_UpdateAsync
    intent: Update custom settings
    question: How do I change a custom setting?
  - id: CustomSettings_GetByPromptAsync
    intent: Get a custom setting by prompt name
    question: What is the value of a custom setting with a given prompt name?
  - id: CustomSettings_PutV1SettingsCustomSettingsByPromptName
    intent: Update a custom setting by prompt name
    question: How do I change the value of a custom setting?
  - id: CustomSettings_GetImageAsync
    intent: Get an image custom setting
    question: Can I download the image behind a custom setting?
  - id: CustomSettings_ResetAsync
    intent: Reset a custom setting
    question: How do I reset a custom setting to its default?
  phrasing_ops: 6
  slug: orion-advisor-solutions-settings-customsettings-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Settings/Database API from Orion Advisor Solutions — 6 operation(s) for settings/database.
  name: Orion Advisor Solutions Settings/Database API
  phrasing_intents:
  - id: DatabaseEntityOptions_GetAsync
    intent: List database entity options
    question: What entity options are available in the database settings?
  - id: DatabaseEntityOptions_GetV1SettingsDatabaseEntityOptionsByUserDefineDefinitionId
    intent: Get a database entity option by definition ID
    question: How do I fetch one database entity option by its user-defined definition ID?
  - id: DatabaseEntityOptions_GetCategoriesAsync
    intent: List categories of database entity options
    question: Which categories group the database entity options?
  - id: DatabaseEntityOptions_GetByCategoryAsync
    intent: List database entity options in a category
    question: Which entity options belong to a particular category?
  - id: DatabaseEntityOptions_GetByCodeAsync
    intent: Get a database entity option by code
    question: How do I look up a database entity option by its code?
  - id: DatabaseEntityOptions_GetByNameAsync
    intent: Get a database entity option by name
    question: Can I fetch a database entity option by its name?
  phrasing_ops: 6
  slug: orion-advisor-solutions-settings-database-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Settings/EntityOptions API from Orion Advisor Solutions — 15 operation(s) for settings/entityoptions.
  name: Orion Advisor Solutions Settings/Entity Options API
  phrasing_intents:
  - id: EntityEntityOptions_UpdateEntityOptionsAsync
    intent: Update entity option values
    question: How do I change the entity-level options for a setting?
  - id: EntityEntityOptions_GetAsync
    intent: List entity options for an entity
    question: Which entity options are available to the logged-in user for a given entity?
  - id: EntityEntityOptions_GetEntityOptionValueAsync
    intent: Get one entity option's value
    question: What value is set for a specific entity option code?
  - id: EntityEntityOptions_UpdateEntityOptionValueAsync
    intent: Set one entity option's value
    question: How do I change the value of a single entity option?
  - id: EntityEntityOptions_GetV1SettingsEntityOptionsByEntityByEntityIdByUserDefineDefinitionId
    intent: Get an entity option by user-defined definition ID
    question: Can I fetch an entity option by its user-defined definition ID?
  - id: EntityEntityOptions_DeleteAsync
    intent: Delete a user-defined entity option value
    question: How do I remove a user-defined entity option value?
  - id: EntityEntityOptions_GetCategoriesAsync
    intent: List categories of entity options
    question: What categories group the entity options for a level?
  - id: EntityEntityOptions_GetByCategoryAsync
    intent: List entity options in a category
    question: Which entity options belong to a particular category?
  phrasing_ops: 21
  slug: orion-advisor-solutions-settings-entityoptions-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Settings/Options API from Orion Advisor Solutions — 2 operation(s) for settings/options.
  name: Orion Advisor Solutions Settings/Options API
  phrasing_intents:
  - id: Options_Get
    intent: List user-accessible settings options
    question: Which settings options can the logged-in user access?
  - id: Options_GetByFieldName
    intent: Get one settings option by name
    question: What value is set for a particular option name?
  - id: Options_UpdateOption
    intent: Update a settings option
    question: How do I change the value of an existing option?
  phrasing_ops: 3
  slug: orion-advisor-solutions-settings-options-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Settings/Owner API from Orion Advisor Solutions — 3 operation(s) for settings/owner.
  name: Orion Advisor Solutions Settings/Owner API
  phrasing_intents:
  - id: Owners_GetAsync
    intent: Get the owner profile
    question: Who owns this Orion Connect account?
  - id: Owners_UpdateOwnerAsync
    intent: Update the firm owner's settings
    question: How do I change the owner's name or address?
  - id: Owners_GetOwnerCodeAsync
    intent: Get the owner code
    question: What is the owner code for reporting?
  - id: Owners_GetImageAsync
    intent: Get the owner report image
    question: Is there a report image for the owner?
  phrasing_ops: 4
  slug: orion-advisor-solutions-settings-owner-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Settings/UserDefinedFields API from Orion Advisor Solutions — 14 operation(s) for settings/userdefinedfields.
  name: Orion Advisor Solutions Settings/User Defined Fields API
  phrasing_intents:
  - id: EntityUserDefinedFields_UpdateEntityOptions
    intent: Update user-defined fields on an entity
    question: Can I change the user-defined fields set on a contact or account?
  - id: EntityUserDefinedFields_Get
    intent: Get user defined field options for an entity
    question: What user defined field values does a contact have?
  - id: EntityUserDefinedFields_GetV1SettingsUserDefinedFieldsByEntityByEntityIdByKey
    intent: Get a user defined field by key
    question: How do I fetch a single user defined field by its key?
  - id: EntityUserDefinedFields_GetCategories
    intent: List categories of user defined fields
    question: Which categories exist for a contact's user defined fields?
  - id: EntityUserDefinedFields_GetByCategory
    intent: List user defined fields in a category
    question: What user defined fields belong to a particular category?
  - id: EntityUserDefinedFields_GetByCode
    intent: Get an entity's user-defined field by code
    question: What user-defined value does an account or contact currently have for a given field code?
  - id: EntityUserDefinedFields_GetByName
    intent: Get an entity's user-defined field by name
    question: Can I fetch an account's user-defined field by name?
  - id: EntityUserDefinedFields_GetAssignedByCode
    intent: List assigned user-defined options by field code
    question: Which user-defined options on an entity type use a certain field code and are assigned to me?
  phrasing_ops: 19
  slug: orion-advisor-solutions-settings-userdefinedfields-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Settings/UserDefinedTimeFields API from Orion Advisor Solutions — 12 operation(s) for settings/userdefinedtimefields.
  name: Orion Advisor Solutions Settings/User Defined Time Fields API
  phrasing_intents:
  - id: EntityUserDefinedTimeFields_UpdateEntityOptions
    intent: Update user defined time fields for an entity
    question: Can I change the user defined time fields for an entity type?
  - id: EntityUserDefinedTimeFields_Get
    intent: List user defined time fields for an entity
    question: What user defined time fields are set on a record?
  - id: EntityUserDefinedTimeFields_GetV1SettingsUserDefinedTimeFieldsByEntityByEntityIdByKey
    intent: Look up a user defined time field by its key
    question: Can I fetch a single time field on a record using its key?
  - id: EntityUserDefinedTimeFields_GetCategories
    intent: List categories of user-defined time fields
    question: Which categories group the user-defined time fields on an entity?
  - id: EntityUserDefinedTimeFields_GetByCategory
    intent: List user-defined time fields in a category
    question: Which time fields belong to a particular category on an entity?
  - id: EntityUserDefinedTimeFields_GetByCode
    intent: Get a user-defined time field by code
    question: Can I fetch a time field by its code?
  - id: EntityUserDefinedTimeFields_GetByName
    intent: Look up a user defined time field by its name
    question: Is there a lookup that finds one user defined time field by its name on a specific record?
  - id: EntityUserDefinedTimeFields_GetAssignedByCode
    intent: List user-defined time fields by code
    question: Which user-defined time fields exist with a given code?
  phrasing_ops: 14
  slug: orion-advisor-solutions-settings-userdefinedtimefields-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Settings/UserOptions API from Orion Advisor Solutions — 2 operation(s) for settings/useroptions.
  name: Orion Advisor Solutions Settings/User Options API
  phrasing_intents:
  - id: UserOptions_Get
    intent: List my user options
    question: Which user options can I access?
  - id: UserOptions_GetByOptionName
    intent: Get a user option by name
    question: What is the value of a specific user option?
  - id: UserOptions_UpsertEntity
    intent: Set a user option
    question: How do I change a user option's value?
  - id: UserOptions_Delete
    intent: Delete a user option
    question: How do I remove a user option?
  phrasing_ops: 4
  slug: orion-advisor-solutions-settings-useroptions-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Settings/Views API from Orion Advisor Solutions — 7 operation(s) for settings/views.
  name: Orion Advisor Solutions Settings/Views API
  phrasing_intents:
  - id: Views_CreateViewAsync
    intent: Create a saved view for a page
    question: How do I save a custom view of a page for my own use?
  - id: Views_GetViewsAsync
    intent: List saved views for a page and grid type
    question: Which saved views exist for a page in the grid type I use?
  - id: Views_GetViewAsync
    intent: Get one saved view
    question: How do I fetch a single saved view by its key?
  - id: Views_UpdateViewAsync
    intent: Update a saved view
    question: How do I change the filters on a saved view?
  - id: Views_DeleteViewAsync
    intent: Delete a saved view
    question: How do I remove a saved view I no longer use?
  - id: Views_RemoveAsDefaultViewAsync
    intent: Stop a view from being my default
    question: How do I stop a saved view from being my default view?
  - id: Views_UpdateAsDefaultViewAsync
    intent: Make a view my default
    question: How do I make one of my saved views my default view?
  - id: Views_ConvertViewsAsync
    intent: Convert views to the agGrid format
    question: How do I convert all my saved views to the agGrid format?
  phrasing_ops: 9
  slug: orion-advisor-solutions-settings-views-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Settings/WebAcknowledgements API from Orion Advisor Solutions — 4 operation(s) for settings/webacknowledgements.
  name: Orion Advisor Solutions Settings/Web Acknowledgements API
  phrasing_intents:
  - id: WebAcknowledgements_GetAll
    intent: List web acknowledgement banners
    question: Which web acknowledgement banners are configured for my user?
  - id: WebAcknowledgements_UpdateItems
    intent: Update many web acknowledgements at once
    question: Can I change several web acknowledgement banners in one request?
  - id: WebAcknowledgements_CreateWebAcknowledgement
    intent: Create a web acknowledgement banner
    question: How do I add a new web acknowledgement banner for users to accept?
  - id: WebAcknowledgements_GetItemByKey
    intent: Get one web acknowledgement banner
    question: What text and buttons does a specific web acknowledgement banner show?
  - id: WebAcknowledgements_UpdateWebAcknowledgement
    intent: Update one web acknowledgement banner
    question: Can I change the text or buttons on an existing web acknowledgement banner?
  - id: WebAcknowledgements_DeleteItem
    intent: Delete a web acknowledgement banner
    question: How do I remove a web acknowledgement banner?
  - id: WebAcknowledgements_RespondToWebAcknowledgement
    intent: Record a user's response to a web acknowledgement
    question: How do I log that a user accepted a web acknowledgement banner?
  - id: WebAcknowledgements_GetResponsesForItem
    intent: List responses to a web acknowledgement
    question: Who has accepted or rejected a particular web acknowledgement banner?
  phrasing_ops: 8
  slug: orion-advisor-solutions-settings-webacknowledgements-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Settings/WebOptions API from Orion Advisor Solutions — 2 operation(s) for settings/weboptions.
  name: Orion Advisor Solutions Settings/Web Options API
  phrasing_intents:
  - id: WebOptions_Get
    intent: List web options
    question: Which web options are available to me?
  - id: WebOptions_UpdateWebOption
    intent: Update a web option
    question: How do I change the value of an existing web option?
  - id: WebOptions_CreateWebOption
    intent: Create a web option
    question: How do I add a new web option?
  - id: WebOptions_GetByOptionName
    intent: Get a web option by name
    question: What value does a particular web option have?
  - id: WebOptions_Delete
    intent: Delete a web option
    question: How do I remove a web option?
  phrasing_ops: 5
  slug: orion-advisor-solutions-settings-weboptions-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Setup API from Orion Advisor Solutions — 1 operation(s) for setup.
  name: Orion Advisor Solutions Setup API
  phrasing_intents:
  - id: Supernova_SetupService
    intent: Set up a product for Supernova
    question: How do I set up a product for Supernova?
  phrasing_ops: 1
  slug: orion-advisor-solutions-setup-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Status/Hangfire API from Orion Advisor Solutions — 2 operation(s) for status/hangfire.
  name: Orion Advisor Solutions Status/Hangfire API
  phrasing_intents:
  - id: Status_GetHangfireStatus
    intent: Check Hangfire server status
    question: Is the Hangfire server up and running?
  - id: Status_JobsOnInactiveServers
    intent: List jobs on inactive Hangfire servers
    question: Which jobs are still running on Hangfire servers that are no longer active?
  phrasing_ops: 2
  slug: orion-advisor-solutions-status-hangfire-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Theoretical/InflationRates API from Orion Advisor Solutions — 2 operation(s) for theoretical/inflationrates.
  name: Orion Advisor Solutions Theoretical/Inflation Rates API
  phrasing_intents:
  - id: InflationRates_Get
    intent: List theoretical inflation rates
    question: Which theoretical inflation rates can I see?
  - id: InflationRates_Create
    intent: Create a theoretical inflation rate
    question: How do I add a theoretical inflation rate?
  - id: InflationRates_GetByKey
    intent: Get a theoretical inflation rate
    question: What inflation rate is stored under a given key?
  - id: InflationRates_Update
    intent: Update a theoretical inflation rate
    question: How do I change an existing theoretical inflation rate?
  - id: InflationRates_Delete
    intent: Delete a theoretical inflation rate
    question: How do I remove a theoretical inflation rate?
  phrasing_ops: 5
  slug: orion-advisor-solutions-theoretical-inflationrates-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/AccountTradeInfo API from Orion Advisor Solutions — 1 operation(s) for trading/accounttradeinfo.
  name: Orion Advisor Solutions Trading/Account Trade Info API
  phrasing_intents:
  - id: Trading_GetAccountTradeInfo
    intent: Get an account's trade info
    question: What trade information is available for a brokerage account?
  phrasing_ops: 1
  slug: orion-advisor-solutions-trading-accounttradeinfo-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/Confirm API from Orion Advisor Solutions — 6 operation(s) for trading/confirm.
  name: Orion Advisor Solutions Trading/Confirm API
  phrasing_intents:
  - id: TradeConfirmations_GetAll
    intent: List trade confirmations
    question: What trade confirmations have been sent for a client?
  - id: TradeConfirmations_GetItemByKey
    intent: Get a trade confirmation by key
    question: How do I fetch one trade confirmation when I have its key?
  - id: TradeConfirmations_GetItemDetailsByKey
    intent: Get parsed details of a trade confirmation
    question: Can I get the parsed XML details of a trade confirmation?
  - id: TradeConfirmations_GetItemForAccountConfirmDateAndType
    intent: Get a trade confirmation for an account
    question: Which confirmations have been sent to a particular account?
  - id: TradeConfirmations_GetItemForClientAndConfirmDate
    intent: Get a client's trade confirmations for a date
    question: What trade confirmations were sent to a client on a given date?
  - id: TradeConfirmations_GetAllDates
    intent: List trade confirmation dates
    question: Which dates have trade confirmations been sent?
  phrasing_ops: 6
  slug: orion-advisor-solutions-trading-confirm-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/ContributionCodeExts API from Orion Advisor Solutions — 2 operation(s) for trading/contributioncodeexts.
  name: Orion Advisor Solutions Trading/Contribution Code Exts API
  phrasing_intents:
  - id: ContributionCodes_GetContributionCodeExts
    intent: List contribution code extensions
    question: Which contribution code extensions can I see on Orion?
  - id: ContributionCodes_GetContributionCodeExtsSimple
    intent: List simple contribution code extensions
    question: Can I get a simpler list of contribution code extensions?
  phrasing_ops: 2
  slug: orion-advisor-solutions-trading-contributioncodeexts-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/ContributionCodes API from Orion Advisor Solutions — 1 operation(s) for trading/contributioncodes.
  name: Orion Advisor Solutions Trading/Contribution Codes API
  phrasing_intents:
  - id: ContributionCodes_GetContributionCodesSimple
    intent: List contribution codes
    question: Which contribution codes can I use for trading?
  phrasing_ops: 1
  slug: orion-advisor-solutions-trading-contributioncodes-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/Contributions API from Orion Advisor Solutions — 1 operation(s) for trading/contributions.
  name: Orion Advisor Solutions Trading/Contributions API
  phrasing_intents:
  - id: Trading_CalcAndSaveContributionsAsync
    intent: Calculate and save contributions
    question: How do I save a client's contributions to the trading account?
  phrasing_ops: 1
  slug: orion-advisor-solutions-trading-contributions-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/ConvexRebalanceAccount API from Orion Advisor Solutions — 3 operation(s) for trading/convexrebalanceaccount.
  name: Orion Advisor Solutions Trading/Convex Rebalance Account API
  phrasing_intents:
  - id: ConvexRebalanceAccount_Get
    intent: List convex rebalance accounts
    question: Which accounts use convex rebalancing?
  - id: ConvexRebalanceAccount_GetByKey
    intent: Get a convex rebalance account
    question: What is the current floor and risk of one convex rebalance account?
  - id: ConvexRebalanceAccount_UpdateEntity
    intent: Update a convex rebalance account
    question: Can I change the cushion percent on a convex rebalance account?
  - id: ConvexRebalanceAccount_ConvexRecalculateAccounts
    intent: Recalculate convex rebalance accounts
    question: Can I recalculate the convex rebalance for one account?
  phrasing_ops: 4
  slug: orion-advisor-solutions-trading-convexrebalanceaccount-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/DistributionCodes API from Orion Advisor Solutions — 4 operation(s) for trading/distributioncodes.
  name: Orion Advisor Solutions Trading/Distribution Codes API
  phrasing_intents:
  - id: DistributionCodes_Get
    intent: List distribution codes
    question: What distribution codes are available for trading?
  - id: DistributionCodes_GetSimpleByKey
    intent: Get a simple distribution code by key
    question: Can I get a single distribution code by its key?
  - id: DistributionCodes_GetSimple
    intent: List my accessible distribution codes
    question: Which distribution codes can I access?
  - id: DistributionCodes_GetTransDesc
    intent: List distribution codes by qualification
    question: Can I list only qualified distribution codes?
  phrasing_ops: 4
  slug: orion-advisor-solutions-trading-distributioncodes-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/ExecutionLogs API from Orion Advisor Solutions — 3 operation(s) for trading/executionlogs.
  name: Orion Advisor Solutions Trading/Execution Logs API
  phrasing_intents:
  - id: TradeExecutionLogs_GetTradeExecutionLogs
    intent: Get trade execution logs for a date
    question: What trades were executed on a given date?
  - id: TradeExecutionLogSchedules_GetScheduledJobs
    intent: List scheduled execution log jobs
    question: Which scheduled jobs are set up for execution logs?
  - id: TradeExecutionLogSchedules_UpdateScheduledJobs
    intent: Update the status of execution log jobs
    question: How do I change the queue status of execution log jobs?
  phrasing_ops: 3
  slug: orion-advisor-solutions-trading-executionlogs-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/FixBatches API from Orion Advisor Solutions — 1 operation(s) for trading/fixbatches.
  name: Orion Advisor Solutions Trading/Fix Batches API
  phrasing_intents:
  - id: FixBatch_GetBlocks
    intent: List FIX block orders in a FIX batch
    question: What FIX block orders are in a FIX batch?
  phrasing_ops: 1
  slug: orion-advisor-solutions-trading-fixbatches-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/FixBlockOrders API from Orion Advisor Solutions — 17 operation(s) for trading/fixblockorders.
  name: Orion Advisor Solutions Trading/Fix Block Orders API
  phrasing_intents:
  - id: FixBlockOrders_Get
    intent: List my FIX block orders
    question: Which FIX block orders have I placed?
  - id: FixBlockOrders_CreateEntity
    intent: Create a FIX block order
    question: How do I send a large block of shares to the exchange as one FIX order?
  - id: FixBlockOrdersFees_Get
    intent: Get the fees for a block order
    question: What commission and tax fees were charged on a block order?
  - id: FixBlockOrdersFees_PutUpdateEntity
    intent: Update a block order's fees
    question: How do I correct the commission charged on a block order?
  - id: FixBlockOrders_GetFixLogsAsync
    intent: Get FIX log messages for a block
    question: Where can I see the FIX messages sent for a block order?
  - id: FixBlockOrders_GetOrdersForBlock
    intent: List orders in a block
    question: Which individual orders make up a FIX block?
  - id: FixBlockOrders_GetTransactionsForBlock
    intent: List transactions in a block
    question: Which trades settled as part of a FIX block?
  - id: FixBlockOrders_GetV1TradingFixBlockOrdersByKey
    intent: Get a FIX block order by key
    question: How do I look up one FIX block order by its key?
  phrasing_ops: 21
  slug: orion-advisor-solutions-trading-fixblockorders-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/GenerateTrades API from Orion Advisor Solutions — 3 operation(s) for trading/generatetrades.
  name: Orion Advisor Solutions Trading/Generate Trades API
  phrasing_intents:
  - id: Trading_GenerateTradesAsync
    intent: Generate trades from a trade definition
    question: How do I create trade instructions from a custom trade definition?
  - id: Trading_GenerateTradesBuyAsync
    intent: Buy securities from cash
    question: How do I buy securities from cash?
  - id: Trading_GenerateTradesSellAsync
    intent: Sell securities to cash
    question: How do I sell securities to cash?
  phrasing_ops: 3
  slug: orion-advisor-solutions-trading-generatetrades-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/GlobalTradeCount API from Orion Advisor Solutions — 1 operation(s) for trading/globaltradecount.
  name: Orion Advisor Solutions Trading/Global Trade Count API
  phrasing_intents:
  - id: Trading_PostGetGlobalTradeCount
    intent: Count the user's global trades
    question: How many global trades does the logged-in user have access to?
  phrasing_ops: 1
  slug: orion-advisor-solutions-trading-globaltradecount-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/Instances API from Orion Advisor Solutions — 14 operation(s) for trading/instances.
  name: Orion Advisor Solutions Trading/Instances API
  phrasing_intents:
  - id: TradeRequestInstances_Get
    intent: List trade request instances
    question: Which trade request instances have I been given access to?
  - id: TradeRequestInstances_GetRepCodeInstances
    intent: Get rep code instances for an entity
    question: What rep code instances exist for a particular entity?
  - id: TradeRequestInstances_GetByKey
    intent: Get a trade request instance by key
    question: How do I fetch one trade request instance when I know its key?
  - id: TradeRequestInstances_GetOrdersAsync
    intent: List orders under a trade request instance
    question: Which orders fall under a given trade request instance?
  - id: TradeRequestInstances_ActionCancel
    intent: Cancel a trade request instance
    question: How do I cancel a trade request instance?
  - id: TradeRequestInstances_CreateBlocksAsync
    intent: Create blocks for trade request instances
    question: Can I create blocks for trade request instances in the background?
  - id: TradeRequestInstances_CreateFeeInstance
    intent: Create a fee instance for trade request instances
    question: How do I create a fee instance for a trade request instance?
  - id: TradeRequestInstances_ActionDelete
    intent: Delete a trade request instance
    question: How do I delete a trade request instance?
  phrasing_ops: 14
  slug: orion-advisor-solutions-trading-instances-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/ModelAggs API from Orion Advisor Solutions — 28 operation(s) for trading/modelaggs.
  name: Orion Advisor Solutions Trading/Model Aggs API
  phrasing_intents:
  - id: ModelAggs_GetAsync
    intent: List model aggregates
    question: Which model aggregates can I see?
  - id: ModelAggs_CreateEntityAsync
    intent: Create a model aggregate
    question: How do I create a model aggregate?
  - id: ModelAggs_GetByKeyAsync
    intent: Get a model aggregate by key
    question: How do I look up one model aggregate by its key?
  - id: ModelAggs_UpdateAggregateModelAsync
    intent: Update a model aggregate's fee schedule
    question: How do I change the bill fee schedule of a model aggregate?
  - id: ModelAggs_DeleteAsync
    intent: Delete a model aggregate
    question: How do I delete a model aggregate?
  - id: ModelAggs_GetAllocationsForAccount
    intent: Get allocations for an account in a model aggregate
    question: What are the allocations of a specific account within a model aggregate?
  - id: ModelAggs_GetV1TradingModelAggsByKeyAccounts
    intent: List accounts in a model aggregate
    question: Which accounts belong to a given model aggregate?
  - id: ModelAggs_GetAllocationsForAggregateModel
    intent: Get allocations for a model aggregate
    question: What are the allocations of a model aggregate?
  phrasing_ops: 34
  slug: orion-advisor-solutions-trading-modelaggs-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/ModelAggTypes API from Orion Advisor Solutions — 1 operation(s) for trading/modelaggtypes.
  name: Orion Advisor Solutions Trading/Model Agg Types API
  phrasing_intents:
  - id: AggregateModelType_Get
    intent: List model aggregation types
    question: What model aggregation types are available for trading?
  phrasing_ops: 1
  slug: orion-advisor-solutions-trading-modelaggtypes-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/ModelAnalyzer API from Orion Advisor Solutions — 1 operation(s) for trading/modelanalyzer.
  name: Orion Advisor Solutions Trading/Model Analyzer API
  phrasing_intents:
  - id: ModelAnalyzer_GetByIdAsync
    intent: Get a model aggregation summary
    question: Can I see the model aggregation summary for a model aggregation ID?
  phrasing_ops: 1
  slug: orion-advisor-solutions-trading-modelanalyzer-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/ModelDetails API from Orion Advisor Solutions — 2 operation(s) for trading/modeldetails.
  name: Orion Advisor Solutions Trading/Model Details API
  phrasing_intents:
  - id: ModelDetails_GetDetails
    intent: Get stats for one community model
    question: How do I see the stats of a single community model?
  - id: ModelDetails_GetByListOfId
    intent: Get stats for a batch of community models
    question: What are the stats for the community strategist models available to my rep login?
  phrasing_ops: 2
  slug: orion-advisor-solutions-trading-modeldetails-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/Models API from Orion Advisor Solutions — 29 operation(s) for trading/models.
  name: Orion Advisor Solutions Trading/Models API
  phrasing_intents:
  - id: Models_Get
    intent: List trading models
    question: Which investment models can I see?
  - id: Models_CreateEntityAsync
    intent: Create a trading model
    question: How do I create a new model in Orion?
  - id: Models_GetEntityByKey
    intent: Get a trading model
    question: What are the details of one model?
  - id: Models_UpdateEntityAsync
    intent: Update a trading model
    question: How do I change a model's equity percentage?
  - id: Models_DeleteAsync
    intent: Delete a trading model
    question: How do I delete a model?
  - id: Models_RefreshDynamicModel
    intent: Refresh a dynamic model
    question: How do I refresh a dynamic model?
  - id: Models_GetModelRangesForModelId
    intent: Get a model's ranges
    question: What are the risk ranges on a model?
  - id: Models_DeleteModelsAsync
    intent: Delete multiple trading models in bulk
    question: How do I bulk delete trading models with the delete models action?
  phrasing_ops: 35
  slug: orion-advisor-solutions-trading-models-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/Orders API from Orion Advisor Solutions — 23 operation(s) for trading/orders.
  name: Orion Advisor Solutions Trading/Orders API
  phrasing_intents:
  - id: Orders_GetAsync
    intent: List my trading orders
    question: Which trades have I placed in Orion over a date range?
  - id: Orders_GetByKey
    intent: Get a trading order
    question: What are the details of one specific trade order?
  - id: Orders_UpdateEntityAsync
    intent: Save or edit a trading order
    question: How do I change the quantity or price on an existing trade order?
  - id: Orders_Delete
    intent: Delete a trading order
    question: Can I delete a trade order I no longer want?
  - id: Orders_GetAssetCostCustodianOnlyUnrealized
    intent: Get unrealized gain/loss on lots
    question: What is the unrealized gain or loss on the lots of an order?
  - id: Orders_GetRealtimePriceAsync
    intent: Get the price to use for an order
    question: What price should I use to fill a trade order right now?
  - id: Orders_SplitOrderByLots
    intent: Split an order by lots
    question: Can I split a trade order into separate lots?
  - id: Orders_ActionCalculateGainLossAsync
    intent: Calculate daily gain and loss
    question: How do I calculate the gain and loss on all trades for today?
  phrasing_ops: 25
  slug: orion-advisor-solutions-trading-orders-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/OutsideTrading API from Orion Advisor Solutions — 8 operation(s) for trading/outsidetrading.
  name: Orion Advisor Solutions Trading/Outside Trading API
  phrasing_intents:
  - id: OutsideTrading_GetAvailableCustodians
    intent: List custodians available for outside trading
    question: Which custodians can I trade outside of?
  - id: OutsideTrading_CreateAccountModelAndRebalanceAsync
    intent: Create a model and rebalance an outside trading account
    question: How do I rebalance an outside-traded account with new positions and allocations?
  - id: OutsideTrading_CreateAdditionalCustodians
    intent: Add new custodians to a household
    question: How do I add more custodians to a household for outside trading?
  - id: OutsideTrading_CreateClientAndCustodianAsync
    intent: Create a client and its custodians
    question: How do I create a new client and its custodians in one step?
  - id: OutsideTrading_OutsideTradingCreateTradeFilesAsync
    intent: Create trade files from orders
    question: How do I create trade files from a list of orders?
  - id: OutsideTrading_UpdateBlockAccountNumber
    intent: Update a block account number
    question: How do I change the block account number for a household?
  - id: OutsideTrading_ValidateAccountAsync
    intent: Validate an outside trading account
    question: Can I check that an account is valid before outside trading?
  - id: OutsideTrading_ValidateModelAsync
    intent: Validate an outside trading model
    question: Can I validate a trading model before using it for outside trading?
  phrasing_ops: 8
  slug: orion-advisor-solutions-trading-outsidetrading-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/Overlays API from Orion Advisor Solutions — 4 operation(s) for trading/overlays.
  name: Orion Advisor Solutions Trading/Overlays API
  phrasing_intents:
  - id: Overlays_GetAsync
    intent: List active overlay grids
    question: Which overlay grids are active and how many restrictions does each have?
  - id: Overlays_GetByKeyAsync
    intent: Get an overlay grid
    question: What restrictions does a specific overlay grid contain?
  - id: Overlays_UpdateAsync
    intent: Turn overlay restrictions on or off
    question: How do I stop an overlay from applying restrictions to trades?
  - id: OverlayRestrictions_GetAsync
    intent: List overlay restrictions
    question: What restrictions apply to a given overlay?
  - id: OverlayRestrictions_CreateAsync
    intent: Add a restriction to an overlay
    question: How do I block a specific entity from trading on an overlay?
  - id: OverlayRestrictions_GetByKeyAsync
    intent: Get an overlay restriction
    question: What entity and validation message does a specific overlay restriction carry?
  - id: OverlayRestrictions_UpdateAsync
    intent: Edit an overlay restriction
    question: Can I change the validation message on an existing overlay restriction?
  - id: OverlayRestrictions_DeleteAsync
    intent: Delete an overlay restriction
    question: How do I remove a restriction from an overlay?
  phrasing_ops: 8
  slug: orion-advisor-solutions-trading-overlays-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/PendAccounts API from Orion Advisor Solutions — 5 operation(s) for trading/pendaccounts.
  name: Orion Advisor Solutions Trading/Pend Accounts API
  phrasing_intents:
  - id: PendAccounts_Get
    intent: List pending accounts
    question: Which pending accounts can I see for a given trade date?
  - id: PendAccounts_CreatePendAccounts
    intent: Create trading pend accounts
    question: How do I create pend accounts for trading?
  - id: PendAccounts_CreateEntity
    intent: Create a pending account
    question: How do I create one pending account for a trade date?
  - id: PendAccounts_GetEntityByKey
    intent: Get a pending account by key
    question: How do I look up one pending account by its key?
  - id: PendAccounts_Delete
    intent: Delete pending accounts
    question: How do I delete pending accounts?
  - id: PendAccounts_GetListById
    intent: Get pending accounts by ID
    question: Can I fetch pending accounts using a list of IDs?
  - id: PendAccounts_PostV1TradingPendAccountsListId
    intent: Post pending accounts list by ID
    question: How do I post a pending accounts list using the /Id path?
  phrasing_ops: 7
  slug: orion-advisor-solutions-trading-pendaccounts-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/Ping API from Orion Advisor Solutions — 1 operation(s) for trading/ping.
  name: Orion Advisor Solutions Trading/Ping API
  phrasing_intents:
  - id: Trading_PingAsync
    intent: Ping the trading data service
    question: Is the Orion batch data service up?
  phrasing_ops: 1
  slug: orion-advisor-solutions-trading-ping-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/PingMany API from Orion Advisor Solutions — 1 operation(s) for trading/pingmany.
  name: Orion Advisor Solutions Trading/Ping Many API
  phrasing_intents:
  - id: Trading_PingManyAsync
    intent: Test access to the batch data service
    question: How do I check that the batch data service is reachable?
  phrasing_ops: 1
  slug: orion-advisor-solutions-trading-pingmany-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/Price API from Orion Advisor Solutions — 1 operation(s) for trading/price.
  name: Orion Advisor Solutions Trading/Price API
  phrasing_intents:
  - id: Price_OrionPriceServiceReviewPricesAsync
    intent: Review prices for a client asynchronously
    question: How do I review prices for an account without waiting for the result?
  phrasing_ops: 1
  slug: orion-advisor-solutions-trading-price-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/Products API from Orion Advisor Solutions — 6 operation(s) for trading/products.
  name: Orion Advisor Solutions Trading/Products API
  phrasing_intents:
  - id: TradingProducts_GetRealtimePriceAsync
    intent: Get the real-time price of a product
    question: What is the current price of a stock or fund by ticker?
  - id: TradingProducts_GetFundFamilyOverride
    intent: Get a fund family override setting
    question: What fund family override is set for a given key?
  - id: TradingProducts_SetFundFamilyOverride
    intent: Set fund family override settings
    question: How do I override the fund family for a product?
  - id: TradingProducts_GetRealtimePricesAsync
    intent: Get real-time prices for several products
    question: Can I fetch real-time prices for a list of products in one call?
  - id: TradingProducts_GetAsync
    intent: Search trading products
    question: Which mutual funds or stocks can I trade?
  - id: TradingProducts_GetV1TradingProductsSearchBySearch
    intent: Search trading products by ticker or name
    question: Can I search products by ticker and get the top results?
  phrasing_ops: 6
  slug: orion-advisor-solutions-trading-products-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/Queues API from Orion Advisor Solutions — 5 operation(s) for trading/queues.
  name: Orion Advisor Solutions Trading/Queues API
  phrasing_intents:
  - id: TradeQueues_GetAllItemsAsync
    intent: List trade queues
    question: Which trades are sitting in the trading queues right now?
  - id: TradeQueues_ActionHoldUntil
    intent: Hold trades until a date
    question: How do I hold trades in the queue until a specific date?
  - id: TradeQueues_RebalanceTradeQueueItemAsync
    intent: Rebalance a trade queue item
    question: How do I rebalance a single trade queue item?
  - id: TradeQueues_ActionReschedule
    intent: Reschedule trades in the queue
    question: How do I reschedule trades that are stuck in the queue?
  - id: TradeQueues_ActionStatusChange
    intent: Change the status of queued trades
    question: How do I change the status of trades in the queue?
  phrasing_ops: 5
  slug: orion-advisor-solutions-trading-queues-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/QUODD API from Orion Advisor Solutions — 4 operation(s) for trading/quodd.
  name: Orion Advisor Solutions Trading/QUODD API
  phrasing_intents:
  - id: Quodd_GetQuoddSetupPermissions
    intent: Check QUODD setup permissions
    question: Which Orion client IDs can access QUODD real-time pricing?
  - id: Quodd_AgreementStatusAsync
    intent: Check QUODD exchange agreement status
    question: Are my QUODD exchange agreements signed yet?
  - id: Quodd_SignExchangeAgreementsAsync
    intent: Sign an exchange agreement for QUODD
    question: Can my Orion client sign the QUODD exchange agreement?
  - id: Quodd_QuoddRegistrationAsync
    intent: Register or update QUODD user information
    question: How do I register a new user with QUODD?
  phrasing_ops: 4
  slug: orion-advisor-solutions-trading-quodd-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/RebalanceLog API from Orion Advisor Solutions — 3 operation(s) for trading/rebalancelog.
  name: Orion Advisor Solutions Trading/Rebalance Log API
  phrasing_intents:
  - id: RebalanceLogs_GetByKey
    intent: Get one rebalance log
    question: How do I see the details of a single rebalance log?
  - id: RebalanceLogs_GetByAccountId
    intent: List rebalance logs for an account
    question: Which rebalance logs exist for a given account?
  - id: RebalanceLogs_GetByInstanceId
    intent: List rebalance logs for an instance
    question: Which rebalance logs were run on a particular instance?
  phrasing_ops: 3
  slug: orion-advisor-solutions-trading-rebalancelog-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/Sleeve API from Orion Advisor Solutions — 40 operation(s) for trading/sleeve.
  name: Orion Advisor Solutions Trading/Sleeve API
  phrasing_intents:
  - id: SleeveAccounts_Get
    intent: List trading sleeves
    question: Which account sleeves can I see?
  - id: SleeveAccounts_ActionGetETLPreference
    intent: Get an account sleeve's ETL preference
    question: What ETL preference does a particular account sleeve have?
  - id: SleeveAccounts_ActionTransfer
    intent: Transfer an account sleeve (legacy)
    question: Is there an older endpoint for transferring an account sleeve?
  - id: SleeveAccounts_V2PartialETL
    intent: Extract an account sleeve partially (v2)
    question: Can I extract an account sleeve with the v2 partial ETL action?
  - id: SleeveAccounts_GetByKey
    intent: Get an account sleeve by key
    question: How do I look up one account sleeve by its key?
  - id: SleeveAccounts_GetHistoriesByKey
    intent: List an account sleeve's history
    question: What has changed on an account sleeve over time?
  - id: SleeveAccounts_ValidateAccountSleeve
    intent: Validate an account sleeve's values
    question: How do I check that the values on an account sleeve are valid before saving?
  - id: SleeveAccounts_GetAgingCashBalance
    intent: Find sleeves with aging cash
    question: Which contribution or distribution sleeves hold aging cash?
  phrasing_ops: 40
  slug: orion-advisor-solutions-trading-sleeve-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/SleeveStrategy API from Orion Advisor Solutions — 30 operation(s) for trading/sleevestrategy.
  name: Orion Advisor Solutions Trading/Sleeve Strategy API
  phrasing_intents:
  - id: SleeveStrategy_GetV1TradingSleeveStrategy
    intent: List sleeve strategies
    question: Which sleeve strategies exist in Orion?
  - id: SleeveStrategy_CreateEntityAsync
    intent: Create a sleeve strategy
    question: How do I set up a new sleeve strategy with Orion Advisor Solutions?
  - id: SleeveStrategy_GetByKeyAsync
    intent: Get a sleeve strategy
    question: What are the details of one sleeve strategy?
  - id: SleeveStrategy_UpdateSleeveStrategyAsync
    intent: Update a sleeve strategy
    question: How do I change the auto-rebalance frequency of a sleeve strategy?
  - id: SleeveStrategy_DeleteAsync
    intent: Delete a sleeve strategy
    question: How do I delete a sleeve strategy?
  - id: SleeveStrategy_PostV1TradingSleeveStrategyByKeyByBatchIdActionProcessRegistration
    intent: Process registration sleeves in bulk
    question: How do I update many registration sleeves to match a sleeve strategy at once?
  - id: SleeveStrategy_AssignAccountsToSleeveStrategyAsync
    intent: Assign accounts to a sleeve strategy
    question: How do I assign accounts to a sleeve strategy?
  - id: SleeveStrategy_ProcessSleeveStrategiesAsync
    intent: Rebalance or re-register sleeves in a strategy
    question: How do I rebalance sleeve registrations to match the strategy?
  phrasing_ops: 38
  slug: orion-advisor-solutions-trading-sleevestrategy-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/SleeveStrategyAggregate API from Orion Advisor Solutions — 13 operation(s) for trading/sleevestrategyaggregate.
  name: Orion Advisor Solutions Trading/Sleeve Strategy Aggregate API
  phrasing_intents:
  - id: SleeveStrategyAggregate_Get
    intent: List sleeve strategy aggregates
    question: Which sleeve strategy aggregates exist in Orion Advisor Solutions?
  - id: SleeveStrategyAggregate_CreateEntityAsync
    intent: Create a sleeve strategy aggregate
    question: How do I create a sleeve strategy aggregate from a list of sleeve details?
  - id: SleeveStrategyAggregate_GetByKeyAsync
    intent: Get a sleeve strategy aggregate
    question: What are the details of one sleeve strategy aggregate?
  - id: SleeveStrategyAggregate_UpdateSleeveStrategyAggregateAsync
    intent: Update a sleeve strategy aggregate
    question: How do I change the auto-rebalance settings of an existing sleeve aggregate?
  - id: SleeveStrategyAggregate_Delete
    intent: Delete a sleeve strategy aggregate
    question: How do I delete a sleeve strategy aggregate?
  - id: SleeveStrategyAggregate_ProcessSleeveStrategyAggregateAsync
    intent: Update assigned registrations on a sleeve aggregate
    question: How do I reassign registrations to a sleeve strategy aggregate?
  - id: SleeveStrategyAggregate_GetSleeveStrategyDetailHistoryByKey
    intent: Get sleeve detail change history
    question: What changes have been made to the sleeve details of an aggregate?
  - id: SleeveStrategyAggregate_GetSleeveStrategyHistoryByKey
    intent: Get sleeve aggregate change history
    question: What changes have been made to a sleeve strategy aggregate?
  phrasing_ops: 20
  slug: orion-advisor-solutions-trading-sleevestrategyaggregate-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/SleeveStrategyRiskType API from Orion Advisor Solutions — 2 operation(s) for trading/sleevestrategyrisktype.
  name: Orion Advisor Solutions Trading/Sleeve Strategy Risk Type API
  phrasing_intents:
  - id: SleeveStrategyRiskType_Get
    intent: List sleeve strategy risk types
    question: What sleeve strategy risk types are available?
  - id: SleeveStrategyRiskType_UpdateListRiskTypes
    intent: Replace the sleeve strategy risk type list
    question: How do I replace the entire list of sleeve strategy risk types?
  - id: SleeveStrategyRiskType_GetByKey
    intent: Get a sleeve strategy risk type
    question: What are the limits of one sleeve strategy risk type?
  - id: SleeveStrategyRiskType_UpdateRiskType
    intent: Update a sleeve strategy risk type
    question: How do I change the upper limit of a sleeve risk type?
  phrasing_ops: 4
  slug: orion-advisor-solutions-trading-sleevestrategyrisktype-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/SleeveUpdateQueue API from Orion Advisor Solutions — 5 operation(s) for trading/sleeveupdatequeue.
  name: Orion Advisor Solutions Trading/Sleeve Update Queue API
  phrasing_intents:
  - id: SleeveUpdateQueue_GetAsync
    intent: List sleeve update queue items
    question: Which sleeve update queue items are waiting to be processed?
  - id: SleeveUpdateQueue_CreateEntityAsync
    intent: Add sleeve update queue items
    question: How do I add a new sleeve update to the queue?
  - id: SleeveUpdateQueue_GetByKeyAsync
    intent: Get a sleeve update queue item
    question: What sleeves are in a particular sleeve update queue item?
  - id: SleeveUpdateQueue_ProcessAllApprovedAsync
    intent: Process all approved sleeve updates
    question: How do I run every approved sleeve update in the queue in one go?
  - id: SleeveUpdateQueue_UpdateAsync
    intent: Change one sleeve update's status
    question: How do I approve or reject a single sleeve update?
  - id: SleeveUpdateQueue_UpdateListAsync
    intent: Change several sleeve updates' status
    question: Can I approve or reject many sleeve updates at once?
  phrasing_ops: 6
  slug: orion-advisor-solutions-trading-sleeveupdatequeue-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/SummaryCount API from Orion Advisor Solutions — 1 operation(s) for trading/summarycount.
  name: Orion Advisor Solutions Trading/Summary Count API
  phrasing_intents:
  - id: Trading_GetSummaryCountAsync
    intent: Count open and pending trading items
    question: How many open orders, pending transactions and allocation orders do I have?
  phrasing_ops: 1
  slug: orion-advisor-solutions-trading-summarycount-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/Tactical API from Orion Advisor Solutions — 17 operation(s) for trading/tactical.
  name: Orion Advisor Solutions Trading/Tactical API
  phrasing_intents:
  - id: TradingTactical_UpdateTacticalAsync
    intent: Recalculate tactical trades for a trade type
    question: How do I recalculate tactical trades for a specific trade type?
  - id: TradingTactical_CreateTradeAsync
    intent: Create a tactical trade
    question: How do I create a tactical trade for a stock?
  - id: TradingTactical_UpdateTradeAndPostTradeValuesAsync
    intent: Recalculate tactical trade values for an account and product
    question: How do I recalculate tactical trade values for one product in an account?
  - id: TradingTactical_GetTacticalTradesByAccountKeyAsync
    intent: List tactical trades for an account
    question: What tactical trades are on a single account?
  - id: TradingTactical_GetTacticalTradesByAccountListAsync
    intent: List tactical trades for several accounts
    question: How do I get tactical trades for a list of account IDs?
  - id: TradingTactical_PostTacticalTradesByAccountListAsync
    intent: Get tactical trades for a list of accounts
    question: How do I see tactical trades for several accounts at once?
  - id: TradingTactical_Balance
    intent: Balance tactical rows in memory
    question: How do I balance tactical rows in memory?
  - id: TradingTactical_BuyProportionatelyAsync
    intent: Buy cash pro rata to the model
    question: How do I spend available cash proportionally across the model?
  phrasing_ops: 19
  slug: orion-advisor-solutions-trading-tactical-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/TradeBlockReasons API from Orion Advisor Solutions — 2 operation(s) for trading/tradeblockreasons.
  name: Orion Advisor Solutions Trading/Trade Block Reasons API
  phrasing_intents:
  - id: TradeBlockReason_UpdateTradeBlockReasonAsync
    intent: Update a trade block reason
    question: Can I change the name of a trade block reason?
  - id: TradeBlockReason_DeleteTradeBlockReasonAsync
    intent: Delete a trade block reason
    question: Can I delete a trade block reason?
  phrasing_ops: 2
  slug: orion-advisor-solutions-trading-tradeblockreasons-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/TradeBlocks API from Orion Advisor Solutions — 9 operation(s) for trading/tradeblocks.
  name: Orion Advisor Solutions Trading/Trade Blocks API
  phrasing_intents:
  - id: TradeBlock_GetTradeBlockDetailsAsync
    intent: Get trade block details for an entity
    question: What trade blocks are in place for a given account or registration?
  - id: TradeBlock_UpdateTradeBlockDetailsAsync
    intent: Replace existing trade block detail records
    question: Can I replace several existing trade block detail records in one call?
  - id: TradeBlock_CreateTradeBlockDetailsAsync
    intent: Create trade block detail records
    question: Can I add new trade block detail records in a single request?
  - id: TradeBlock_GetAsync
    intent: Get a trade block detail record
    question: What are the details of one trade block?
  - id: TradeBlock_DeleteAsync
    intent: Delete a trade block detail record
    question: How do I delete one trade block record?
  - id: TradeBlock_DeleteBlocksByGlobalIdsAsync
    intent: Delete trade blocks by a list of global ids
    question: Is there an endpoint that deletes trade blocks from a list of Guids?
  - id: TradeBlock_DeleteTradeBlockDetailsByGlobalIdAsync
    intent: Delete trade blocks by global ID list
    question: How do I delete trade block details from a list of global IDs?
  - id: TradeBlock_DeleteByReasonForCurrentUserAsync
    intent: Soft-delete trade blocks for the user
    question: How do I remove trade blocks for the logged-in user?
  phrasing_ops: 14
  slug: orion-advisor-solutions-trading-tradeblocks-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/TradeDefinition API from Orion Advisor Solutions — 1 operation(s) for trading/tradedefinition.
  name: Orion Advisor Solutions Trading/Trade Definition API
  phrasing_intents:
  - id: Trading_GetTradeDefinitionAsync
    intent: Get a generic trade definition
    question: Can I get a blank trade definition with default values for a routine?
  phrasing_ops: 1
  slug: orion-advisor-solutions-trading-tradedefinition-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/TradeExecution API from Orion Advisor Solutions — 1 operation(s) for trading/tradeexecution.
  name: Orion Advisor Solutions Trading/Trade Execution API
  phrasing_intents:
  - id: Trading_GetRunTradeErrorChecks
    intent: Run trade execution error checks
    question: What errors would block a trade from being executed?
  phrasing_ops: 1
  slug: orion-advisor-solutions-trading-tradeexecution-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/TradeFiles API from Orion Advisor Solutions — 9 operation(s) for trading/tradefiles.
  name: Orion Advisor Solutions Trading/Trade Files API
  phrasing_intents:
  - id: TradeFiles_Get
    intent: List generated trade files
    question: Which trade files have already been generated for my account?
  - id: TradeFiles_GetById
    intent: Get a generated trade file
    question: What is the status of a trade file I already generated?
  - id: TradeFiles_DownloadFile
    intent: Download a generated trade file
    question: How do I download the actual trade file after it's generated?
  - id: TradeFiles_DownloadLog
    intent: Download a trade file's log
    question: Can I download the processing log for a trade file?
  - id: TradeFiles_ResetFile
    intent: Reset a generated trade file
    question: Can I reset a trade file so it can be reprocessed?
  - id: TradeFiles_TransmitFileAsync
    intent: Transmit a trade file to FTP
    question: How do I send a generated trade file to its FTP destination?
  - id: TradeFiles_CreateTradeFileFromBlocksAsync
    intent: Create a trade file from allocation blocks
    question: Can I build a trade file from allocation blocks?
  - id: TradeFiles_GetFeeFilesAsync
    intent: List generated fee files
    question: Which fee files have already been generated?
  phrasing_ops: 9
  slug: orion-advisor-solutions-trading-tradefiles-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/TradeGenerationStatus API from Orion Advisor Solutions — 2 operation(s) for trading/tradegenerationstatus.
  name: Orion Advisor Solutions Trading/Trade Generation Status API
  phrasing_intents:
  - id: Trading_TradeGenerationStatus
    intent: Check trade generation status for a batch
    question: Has the trade generation for my batch finished?
  - id: Trading_TradeGenerationStatusMessage
    intent: Get the user message for a trade batch
    question: What message should I send to the user about a trade batch?
  phrasing_ops: 2
  slug: orion-advisor-solutions-trading-tradegenerationstatus-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/TradeStatuses API from Orion Advisor Solutions — 1 operation(s) for trading/tradestatuses.
  name: Orion Advisor Solutions Trading/Trade Statuses API
  phrasing_intents:
  - id: TradeStatuses_Get
    intent: List trade statuses
    question: Which trade statuses can I see for my trades?
  phrasing_ops: 1
  slug: orion-advisor-solutions-trading-tradestatuses-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/TradeValidation API from Orion Advisor Solutions — 1 operation(s) for trading/tradevalidation.
  name: Orion Advisor Solutions Trading/Trade Validation API
  phrasing_intents:
  - id: Trading_GetAccountTradeValidation
    intent: Check a trade for a client account
    question: Can I check whether a client account can sell a stock at a given price?
  phrasing_ops: 1
  slug: orion-advisor-solutions-trading-tradevalidation-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/Transactions API from Orion Advisor Solutions — 6 operation(s) for trading/transactions.
  name: Orion Advisor Solutions Trading/Transactions API
  phrasing_intents:
  - id: TradingTransactions_Get
    intent: List trading transactions
    question: How do I pull all trades that went through a given account?
  - id: TradingTransactions_UpdateList
    intent: Update a list of trading transactions (obsolete)
    question: Is there an obsolete endpoint for bulk updating trades?
  - id: TradingTransactions_GetByKey
    intent: Get one trading transaction
    question: How do I look up a single trade by its key?
  - id: TradingTransactions_Update
    intent: Update a trading transaction (deprecated)
    question: Can I still update a trading transaction through the deprecated v1 API?
  - id: TradingTransactions_ActionDelete
    intent: Delete trading transactions
    question: How do I delete trades that were imported by mistake?
  - id: TradingTransactions_ActionReject
    intent: Reject trading transactions
    question: How do I reject trades that were imported with the wrong status?
  - id: TradingTransactions_GetListById
    intent: Look up trades by a list of keys
    question: How do I fetch several trades when I have their keys?
  - id: TradingTransactions_PostV1TradingTransactionsListId
    intent: Look up trades by a list of keys (POST)
    question: Is there a POST endpoint for fetching trades by a list of keys?
  phrasing_ops: 8
  slug: orion-advisor-solutions-trading-transactions-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/TransactionSubTypes API from Orion Advisor Solutions — 1 operation(s) for trading/transactionsubtypes.
  name: Orion Advisor Solutions Trading/Transaction Sub Types API
  phrasing_intents:
  - id: TransactionSubTypes_Get
    intent: List transaction sub types
    question: What sub types exist for a given transaction type?
  phrasing_ops: 1
  slug: orion-advisor-solutions-trading-transactionsubtypes-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/TransactionTypes API from Orion Advisor Solutions — 2 operation(s) for trading/transactiontypes.
  name: Orion Advisor Solutions Trading/Transaction Types API
  phrasing_intents:
  - id: TransactionTypes_Get
    intent: List trading transaction types
    question: What transaction types can I use for trades?
  - id: TransactionTypes_GetByKey
    intent: Look up a transaction type by key
    question: How do I look up a trading transaction type from its ID?
  phrasing_ops: 2
  slug: orion-advisor-solutions-trading-transactiontypes-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/UnallocatedOrders API from Orion Advisor Solutions — 3 operation(s) for trading/unallocatedorders.
  name: Orion Advisor Solutions Trading/Unallocated Orders API
  phrasing_intents:
  - id: UnallocatedOrders_UpdateEntityAsync
    intent: Update or reallocate unallocated orders
    question: Can I reallocate an unallocated order without marking it complete?
  - id: UnallocatedOrders_CreateEntity
    intent: Create an unallocated order tied to a block
    question: How do I create an unallocated order for a fix block?
  - id: UnallocatedOrders_GetEntityByKey
    intent: Get an unallocated order
    question: What is the quantity on a specific unallocated order?
  - id: UnallocatedOrders_UpdateEntity
    intent: Change the quantity on an unallocated order
    question: Can I change just the quantity on an unallocated order?
  - id: UnallocatedOrders_Delete
    intent: Delete an unallocated order
    question: How do I remove an unallocated order?
  - id: UnallocatedOrders_GetNew
    intent: Get a blank unallocated order for a block
    question: What does a new unallocated order look like for a fix block?
  phrasing_ops: 6
  slug: orion-advisor-solutions-trading-unallocatedorders-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/UploadTargets API from Orion Advisor Solutions — 1 operation(s) for trading/uploadtargets.
  name: Orion Advisor Solutions Trading/Upload Targets API
  phrasing_intents:
  - id: UploadTargets_GetSimple
    intent: List upload targets I can access
    question: Which upload targets can I upload to?
  phrasing_ops: 1
  slug: orion-advisor-solutions-trading-uploadtargets-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Trading/ValidateImport API from Orion Advisor Solutions — 19 operation(s) for trading/validateimport.
  name: Orion Advisor Solutions Trading/Validate Import API
  phrasing_intents:
  - id: ValidateImportDistribution_AccountValidationForDistribution
    intent: Validate a distribution import file
    question: How do I check a distribution file before importing it?
  - id: ValidateImportFeeAndLoanDistribution_ValidationForFeeAndLoanDistributionAsync
    intent: Validate a fee and loan distribution file
    question: How do I validate a fee and loan distribution import?
  - id: ValidateImportFeeAndLoanDistribution_ImportFeeAndLoanDistributionsAsync
    intent: Import fee and loan distributions
    question: How do I import a batch of fee and loan distributions?
  - id: TradingValidateImportOrders_OrderPostAsMultipartStreamAsync
    intent: Validate an order import file
    question: How do I validate an order import file?
  - id: TradingValidateImportOrders_OrdersPostAsContent
    intent: Validate a list of order accounts
    question: How do I validate order accounts by passing a list?
  - id: TradingValidateImportOrders_GetCsvTemplate
    intent: Get the order import CSV template
    question: Where do I get a CSV template for importing orders?
  - id: TradingValidateImportOrders_GetXlsTemplate
    intent: Get the order import XLS template
    question: Where do I get an XLS template for importing orders?
  - id: TradingValidateImportOrders_GetXlsxTemplate
    intent: Get the order import XLSX template
    question: Where do I get an XLSX template for importing orders?
  phrasing_ops: 19
  slug: orion-advisor-solutions-trading-validateimport-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The {uri} API from Orion Advisor Solutions — 1 operation(s) for {uri}.
  name: Orion Advisor Solutions {uri} API
  phrasing_intents:
  - id: Catchall_GetRedirect
    intent: Get a catchall redirect
    question: How do I fetch the catchall redirect for a given URI?
  - id: Catchall_MethodNotAllowed
    intent: Send a catchall request to a non-allowed method
    question: What happens if I PUT to a catchall URI?
  - id: Catchall_PostV1ByUri
    intent: Post to a catchall URI
    question: How do I post data to a catchall URI?
  - id: Catchall_DeleteV1ByUri
    intent: Delete a catchall URI
    question: How do I delete a catchall URI?
  - id: Catchall_OptionsV1ByUri
    intent: Get allowed methods for a catchall URI
    question: Which methods does a catchall URI accept?
  - id: Catchall_HeadV1ByUri
    intent: Check a catchall URI without a body
    question: Can I HEAD a catchall URI to check it exists?
  - id: Catchall_PatchV1ByUri
    intent: Patch a catchall URI
    question: How do I patch a catchall URI?
  phrasing_ops: 7
  slug: orion-advisor-solutions-uri-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The User/Homepage API from Orion Advisor Solutions — 4 operation(s) for user/homepage.
  name: Orion Advisor Solutions User/Homepage API
  phrasing_intents:
  - id: UserDashboard_RemoveCardFromDashboardAsync
    intent: Remove a card from a dashboard
    question: How do I take a card off a dashboard?
  - id: UserDashboard_GetPortfolioViewDashboardAsync
    intent: Get a portfolio view dashboard
    question: What does the portfolio view dashboard show?
  - id: UserDashboard_UpdateRoleDashboardsAsync
    intent: Update role-based dashboards
    question: How do I update the dashboards assigned to a role?
  - id: UserDashboard_UpdateUserDashboardsAsync
    intent: Update my personal dashboards
    question: How do I change the dashboards assigned to my user?
  phrasing_ops: 4
  slug: orion-advisor-solutions-user-homepage-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/APILogs API from Orion Advisor Solutions — 2 operation(s) for utility/apilogs.
  name: Orion Advisor Solutions Utility/API Logs API
  phrasing_intents:
  - id: APILogs_GetAllAPILogs
    intent: List API log records
    question: Which API calls did my partner app make over a time range?
  - id: APILogs_GetByCorrelationId
    intent: Get one API log by correlation ID
    question: How do I look up a single API log record using its correlation ID?
  phrasing_ops: 2
  slug: orion-advisor-solutions-utility-apilogs-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/Archive API from Orion Advisor Solutions — 4 operation(s) for utility/archive.
  name: Orion Advisor Solutions Utility/Archive API
  phrasing_intents:
  - id: Archive_BlobArchiverTrigger
    intent: Trigger the policy blob archiver
    question: How do I kick off the policy blob archiver?
  - id: Archive_RelocateAsync
    intent: Relocate S3 files to the database via background job
    question: Can I move files from S3 into the database as a single Hangfire job?
  - id: Archive_PostV1UtilityArchiveRelocateS3DatabaseBlobList
    intent: Relocate specific files from S3 to the database
    question: Can I move a specific list of files from S3 into the database?
  - id: Archive_RetireDatabaseBlobs
    intent: Retire all blobs from the database
    question: How do I retire every blob from the database?
  phrasing_ops: 4
  slug: orion-advisor-solutions-utility-archive-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/AuditAlert API from Orion Advisor Solutions — 1 operation(s) for utility/auditalert.
  name: Orion Advisor Solutions Utility/Audit Alert API
  phrasing_intents:
  - id: Utility_AuditAlertAsync
    intent: Send an audit alert for a utility
    question: How do I raise an audit alert for a utility provider?
  phrasing_ops: 1
  slug: orion-advisor-solutions-utility-auditalert-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/BatchProcessing API from Orion Advisor Solutions — 7 operation(s) for utility/batchprocessing.
  name: Orion Advisor Solutions Utility/Batch Processing API
  phrasing_intents:
  - id: BatchProcessing_GetAllBatchProcessing
    intent: List batch processing jobs
    question: Which batch processing jobs ran last week?
  - id: BatchProcessing_BatchProcessingStatus
    intent: Get a batch job's status
    question: Has a particular batch job finished yet?
  - id: BatchProcessing_GetBatchProcessingErrors
    intent: List errors for a batch job
    question: What errors did a batch job fail with?
  - id: BatchProcessing_GetAllBatchProcessingCounts
    intent: Count batch processing jobs
    question: How many batch jobs ran last week?
  - id: BatchProcessing_GetLastBatchProcessing
    intent: Get the most recent batch job
    question: What was the most recent batch job for a given processing type and status?
  - id: BatchProcessing_GetListById
    intent: Look up batch jobs by ID
    question: Can I fetch several batch jobs by their IDs in one request?
  - id: BatchProcessing_PostV1UtilityBatchProcessingListId
    intent: Look up batch jobs by ID (POST)
    question: Is there a POST endpoint that returns batch jobs for a list of IDs?
  phrasing_ops: 7
  slug: orion-advisor-solutions-utility-batchprocessing-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/Cache API from Orion Advisor Solutions — 1 operation(s) for utility/cache.
  name: Orion Advisor Solutions Utility/Cache API
  phrasing_intents:
  - id: Utility_Cache
    intent: Test the utility cache
    question: How do I clear the utility cache?
  phrasing_ops: 1
  slug: orion-advisor-solutions-utility-cache-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/DatabaseActionQueue API from Orion Advisor Solutions — 2 operation(s) for utility/databaseactionqueue.
  name: Orion Advisor Solutions Utility/Database Action Queue API
  phrasing_intents:
  - id: DatabaseAction_ViewAllDatabaseActionsAsync
    intent: List all database actions
    question: What database actions are queued for processing?
  - id: DatabaseAction_CreateNewDatabaseAsync
    intent: Queue a new database action
    question: How do I queue a new database action?
  - id: DatabaseAction_ViewDatabaseActionsAsync
    intent: View a database action queue
    question: What is in a specific database action queue?
  phrasing_ops: 3
  slug: orion-advisor-solutions-utility-databaseactionqueue-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/DatabaseGroups API from Orion Advisor Solutions — 3 operation(s) for utility/databasegroups.
  name: Orion Advisor Solutions Utility/Database Groups API
  phrasing_intents:
  - id: DatabaseGroups_Get
    intent: List database groups
    question: Which database groups exist in the utility database?
  - id: DatabaseGroups_CreateEntity
    intent: Create a database group
    question: How do I create a new database group for a client?
  - id: DatabaseGroups_GetEntityByKey
    intent: Get a database group
    question: What databases are in a particular database group?
  - id: DatabaseGroups_UpdateEntity
    intent: Update a database group
    question: How do I change the databases in an existing database group?
  - id: DatabaseGroups_Delete
    intent: Delete a database group
    question: How do I delete a database group?
  - id: DatabaseGroups_GetSimpleAll
    intent: List database group IDs and names
    question: Can I get just the IDs and names of all database groups?
  phrasing_ops: 6
  slug: orion-advisor-solutions-utility-databasegroups-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/DateExpressions API from Orion Advisor Solutions — 2 operation(s) for utility/dateexpressions.
  name: Orion Advisor Solutions Utility/Date Expressions API
  phrasing_intents:
  - id: Utility_ResolveDateExpressions
    intent: Resolve date expressions
    question: How do I expand date expressions like 'next Friday' into actual dates?
  - id: Utility_PostV1UtilityDateExpressionsByAsOfDate
    intent: Resolve date expressions as of a date
    question: How do I resolve date expressions as of a specific date, not today?
  phrasing_ops: 2
  slug: orion-advisor-solutions-utility-dateexpressions-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/EmailClients API from Orion Advisor Solutions — 1 operation(s) for utility/emailclients.
  name: Orion Advisor Solutions Utility/Email Clients API
  phrasing_intents:
  - id: Utility_SendEmailMessage
    intent: Email a message to a list of clients
    question: How do I email a newsletter to a list of clients?
  phrasing_ops: 1
  slug: orion-advisor-solutions-utility-emailclients-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/EntitySession API from Orion Advisor Solutions — 2 operation(s) for utility/entitysession.
  name: Orion Advisor Solutions Utility/Entity Session API
  phrasing_intents:
  - id: EntitySession_CreateEntitySessionBodyAsync
    intent: Create an entity session from a file
    question: How do I start an entity session from a file for a given entity type?
  - id: EntitySession_CreateFileFilterFromFileAsync
    intent: Read a column from a file into an entity session
    question: How do I read a column from a CSV or Excel file into an entity session?
  - id: EntitySession_CreateFileFilterFromValuesAsync
    intent: Recreate a file filter from saved values
    question: Can I rebuild a file filter session from values I already have?
  - id: EntitySession_CreateEntitySessionAsync
    intent: Create a simple entity session from a file
    question: How do I create a simple entity session from a file?
  phrasing_ops: 4
  slug: orion-advisor-solutions-utility-entitysession-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/Excel API from Orion Advisor Solutions — 2 operation(s) for utility/excel.
  name: Orion Advisor Solutions Utility/Excel API
  phrasing_intents:
  - id: Excel_MakeExcelFileAsync
    intent: Convert a workbook to an Excel file
    question: How do I turn a workbook into an Excel file?
  - id: Excel_RunReportAsync
    intent: Download a generated Excel export
    question: How do I download an Excel export I generated earlier?
  phrasing_ops: 2
  slug: orion-advisor-solutions-utility-excel-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/FeatureFlag API from Orion Advisor Solutions — 3 operation(s) for utility/featureflag.
  name: Orion Advisor Solutions Utility/Feature Flag API
  phrasing_intents:
  - id: FeatureFlag_GetAllFeatureFlagAsync
    intent: List all feature flags
    question: Which feature flags are currently enabled in Orion?
  - id: FeatureFlag_UpdateFeatureFlagDetailsAsync
    intent: Update a feature flag's global value
    question: How do I change the global value of a feature flag?
  - id: FeatureFlag_GetFeatureFlagDetailsByIdAsync
    intent: Get a feature flag's details for a client
    question: What are the details of a feature flag for a specific client?
  - id: FeatureFlag_CreateFeatureFlagAsync
    intent: Create a feature flag for a client
    question: How do I create a feature flag for a client?
  phrasing_ops: 4
  slug: orion-advisor-solutions-utility-featureflag-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/FileToBase64 API from Orion Advisor Solutions — 1 operation(s) for utility/filetobase64.
  name: Orion Advisor Solutions Utility/File To Base64 API
  phrasing_intents:
  - id: Utility_PostMultipartStreamAsync
    intent: Convert a file to base64
    question: How do I turn a file into a base64 string?
  phrasing_ops: 1
  slug: orion-advisor-solutions-utility-filetobase64-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/Groupings API from Orion Advisor Solutions — 10 operation(s) for utility/groupings.
  name: Orion Advisor Solutions Utility/Groupings API
  phrasing_intents:
  - id: GroupingViews_Get
    intent: List dynamic groupings for an entity
    question: Which dynamic groupings exist for a given entity?
  - id: GroupingViews_GetByKeyAsync
    intent: Get a dynamic grouping by key
    question: How do I look up one dynamic grouping by its key?
  - id: GroupingViews_AccessPersonView
    intent: List access persons in a group
    question: Who is set up as an access person for a group?
  - id: GroupingViews_AccountView
    intent: List accounts in a group
    question: Which accounts belong to a particular group?
  - id: GroupingViews_PostV1UtilityGroupingsAccounts
    intent: Fetch accounts for a grouping view
    question: Which accounts are available to build a grouping view?
  - id: GroupingViews_ActionRefreshAsync
    intent: Refresh all dynamic groupings
    question: How do I force a refresh of every dynamic grouping at once?
  - id: GroupingViews_ClientView
    intent: List clients in a group
    question: Which clients see a particular group?
  - id: GroupingViews_PostV1UtilityGroupingsClients
    intent: Fetch clients for a grouping view
    question: Which clients are available to build a grouping view?
  phrasing_ops: 14
  slug: orion-advisor-solutions-utility-groupings-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/Hangfire API from Orion Advisor Solutions — 1 operation(s) for utility/hangfire.
  name: Orion Advisor Solutions Utility/Hangfire API
  phrasing_intents:
  - id: Utility_HangfireServers
    intent: List Hangfire servers
    question: Which Hangfire servers are running?
  phrasing_ops: 1
  slug: orion-advisor-solutions-utility-hangfire-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/HomepageDashboard API from Orion Advisor Solutions — 1 operation(s) for utility/homepagedashboard.
  name: Orion Advisor Solutions Utility/Homepage Dashboard API
  phrasing_intents:
  - id: ExcelExporter_ExcelExporterAsync
    intent: Export homepage dashboard data to Excel
    question: How do I export the utility homepage dashboard data into an Excel file?
  phrasing_ops: 1
  slug: orion-advisor-solutions-utility-homepagedashboard-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/Html API from Orion Advisor Solutions — 1 operation(s) for utility/html.
  name: Orion Advisor Solutions Utility/Html API
  phrasing_intents:
  - id: Utility_HtmlAsync
    intent: Get the HTML for a session
    question: How do I fetch the HTML for a session asynchronously?
  phrasing_ops: 1
  slug: orion-advisor-solutions-utility-html-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/Html2Pdf API from Orion Advisor Solutions — 2 operation(s) for utility/html2pdf.
  name: Orion Advisor Solutions Utility/Html2 PDF API
  phrasing_intents:
  - id: Utility_Html2Pdf
    intent: Convert an HTML page to PDF
    question: How do I turn a web page into a PDF?
  - id: Utility_Html2PdfAsync
    intent: Check an HTML-to-PDF conversion session
    question: Has my HTML-to-PDF conversion finished?
  phrasing_ops: 2
  slug: orion-advisor-solutions-utility-html2pdf-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/Import API from Orion Advisor Solutions — 23 operation(s) for utility/import.
  name: Orion Advisor Solutions Utility/Import API
  phrasing_intents:
  - id: Import_GetImportsWithoutDataAsync
    intent: List custom utility imports
    question: Which utility imports have been processed for a given import type?
  - id: Import_ProcessImportsByStateAsync
    intent: Process custom imports by state
    question: How do I move a batch of custom imports to the next processing state?
  - id: ImportCommon_ApplyMultiDbImportAsync
    intent: Apply a client's data in a multi-db import
    question: How do I apply a client's data to a multi-database custom import?
  - id: ImportCommon_CreateMultiDbImportAsync
    intent: Create a client's import in a multi-db import
    question: How do I create a new import for a single client in a multi-database custom import?
  - id: ImportCommon_DeleteImportExtAsync
    intent: Reverse a client's data in a multi-db import
    question: How do I reverse a client's data in a multi-database custom import?
  - id: ImportCommon_ExcludeErrorsMultiDbImportAsync
    intent: Exclude errors for a client in a multi-db import
    question: How do I exclude errors for a single client in a multi-database custom import?
  - id: ImportCommon_ResetMultiDbImportAsync
    intent: Reset a client's multi-db import data
    question: How do I clear a single client's import data in a multi-database custom import?
  - id: ImportCommon_ReverseMultiDbImportAsync
    intent: Reverse one client's multi-db import data
    question: What happens to a client's records when I roll back its part of a multi-db import?
  phrasing_ops: 23
  slug: orion-advisor-solutions-utility-import-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/ImportType API from Orion Advisor Solutions — 5 operation(s) for utility/importtype.
  name: Orion Advisor Solutions Utility/Import Type API
  phrasing_intents:
  - id: ImportType_GetImportTypesAsync
    intent: List import types for custom imports
    question: Which import types can I use for custom data imports?
  - id: ImportType_GetImportTypeAsync
    intent: Get an import type by key
    question: What column definitions does a given import type have?
  - id: ImportType_GetImportTypeByNameAsync
    intent: Get an import type by name
    question: Can I look up an import type by its name?
  - id: ImportType_GetAllImportTypesAsync
    intent: List every import type in the system
    question: What import types exist in Orion Connect?
  - id: ImportType_UpdateImportTypeResultSetStructureAsync
    intent: Update an import type's result set structure
    question: How do I change the column structure of an import type?
  phrasing_ops: 5
  slug: orion-advisor-solutions-utility-importtype-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/Logging API from Orion Advisor Solutions — 1 operation(s) for utility/logging.
  name: Orion Advisor Solutions Utility/Logging API
  phrasing_intents:
  - id: Utility_LogCustomInfo
    intent: Log custom user information
    question: Can I log custom user events for tracking?
  phrasing_ops: 1
  slug: orion-advisor-solutions-utility-logging-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/MaintenanceLastRun API from Orion Advisor Solutions — 1 operation(s) for utility/maintenancelastrun.
  name: Orion Advisor Solutions Utility/Maintenance Last Run API
  phrasing_intents:
  - id: Utility_GetEntityByKey
    intent: Get a maintenance last run record
    question: When was a particular maintenance run last executed?
  phrasing_ops: 1
  slug: orion-advisor-solutions-utility-maintenancelastrun-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/PageQueries API from Orion Advisor Solutions — 4 operation(s) for utility/pagequeries.
  name: Orion Advisor Solutions Utility/Page Queries API
  phrasing_intents:
  - id: PageQueries_GetQueries
    intent: Get the queries defined for a page
    question: What queries are defined for a given page code?
  - id: PageQueries_GetQueriesWithDefaults
    intent: Get page queries with default values
    question: Can I fetch page queries along with their default values?
  - id: PageQueries_GetQueryByKey
    intent: Get one page query by key
    question: How do I look up a single page query by its key?
  - id: PageQueries_RunQueryCountAsync
    intent: Count rows a page query would return
    question: How many rows would a page query return without fetching them?
  - id: PageQueries_RunQueryAsync
    intent: Run a page query and return its results
    question: How do I execute a page query and get its result rows?
  phrasing_ops: 5
  slug: orion-advisor-solutions-utility-pagequeries-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/Pgp API from Orion Advisor Solutions — 1 operation(s) for utility/pgp.
  name: Orion Advisor Solutions Utility/Pgp API
  phrasing_intents:
  - id: Pgp_PgpKeys
    intent: List PGP public keys for user IDs
    question: Which PGP public keys are available for a user ID?
  phrasing_ops: 1
  slug: orion-advisor-solutions-utility-pgp-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/PreviousBusinessDay API from Orion Advisor Solutions — 2 operation(s) for utility/previousbusinessday.
  name: Orion Advisor Solutions Utility/Previous Business Day API
  phrasing_intents:
  - id: Utility_GetPreviousBusinessDay
    intent: Get the previous business day (v1)
    question: What was the previous business day before a given date?
  - id: Utility_GetV1UtilityPreviousBusinessDayV2
    intent: Get the previous business day (v2)
    question: Which endpoint returns the previous business day in v2?
  phrasing_ops: 2
  slug: orion-advisor-solutions-utility-previousbusinessday-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/Process API from Orion Advisor Solutions — 20 operation(s) for utility/process.
  name: Orion Advisor Solutions Utility/Process API
  phrasing_intents:
  - id: ProcessActivities_Get
    intent: List corporate action process activities
    question: What corporate action activities are defined in the process utility?
  - id: ProcessActivities_CreateEntity
    intent: Add a corporate action extension
    question: How do I add a new corporate action to my process database?
  - id: ProcessActivities_GetEntityByKey
    intent: Get a corporate action process activity
    question: What type and name does a specific process activity have?
  - id: ProcessActivities_UpdateEntity
    intent: Update a corporate action process activity
    question: How do I change the type or name of an existing process activity?
  - id: ProcessActivities_DeleteEntity
    intent: Delete a corporate action process activity
    question: How do I remove a process activity?
  - id: ProcessAssignments_Get
    intent: List process assignments
    question: Which users are assigned to corporate action processes?
  - id: ProcessAssignments_CreateEntity
    intent: Assign a user to a process task
    question: How do I assign a user to a task in a corporate action process?
  - id: ProcessAssignments_GetEntityByKey
    intent: Get a process assignment
    question: What participant and user does a process assignment link?
  phrasing_ops: 45
  slug: orion-advisor-solutions-utility-process-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/Routing API from Orion Advisor Solutions — 16 operation(s) for utility/routing.
  name: Orion Advisor Solutions Utility/Routing API
  phrasing_intents:
  - id: Routing_AssignAccountsToSleeveStrategy
    intent: Assign accounts to a sleeve strategy
    question: How do I assign a batch of accounts to a sleeve strategy?
  - id: Routing_CreateTrade
    intent: Create a trade in Eclipse
    question: How do I route a new trade into Eclipse?
  - id: Routing_GetTradeInstanceById
    intent: Get an Eclipse trade instance
    question: What is the status of a specific Eclipse trade instance?
  - id: Routing_UpdateEclipseInstanceStatus
    intent: Enable or disable an Eclipse trade instance
    question: How do I turn an Eclipse trade instance on or off?
  - id: Routing_GetEclipseTradesForTradeOrderInstance
    intent: List Eclipse trades for a trade order
    question: Which Eclipse trades were generated from a trade order?
  - id: Routing_GetTradeOrdersForInstances
    intent: Get a trading instance's orders
    question: What trades has a given trading instance placed?
  - id: Routing_UpdateModelEditedBy
    intent: Set the last editor of a model
    question: How do I record who last edited a model?
  - id: Routing_CreateModel
    intent: Create a TOM or Eclipse model
    question: How do I create a new TOM or Eclipse model?
  phrasing_ops: 16
  slug: orion-advisor-solutions-utility-routing-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/Search API from Orion Advisor Solutions — 2 operation(s) for utility/search.
  name: Orion Advisor Solutions Utility/Search API
  phrasing_intents:
  - id: AllDatabaseSearches_Get
    intent: Search across all databases
    question: Can I search every database at once for a client or account?
  - id: AllDatabaseSearches_Count
    intent: Count results across all databases
    question: How many records match a client or account across all databases?
  phrasing_ops: 2
  slug: orion-advisor-solutions-utility-search-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/SlickGridExport API from Orion Advisor Solutions — 7 operation(s) for utility/slickgridexport.
  name: Orion Advisor Solutions Utility/Slick Grid Export API
  phrasing_intents:
  - id: SlickGridToExcel_MakeExcelFileAsync
    intent: Export SlickGrid data as an Excel file
    question: How do I turn SlickGrid JSON data into an Excel file?
  - id: SlickGridToExcel_MakeXlsxEncryptedFileAsync
    intent: Export SlickGrid data as an encrypted XLSX file
    question: Can I export SlickGrid data as an encrypted XLSX file?
  - id: SlickGridToExcel_MakeCsvFileAsync
    intent: Export SlickGrid data as a CSV file
    question: How do I export SlickGrid data as a CSV?
  - id: SlickGridToExcel_RunReportAsync
    intent: Download a previously generated SlickGrid export
    question: How do I download a SlickGrid export I generated earlier?
  - id: SlickGridToExcel_MakeXlsFileAsync
    intent: Export SlickGrid data as an older XLS file
    question: Can I export SlickGrid data as the older XLS format?
  - id: SlickGridToExcel_MakeXlsxFileAsync
    intent: Export a Slick Grid to Excel
    question: How do I export a Slick Grid into an Excel file for reporting?
  - id: SlickGridToExcel_MakeZipFileAsync
    intent: Export SlickGrid data as a ZIP file
    question: Can I bundle SlickGrid data into a ZIP file?
  phrasing_ops: 7
  slug: orion-advisor-solutions-utility-slickgridexport-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/SMS API from Orion Advisor Solutions — 3 operation(s) for utility/sms.
  name: Orion Advisor Solutions Utility/SMS API
  phrasing_intents:
  - id: Sms_SendPINAsync
    intent: Send a validation PIN to a phone number
    question: How do I send a text message with a validation PIN to a user's phone?
  - id: Sms_TestAsync
    intent: Test the SMS service
    question: Can I test that the SMS service is working?
  - id: Sms_VerifyPINAsync
    intent: Verify a user's entered PIN
    question: How do I confirm the user typed the right PIN?
  phrasing_ops: 3
  slug: orion-advisor-solutions-utility-sms-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/SubscriptionCenter API from Orion Advisor Solutions — 3 operation(s) for utility/subscriptioncenter.
  name: Orion Advisor Solutions Utility/Subscription Center API
  phrasing_intents:
  - id: SubscriptionCenter_SetupDatabaseUserAsync
    intent: Set up a database user for the subscription center
    question: How do I set up a database user for the subscription center?
  - id: SubscriptionCenter_RetrySetupAsync
    intent: Retry a failed subscription center setup
    question: A subscription center setup failed; can I retry it?
  - id: SubscriptionCenter_GetDatabaseUserAsync
    intent: Get a subscription center database user
    question: Which firm does a subscription center database user belong to?
  - id: SubscriptionCenter_CreateDatabaseUserAsync
    intent: Create a database user for the Subscription Center
    question: How do I provision a database user for the Subscription Center for my utility firm?
  phrasing_ops: 4
  slug: orion-advisor-solutions-utility-subscriptioncenter-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/ValidateExpressions API from Orion Advisor Solutions — 1 operation(s) for utility/validateexpressions.
  name: Orion Advisor Solutions Utility/Validate Expressions API
  phrasing_intents:
  - id: Utility_ValidateExpressions
    intent: Validate a mathematical or logical expression
    question: Can I check whether a formula is valid before using it?
  phrasing_ops: 1
  slug: orion-advisor-solutions-utility-validateexpressions-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/WorkflowProcessInstances API from Orion Advisor Solutions — 4 operation(s) for utility/workflowprocessinstances.
  name: Orion Advisor Solutions Utility/Workflow Process Instances API
  phrasing_intents:
  - id: WorkflowProcessInstances_Get
    intent: List workflow process instances
    question: Which workflow process instances can I see?
  - id: WorkflowProcessInstances_GetEntityByKey
    intent: Get a workflow process instance
    question: How do I look up one workflow process instance by key?
  - id: WorkflowProcessInstances_Delete
    intent: Delete a workflow process instance
    question: Can I delete a workflow process instance?
  - id: WorkflowProcessInstances_CreateNewInstance
    intent: Start a workflow process instance
    question: How do I start a new workflow process instance from a template?
  - id: WorkflowProcessInstances_GetDashboard
    intent: Show my workflow dashboard
    question: What workflows are on my dashboard right now?
  phrasing_ops: 5
  slug: orion-advisor-solutions-utility-workflowprocessinstances-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/WorkflowProcessTemplates API from Orion Advisor Solutions — 2 operation(s) for utility/workflowprocesstemplates.
  name: Orion Advisor Solutions Utility/Workflow Process Templates API
  phrasing_intents:
  - id: WorkflowProcessTemplates_Get
    intent: List workflow process templates
    question: Which workflow process templates can I access?
  - id: WorkflowProcessTemplates_GetEntityByKey
    intent: Get a workflow process template
    question: How do I fetch one workflow process template by key?
  phrasing_ops: 2
  slug: orion-advisor-solutions-utility-workflowprocesstemplates-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The Utility/WorkflowProcessTypes API from Orion Advisor Solutions — 2 operation(s) for utility/workflowprocesstypes.
  name: Orion Advisor Solutions Utility/Workflow Process Types API
  phrasing_intents:
  - id: WorkflowProcessTypes_Get
    intent: List workflow process types
    question: Which workflow process types can I use?
  - id: WorkflowProcessTypes_GetEntityByKey
    intent: Get a workflow process type
    question: What are the details of one workflow process type?
  phrasing_ops: 2
  slug: orion-advisor-solutions-utility-workflowprocesstypes-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The ValidateImport/Accounts API from Orion Advisor Solutions — 5 operation(s) for validateimport/accounts.
  name: Orion Advisor Solutions Validate Import/Accounts API
  phrasing_intents:
  - id: ValidateImportAccounts_AccountPostAsMultipartStream
    intent: Validate an account import file
    question: How do I check an uploaded spreadsheet of accounts before importing it?
  - id: ValidateImportAccounts_AccountWithContributionPostAsMultipartStream
    intent: Validate an account import with contributions
    question: Can I validate a file that includes account contributions?
  - id: ValidateImportAccounts_AccountPostAsContent
    intent: Validate a list of accounts
    question: Can I validate a list of accounts sent as JSON?
  - id: ValidateImportAccounts_AccountsForPostPaymentsAsync
    intent: Validate accounts for posting payments
    question: How do I validate accounts that will receive payments?
  - id: ValidateImportAccounts_TransactionsPostAsMultipartStream
    intent: Validate a transactions import file
    question: How do I validate a spreadsheet of transactions?
  phrasing_ops: 5
  slug: orion-advisor-solutions-validateimport-accounts-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The ValidateImport/Billing API from Orion Advisor Solutions — 1 operation(s) for validateimport/billing.
  name: Orion Advisor Solutions Validate Import/Billing API
  phrasing_intents:
  - id: ValidateImportBilling_ValidateAsync
    intent: Validate a billing import file
    question: How do I check a CSV of bills before importing it?
  phrasing_ops: 1
  slug: orion-advisor-solutions-validateimport-billing-api
- baseURL: https://api.orionadvisor.com/api/v1
  baseurl_source: declared
  description: The ValidateImport/Echo API from Orion Advisor Solutions — 1 operation(s) for validateimport/echo.
  name: Orion Advisor Solutions Validate Import/Echo API
  phrasing_intents:
  - id: ValidateImportEcho_PostMultipartStream
    intent: Echo back an uploaded import file
    question: Can I upload an Excel or CSV file and get it back unchanged?
  phrasing_ops: 1
  slug: orion-advisor-solutions-validateimport-echo-api
- baseURL: https://api.orionadvisor.com/api
  baseurl_source: declared
  description: The Billing/Cloud API from Orion Advisor Solutions — 3 operation(s) for billing/cloud.
  name: Orion Advisor Solutions Billing/Cloud API
  phrasing_intents:
  - id: BillCompareCloud_StartCloudBillingCompareAsync
    intent: Start a cloud billing comparison
    question: How do I compare a legacy cloud bill against the current calculation?
  - id: BillCompareCloud_GetLatestCloudComparableInstanceAsync
    intent: Get the latest cloud bill instance
    question: What is the most recent bill instance for a cloud bill type?
  - id: BillCompareCloud_GetCloudBillingCompareStatusAsync
    intent: Check a cloud billing compare status
    question: Has my cloud billing compare finished, and what did it find?
  phrasing_ops: 3
  slug: orion-advisor-solutions-billing-cloud-api
- baseURL: https://api.orionadvisor.com/api
  baseurl_source: declared
  description: The Confirm/ReconCases API from Orion Advisor Solutions — 1 operation(s) for confirm/reconcases.
  name: Orion Advisor Solutions Confirm/Recon Cases API
  phrasing_intents:
  - id: ReconCases_ManualCloseAsync
    intent: Close a reconciliation case manually
    question: How do I close a reconciliation case that was opened by mistake?
  phrasing_ops: 1
  slug: orion-advisor-solutions-confirm-reconcases-api
- baseURL: https://api.orionadvisor.com/api
  baseurl_source: declared
  description: The Reporting/Income API from Orion Advisor Solutions — 1 operation(s) for reporting/income.
  name: Orion Advisor Solutions Reporting/Income API
  phrasing_intents:
  - id: ReportingIncome_GetProductProjectedIncomeAsync
    intent: Get projected income by product
    question: What projected income does Orion forecast across products as of a given date?
  phrasing_ops: 1
  slug: orion-advisor-solutions-reporting-income-api
- baseURL: https://api.orionadvisor.com/api
  baseurl_source: declared
  description: The Utility/GridExport API from Orion Advisor Solutions — 3 operation(s) for utility/gridexport.
  name: Orion Advisor Solutions Utility/Grid Export API
  phrasing_intents:
  - id: GridExport_ExportAsync
    intent: Queue a grid export
    question: How do I export the rows of a grid view to a file?
  - id: GridExport_CountAsync
    intent: Count rows a grid export would return
    question: How many rows would a grid export contain?
  - id: GridExport_RunAsync
    intent: Download a generated grid export
    question: How do I download a grid export I queued earlier?
  phrasing_ops: 3
  slug: orion-advisor-solutions-utility-gridexport-api
artifact_total: 821
asyncapis:
- description: ''
  name: Orion Advisor Solutions Webhooks
  slug: orion-advisor-solutions-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/orion-advisor-solutions/agentic-access/orion-advisor-solutions-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/orion-advisor-solutions-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/orion-advisor-solutions/finops/orion-advisor-solutions-finops.yml
  title: ''
  type: FinOps
  url: finops/orion-advisor-solutions-finops.yml
- group: design
  href: https://artifacts.apis.io/orion-advisor-solutions/rules/orion-advisor-solutions-rules.yml
  title: ''
  type: Spectral
  url: rules/orion-advisor-solutions-rules.yml
- group: design
  href: https://artifacts.apis.io/orion-advisor-solutions/json-ld/orion-advisor-solutions-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/orion-advisor-solutions-context.jsonld
- group: design
  href: https://artifacts.apis.io/orion-advisor-solutions/vocabulary/orion-advisor-solutions-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/orion-advisor-solutions-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/orion-advisor-solutions/changelog/orion-advisor-solutions-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/orion-advisor-solutions-changelog.yml
- group: auth
  href: https://artifacts.apis.io/orion-advisor-solutions/security/orion-advisor-solutions-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/orion-advisor-solutions-trust-center.yml
- group: other
  href: https://artifacts.apis.io/orion-advisor-solutions/overlays/orion-advisor-solutions-portfolio-accounts-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/orion-advisor-solutions-portfolio-accounts-overlay.yaml
- group: build
  href: https://artifacts.apis.io/orion-advisor-solutions/mcp/orion-advisor-solutions-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/orion-advisor-solutions-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/orion-advisor-solutions/mcp/orion-advisor-solutions-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/orion-advisor-solutions-mcp.yml
- group: other
  href: https://artifacts.apis.io/orion-advisor-solutions/hosts/orion-advisor-solutions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/orion-advisor-solutions-hosts.yml
- group: build
  href: https://artifacts.apis.io/orion-advisor-solutions/integrations/orion-advisor-solutions-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/orion-advisor-solutions-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/orion-advisor-solutions/vendors/orion-advisor-solutions-vendors.yml
  title: ''
  type: Vendors
  url: vendors/orion-advisor-solutions-vendors.yml
- group: build
  href: https://artifacts.apis.io/orion-advisor-solutions/packages/orion-advisor-solutions-packages.yml
  title: ''
  type: SDKs
  url: packages/orion-advisor-solutions-packages.yml
- group: other
  href: https://artifacts.apis.io/orion-advisor-solutions/capabilities/orion-advisor-solutions-capability-edges.yml
  title: Orion Advisor Solutions Business Capability Map
  type: CapabilityMap
  url: capabilities/orion-advisor-solutions-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/orion-advisor-solutions/security/orion-advisor-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/orion-advisor-solutions-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/orion-advisor-solutions/authentication/orion-advisor-solutions-authentication.yml
  title: ''
  type: Authentication
  url: authentication/orion-advisor-solutions-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://orion.com
- group: commercial
  title: ''
  type: Pricing
  url: https://orion.com/plans-orion-trading-software
- group: operate
  title: ''
  type: ChangeLog
  url: https://orion.com/orion-release-highlights
- group: company
  title: ''
  type: Newsroom
  url: https://orion.com/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.orionadvisor.com/
- group: start
  title: ''
  type: Login
  url: https://login.orionadvisor.com/
- group: start
  title: ''
  type: SignUp
  url: https://developers.orionadvisor.com/creds-request/
- group: operate
  title: ''
  type: Support
  url: https://orion.com/contact
- group: company
  title: ''
  type: Blog
  url: https://orion.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/orionadvisor
- group: commercial
  title: ''
  type: TermsOfService
  url: https://orion.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://orion.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.orionadvisor.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trustcenter.orion.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trustcenter.orion.com/
- group: design
  href: https://artifacts.apis.io/orion-advisor-solutions/conformance/orion-advisor-solutions-conformance.yml
  title: ''
  type: Conformance
  url: conformance/orion-advisor-solutions-conformance.yml
- group: design
  href: https://artifacts.apis.io/orion-advisor-solutions/errors/orion-advisor-solutions-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/orion-advisor-solutions-problem-types.yml
- group: design
  href: https://artifacts.apis.io/orion-advisor-solutions/lifecycle/orion-advisor-solutions-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/orion-advisor-solutions-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/orion-advisor-solutions/sandbox/orion-advisor-solutions-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/orion-advisor-solutions-sandbox.yml
- group: design
  href: https://artifacts.apis.io/orion-advisor-solutions/conventions/orion-advisor-solutions-conventions.yml
  title: ''
  type: Conventions
  url: conventions/orion-advisor-solutions-conventions.yml
- group: build
  href: https://artifacts.apis.io/orion-advisor-solutions/packages/orion-advisor-solutions-packages.yml
  title: ''
  type: Packages
  url: packages/orion-advisor-solutions-packages.yml
- group: agent
  href: https://artifacts.apis.io/orion-advisor-solutions/llms/orion-advisor-solutions-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/orion-advisor-solutions-llms.txt
- group: agent
  href: https://artifacts.apis.io/orion-advisor-solutions/mcp/orion-advisor-solutions-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/orion-advisor-solutions-mcp.yml
- group: agent
  href: https://artifacts.apis.io/orion-advisor-solutions/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/orion-advisor-solutions/data-model/orion-advisor-solutions-data-model.yml
  title: ''
  type: DataModel
  url: data-model/orion-advisor-solutions-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/orion-advisor-solutions/plans/orion-advisor-solutions-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/orion-advisor-solutions-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/orion-advisor-solutions/rate-limits/orion-advisor-solutions-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/orion-advisor-solutions-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/orion-advisor-solutions/terms/orion-advisor-solutions-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/orion-advisor-solutions-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/orion-advisor-solutions/privacy/orion-advisor-solutions-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/orion-advisor-solutions-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/orion-advisor-solutions/eligibility/orion-advisor-solutions-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/orion-advisor-solutions-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/orion-advisor-solutions/ai-preferences/orion-advisor-solutions-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/orion-advisor-solutions-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/orion-advisor-solutions/data-license/orion-advisor-solutions-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/orion-advisor-solutions-data-license.yml
created: '2026-09-10'
description: Orion Advisor Solutions, Inc. (orion.com) is a US wealth-tech provider whose two integrated divisions, Orion Advisor Technology and Orion Wealth Management, serve financial advisors and RIAs. It offers an open REST API framework (Orion Connect) covering portfolio accounting, trading/rebalancing (Eclipse), billing, reporting, planning, risk, and client engagement. API access is credential-gated and provisioned to partners on request through the Orion Developers Portal.
finops:
- has_sources: true
  method: derived
  name: Orion Advisor Solutions Finops
  primary_unit: up to 10 users
  service_category: ''
  slug: orion-advisor-solutions-finops
  template: false
image: https://orion.com/themes/custom/themekit/logo.svg
json_schemas:
- name: Hangfire.Console.Monitoring.LineDto
  property_count: 3
  slug: orion-advisor-solutions-hangfire-console-monitoring-line-dto
- name: OAS.DataModel.Billing.BillAccountItem
  property_count: 52
  slug: orion-advisor-solutions-oas-data-model-billing-bill-account-item
- name: OAS.DataModel.Billing.BillAccountStatus
  property_count: 3
  slug: orion-advisor-solutions-oas-data-model-billing-bill-account-status
- name: OAS.DataModel.Billing.BillComboForHousehold
  property_count: 3
  slug: orion-advisor-solutions-oas-data-model-billing-bill-combo-for-household
- name: OAS.DataModel.Billing.BillCompareDashboardCounts
  property_count: 8
  slug: orion-advisor-solutions-oas-data-model-billing-bill-compare-dashboard-counts
- name: OAS.DataModel.Billing.BillCompareDashboard
  property_count: 3
  slug: orion-advisor-solutions-oas-data-model-billing-bill-compare-dashboard
- name: OAS.DataModel.Billing.BillPayoutDashboardPaymentListDto
  property_count: 8
  slug: orion-advisor-solutions-oas-data-model-billing-bill-payout-dashboard-payment-list-dto
- name: OAS.DataModel.Billing.FeeHierarchyEstimate
  property_count: 9
  slug: orion-advisor-solutions-oas-data-model-billing-fee-hierarchy-estimate
- name: OAS.DataModel.Billing.FinalBillInstanceItem
  property_count: 10
  slug: orion-advisor-solutions-oas-data-model-billing-final-bill-instance-item
- name: OAS.DataModel.Billing.FinalBillInstance
  property_count: 11
  slug: orion-advisor-solutions-oas-data-model-billing-final-bill-instance
- name: OAS.DataModel.Compliance.AuditTestResultRow
  property_count: 20
  slug: orion-advisor-solutions-oas-data-model-compliance-audit-test-result-row
- name: OAS.DataModel.Confirm.CorpAction.CorpActionProcessing
  property_count: 17
  slug: orion-advisor-solutions-oas-data-model-confirm-corp-action-corp-action-processing
- name: OAS.DataModel.Confirm.DownloadSubFormatSchedulerDefaultKey
  property_count: 3
  slug: orion-advisor-solutions-oas-data-model-confirm-download-sub-format-scheduler-default-key
- name: OAS.DataModel.Confirm.PlanningName
  property_count: 21
  slug: orion-advisor-solutions-oas-data-model-confirm-planning-name
- name: OAS.DataModel.Confirm.PlanningPosition
  property_count: 12
  slug: orion-advisor-solutions-oas-data-model-confirm-planning-position
- name: OAS.DataModel.Confirm.PlanningTransaction
  property_count: 17
  slug: orion-advisor-solutions-oas-data-model-confirm-planning-transaction
- name: OAS.DataModel.FeatureFlagInputParameter
  property_count: 2
  slug: orion-advisor-solutions-oas-data-model-feature-flag-input-parameter
- name: OAS.DataModel.Portfolio.AdvisorBlob
  property_count: 16
  slug: orion-advisor-solutions-oas-data-model-portfolio-advisor-blob
- name: OAS.DataModel.Security.NewUserDto
  property_count: 6
  slug: orion-advisor-solutions-oas-data-model-security-new-user-dto
- name: OAS.DataModel.Security.UserDetailIntegration
  property_count: 4
  slug: orion-advisor-solutions-oas-data-model-security-user-detail-integration
- name: OAS.DataModel.SimpleEntity
  property_count: 2
  slug: orion-advisor-solutions-oas-data-model-simple-entity
- name: OAS.DataModel.Trading.FeeExcludedAsset
  property_count: 3
  slug: orion-advisor-solutions-oas-data-model-trading-fee-excluded-asset
- name: OAS.DataModel.Trading.TransactionSleeveCashflow
  property_count: 5
  slug: orion-advisor-solutions-oas-data-model-trading-transaction-sleeve-cashflow
- name: OAS.DataProcess.DTO.Compliance.ADVConsolidatedDetailDto
  property_count: 43
  slug: orion-advisor-solutions-oas-data-process-dto-compliance-advconsolidated-detail-dto
- name: OAS.Integrations.Eclipse.Model.EclipseCashFundingResponse
  property_count: 15
  slug: orion-advisor-solutions-oas-integrations-eclipse-model-eclipse-cash-funding-response
- name: OAS.WebApi.Domains.Compliance.DiscloseController.AdvDetailUpdateDto
  property_count: 5
  slug: orion-advisor-solutions-oas-web-api-domains-compliance-disclose-controller-adv-detail-update-dto
- name: OAS.WebApi.DTO.Authorization.ALClientDto
  property_count: 6
  slug: orion-advisor-solutions-oas-web-api-dto-authorization-alclient-dto
- name: OAS.WebApi.DTO.Authorization.ServiceTeamDto
  property_count: 10
  slug: orion-advisor-solutions-oas-web-api-dto-authorization-service-team-dto
- name: OAS.WebApi.DTO.Billing.AdvisoryFeeReportBlobDto
  property_count: 9
  slug: orion-advisor-solutions-oas-web-api-dto-billing-advisory-fee-report-blob-dto
- name: OAS.WebApi.DTO.Billing.AuditFileBlobDto
  property_count: 11
  slug: orion-advisor-solutions-oas-web-api-dto-billing-audit-file-blob-dto
- name: OAS.WebApi.DTO.Billing.AutomateCashflowSettingDto
  property_count: 6
  slug: orion-advisor-solutions-oas-web-api-dto-billing-automate-cashflow-setting-dto
- name: OAS.WebApi.DTO.Billing.BillAccountBaseDto
  property_count: 46
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-account-base-dto
- name: OAS.WebApi.DTO.Billing.BillAccountDto
  property_count: 66
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-account-dto
- name: OAS.WebApi.DTO.Billing.BillAccountGridDto
  property_count: 48
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-account-grid-dto
- name: OAS.WebApi.DTO.Billing.BillAccountRecurringAdjustmentDto
  property_count: 27
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-account-recurring-adjustment-dto
- name: OAS.WebApi.DTO.Billing.BillAccountSummaryDto
  property_count: 21
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-account-summary-dto
- name: OAS.WebApi.DTO.Billing.BillAdjustmentTypeDto
  property_count: 14
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-adjustment-type-dto
- name: OAS.WebApi.DTO.Billing.BillAdjustmentTypeHistoryDto
  property_count: 9
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-adjustment-type-history-dto
- name: OAS.WebApi.DTO.Billing.BillAssetDto
  property_count: 29
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-asset-dto
- name: OAS.WebApi.DTO.Billing.BillAssetItemDto
  property_count: 19
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-asset-item-dto
- name: OAS.WebApi.DTO.Billing.BillAssignedSchedulesDto
  property_count: 6
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-assigned-schedules-dto
- name: OAS.WebApi.DTO.Billing.BillClientGridDto
  property_count: 23
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-client-grid-dto
- name: OAS.WebApi.DTO.Billing.BillCompareNoteDto
  property_count: 14
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-compare-note-dto
- name: OAS.WebApi.DTO.Billing.BillCompareTypeDto
  property_count: 4
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-compare-type-dto
- name: OAS.WebApi.DTO.Billing.BillDataDto
  property_count: 33
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-data-dto
- name: OAS.WebApi.DTO.Billing.BillDto
  property_count: 21
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-dto
- name: OAS.WebApi.DTO.Billing.BillEntityAuditDto
  property_count: 16
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-entity-audit-dto
- name: OAS.WebApi.DTO.Billing.BillEntityDto
  property_count: 16
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-entity-dto
- name: OAS.WebApi.DTO.Billing.BillFeeCollectDetailCountDto
  property_count: 6
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-fee-collect-detail-count-dto
- name: OAS.WebApi.DTO.Billing.BillFeeCollectDetailDto
  property_count: 14
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-fee-collect-detail-dto
- name: OAS.WebApi.DTO.Billing.BillFeeCollectDetailPaymentCountDto
  property_count: 5
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-fee-collect-detail-payment-count-dto
- name: OAS.WebApi.DTO.Billing.BillFeeCollectGeneratorDto
  property_count: 7
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-fee-collect-generator-dto
- name: OAS.WebApi.DTO.Billing.BillFeeCollectInstanceDto
  property_count: 6
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-fee-collect-instance-dto
- name: OAS.WebApi.DTO.Billing.BillGeneratorInfoDto
  property_count: 18
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-generator-info-dto
- name: OAS.WebApi.DTO.Billing.BillHouseholdSummaryDto
  property_count: 9
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-household-summary-dto
- name: OAS.WebApi.DTO.Billing.BillInstanceClientDto
  property_count: 24
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-instance-client-dto
- name: OAS.WebApi.DTO.Billing.BillInstanceDto
  property_count: 21
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-instance-dto
- name: OAS.WebApi.DTO.Billing.BillLogDto
  property_count: 1
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-log-dto
- name: OAS.WebApi.DTO.Billing.BillPayMethodDto
  property_count: 4
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-pay-method-dto
- name: OAS.WebApi.DTO.Billing.BillPaymentDto
  property_count: 14
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-payment-dto
- name: OAS.WebApi.DTO.Billing.BillPayoutDashboardPaymentDto
  property_count: 16
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-payout-dashboard-payment-dto
- name: OAS.WebApi.DTO.Billing.BillPaysForAccountValidateDto
  property_count: 3
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-pays-for-account-validate-dto
- name: OAS.WebApi.DTO.Billing.BillProductDto
  property_count: 9
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-product-dto
- name: OAS.WebApi.DTO.Billing.BillProductGroupDetailDto
  property_count: 5
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-product-group-detail-dto
- name: OAS.WebApi.DTO.Billing.BillProductGroupDto
  property_count: 3
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-product-group-dto
- name: OAS.WebApi.DTO.Billing.BillScheduleDetailHistoryDto
  property_count: 12
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-schedule-detail-history-dto
- name: OAS.WebApi.DTO.Billing.BillScheduleDto
  property_count: 20
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-schedule-dto
- name: OAS.WebApi.DTO.Billing.BillScheduleElementBrokerDealerRestrictionDto
  property_count: 2
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-schedule-element-broker-dealer-restriction-dto
- name: OAS.WebApi.DTO.Billing.BillScheduleFullDto
  property_count: 24
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-schedule-full-dto
- name: OAS.WebApi.DTO.Billing.BillScheduleHistoryDto
  property_count: 19
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-schedule-history-dto
- name: OAS.WebApi.DTO.Billing.BillTransactionDto
  property_count: 37
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-transaction-dto
- name: OAS.WebApi.DTO.Billing.BillTransmitMethodDto
  property_count: 4
  slug: orion-advisor-solutions-oas-web-api-dto-billing-bill-transmit-method-dto
- name: OAS.WebApi.DTO.Billing.BillingAccountCountsDto
  property_count: 12
  slug: orion-advisor-solutions-oas-web-api-dto-billing-billing-account-counts-dto
- name: OAS.WebApi.DTO.Billing.BillingCompareDto
  property_count: 38
  slug: orion-advisor-solutions-oas-web-api-dto-billing-billing-compare-dto
- name: OAS.WebApi.DTO.Billing.BillingCompareEnhancedDto
  property_count: 3
  slug: orion-advisor-solutions-oas-web-api-dto-billing-billing-compare-enhanced-dto
- name: OAS.WebApi.DTO.Billing.BillingEngineStatusDto
  property_count: 7
  slug: orion-advisor-solutions-oas-web-api-dto-billing-billing-engine-status-dto
- name: OAS.WebApi.DTO.Billing.BillingEntitySearchItemDto
  property_count: 3
  slug: orion-advisor-solutions-oas-web-api-dto-billing-billing-entity-search-item-dto
- name: OAS.WebApi.DTO.Billing.BillingSummaryDto
  property_count: 27
  slug: orion-advisor-solutions-oas-web-api-dto-billing-billing-summary-dto
- name: OAS.WebApi.DTO.Billing.CancellationFeeAdjustmentDefaultDto
  property_count: 15
  slug: orion-advisor-solutions-oas-web-api-dto-billing-cancellation-fee-adjustment-default-dto
- name: OAS.WebApi.DTO.Billing.CancellationFeeAdjustmentDefaultHistoryDto
  property_count: 12
  slug: orion-advisor-solutions-oas-web-api-dto-billing-cancellation-fee-adjustment-default-history-dto
- name: OAS.WebApi.DTO.Billing.CashFundingGridDto
  property_count: 19
  slug: orion-advisor-solutions-oas-web-api-dto-billing-cash-funding-grid-dto
- name: OAS.WebApi.DTO.Billing.ClsBillingWizardDto
  property_count: 7
  slug: orion-advisor-solutions-oas-web-api-dto-billing-cls-billing-wizard-dto
- name: OAS.WebApi.DTO.Billing.CreateBillFeeFilesDto
  property_count: 7
  slug: orion-advisor-solutions-oas-web-api-dto-billing-create-bill-fee-files-dto
- name: OAS.WebApi.DTO.Billing.FeeHierarchyConsolidationAuditDto
  property_count: 17
  slug: orion-advisor-solutions-oas-web-api-dto-billing-fee-hierarchy-consolidation-audit-dto
- name: OAS.WebApi.DTO.Billing.FeeHierarchyConsolidationDto
  property_count: 23
  slug: orion-advisor-solutions-oas-web-api-dto-billing-fee-hierarchy-consolidation-dto
- name: OAS.WebApi.DTO.Billing.FeeHierarchyTopLevelDto
  property_count: 4
  slug: orion-advisor-solutions-oas-web-api-dto-billing-fee-hierarchy-top-level-dto
- name: OAS.WebApi.DTO.Billing.FeeHierarchyValidationDto
  property_count: 13
  slug: orion-advisor-solutions-oas-web-api-dto-billing-fee-hierarchy-validation-dto
- name: OAS.WebApi.DTO.Billing.FeeHierarchyVerboseDto
  property_count: 6
  slug: orion-advisor-solutions-oas-web-api-dto-billing-fee-hierarchy-verbose-dto
- name: OAS.WebApi.DTO.Billing.FeeTypeDto
  property_count: 7
  slug: orion-advisor-solutions-oas-web-api-dto-billing-fee-type-dto
- name: OAS.WebApi.DTO.Billing.FinalBillInstanceDto
  property_count: 6
  slug: orion-advisor-solutions-oas-web-api-dto-billing-final-bill-instance-dto
- name: OAS.WebApi.DTO.Billing.FinalBillInstanceItemAccountDto
  property_count: 14
  slug: orion-advisor-solutions-oas-web-api-dto-billing-final-bill-instance-item-account-dto
- name: OAS.WebApi.DTO.Billing.FinancialPlanningFeeDto
  property_count: 19
  slug: orion-advisor-solutions-oas-web-api-dto-billing-financial-planning-fee-dto
- name: OAS.WebApi.DTO.Billing.HouseholdExclusionDto
  property_count: 11
  slug: orion-advisor-solutions-oas-web-api-dto-billing-household-exclusion-dto
- name: OAS.WebApi.DTO.Billing.IndirectManagementFeeAdjustmentDto
  property_count: 9
  slug: orion-advisor-solutions-oas-web-api-dto-billing-indirect-management-fee-adjustment-dto
- name: OAS.WebApi.DTO.Billing.IndirectScriptDto
  property_count: 2
  slug: orion-advisor-solutions-oas-web-api-dto-billing-indirect-script-dto
- name: OAS.WebApi.DTO.Billing.InvoiceDto
  property_count: 7
  slug: orion-advisor-solutions-oas-web-api-dto-billing-invoice-dto
- name: OAS.WebApi.DTO.Billing.ManagementFeesNotPostedDto
  property_count: 12
  slug: orion-advisor-solutions-oas-web-api-dto-billing-management-fees-not-posted-dto
- name: OAS.WebApi.DTO.Billing.ManualReportFileUploadDto
  property_count: 5
  slug: orion-advisor-solutions-oas-web-api-dto-billing-manual-report-file-upload-dto
- name: OAS.WebApi.DTO.Billing.MasterPayoutScheduleDetailHistoryDto
  property_count: 10
  slug: orion-advisor-solutions-oas-web-api-dto-billing-master-payout-schedule-detail-history-dto
- name: OAS.WebApi.DTO.Billing.MasterPayoutScheduleDto
  property_count: 9
  slug: orion-advisor-solutions-oas-web-api-dto-billing-master-payout-schedule-dto
- name: OAS.WebApi.DTO.Billing.MasterPayoutScheduleFullDto
  property_count: 10
  slug: orion-advisor-solutions-oas-web-api-dto-billing-master-payout-schedule-full-dto
- name: OAS.WebApi.DTO.Billing.MasterPayoutScheduleHistoryDto
  property_count: 9
  slug: orion-advisor-solutions-oas-web-api-dto-billing-master-payout-schedule-history-dto
- name: OAS.WebApi.DTO.Billing.MockBillInfoDto
  property_count: 7
  slug: orion-advisor-solutions-oas-web-api-dto-billing-mock-bill-info-dto
- name: OAS.WebApi.DTO.Billing.PartialExclusionValidationDto
  property_count: 32
  slug: orion-advisor-solutions-oas-web-api-dto-billing-partial-exclusion-validation-dto
- name: OAS.WebApi.DTO.Billing.PayForAccountValidationDto
  property_count: 36
  slug: orion-advisor-solutions-oas-web-api-dto-billing-pay-for-account-validation-dto
- name: OAS.WebApi.DTO.Billing.PayableItemAdjustmentDto
  property_count: 16
  slug: orion-advisor-solutions-oas-web-api-dto-billing-payable-item-adjustment-dto
- name: OAS.WebApi.DTO.Billing.PayableSummaryDto
  property_count: 61
  slug: orion-advisor-solutions-oas-web-api-dto-billing-payable-summary-dto
- name: OAS.WebApi.DTO.Billing.PayeeDto
  property_count: 28
  slug: orion-advisor-solutions-oas-web-api-dto-billing-payee-dto
- name: OAS.WebApi.DTO.Billing.PayoutDashboardDto
  property_count: 32
  slug: orion-advisor-solutions-oas-web-api-dto-billing-payout-dashboard-dto
- name: OAS.WebApi.DTO.Billing.PostAuditDataDto
  property_count: 7
  slug: orion-advisor-solutions-oas-web-api-dto-billing-post-audit-data-dto
- name: OAS.WebApi.DTO.Billing.PostPaymentBatchDto
  property_count: 10
  slug: orion-advisor-solutions-oas-web-api-dto-billing-post-payment-batch-dto
- name: OAS.WebApi.DTO.Billing.PostPaymentsDto
  property_count: 29
  slug: orion-advisor-solutions-oas-web-api-dto-billing-post-payments-dto
- name: OAS.WebApi.DTO.Billing.PostedPaymentDto
  property_count: 21
  slug: orion-advisor-solutions-oas-web-api-dto-billing-posted-payment-dto
- name: OAS.WebApi.DTO.Billing.PostedPaymentReportDTO
  property_count: 8
  slug: orion-advisor-solutions-oas-web-api-dto-billing-posted-payment-report-dto
- name: OAS.WebApi.DTO.Billing.ReceiveableSummaryDto
  property_count: 19
  slug: orion-advisor-solutions-oas-web-api-dto-billing-receiveable-summary-dto
- name: OAS.WebApi.DTO.Billing.ReferralPaymentBatchDto
  property_count: 9
  slug: orion-advisor-solutions-oas-web-api-dto-billing-referral-payment-batch-dto
- name: OAS.WebApi.DTO.Billing.ReferralPaymentBatchFullDto
  property_count: 10
  slug: orion-advisor-solutions-oas-web-api-dto-billing-referral-payment-batch-full-dto
- name: OAS.WebApi.DTO.Billing.ReferralPaymentDto
  property_count: 24
  slug: orion-advisor-solutions-oas-web-api-dto-billing-referral-payment-dto
- name: OAS.WebApi.DTO.Billing.ReferralPayoutDto
  property_count: 12
  slug: orion-advisor-solutions-oas-web-api-dto-billing-referral-payout-dto
- name: OAS.WebApi.DTO.Billing.RelatedBillingClientDto
  property_count: 18
  slug: orion-advisor-solutions-oas-web-api-dto-billing-related-billing-client-dto
- name: OAS.WebApi.DTO.Billing.RevenuePayoutDetailDto
  property_count: 8
  slug: orion-advisor-solutions-oas-web-api-dto-billing-revenue-payout-detail-dto
- name: OAS.WebApi.DTO.Billing.RevenuePayoutDto
  property_count: 14
  slug: orion-advisor-solutions-oas-web-api-dto-billing-revenue-payout-dto
- name: OAS.WebApi.DTO.Billing.RevenuePayoutPaymentDto
  property_count: 15
  slug: orion-advisor-solutions-oas-web-api-dto-billing-revenue-payout-payment-dto
- name: OAS.WebApi.DTO.Billing.SecurityClassExclusionDto
  property_count: 4
  slug: orion-advisor-solutions-oas-web-api-dto-billing-security-class-exclusion-dto
- name: OAS.WebApi.DTO.Billing.SimpleBillClientStatus
  property_count: 3
  slug: orion-advisor-solutions-oas-web-api-dto-billing-simple-bill-client-status
- name: OAS.WebApi.DTO.Billing.SimpleBillingEntityDto
  property_count: 4
  slug: orion-advisor-solutions-oas-web-api-dto-billing-simple-billing-entity-dto
- name: OAS.WebApi.DTO.Billing.SimpleInvoiceDto
  property_count: 3
  slug: orion-advisor-solutions-oas-web-api-dto-billing-simple-invoice-dto
- name: OAS.WebApi.DTO.Billing.SimpleMasterPayoutScheduleDto
  property_count: 2
  slug: orion-advisor-solutions-oas-web-api-dto-billing-simple-master-payout-schedule-dto
- name: OAS.WebApi.DTO.Billing.SimplePayMethodDto
  property_count: 6
  slug: orion-advisor-solutions-oas-web-api-dto-billing-simple-pay-method-dto
- name: OAS.WebApi.DTO.Billing.SimplePayeeDto
  property_count: 9
  slug: orion-advisor-solutions-oas-web-api-dto-billing-simple-payee-dto
- name: OAS.WebApi.DTO.Billing.UndoPostedPaymentRequestDto
  property_count: 2
  slug: orion-advisor-solutions-oas-web-api-dto-billing-undo-posted-payment-request-dto
- name: OAS.WebApi.DTO.Blogging.BlogDto
  property_count: 7
  slug: orion-advisor-solutions-oas-web-api-dto-blogging-blog-dto
- name: OAS.WebApi.DTO.Blogging.EmailDto
  property_count: 7
  slug: orion-advisor-solutions-oas-web-api-dto-blogging-email-dto
- name: OAS.WebApi.DTO.Blogging.EmailListDto
  property_count: 4
  slug: orion-advisor-solutions-oas-web-api-dto-blogging-email-list-dto
- name: OAS.WebApi.DTO.Blogging.NewEmailDto
  property_count: 5
  slug: orion-advisor-solutions-oas-web-api-dto-blogging-new-email-dto
- name: OAS.WebApi.DTO.Blogging.NewsFeedCompilationDto
  property_count: 2
  slug: orion-advisor-solutions-oas-web-api-dto-blogging-news-feed-compilation-dto
- name: OAS.WebApi.DTO.Blogging.NewsFeedTypeCountDto
  property_count: 5
  slug: orion-advisor-solutions-oas-web-api-dto-blogging-news-feed-type-count-dto
- name: OAS.WebApi.DTO.Blogging.NewsfeedAdvisorMaterialDto
  property_count: 18
  slug: orion-advisor-solutions-oas-web-api-dto-blogging-newsfeed-advisor-material-dto
- name: OAS.WebApi.DTO.Blogging.NewsfeedDto
  property_count: 12
  slug: orion-advisor-solutions-oas-web-api-dto-blogging-newsfeed-dto
- name: OAS.WebApi.DTO.Blogging.NewsfeedPostGridDto
  property_count: 6
  slug: orion-advisor-solutions-oas-web-api-dto-blogging-newsfeed-post-grid-dto
- name: OAS.WebApi.DTO.Blogging.RecipientDto
  property_count: 11
  slug: orion-advisor-solutions-oas-web-api-dto-blogging-recipient-dto
- name: OAS.WebApi.DTO.Compliance.AuditDefaultRequestCategoryDto
  property_count: 6
  slug: orion-advisor-solutions-oas-web-api-dto-compliance-audit-default-request-category-dto
- name: OAS.WebApi.DTO.Compliance.AuditDefaultRequestItemDto
  property_count: 10
  slug: orion-advisor-solutions-oas-web-api-dto-compliance-audit-default-request-item-dto
- name: OAS.WebApi.DTO.Compliance.AuditRequestDto
  property_count: 12
  slug: orion-advisor-solutions-oas-web-api-dto-compliance-audit-request-dto
- name: OAS.WebApi.DTO.Compliance.AuditRequestItemDto
  property_count: 9
  slug: orion-advisor-solutions-oas-web-api-dto-compliance-audit-request-item-dto
- name: OAS.WebApi.DTO.Compliance.AuditTestExceptionResultRowDto
  property_count: 24
  slug: orion-advisor-solutions-oas-web-api-dto-compliance-audit-test-exception-result-row-dto
- name: OAS.WebApi.DTO.Compliance.AuditTestResultDto
  property_count: 22
  slug: orion-advisor-solutions-oas-web-api-dto-compliance-audit-test-result-dto
- name: OAS.WebApi.DTO.Compliance.AuditTestScheduleDto
  property_count: 27
  slug: orion-advisor-solutions-oas-web-api-dto-compliance-audit-test-schedule-dto
- name: OAS.WebApi.DTO.Compliance.AuditTestTemplateDto
  property_count: 21
  slug: orion-advisor-solutions-oas-web-api-dto-compliance-audit-test-template-dto
- name: OAS.WebApi.DTO.Compliance.CompassDashboardInformDto
  property_count: 2
  slug: orion-advisor-solutions-oas-web-api-dto-compliance-compass-dashboard-inform-dto
- name: OAS.WebApi.DTO.Compliance.CompassDashboardTestsDto
  property_count: 2
  slug: orion-advisor-solutions-oas-web-api-dto-compliance-compass-dashboard-tests-dto
- name: OAS.WebApi.DTO.Compliance.CompassDashboardVerifyDto
  property_count: 2
  slug: orion-advisor-solutions-oas-web-api-dto-compliance-compass-dashboard-verify-dto
- name: OAS.WebApi.DTO.Compliance.CompassDashboardWidgetDto
  property_count: 1
  slug: orion-advisor-solutions-oas-web-api-dto-compliance-compass-dashboard-widget-dto
- name: OAS.WebApi.DTO.Compliance.ComplianceFilterDto
  property_count: 6
  slug: orion-advisor-solutions-oas-web-api-dto-compliance-compliance-filter-dto
- name: OAS.WebApi.DTO.Compliance.DashboardRiskTileDto
  property_count: 6
  slug: orion-advisor-solutions-oas-web-api-dto-compliance-dashboard-risk-tile-dto
- name: OAS.WebApi.DTO.Compliance.DiscloseAdvAumDto
  property_count: 5
  slug: orion-advisor-solutions-oas-web-api-dto-compliance-disclose-adv-aum-dto
- name: OAS.WebApi.DTO.Compliance.DiscloseAdvCustodyDto
  property_count: 5
  slug: orion-advisor-solutions-oas-web-api-dto-compliance-disclose-adv-custody-dto
- name: OAS.WebApi.DTO.Compliance.DiscloseAdvSloaDto
  property_count: 4
  slug: orion-advisor-solutions-oas-web-api-dto-compliance-disclose-adv-sloa-dto
- name: OAS.WebApi.DTO.Compliance.InformHoldingForBccDto
  property_count: 13
  slug: orion-advisor-solutions-oas-web-api-dto-compliance-inform-holding-for-bcc-dto
- name: OAS.WebApi.DTO.Compliance.Inform.InformEmailTemplateDto
  property_count: 7
  slug: orion-advisor-solutions-oas-web-api-dto-compliance-inform-inform-email-template-dto
- name: OAS.WebApi.DTO.Compliance.Inform.InformTestEmailDto
  property_count: 3
  slug: orion-advisor-solutions-oas-web-api-dto-compliance-inform-inform-test-email-dto
- name: OAS.WebApi.DTO.Compliance.InformMonitoredProductAuditDto
  property_count: 19
  slug: orion-advisor-solutions-oas-web-api-dto-compliance-inform-monitored-product-audit-dto
- name: OAS.WebApi.DTO.Compliance.InformMonitoredProductDto
  property_count: 14
  slug: orion-advisor-solutions-oas-web-api-dto-compliance-inform-monitored-product-dto
- name: OAS.WebApi.DTO.Compliance.InformMonitoredProductImportRowDto
  property_count: 5
  slug: orion-advisor-solutions-oas-web-api-dto-compliance-inform-monitored-product-import-row-dto
- name: OAS.WebApi.DTO.Compliance.InformPreClearanceDto
  property_count: 38
  slug: orion-advisor-solutions-oas-web-api-dto-compliance-inform-pre-clearance-dto
- name: OAS.WebApi.DTO.Compliance.NonRegisteredStatesDto
  property_count: 4
  slug: orion-advisor-solutions-oas-web-api-dto-compliance-non-registered-states-dto
- name: OAS.WebApi.DTO.Compliance.ReportPdfArchiveDto
  property_count: 19
  slug: orion-advisor-solutions-oas-web-api-dto-compliance-report-pdf-archive-dto
- name: OAS.WebApi.DTO.Compliance.RiskAccountAlertDashboardDto
  property_count: 3
  slug: orion-advisor-solutions-oas-web-api-dto-compliance-risk-account-alert-dashboard-dto
- name: OAS.WebApi.DTO.Compliance.RiskAlertSettingDto
  property_count: 11
  slug: orion-advisor-solutions-oas-web-api-dto-compliance-risk-alert-setting-dto
- name: OAS.WebApi.DTO.Compliance.RiskToleranceDto
  property_count: 8
  slug: orion-advisor-solutions-oas-web-api-dto-compliance-risk-tolerance-dto
- name: OAS.WebApi.DTO.Compliance.ValidateMonitoredProductImportRowDto
  property_count: 8
  slug: orion-advisor-solutions-oas-web-api-dto-compliance-validate-monitored-product-import-row-dto
- name: OAS.WebApi.DTO.Confirm.ABConfirmCompareDifferenceDto
  property_count: 15
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-abconfirm-compare-difference-dto
- name: OAS.WebApi.DTO.Confirm.AccountMerge.AccountMergeBatchDetailUpdateDto
  property_count: 4
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-account-merge-account-merge-batch-detail-update-dto
- name: OAS.WebApi.DTO.Confirm.AccountRestore.AccountRestoreBatchStatusDetailDto
  property_count: 16
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-account-restore-account-restore-batch-status-detail-dto
- name: OAS.WebApi.DTO.Confirm.AccountRestore.AccountRestoreSimpleDto
  property_count: 15
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-account-restore-account-restore-simple-dto
- name: OAS.WebApi.DTO.Confirm.AccountRestore.AccountRestoreSummaryDto
  property_count: 5
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-account-restore-account-restore-summary-dto
- name: OAS.WebApi.DTO.Confirm.AccountRestore.RestoreAccountDto
  property_count: 2
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-account-restore-restore-account-dto
- name: OAS.WebApi.DTO.Confirm.AggregatorDto
  property_count: 2
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-aggregator-dto
- name: OAS.WebApi.DTO.Confirm.AggregatorIdTokenDto
  property_count: 2
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-aggregator-id-token-dto
- name: OAS.WebApi.DTO.Confirm.AggregatorTokenResponseDto
  property_count: 2
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-aggregator-token-response-dto
- name: OAS.WebApi.DTO.Confirm.Alternative.AIPAssetReviewCompareDto
  property_count: 42
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-alternative-aipasset-review-compare-dto
- name: OAS.WebApi.DTO.Confirm.Alternative.AIPAssetReviewDto
  property_count: 18
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-alternative-aipasset-review-dto
- name: OAS.WebApi.DTO.Confirm.Alternative.AIPAssetReviewIngestResultDto
  property_count: 20
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-alternative-aipasset-review-ingest-result-dto
- name: OAS.WebApi.DTO.Confirm.Alternative.AssetValuationDto
  property_count: 54
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-alternative-asset-valuation-dto
- name: OAS.WebApi.DTO.Confirm.Alternative.AssetVerboseValidationDto
  property_count: 20
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-alternative-asset-verbose-validation-dto
- name: OAS.WebApi.DTO.Confirm.Alternative.TransactionAlternativeValidationDto
  property_count: 66
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-alternative-transaction-alternative-validation-dto
- name: OAS.WebApi.DTO.Confirm.CorpAction.CorpActionProcessingStatusDto
  property_count: 36
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-corp-action-corp-action-processing-status-dto
- name: OAS.WebApi.DTO.Confirm.CorpAction.CorpActionProcessingTaskDto
  property_count: 4
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-corp-action-corp-action-processing-task-dto
- name: OAS.WebApi.DTO.Confirm.CorpAction.CorpActionTransactionV2Dto
  property_count: 30
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-corp-action-corp-action-transaction-v2-dto
- name: OAS.WebApi.DTO.Confirm.CorpAction.CorporateActionProcessingDetailDto
  property_count: 55
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-corp-action-corporate-action-processing-detail-dto
- name: OAS.WebApi.DTO.Confirm.CorpAction.CorporateActionProcessingDto
  property_count: 16
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-corp-action-corporate-action-processing-dto
- name: OAS.WebApi.DTO.Confirm.CustomImportDto
  property_count: 3
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-custom-import-dto
- name: OAS.WebApi.DTO.Confirm.CustomImportFileDto
  property_count: 8
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-custom-import-file-dto
- name: OAS.WebApi.DTO.Confirm.DataQueryEntityExcludeDto
  property_count: 9
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-data-query-entity-exclude-dto
- name: OAS.WebApi.DTO.Confirm.DatabaseBackupFileRestoreHistoryDto
  property_count: 14
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-database-backup-file-restore-history-dto
- name: OAS.WebApi.DTO.Confirm.DownloadFileDetailDto
  property_count: 19
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-download-file-detail-dto
- name: OAS.WebApi.DTO.Confirm.DownloadFileDto
  property_count: 14
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-download-file-dto
- name: OAS.WebApi.DTO.Confirm.DownloadFileImportFileDto
  property_count: 3
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-download-file-import-file-dto
- name: OAS.WebApi.DTO.Confirm.DownloadFileImportFilesMultiDownloadSourceDto
  property_count: 3
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-download-file-import-files-multi-download-source-dto
- name: OAS.WebApi.DTO.Confirm.DownloadFileImportMultiFileDto
  property_count: 4
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-download-file-import-multi-file-dto
- name: OAS.WebApi.DTO.Confirm.DownloadFormatDto
  property_count: 8
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-download-format-dto
- name: OAS.WebApi.DTO.Confirm.DownloadFormatMarkupDto
  property_count: 1
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-download-format-markup-dto
- name: OAS.WebApi.DTO.Confirm.DownloadFormatRectypeDto
  property_count: 1
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-download-format-rectype-dto
- name: OAS.WebApi.DTO.Confirm.DownloadFormatSourceDefaultDto
  property_count: 77
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-download-format-source-default-dto
- name: OAS.WebApi.DTO.Confirm.DownloadFormatVerboseDto
  property_count: 9
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-download-format-verbose-dto
- name: OAS.WebApi.DTO.Confirm.DownloadSubFormatSchedulerDefaultDto
  property_count: 46
  slug: orion-advisor-solutions-oas-web-api-dto-confirm-download-sub-format-scheduler-default-dto
- name: OAS.WebApi.DTO.Portfolio.AccountDto
  property_count: 99
  slug: orion-advisor-solutions-oas-web-api-dto-portfolio-account-dto
- name: OAS.WebApi.DTO.Portfolio.AccountVerboseValidationDto
  property_count: 35
  slug: orion-advisor-solutions-oas-web-api-dto-portfolio-account-verbose-validation-dto
- name: OAS.WebApi.DTO.Portfolio.BillAccountItemDto
  property_count: 48
  slug: orion-advisor-solutions-oas-web-api-dto-portfolio-bill-account-item-dto
- name: OAS.WebApi.DTO.Portfolio.BlobBaseDto
  property_count: 8
  slug: orion-advisor-solutions-oas-web-api-dto-portfolio-blob-base-dto
- name: OAS.WebApi.DTO.Portfolio.RelatedHouseholdValidationDto
  property_count: 28
  slug: orion-advisor-solutions-oas-web-api-dto-portfolio-related-household-validation-dto
- name: OAS.WebApi.DTO.Portfolio.UpdateSsnDto
  property_count: 2
  slug: orion-advisor-solutions-oas-web-api-dto-portfolio-update-ssn-dto
- name: OAS.WebApi.DTO.Reporting.Custom.CustomReportFullDto
  property_count: 26
  slug: orion-advisor-solutions-oas-web-api-dto-reporting-custom-custom-report-full-dto
- name: OAS.WebApi.DTO.Reporting.RepPayableSummaryDto
  property_count: 8
  slug: orion-advisor-solutions-oas-web-api-dto-reporting-rep-payable-summary-dto
- name: OAS.WebApi.DTO.Reporting.RepPayableSummaryParamsDto
  property_count: 3
  slug: orion-advisor-solutions-oas-web-api-dto-reporting-rep-payable-summary-params-dto
- name: OAS.WebApi.DTO.Security.DatabaseDto
  property_count: 9
  slug: orion-advisor-solutions-oas-web-api-dto-security-database-dto
- name: OAS.WebApi.DTO.Security.RightDto
  property_count: 8
  slug: orion-advisor-solutions-oas-web-api-dto-security-right-dto
- name: OAS.WebApi.DTO.Security.UserDetailDto
  property_count: 13
  slug: orion-advisor-solutions-oas-web-api-dto-security-user-detail-dto
- name: OAS.WebApi.DTO.Security.UserInfoDetailsDto
  property_count: 25
  slug: orion-advisor-solutions-oas-web-api-dto-security-user-info-details-dto
- name: OAS.WebApi.DTO.Security.UserProfileDto
  property_count: 28
  slug: orion-advisor-solutions-oas-web-api-dto-security-user-profile-dto
- name: OAS.WebApi.DTO.SimpleEntityCheckedDto
  property_count: 3
  slug: orion-advisor-solutions-oas-web-api-dto-simple-entity-checked-dto
- name: OAS.WebApi.DTO.Trading.TradeFileDto
  property_count: 11
  slug: orion-advisor-solutions-oas-web-api-dto-trading-trade-file-dto
- name: OAS.WebApi.DTO.Trading.TransactionTypeDto
  property_count: 4
  slug: orion-advisor-solutions-oas-web-api-dto-trading-transaction-type-dto
- name: OAS.WebApi.DTO.Utility.BatchProcessingDto
  property_count: 17
  slug: orion-advisor-solutions-oas-web-api-dto-utility-batch-processing-dto
- name: OAS.WebApi.DTO.Utility.FileImportDto
  property_count: 8
  slug: orion-advisor-solutions-oas-web-api-dto-utility-file-import-dto
- name: OAS.WebApi.DTO.ValidateImport.ValidateFileImportDto
  property_count: 1
  slug: orion-advisor-solutions-oas-web-api-dto-validate-import-validate-file-import-dto
- name: OAT.Integrations.Schwab.SII.Dto.SchwabSIIUploadFileDto
  property_count: 4
  slug: orion-advisor-solutions-oat-integrations-schwab-sii-dto-schwab-siiupload-file-dto
- name: OAT.Utilities.Email.EmailResult
  property_count: 2
  slug: orion-advisor-solutions-oat-utilities-email-email-result
jsonld:
- class_count: 120
  name: Orion Advisor Solutions Context
  property_count: 767
  slug: orion-advisor-solutions-context
layout: provider
mcp_servers:
- description: Remote MCP server at gateway.oriondenali.ai over streamable HTTP requiring OAuth; 19 tools listed.
  name: Orion Advisor Solutions (Orion connector for Claude)
  slug: orion-advisor-solutions-orion-connector-for-claude
modified: '2026-11-11'
name: Orion Advisor Solutions
nav: Providers
network: true
overview: 'Orion Advisor Solutions publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 577 APIs, including Advisor Trading/Buy Sell API, Advisor Trading/Core API, Advisor Trading/Instances API, and 574 more. Tagged areas include Wealth Management, Fintech, Financial Advisors, Portfolio Accounting, and Trading Rebalancing.


  The Orion Advisor Solutions catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Orion Advisor Solutions'' developer surface includes changelog, authentication, pricing, signup flow, support, engineering blog, sandbox, and 42 more developer resources.'
plans:
- name: Orion Advisor Solutions Plans Pricing
  plan_count: 6
  slug: orion-advisor-solutions-plans-pricing
- name: Orion Advisor Solutions Price Estimates
  plan_count: 0
  slug: orion-advisor-solutions-price-estimates
random_paper: 9
rate_limits:
- limit_count: 0
  name: Orion Advisor Solutions Rate Limits
  slug: orion-advisor-solutions-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Orion Advisor Solutions API Rules
  rule_count: 50
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 9
  slug: orion-advisor-solutions-rules
score:
  band: exemplar
  composite: 69.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 64.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 68.96
  coverage:
    artifact_dirs: 45
    catalog_earned: 77.8
    catalog_earned_first_party: 12.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 22.0
    contract_quality: 63.0
    developer_ergonomics: 71.5
    discoverability: 76.7
    operational_transparency: 40.5
  previous_composite: 69.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 577
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/orion-advisor-solutions/orion-advisor-solutions-2026-10-11T112208.png
security:
- kind: authentication
  name: Orion Advisor Solutions Authentication
  slug: orion-advisor-solutions-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Orion Advisor Solutions Domain Security
  slug: orion-advisor-solutions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Orion Advisor Solutions Trust Center
  slug: orion-advisor-solutions-trust-center
  summary_line: SOC 1 Type 1, SOC 1 Type 2, SOC 2 Type 2, ISO/IEC 27001:2022, ISO/IEC 42001:2023
skill_count: 4
skills:
- name: add-portfolio-transactions
  slug: orion-advisor-solutions-add-portfolio-transactions
  url: https://artifacts.apis.io/orion-advisor-solutions/skills/orion-advisor-solutions-add-portfolio-transactions.md
- name: authenticate-and-list-portfolio
  slug: orion-advisor-solutions-authenticate-and-list-portfolio
  url: https://artifacts.apis.io/orion-advisor-solutions/skills/orion-advisor-solutions-authenticate-and-list-portfolio.md
- name: fuse-notifications
  slug: orion-advisor-solutions-fuse-notifications
  url: https://artifacts.apis.io/orion-advisor-solutions/skills/orion-advisor-solutions-fuse-notifications.md
- name: household-meeting-prep
  slug: orion-advisor-solutions-household-meeting-prep
  url: https://artifacts.apis.io/orion-advisor-solutions/skills/orion-advisor-solutions-household-meeting-prep.md
slug: orion-advisor-solutions
tags:
- Wealth Management
- Fintech
- Financial Advisors
- Portfolio Accounting
- Trading Rebalancing
- Financial Planning
- Billing
- Reporting
- Risk Management
- RIA-technology
website: https://orion.com
---
