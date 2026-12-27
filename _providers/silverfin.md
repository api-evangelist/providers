---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 101
  human_in_the_loop: 1
  name: Silverfin Agentic Access
  operation_count: 192
  slug: silverfin-agentic-access
  summary_line: 192 operations · 101 acting · 1 human-in-the-loop
api_count: 3
apis:
- description: 'Silverfin''s public v4 REST API and SyncAPI for accountancy automation: companies, periods, accounts, reconciliations, reports, adjustments, budgets, workflows, users, permanent documents, exports, and'
  name: Silverfin API v4
  slug: silverfin-api-v4
- baseURL: https://live.getsilverfin.com/api/v4
  baseurl_source: declared
  description: The Account Mapping Lists API from Silverfin — 2 operation(s) for account mapping lists.
  name: Silverfin Account Mapping Lists API
  phrasing_intents:
  - id: getAccountMappingLists
    intent: List account mapping lists
    question: What account mapping lists exist for my firm?
  - id: getAccountMappingByAccountMappingListId
    intent: List mappings in an account mapping list
    question: Which chart of accounts mappings are in a given account mapping list?
  phrasing_ops: 2
  slug: silverfin-account-mapping-lists-api
- baseURL: https://live.getsilverfin.com/api/v4
  baseurl_source: declared
  description: The Accountancy Synchronisation Entities API from Silverfin — 1 operation(s) for accountancy synchronisation entities.
  name: Silverfin Accountancy Synchronisation Entities API
  phrasing_intents:
  - id: getAccountancySyncEntities
    intent: List accountancy synchronisation entities
    question: Which accountancy synchronisation entities are set up for my firm?
  phrasing_ops: 1
  slug: silverfin-accountancy-synchronisation-entities-api
- baseURL: https://live.getsilverfin.com/api/v4
  baseurl_source: declared
  description: The Accounts API from Silverfin — 3 operation(s) for accounts.
  name: Silverfin Accounts API
  phrasing_intents:
  - id: createNewAccount
    intent: Create a company account
    question: How do I add a new bank or nominal account to a company?
  - id: getCompanyAccounts
    intent: List a company's chart of accounts
    question: What bank and nominal accounts exist in a company?
  - id: updateBatchAccountContent
    intent: Update several company accounts in one request
    question: How do I update many accounts in a company with a single bulk request?
  - id: getAccountContent
    intent: Get a company account
    question: What number and name does a specific company account have?
  - id: updateAccountContent
    intent: Update a company account
    question: How do I change the name of an existing company account?
  phrasing_ops: 5
  slug: silverfin-accounts-api
- baseURL: https://live.getsilverfin.com/api/v4
  baseurl_source: declared
  description: The App API from Silverfin — 2 operation(s) for app.
  name: Silverfin App API
  phrasing_intents:
  - id: getAppLinkByUser
    intent: List app links for the current user
    question: Which links have I registered in Silverfin?
  - id: createAppLink
    intent: Register an app link in a menu
    question: How do I add a link to my e-signing flow in the Silverfin menu?
  - id: deleteAppLink
    intent: Delete an app link
    question: How do I remove an app link I registered?
  phrasing_ops: 3
  slug: silverfin-app-api
- baseURL: https://live.getsilverfin.com/api/v4
  baseurl_source: declared
  description: The Budgets API from Silverfin — 5 operation(s) for budgets.
  name: Silverfin Budgets API
  phrasing_intents:
  - id: getBudgetEntriesList
    intent: List a company's budgets
    question: What budgets exist for a company?
  - id: getBudgetEntryContent
    intent: Get a budget's details
    question: What are the details of one budget?
  - id: getBudgetEntryAccountIds
    intent: List the accounts in a budget
    question: Which accounts are included in a budget?
  - id: getBudgetEntryEndDates
    intent: List a budget's end dates
    question: When does a budget end?
  - id: getBudgetEntriesListByAccountId
    intent: List budget entries for accounts and end dates
    question: How do I see budget entries for certain accounts?
  phrasing_ops: 5
  slug: silverfin-budgets-api
- baseURL: https://live.getsilverfin.com/api/v4
  baseurl_source: declared
  description: The Client Meetings API from Silverfin — 4 operation(s) for client meetings.
  name: Silverfin Client Meetings API
  phrasing_intents:
  - id: getClientMeetingsList
    intent: List completed client meetings
    question: Which client meetings have been completed for a company?
  - id: createClientMeetingAttachment
    intent: Upload an attachment to the current client meeting
    question: How do I attach a file to the client meeting in progress?
  - id: getCurrentClientMeeting
    intent: Get the current client meeting
    question: What talking points and action points are in the client meeting that is in progress?
  - id: getClientMeeting
    intent: Get a completed client meeting
    question: How do I read the talking points and action points from a past client meeting?
  phrasing_ops: 4
  slug: silverfin-client-meetings-api
- baseURL: https://live.getsilverfin.com/api/v4
  baseurl_source: declared
  description: The Companies API from Silverfin — 10 operation(s) for companies.
  name: Silverfin Companies API
  phrasing_intents:
  - id: getCompanies
    intent: List a firm's companies
    question: Which companies are set up in my Silverfin firm?
  - id: createCompany
    intent: Add a company to a firm
    question: How do I add a new client company to my firm?
  - id: getArchivedCompanyList
    intent: List a firm's archived companies
    question: Which companies have been archived in my firm?
  - id: updateArchivedCompany
    intent: Unarchive a company
    question: How do I bring an archived company back into a firm?
  - id: deleteCompany
    intent: Archive a company
    question: How do I archive a company I no longer need?
  - id: getCompanyDetails
    intent: Get a company's details
    question: What are the details of a specific company in my firm?
  - id: updateCompanyDetails
    intent: Update a company's details
    question: How do I change a company's year-end or address?
  - id: getAllPeople
    intent: List a company's people
    question: Who are the people registered with a company?
  phrasing_ops: 17
  slug: silverfin-companies-api
- baseURL: https://live.getsilverfin.com/api/v4
  baseurl_source: declared
  description: The Company Templates API from Silverfin — 1 operation(s) for company templates.
  name: Silverfin Company Templates API
  phrasing_intents:
  - id: getClientTemplatesList
    intent: List client templates
    question: Which client templates are available for my firm?
  phrasing_ops: 1
  slug: silverfin-company-templates-api
- baseURL: https://live.getsilverfin.com/api/v4
  baseurl_source: declared
  description: The Exports API from Silverfin — 7 operation(s) for exports.
  name: Silverfin Exports API
  phrasing_intents:
  - id: getExportFileInstancesList
    intent: List export file instances for a period
    question: Which export file instances have been created for a period?
  - id: createExportFileInstance
    intent: Create an export file instance
    question: How do I kick off an export file instance from an export file?
  - id: getExportFileInstanceContent
    intent: Get the content of an export file instance
    question: Where do I download the file once an export file instance is created?
  - id: getExportFilesList
    intent: List export files for a period
    question: What export files are available for a period?
  - id: getExportPdfInstancesList
    intent: List export PDF instances for a period
    question: Which PDF export instances have been created for a period?
  - id: createExportPdfInstance
    intent: Create an export PDF instance
    question: How do I generate a PDF export instance from a template?
  - id: getExportPdfInstanceContent
    intent: Get details of an export PDF instance
    question: What state is an export PDF instance in, and where is its download link?
  - id: moveExportPdfInstanceToDocuments
    intent: Move a PDF export instance to documents
    question: How do I file an export PDF instance into a permanent folder?
  phrasing_ops: 9
  slug: silverfin-exports-api
- baseURL: https://live.getsilverfin.com/api/v4
  baseurl_source: declared
  description: The Financials API from Silverfin — 24 operation(s) for financials.
  name: Silverfin Financials API
  phrasing_intents:
  - id: getAnalyticalDimensionsList
    intent: List analytical dimensions for a company
    question: What analytical dimensions are set up for a company?
  - id: getOpenTransactions
    intent: List open payables and receivables
    question: Which payables and receivables are still open for a company?
  - id: getAccountsValuesByPeriodId
    intent: List account balances for a period
    question: What are the balances of all accounts in a period?
  - id: getAccountContentByPeriodId
    intent: Get one account's values for a period
    question: What are the values of a specific account in a period?
  - id: updateAccountContentByPeriodId
    intent: Set a period's account reconciliation template
    question: How do I change the reconciliation template for an account in a period?
  - id: getAccountCustomProperties
    intent: List an account's custom properties for a period
    question: What custom properties are set on an account in a period?
  - id: createAccountCustomProperties
    intent: Set a custom property on a chart of accounts account
    question: How do I attach a custom property to a general ledger account?
  - id: deleteAccountCustomProperty
    intent: Delete an account custom property
    question: How do I remove a custom property from an account?
  phrasing_ops: 35
  slug: silverfin-financials-api
- baseURL: https://live.getsilverfin.com/api/v4
  baseurl_source: declared
  description: The Groups API from Silverfin — 5 operation(s) for groups.
  name: Silverfin Groups API
  phrasing_intents:
  - id: getGroupsList
    intent: List groups in a firm
    question: Which groups exist in my Silverfin firm?
  - id: createGroup
    intent: Create a group
    question: How do I create a new group for my firm?
  - id: deleteGroup
    intent: Delete a group
    question: Can I delete a group I no longer use?
  - id: getCompaniesFromGroupList
    intent: List companies in a group
    question: Which companies belong to a particular group?
  - id: addCompanyToGroupById
    intent: Add a company to a group
    question: How do I add an existing company to a group?
  - id: deleteCompanyFromGroupById
    intent: Remove a company from a group
    question: Can I take a company out of a group?
  - id: deleteUserFromGroupById
    intent: Remove a user from a group
    question: Can I take a user out of a group?
  - id: getUsersFromGroupList
    intent: List users in a group
    question: Which users are in a given group?
  phrasing_ops: 9
  slug: silverfin-groups-api
- baseURL: https://live.getsilverfin.com/api/v4
  baseurl_source: declared
  description: The Insights API from Silverfin — 2 operation(s) for insights.
  name: Silverfin Insights API
  phrasing_intents:
  - id: getInsightsSegmentResults
    intent: Get the latest run results of an Insights segment
    question: What did my Insights segment find in the latest run?
  - id: runInsightsSegment
    intent: Run an Insights segment
    question: How do I kick off an Insights segment run?
  phrasing_ops: 2
  slug: silverfin-insights-api
- baseURL: https://live.getsilverfin.com/api/v4
  baseurl_source: declared
  description: The Live Export Documents API from Silverfin — 3 operation(s) for live export documents.
  name: Silverfin Live Export Documents API
  phrasing_intents:
  - id: createLiveExportDocumentInExportPdfInstance
    intent: Upload a document to a live export PDF block
    question: How do I add a document to a live export PDF block?
  - id: getLiveExportDocumentsList
    intent: List live export documents
    question: Which live export documents exist for my firm?
  - id: createLiveExportDocument
    intent: Add a live export document
    question: How do I add a new live export document that sends data to a URL?
  - id: getLiveExportDocument
    intent: Get a live export document
    question: What URL is a specific live export document set up to send to?
  - id: updateLiveExportDocument
    intent: Update a live export document
    question: How do I change the URL of an existing live export document?
  phrasing_ops: 5
  slug: silverfin-live-export-documents-api
- baseURL: https://live.getsilverfin.com/api/v4
  baseurl_source: declared
  description: The Periods API from Silverfin — 4 operation(s) for periods.
  name: Silverfin Periods API
  phrasing_intents:
  - id: getPeriods
    intent: List a company's accounting periods
    question: Which accounting periods exist for a client company?
  - id: createPeriod
    intent: Add an accounting period
    question: How do I add a new accounting period for a company?
  - id: updatePeriodsPublicFlag
    intent: Make periods public or private
    question: How do I make a period and all earlier ones public?
  - id: getPeriodDetails
    intent: Get one period's details
    question: What are the details of a specific accounting period?
  - id: getPeriodCustomProperties
    intent: Get custom properties on a period
    question: Can I read custom properties set on a period?
  - id: createPeriodCustomProperties
    intent: Set custom properties on a period
    question: How do I attach custom fields to an accounting period?
  phrasing_ops: 6
  slug: silverfin-periods-api
- baseURL: https://live.getsilverfin.com/api/v4
  baseurl_source: declared
  description: The Permanent API from Silverfin — 5 operation(s) for permanent.
  name: Silverfin Permanent API
  phrasing_intents:
  - id: createPermanentDocument
    intent: Create a permanent document
    question: How do I save a document in a client's permanent folder?
  - id: deletePermanentDocument
    intent: Delete a permanent document
    question: How do I delete a permanent document?
  - id: getPermanentDocumentContent
    intent: Get a permanent document
    question: Can I download a permanent document?
  - id: updatePermanentDocument
    intent: Rename or move a permanent document
    question: How do I change the name of a permanent document?
  - id: createPermanentFolder
    intent: Create a permanent folder
    question: How do I create a folder for permanent documents?
  - id: deletePermanentFolder
    intent: Delete a permanent folder
    question: How do I delete a permanent folder?
  - id: getPermanentFolderContent
    intent: List a permanent folder's contents
    question: What documents are in a permanent folder?
  - id: updatePermanentFolder
    intent: Rename or change visibility of a permanent folder
    question: Can I switch an existing permanent folder from public to private?
  phrasing_ops: 10
  slug: silverfin-permanent-api
- baseURL: https://live.getsilverfin.com/api/v4
  baseurl_source: declared
  description: The Personal Income Tax API from Silverfin — 4 operation(s) for personal income tax.
  name: Silverfin Personal Income Tax API
  phrasing_intents:
  - id: attachPersonalIncomeTaxDocument
    intent: Attach a PDF to a personal income tax year
    question: How do I upload a PDF to a client's personal income tax year?
  - id: updatePersonalIncomeTaxMetadata
    intent: Set a personal income tax deadline
    question: How do I set a personal income tax deadline for a year?
  - id: getPersonalIncomeTaxQuestionnaire
    intent: Get a client's personal income tax questionnaire
    question: What did a client answer on their personal income tax questionnaire?
  - id: createPersonalIncomeTaxQuestionnaire
    intent: Submit a personal income tax questionnaire
    question: How do I submit a client's personal income tax questionnaire?
  - id: createPersonalIncomeTaxTaxOnWeb
    intent: Submit personal income tax data from TaxOnWeb
    question: How do I push Belgian tax codes from TaxOnWeb into personal income tax?
  phrasing_ops: 5
  slug: silverfin-personal-income-tax-api
- baseURL: https://live.getsilverfin.com/api/v4
  baseurl_source: declared
  description: The Remarks API from Silverfin — 4 operation(s) for remarks.
  name: Silverfin Remarks API
  phrasing_intents:
  - id: getRemarksList
    intent: List remarks in a period
    question: What remarks have been left on a company's period?
  - id: createRemark
    intent: Leave a remark in a period
    question: How do I leave a note on a company's period?
  - id: deleteRemark
    intent: Delete a remark
    question: How do I remove a remark from a company?
  - id: getCommentsListFromRemark
    intent: List comments on a remark
    question: What comments have been left on a remark?
  - id: createComment
    intent: Comment on a remark
    question: How do I reply to a remark?
  - id: updateRemarkFlag
    intent: Mark a remark done or undone
    question: How do I mark a remark as done?
  phrasing_ops: 6
  slug: silverfin-remarks-api
- baseURL: https://live.getsilverfin.com/api/v4
  baseurl_source: declared
  description: The Sync Authentication API from Silverfin — 2 operation(s) for sync authentication.
  name: Silverfin Sync Authentication API
  phrasing_intents:
  - id: postFByFirmIdOauthToken
    intent: Exchange an OAuth code for tokens
    question: How do I get an access token and refresh token for a firm?
  - id: authorizeUser
    intent: Start the OAuth authorization flow
    question: Where do I send the user to start OAuth authorization?
  phrasing_ops: 2
  slug: silverfin-sync-authentication-api
- baseURL: https://live.getsilverfin.com/api/v4
  baseurl_source: declared
  description: The Sync Company-Specific API from Silverfin — 4 operation(s) for sync company-specific.
  name: Silverfin Sync Company-Specific API
  phrasing_intents:
  - id: getSyncCompanyInfo
    intent: Get a company's sync state
    question: Is a company's bookkeeping data currently in sync?
  - id: resetSyncBookkeepingData
    intent: Reset a company's bookkeeping data
    question: How do I clear bookkeeping data for a company?
  - id: setSyncCompanySettings
    intent: Update a company's sync settings
    question: How do I change which financial years Silverfin computes retained earnings for?
  - id: submitSyncTransactions
    intent: Submit bookkeeping transactions
    question: How do I send new bookkeeping transactions to Silverfin?
  phrasing_ops: 4
  slug: silverfin-sync-company-specific-api
- baseURL: https://live.getsilverfin.com/api/v4
  baseurl_source: declared
  description: The Sync Firm-Related API from Silverfin — 3 operation(s) for sync firm-related.
  name: Silverfin Sync Firm-Related API
  phrasing_intents:
  - id: getSyncCompanies
    intent: List companies set up for API sync
    question: Which companies in my firm are configured to sync with my app?
  - id: getSyncSettings
    intent: Get sync settings and limits
    question: What is the maximum number of analytical dimensions per transaction?
  - id: setSyncReferences
    intent: Set sync references for companies
    question: How do I configure which companies sync with my app?
  phrasing_ops: 3
  slug: silverfin-sync-firm-related-api
- baseURL: https://live.getsilverfin.com/api/v4
  baseurl_source: declared
  description: The Sync Webhooks API from Silverfin — 2 operation(s) for sync webhooks.
  name: Silverfin Sync Webhooks API
  phrasing_intents:
  - id: getSyncWebhooksList
    intent: List sync webhooks
    question: Which webhooks are registered for my syncs?
  - id: createSyncWebhook
    intent: Register a sync webhook
    question: How do I register a webhook for my syncs?
  - id: deleteSyncWebhook
    intent: Destroy a sync webhook
    question: How do I remove a sync webhook?
  phrasing_ops: 3
  slug: silverfin-sync-webhooks-api
- baseURL: https://live.getsilverfin.com/api/v4
  baseurl_source: declared
  description: The Talking Points API from Silverfin — 1 operation(s) for talking points.
  name: Silverfin Talking Points API
  phrasing_intents:
  - id: createClientMeetingAttachment
    intent: Upload an attachment to a client meeting
    question: How do I attach a file to the current client meeting for a company?
  phrasing_ops: 1
  slug: silverfin-talking-points-api
- baseURL: https://live.getsilverfin.com/api/v4
  baseurl_source: declared
  description: The Templates API from Silverfin — 16 operation(s) for templates.
  name: Silverfin Templates API
  phrasing_intents:
  - id: getAccountTemplatesList
    intent: List account templates
    question: What account templates exist for my firm?
  - id: createAccountTemplate
    intent: Create an account template
    question: How do I create a new account template?
  - id: deleteAccountTemplate
    intent: Delete an account template
    question: How do I remove an account template?
  - id: getAccountTemplateContent
    intent: Get an account template
    question: What account range and text does a specific account template use?
  - id: updateAccountTemplate
    intent: Update an account template
    question: How do I change the name of an existing account template?
  - id: deleteSharedPartfromAccountTemplate
    intent: Remove a shared part from an account template
    question: How do I remove a shared part from an account template?
  - id: addSharedPartToAccountTemplate
    intent: Add a shared part to an account template
    question: How do I insert a shared part into an account template?
  - id: getExportFileTemplatesList
    intent: List export file templates
    question: What export file templates exist for my firm?
  phrasing_ops: 31
  slug: silverfin-templates-api
- baseURL: https://live.getsilverfin.com/api/v4
  baseurl_source: declared
  description: The User API from Silverfin — 3 operation(s) for user.
  name: Silverfin User API
  phrasing_intents:
  - id: getCurrentUserDetails
    intent: Get the logged-in user's profile
    question: Which user is currently logged in to my Silverfin account?
  - id: getCurrentUserEmail
    intent: Get the logged-in user's email
    question: What email address is attached to the user I'm signed in as?
  - id: getCurrentUserFirm
    intent: Get the firm the user belongs to
    question: Which firm does the current user work for?
  phrasing_ops: 3
  slug: silverfin-user-api
- baseURL: https://live.getsilverfin.com/api/v4
  baseurl_source: declared
  description: The Users API from Silverfin — 6 operation(s) for users.
  name: Silverfin Users API
  phrasing_intents:
  - id: getActiveUsersList
    intent: List active users in a firm
    question: Which users are active in my Silverfin firm?
  - id: createUser
    intent: Add a new user to a firm
    question: How do I add a new accountant or bookkeeper to my firm?
  - id: getInactiveUsersList
    intent: List inactive users in a firm
    question: Who are the inactive users in my firm?
  - id: updateInactiveUser
    intent: Reactivate an inactive user
    question: How do I bring an inactive user back into my firm?
  - id: deleteUser
    intent: Deactivate a user
    question: How do I deactivate a user who left the firm?
  - id: updateUser
    intent: Update a user's settings
    question: Can I change a user's email notifications or locale?
  - id: getUserCompaniesList
    intent: List companies a user can access
    question: Which companies does a given user have access to?
  - id: addCompanyToUserById
    intent: Give a user access to a company
    question: How do I give a user access to a specific company?
  phrasing_ops: 9
  slug: silverfin-users-api
- baseURL: https://live.getsilverfin.com/api/v4
  baseurl_source: declared
  description: The Webhooks API from Silverfin — 2 operation(s) for webhooks.
  name: Silverfin Webhooks API
  phrasing_intents:
  - id: getWebhooksList
    intent: List a company's webhooks
    question: Which webhooks are registered for my company?
  - id: createWebhook
    intent: Register a webhook
    question: How do I get notified when certain events happen in Silverfin?
  - id: deleteWebhook
    intent: Destroy a webhook
    question: How do I stop a webhook from firing?
  phrasing_ops: 3
  slug: silverfin-webhooks-api
- baseURL: https://live.getsilverfin.com/api/v4
  baseurl_source: declared
  description: The Workflows API from Silverfin — 7 operation(s) for workflows.
  name: Silverfin Workflows API
  phrasing_intents:
  - id: addFirmWorkflowToCompany
    intent: Add a FirmWorkflow to a company
    question: How do I add a FirmWorkflow to a company?
  - id: getPeriodWorkflowsList
    intent: List workflows in a period
    question: Which workflows are in a company's period?
  - id: archiveWorkflow
    intent: Archive a workflow
    question: How do I archive a workflow?
  - id: updateInactiveWorkflow
    intent: Reactivate an archived workflow
    question: How do I reactivate an archived workflow?
  - id: getWorkflowReconciliationTextsList
    intent: List reconciliations in a workflow
    question: Which reconciliations are in a workflow?
  - id: getWorkflowStatus
    intent: Get a workflow's status
    question: What is the status of a workflow?
  - id: getActiveFirmWorkflowsList
    intent: List active FirmWorkflows in a firm
    question: Which FirmWorkflows are active in my firm?
  phrasing_ops: 7
  slug: silverfin-workflows-api
artifact_total: 51
asyncapis:
- description: ''
  name: Silverfin Webhooks
  slug: silverfin-webhooks
common:
- group: other
  href: https://artifacts.apis.io/silverfin/capabilities/silverfin-capability-edges.yml
  title: Silverfin Business Capability Map
  type: CapabilityMap
  url: capabilities/silverfin-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/silverfin/agentic-access/silverfin-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/silverfin-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/silverfin/rules/silverfin-rules.yml
  title: ''
  type: Spectral
  url: rules/silverfin-rules.yml
- group: design
  href: https://artifacts.apis.io/silverfin/json-ld/silverfin-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/silverfin-context.jsonld
- group: design
  href: https://artifacts.apis.io/silverfin/vocabulary/silverfin-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/silverfin-vocabulary.yml
- group: other
  href: https://artifacts.apis.io/silverfin/hosts/silverfin-hosts.yml
  title: ''
  type: Hosts
  url: hosts/silverfin-hosts.yml
- group: other
  href: https://artifacts.apis.io/silverfin/vendors/silverfin-vendors.yml
  title: ''
  type: Vendors
  url: vendors/silverfin-vendors.yml
- group: build
  href: https://artifacts.apis.io/silverfin/packages/silverfin-packages.yml
  title: ''
  type: SDKs
  url: packages/silverfin-packages.yml
- group: company
  title: ''
  type: Website
  url: https://silverfin.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.silverfin.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.silverfin.com/docs/where-to-start
- group: docs
  title: ''
  type: APIReference
  url: https://developer.silverfin.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.silverfin.com/reference/get-started-1
- group: auth
  href: https://artifacts.apis.io/silverfin/authentication/silverfin-authentication.yml
  title: ''
  type: Authentication
  url: authentication/silverfin-authentication.yml
- group: auth
  href: https://artifacts.apis.io/silverfin/scopes/silverfin-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/silverfin-scopes.yml
- group: design
  href: https://artifacts.apis.io/silverfin/conventions/silverfin-conventions.yml
  title: ''
  type: Conventions
  url: conventions/silverfin-conventions.yml
- group: design
  href: https://artifacts.apis.io/silverfin/errors/silverfin-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/silverfin-problem-types.yml
- group: design
  href: https://artifacts.apis.io/silverfin/lifecycle/silverfin-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/silverfin-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.silverfin.com
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.silverfin.com/docs/changelog
- group: operate
  href: https://artifacts.apis.io/silverfin/changelog/silverfin-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/silverfin-changelog.yml
- group: design
  href: https://artifacts.apis.io/silverfin/asyncapi/silverfin-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/silverfin-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/silverfin/mcp/silverfin-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/silverfin-mcp.yml
- group: build
  href: https://artifacts.apis.io/silverfin/cli/silverfin-cli.yml
  title: ''
  type: CLI
  url: cli/silverfin-cli.yml
- group: build
  href: https://artifacts.apis.io/silverfin/packages/silverfin-packages.yml
  title: ''
  type: Packages
  url: packages/silverfin-packages.yml
- group: design
  href: https://artifacts.apis.io/silverfin/data-model/silverfin-data-model.yml
  title: ''
  type: DataModel
  url: data-model/silverfin-data-model.yml
- group: design
  href: https://artifacts.apis.io/silverfin/conformance/silverfin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/silverfin-conformance.yml
- group: agent
  href: https://artifacts.apis.io/silverfin/llms/silverfin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/silverfin-llms.txt
- group: agent
  href: https://artifacts.apis.io/silverfin/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/silverfin
- group: build
  title: ''
  type: Postman
  url: https://developer.silverfin.com/reference/postman-library-setup
- group: operate
  title: ''
  type: Support
  url: https://community.silverfin.com
- group: auth
  href: https://artifacts.apis.io/silverfin/security/silverfin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/silverfin-domain-security.yml
created: '2026-07-17'
description: Silverfin is a cloud connected-accounting platform for accountancy firms and finance teams that standardises and automates the financial close. It pulls ledger data from bookkeeping systems, runs working papers, reconciliations and analytical review through a Liquid-based templating language, and produces reports, PDF exports and compliance filings. Founded in Ghent, Belgium and now part of Visma, Silverfin exposes a v4 REST API plus a dedicated SyncAPI that let third-party bookkeeping software and integrators submit transactions, manage companies, periods and accounts, drive workflows, generate exports, and subscribe to webhooks — all over OAuth 2.0.
image: https://github.com/silverfin.png
json_schemas:
- name: AccountWithTypePayload
  property_count: 45
  slug: silverfin-account-with-type-payload
- name: ActionPayload
  property_count: 0
  slug: silverfin-action-payload
- name: ExportFileTemplateInfo
  property_count: 9
  slug: silverfin-export-file-template-info
- name: ExportFileTemplateNew
  property_count: 12
  slug: silverfin-export-file-template-new
- name: ExportFileTemplateNewWithLocale
  property_count: 12
  slug: silverfin-export-file-template-new-with-locale
- name: ExtraFieldLabelsPayload
  property_count: 0
  slug: silverfin-extra-field-labels-payload
- name: InsightsSegmentResults
  property_count: 9
  slug: silverfin-insights-segment-results
- name: InsightsSegmentRunPending
  property_count: 5
  slug: silverfin-insights-segment-run-pending
- name: InsightsSegmentRunRecentlyFinished
  property_count: 6
  slug: silverfin-insights-segment-run-recently-finished
- name: RetainedEarningsAccountPayload
  property_count: 45
  slug: silverfin-retained-earnings-account-payload
- name: SyncPoint
  property_count: 0
  slug: silverfin-sync-point
- name: SyncReference
  property_count: 0
  slug: silverfin-sync-reference
- name: WebhookEvent
  property_count: 0
  slug: silverfin-webhook-event
jsonld:
- class_count: 27
  name: Silverfin Context
  property_count: 102
  slug: silverfin-context
layout: provider
modified: '2026-07-21'
name: Silverfin
nav: Providers
network: true
overview: 'Silverfin publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Account Mapping Lists API, Accountancy Synchronisation Entities API, Accounts API, and 25 more. Tagged areas include Company, Business Applications, Accounting, Financial Close, and Bookkeeping.


  The Silverfin catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Silverfin''s developer surface includes documentation, API reference, getting-started guide, authentication, changelog, CLI, support, and 26 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Silverfin API Rules
  rule_count: 14
  severity_counts:
    error: 9
    hint: 0
    info: 2
    warn: 3
  slug: silverfin-rules
scopes:
- name: Silverfin Scopes
  scope_count: 19
  slug: silverfin-scopes
  summary_line: 19 scopes · authorizationCode
score:
  band: developing
  composite: 48.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 15.1
      score: 22.2
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 47.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.73
  coverage:
    artifact_dirs: 34
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 74.4
    developer_ergonomics: 64.5
    discoverability: 78.6
    operational_transparency: 40.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - belgium
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 48.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 27
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/silverfin/silverfin-2026-09-02T155512.png
security:
- kind: authentication
  name: Silverfin Authentication
  slug: silverfin-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Silverfin Domain Security
  slug: silverfin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Generate an export PDF from a period
  slug: silverfin-generate-export-pdf
  url: https://artifacts.apis.io/silverfin/skills/silverfin-generate-export-pdf.md
- name: Manage company accounts
  slug: silverfin-manage-company-accounts
  url: https://artifacts.apis.io/silverfin/skills/silverfin-manage-company-accounts.md
- name: Sync bookkeeping transactions into Silverfin
  slug: silverfin-sync-bookkeeping-transactions
  url: https://artifacts.apis.io/silverfin/skills/silverfin-sync-bookkeeping-transactions.md
slug: silverfin
tags:
- Company
- Business Applications
- Accounting
- Financial Close
- Bookkeeping
- Reporting
- Compliance
- Fintech
- Software-as-a-Service
- Belgium
website: https://silverfin.com
---
