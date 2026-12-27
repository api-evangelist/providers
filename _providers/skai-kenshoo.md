---
access_model:
  confidence: high
  label: Enterprise
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - https://skai.io/pricing/
  - https://developers.skai.io/
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: First-party hosted, remote Model Context Protocol servers exposing the Skai platform to AI assistants. The Reporting MCP is read-only and publishes five tools — fetch_report, relevant_columns, get_tod
  name: Skai MCP Servers
  slug: skai-mcp-servers
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Accounts API from Skai (Kenshoo) — 8 operation(s) for accounts.
  name: Skai (Kenshoo) Accounts API
  phrasing_intents:
  - id: requestAddon
    intent: Request an add-on for a billing account
    question: How do I request an add-on for a billing account?
  - id: optionsApiV1AccountsByBillingAccountIdAddOnsRequest
    intent: Check CORS for add-on requests on an account
    question: What CORS preflight does the add-on request endpoint accept?
  - id: requestAddonNew
    intent: Request an add-on for a billing account (new endpoint)
    question: Is there a newer endpoint for requesting an add-on on a billing account?
  - id: optionsApiV1AccountsAddonRequest
    intent: Describe the accounts addon request endpoint
    question: What does the CORS preflight response for the addon request endpoint say?
  - id: getAddonsData
    intent: Get add-on data for a billing account
    question: What add-ons are enabled on a billing account?
  - id: optionsApiV1AccountsByBillingAccountIdAddons
    intent: Describe account addons per billing account
    question: What do the CORS preflight options say for addons on one billing account?
  - id: getSpendDataNew
    intent: Get spend data for a billing account (new endpoint)
    question: Is there a newer endpoint for getting spend data for a billing account?
  - id: optionsApiV1AccountsSpend
    intent: Check CORS for spend data (new endpoint)
    question: What CORS preflight does the new spend data endpoint accept?
  phrasing_ops: 16
  slug: skai-kenshoo-accounts-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: Create, update, and retrieve ad groups. > **Scope:** This API covers common ad group attributes — name, bid, status, and targeting basics. > For the full range of ad group settings use [Bulk Update (O
  name: Skai (Kenshoo) Ad Groups API
  phrasing_intents:
  - id: getAdGroups
    intent: List ad groups
    question: Which ad groups are running in a campaign?
  - id: updateAdGroups
    intent: Edit an existing ad group
    question: How do I change the bid on an ad group?
  - id: createAdGroups
    intent: Create an ad group
    question: How do I add a new ad group to a campaign?
  phrasing_ops: 3
  slug: skai-kenshoo-ad-groups-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Add Ons API from Skai (Kenshoo) — 3 operation(s) for add ons.
  name: Skai (Kenshoo) Add Ons API
  phrasing_intents:
  - id: getAddonUsage
    intent: Get usage for one add-on
    question: How many units has a specific add-on used?
  - id: optionsApiV1AddOnsByAddonId
    intent: Describe the add-ons endpoint
    question: What does the add-ons endpoint accept for a given add-on ID?
  - id: getAddonsUsage
    intent: Get usage across all add-ons
    question: What is the total usage across every add-on?
  - id: optionsApiV1AddOns
    intent: Describe the add-ons collection
    question: What does the add-ons collection endpoint accept?
  - id: updateAddonUsage
    intent: Update add-on usage data
    question: How do I record new usage for an add-on?
  - id: optionsApiV1AddOnsByBillingAccountIdUsage
    intent: Describe add-on usage by billing account
    question: What does the add-on usage endpoint accept for a billing account?
  phrasing_ops: 6
  slug: skai-kenshoo-add-ons-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: Create, update, and retrieve ads. > **Scope:** This API covers status updates and tag management for ads. > For full ad creation and attribute management use [Bulk Update (One File)](#tag/Bulk-Update)
  name: Skai (Kenshoo) Ads API
  phrasing_intents:
  - id: createAds
    intent: Create a product ad
    question: How do I create a new product ad in Skai?
  phrasing_ops: 1
  slug: skai-kenshoo-ads-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Agencies API from Skai (Kenshoo) — 5 operation(s) for agencies.
  name: Skai (Kenshoo) Agencies API
  phrasing_intents:
  - id: getApiV2AgenciesByAgencyIdMonitoringResultsExplanationFile
    intent: Download a test result explanation file
    question: Where can I download the explanation file for a monitoring test?
  - id: optionsApiV2AgenciesByAgencyIdMonitoringResultsExplanationFile
    intent: Check CORS for a test result explanation file
    question: Which CORS preflight response does the test result explanation file endpoint accept?
  - id: getTestStatusByAlgoType
    intent: Get monitoring data for one algorithm type
    question: How do I see monitoring data for one algorithm type of a test?
  - id: optionsApiV1AgenciesByAgencyIdMonitoringTestsByTestIdAlgoTypesByAlgoTypeDatasourcesByDatasourceIdMonitoringData
    intent: Check CORS for one algorithm type's monitoring data
    question: Which CORS preflight does the per-algorithm monitoring data endpoint accept?
  - id: getTestStatuses
    intent: List all test statuses for an agency
    question: Which monitoring tests are running for my agency?
  - id: optionsApiV1AgenciesByAgencyIdMonitoringTestsStatuses
    intent: Check CORS for all test statuses
    question: Which CORS preflight does the all-test-statuses endpoint accept?
  - id: getTestStatusById
    intent: Get one monitoring test's status
    question: Has a specific monitoring test finished?
  - id: optionsApiV1AgenciesByAgencyIdMonitoringTestsByTestId
    intent: Check CORS for one monitoring test status
    question: Which CORS preflight does the per-test status endpoint accept?
  phrasing_ops: 10
  slug: skai-kenshoo-agencies-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Asynchronous Reports API from Skai (Kenshoo) — 5 operation(s) for asynchronous reports.
  name: Skai (Kenshoo) Asynchronous Reports API
  phrasing_intents:
  - id: runAsyncReportById
    intent: Run an existing report by ID
    question: How do I trigger a report that was already created in the Skai interface?
  - id: getAsyncReportStatus
    intent: Check an asynchronous report's status
    question: Has my long-running report finished processing yet?
  - id: runAsyncReport
    intent: Run a legacy Fusion/Structure report (deprecated)
    question: How do I run a legacy Fusion or Structure template report?
  - id: asyncAnalysisReport
    intent: Run an analysis grid report (recommended)
    question: How do I run a large analysis grid report without blocking?
  - id: downloadAsyncReport
    intent: Download a completed report file
    question: How do I download the file of a report that finished running?
  phrasing_ops: 5
  slug: skai-kenshoo-asynchronous-reports-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Automated Actions API from Skai (Kenshoo) — 1 operation(s) for automated actions.
  name: Skai (Kenshoo) Automated Actions API
  phrasing_intents:
  - id: updateAutomatedActions
    intent: Update an automated action
    question: How do I change the recipients or scheduling of an automated action?
  phrasing_ops: 1
  slug: skai-kenshoo-automated-actions-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The AutomatedAction API from Skai (Kenshoo) — 1 operation(s) for automatedaction.
  name: Skai (Kenshoo) Automated Action API
  phrasing_intents:
  - id: CreateAutomatedAction
    intent: Create an automated action
    question: How do I set up an automated action that emails me when a campaign is ready?
  phrasing_ops: 1
  slug: skai-kenshoo-automatedaction-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Available Columns API from Skai (Kenshoo) — 1 operation(s) for available columns.
  name: Skai (Kenshoo) Available Columns API
  phrasing_intents:
  - id: getAvailableColumns
    intent: List columns available for an Analysis Grid report
    question: Which columns can I include in an Analysis Grid report for a product asset?
  phrasing_ops: 1
  slug: skai-kenshoo-available-columns-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Brands API from Skai (Kenshoo) — 2 operation(s) for brands.
  name: Skai (Kenshoo) Brands API
  phrasing_intents:
  - id: getAgencyBrands
    intent: List brands for an agency
    question: Which brands are set up for an agency?
  - id: optionsApiV1BrandsByAgencyId
    intent: Describe the brands endpoint for an agency
    question: What does the brands endpoint for an agency accept for cross-origin requests?
  - id: createAgencyBrand
    intent: Add a brand to an agency
    question: How do I add a new brand to an agency?
  - id: optionsApiV1Brands
    intent: Describe the brands collection endpoint
    question: What does the brands collection endpoint accept for cross-origin requests?
  phrasing_ops: 4
  slug: skai-kenshoo-brands-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Budget Oversight API from Skai (Kenshoo) — 4 operation(s) for budget oversight.
  name: Skai (Kenshoo) Budget Oversight API
  phrasing_intents:
  - id: getApiV2BudgetOversight([09]+)WidgetData
    intent: Get budget oversight widget data (v2)
    question: Where can I see daily budget consumption for a single budget oversight ID?
  - id: optionsApiV2BudgetOversight([09]+)WidgetData
    intent: Describe the budget oversight widget data endpoint (v2)
    question: What methods and headers does the v2 budget oversight widget data endpoint accept?
  - id: getBudgetOversightCurrencies
    intent: List currencies for budget oversight
    question: Which currencies can I use for budget oversight?
  - id: optionsApiV1BudgetOversightCurrencies
    intent: Describe budget oversight currencies (v1)
    question: What does the budget oversight currencies endpoint accept?
  - id: getBudgetOversightFilters
    intent: List budget oversight filters
    question: What filters can I apply to budget oversight?
  - id: optionsApiV1BudgetOversightAvailableFilters
    intent: Describe budget oversight filters (v1)
    question: What does the budget oversight filters endpoint accept?
  - id: getBudgetOversightWidgetData
    intent: Get v1 budget oversight widget data
    question: Which v1 endpoint returns the widget data for a budget oversight?
  - id: optionsApiV1BudgetOversight([09]+)WidgetData
    intent: Describe the budget oversight widget data endpoint (v1)
    question: What does the v1 budget oversight widget data endpoint accept?
  phrasing_ops: 8
  slug: skai-kenshoo-budget-oversight-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: '<dl> <span>Publishers:</span> <span style="color: white; padding: 8px; background-color: #4CAF50;" >Search</span> <span style="color: white; padding: 8px; background-color: #2196F3;" >Social (excl. Me'
  name: Skai (Kenshoo) Bulk Update API
  phrasing_intents:
  - id: bulkUpdate
    intent: Upload a bulk changes file
    question: How do I create and update campaigns, ad groups and keywords across publishers in one call?
  phrasing_ops: 1
  slug: skai-kenshoo-bulk-update-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Campaign attribution window config API from Skai (Kenshoo) — 1 operation(s) for campaign attribution window config.
  name: Skai (Kenshoo) Campaign attribution window config API
  phrasing_intents:
  - id: getAttributions
    intent: Get attribution window configs for campaigns
    question: What attribution window is set for a Meta campaign?
  - id: updateAttributions
    intent: Update attribution window configs
    question: How do I change the attribution window for a campaign?
  - id: createAttributions
    intent: Create attribution window configs
    question: How do I set an attribution window for a new campaign?
  phrasing_ops: 3
  slug: skai-kenshoo-campaign-attribution-window-config-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: Create, update, and retrieve campaigns. > **Scope:** This API covers common campaign attributes — name, budget, bid, status, dates, and campaign type. > For the full range of campaign settings (target
  name: Skai (Kenshoo) Campaigns API
  phrasing_intents:
  - id: getCampaigns
    intent: List campaigns
    question: Which campaigns are running in a profile?
  - id: updateCampaigns
    intent: Edit existing campaigns
    question: Can I change the budget or status of campaigns I already have?
  - id: createCampaigns
    intent: Create new campaigns
    question: How do I launch a new campaign in Skai?
  phrasing_ops: 3
  slug: skai-kenshoo-campaigns-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Chats API from Skai (Kenshoo) — 5 operation(s) for chats.
  name: Skai (Kenshoo) Chats API
  phrasing_intents:
  - id: abortChatExchange
    intent: Abort a chat exchange
    question: How do I stop a chat exchange that is still running?
  - id: optionsApiV1ChatsByChatIdExchangesByExchangeIdAbort
    intent: Describe aborting a chat exchange
    question: What does the abort endpoint for a chat exchange allow?
  - id: listChatExchanges
    intent: List exchanges in a chat
    question: What questions have been exchanged in a chat?
  - id: createChatExchange
    intent: Ask a question in a chat
    question: How do I ask a new question in an existing chat?
  - id: optionsApiV1ChatsByChatIdExchanges
    intent: Describe listing chat exchanges
    question: What does the exchanges list endpoint for a chat allow?
  - id: listChats
    intent: List my chats
    question: Which chats have I started?
  - id: createChat
    intent: Start a new chat
    question: How do I start a fresh chat?
  - id: optionsApiV1Chats
    intent: Describe the chats endpoint
    question: What does the chats endpoint allow?
  phrasing_ops: 12
  slug: skai-kenshoo-chats-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Columns API from Skai (Kenshoo) — 2 operation(s) for columns.
  name: Skai (Kenshoo) Columns API
  phrasing_intents:
  - id: getDynamicColumns
    intent: Look up a custom column
    question: How do I find the definition of a custom column by name?
  - id: createDynamicColumns
    intent: Create custom columns
    question: How do I add new custom columns for a data source?
  - id: deleteDynamicColumns
    intent: Delete custom columns
    question: How do I remove custom columns I no longer use?
  - id: editDynamicColumns
    intent: Change which profiles use a column
    question: How do I restrict a custom column to only certain profiles?
  phrasing_ops: 4
  slug: skai-kenshoo-columns-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Configuration API from Skai (Kenshoo) — 2 operation(s) for configuration.
  name: Skai (Kenshoo) Configuration API
  phrasing_intents:
  - id: getConfigurationHomepageValues
    intent: Get homepage values for a configuration field
    question: What homepage values are configured for a given field type?
  - id: optionsApiV1ConfigurationByConfigurationTypeByConfigurationFieldHomepageValues
    intent: Describe the homepage values endpoint
    question: What does the homepage values endpoint for a configuration field accept?
  - id: getConfigurationValues
    intent: Get all values for a configuration field
    question: What values are set for a configuration field?
  - id: optionsApiV1ConfigurationByConfigurationTypeByConfigurationFieldValues
    intent: Get allowed values of a configuration field
    question: What values can I set for a configuration field?
  phrasing_ops: 4
  slug: skai-kenshoo-configuration-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The End Test API from Skai (Kenshoo) — 1 operation(s) for end test.
  name: Skai (Kenshoo) End Test API
  phrasing_intents:
  - id: endTestOptions
    intent: End a test
    question: How do I end a test?
  phrasing_ops: 1
  slug: skai-kenshoo-end-test-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Entities Creator API from Skai (Kenshoo) — 10 operation(s) for entities creator.
  name: Skai (Kenshoo) Entities Creator API
  phrasing_intents:
  - id: createItems
    intent: Create a set of item sets
    question: How do I create a new set of item sets?
  - id: optionsApiV1EntitiesCreatorItemsets
    intent: Get item set creation options
    question: What does item set creation accept before I send it?
  - id: bulkUpdateCampaignAmazonDsp
    intent: Edit an Amazon DSP campaign
    question: How do I edit an Amazon DSP campaign?
  - id: bulkCreateCampaignAmazonDsp
    intent: Create an Amazon DSP campaign
    question: How do I create an Amazon DSP campaign?
  - id: optionsApiV1EntitiesCreatorOrderDsp
    intent: Get Amazon DSP campaign creation options
    question: What does Amazon DSP campaign creation accept before I send it?
  - id: updateCampaignAmazonDsp
    intent: Edit an Amazon DSP ad group
    question: How do I change the targeting of an Amazon DSP ad group?
  - id: createCampaignAmazonDsp
    intent: Get an Amazon DSP campaign
    question: How do I look up an Amazon DSP campaign by its order ID?
  - id: optionsApiV1EntitiesCreatorOrderDspByOrderId
    intent: Get an Amazon DSP order
    question: Is there already an Amazon DSP order for a given line item?
  phrasing_ops: 24
  slug: skai-kenshoo-entities-creator-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Error Report API from Skai (Kenshoo) — 1 operation(s) for error report.
  name: Skai (Kenshoo) Error Report API
  phrasing_intents:
  - id: getErrorReport
    intent: Get an execution error report
    question: What errors occurred in a plan execution?
  phrasing_ops: 1
  slug: skai-kenshoo-error-report-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The External Reports API from Skai (Kenshoo) — 1 operation(s) for external reports.
  name: Skai (Kenshoo) External Reports API
  phrasing_intents:
  - id: getExternalReports
    intent: List or get an external score provider
    question: Which external score providers are configured for a profile?
  - id: updateExternalReport
    intent: Replace an external score provider's config
    question: How do I change the configuration of an existing ESP?
  - id: createExternalReport
    intent: Create an external score provider
    question: How do I add a new external score provider to a profile?
  - id: deleteExternalReport
    intent: Delete an external score provider
    question: How do I permanently remove an external score provider?
  phrasing_ops: 4
  slug: skai-kenshoo-external-reports-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Functions API from Skai (Kenshoo) — 1 operation(s) for functions.
  name: Skai (Kenshoo) Functions API
  phrasing_intents:
  - id: getFunctions
    intent: List available functions
    question: Which functions can I call in the Skai Functions API?
  phrasing_ops: 1
  slug: skai-kenshoo-functions-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Homepage API from Skai (Kenshoo) — 2 operation(s) for homepage.
  name: Skai (Kenshoo) Homepage API
  phrasing_intents:
  - id: getBudgetOversight
    intent: Get a homepage budget oversight
    question: What budget oversight settings does a homepage have?
  - id: updateBudgetOversight
    intent: Update a homepage budget oversight
    question: How do I change the budget oversight on a homepage?
  - id: createBudgetOversight
    intent: Create a homepage budget oversight
    question: How do I set up budget oversight for a homepage?
  - id: optionsApiV1Homepage([09]+)BudgetOversight
    intent: Describe homepage budget oversight
    question: What does the budget oversight endpoint on a homepage accept?
  - id: checkBudgetOversightNameUnique
    intent: Check if a homepage budget oversight name is unique
    question: Is a budget oversight name already taken on a homepage?
  - id: optionsApiV1Homepage([09]+)BudgetOversightIsNameUnique
    intent: Describe homepage budget oversight name uniqueness check
    question: What does the homepage budget oversight name uniqueness check accept?
  phrasing_ops: 6
  slug: skai-kenshoo-homepage-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Homepage Auth API from Skai (Kenshoo) — 1 operation(s) for homepage auth.
  name: Skai (Kenshoo) Homepage Auth API
  phrasing_intents:
  - id: getUserPermissions
    intent: Get my homepage user permissions
    question: Which homepage permissions do I have?
  - id: optionsApiV1HomepageAuthUserPermissions
    intent: Describe the homepage permissions endpoint
    question: What does the homepage user permissions endpoint accept for CORS?
  phrasing_ops: 2
  slug: skai-kenshoo-homepage-auth-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Homepage Context API from Skai (Kenshoo) — 2 operation(s) for homepage context.
  name: Skai (Kenshoo) Homepage Context API
  phrasing_intents:
  - id: getHomepageScope
    intent: Get the homepage context scope
    question: What profiles are evaluated for a homepage context?
  - id: optionsApiV1HomepageContext([09]+)Scope
    intent: Describe the homepage scope endpoint
    question: What does the homepage scope endpoint accept for cross-origin requests?
  - id: getBestPracticesInfo
    intent: Get homepage best practices info
    question: What best practices apply to a homepage context?
  - id: optionsApiV1HomepageContext([09]+)BestPracticeInfo
    intent: Describe the homepage best practices info endpoint
    question: What does the homepage best practice info endpoint accept for cross-origin requests?
  phrasing_ops: 4
  slug: skai-kenshoo-homepage-context-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Incrementality API from Skai (Kenshoo) — 17 operation(s) for incrementality.
  name: Skai (Kenshoo) Incrementality API
  phrasing_intents:
  - id: updateDataSource
    intent: Update an incrementality data source (v1)
    question: How do I update a data source in the v1 incrementality API?
  - id: optionsApiV1IncrementalityAgenciesByAgencyIdDataSourcesByDataSourceId
    intent: Check v1 data source update options
    question: What does the v1 incrementality API accept when updating a data source?
  - id: getDataSourceInfo
    intent: Look up a data source's info by name
    question: What information do I need to provide when requesting a data source by name for an agency?
  - id: optionsApiV1IncrementalityAgenciesByAgencyIdDataSourcesInfo
    intent: Check v1 data source lookup by name options
    question: What does the v1 incrementality API accept when looking up a data source by name?
  - id: getDataLoadTaskForAgency
    intent: Get an incrementality data load task (v1)
    question: How do I check the status of a data load task in the v1 incrementality API?
  - id: optionsApiV1IncrementalityAgenciesByAgencyIdDataLoadTasksByDataLoadTaskId
    intent: Check v1 data load task options
    question: What does the v1 incrementality API accept when fetching a data load task?
  - id: uploadSourceFile
    intent: Upload a source file for incrementality data
    question: How do I upload a file to use as incrementality source data?
  - id: optionsApiV1IncrementalityFilesUpload
    intent: Check incrementality file upload options
    question: What does the incrementality API accept when uploading a source file?
  phrasing_ops: 36
  slug: skai-kenshoo-incrementality-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: Operations that can take more than a few seconds are defined as **jobs**. Initiating such operations will return a _job_id_, which can then be used to query the status of the job, and once completed t
  name: Skai (Kenshoo) Jobs API
  phrasing_intents:
  - id: getJobResults
    intent: Download a job's results file
    question: How do I download the file output of a completed Skai job?
  - id: getJobStatus
    intent: Check a job's status
    question: Has my Skai job finished yet?
  phrasing_ops: 2
  slug: skai-kenshoo-jobs-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: 'Manage dimension tags on Meta ad groups. > **Scope:** This section covers applying and removing Skai dimension labels on Meta ad groups. <dl> <span>Publishers:</span> <span style="color: white; paddin'
  name: Skai (Kenshoo) Meta Ad Groups API
  phrasing_intents:
  - id: getApiV2AdGroups
    intent: List ad groups
    question: Which ad groups exist in my Meta campaigns?
  - id: putApiV2AdGroups
    intent: Edit an existing ad group
    question: How do I change the bid on an ad group I already created?
  - id: postApiV2AdGroups
    intent: Create a Meta ad group
    question: How do I create a new ad group in a Meta campaign?
  - id: getAdGroupTags
    intent: List tags on ad groups
    question: Which tags are assigned to my ad groups?
  - id: updateAdGroupTags
    intent: Add or remove tags on ad groups
    question: How do I tag an ad group for reporting?
  phrasing_ops: 5
  slug: skai-kenshoo-meta-ad-groups-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: 'Manage dimension tags on Meta ads. > **Scope:** This section covers applying and removing Skai dimension labels on Meta ads. <dl> <span>Publishers:</span> <span style="color: white; padding: 8px; back'
  name: Skai (Kenshoo) Meta Ads API
  phrasing_intents:
  - id: getApiV2Ads
    intent: List ads
    question: Which ads are running in my account?
  - id: putApiV2Ads
    intent: Edit an existing ad
    question: How do I pause an ad I already created?
  - id: postApiV2Ads
    intent: Create an ad
    question: How do I create a new ad in an ad group?
  - id: getAdsTags
    intent: List tags assigned to ads
    question: Which tags are assigned to my ads?
  - id: updateAdsTags
    intent: Add or remove tags on ads
    question: How do I tag an ad for reporting?
  phrasing_ops: 5
  slug: skai-kenshoo-meta-ads-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: 'Manage dimension tags on Meta campaigns. > **Scope:** This section covers applying and removing Skai dimension labels on Meta campaigns. > For Meta campaign creation and full management, contact your '
  name: Skai (Kenshoo) Meta Campaigns API
  phrasing_intents:
  - id: getApiV2Campaigns
    intent: List campaigns
    question: Which campaigns are running in my account?
  - id: putApiV2Campaigns
    intent: Edit an existing campaign
    question: How do I edit a campaign I already created?
  - id: postApiV2Campaigns
    intent: Create a new campaign
    question: How do I create a new campaign?
  - id: getCampaignTags
    intent: List campaign tags
    question: What tags are assigned to my campaigns?
  - id: updateCampaignTags
    intent: Add or remove campaign tags
    question: How do I tag a campaign?
  phrasing_ops: 5
  slug: skai-kenshoo-meta-campaigns-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Metric Meta Data API from Skai (Kenshoo) — 1 operation(s) for metric meta data.
  name: Skai (Kenshoo) Metric Meta Data API
  phrasing_intents:
  - id: deleteMetricMetaData
    intent: Delete metric metadata
    question: How do I remove custom metric metadata?
  phrasing_ops: 1
  slug: skai-kenshoo-metric-meta-data-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Operators API from Skai (Kenshoo) — 1 operation(s) for operators.
  name: Skai (Kenshoo) Operators API
  phrasing_intents:
  - id: getOperatorsConfig
    intent: Get the operators configuration
    question: What operators are configured for my account?
  phrasing_ops: 1
  slug: skai-kenshoo-operators-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Pacing Monitor API from Skai (Kenshoo) — 3 operation(s) for pacing monitor.
  name: Skai (Kenshoo) Pacing Monitor API
  phrasing_intents:
  - id: getBudgetOversightByOwner
    intent: List my budget oversight plans
    question: Which budget oversight plans do I own?
  - id: exportMediaPlan
    intent: Export a media plan
    question: How do I export a media plan for reporting?
  - id: optionsApiV1PacingMonitorMediaPlanExport
    intent: Describe the media plan export endpoint
    question: What does the media plan export endpoint accept?
  - id: importMediaPlan
    intent: Import a media plan
    question: How do I import a media plan into pacing?
  - id: optionsApiV1PacingMonitorMediaPlanImport
    intent: Describe the media plan import endpoint
    question: What does the media plan import endpoint accept?
  phrasing_ops: 5
  slug: skai-kenshoo-pacing-monitor-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Plans API from Skai (Kenshoo) — 1 operation(s) for plans.
  name: Skai (Kenshoo) Plans API
  phrasing_intents:
  - id: getPlans
    intent: List plans
    question: Which plans are available for managing campaigns?
  phrasing_ops: 1
  slug: skai-kenshoo-plans-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Portfolio Manager API from Skai (Kenshoo) — 2 operation(s) for portfolio manager.
  name: Skai (Kenshoo) Portfolio Manager API
  phrasing_intents:
  - id: getManualPacing
    intent: Get a portfolio's manual pacing settings
    question: What manual pacing is set on a portfolio?
  - id: updateManualPacing
    intent: Update a portfolio's manual pacing settings
    question: How do I change the pacing on a portfolio?
  - id: optionsApiV1PortfolioManagerByKsnamePortfoliosByPortfolioIdManualPacing
    intent: Check CORS for a portfolio's manual pacing
    question: What CORS preflight response does the manual pacing endpoint return?
  - id: getApiV1PortfolioManagerByKsnamePortfoliosByPortfolioIdPlannedBudgets
    intent: Get a portfolio's planned budgets
    question: What planned budgets are set on a portfolio?
  - id: putApiV1PortfolioManagerByKsnamePortfoliosByPortfolioIdPlannedBudgets
    intent: Update a portfolio's planned budgets
    question: How do I change a portfolio's planned budgets?
  - id: optionsApiV1PortfolioManagerByKsnamePortfoliosByPortfolioIdPlannedBudgets
    intent: Check CORS for a portfolio's planned budgets
    question: What CORS preflight does the planned budgets endpoint return?
  phrasing_ops: 6
  slug: skai-kenshoo-portfolio-manager-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: 'Retrieve and update portfolio budgets and settings. <dl> <span>Publishers:</span> <span style="color: white; padding: 8px; background-color: #4CAF50;" >Search</span> <span style="color: white; padding'
  name: Skai (Kenshoo) Portfolios API
  phrasing_intents:
  - id: getPortfolios
    intent: List portfolios
    question: Which portfolios exist in my Skai account?
  - id: updatePortfolios
    intent: Edit an existing portfolio
    question: How do I edit a portfolio that already exists?
  - id: createPortfolios
    intent: Create a new portfolio
    question: How do I create a new portfolio?
  phrasing_ops: 3
  slug: skai-kenshoo-portfolios-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Preview API from Skai (Kenshoo) — 2 operation(s) for preview.
  name: Skai (Kenshoo) Preview API
  phrasing_intents:
  - id: previewFormulas
    intent: Preview a formula
    question: Can I preview a formula before saving it?
  - id: previewTemplate
    intent: Preview a template
    question: Can I preview a template before saving it?
  phrasing_ops: 2
  slug: skai-kenshoo-preview-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: Create, update, and retrieve product groups for Shopping campaigns. > **Scope:** Covers product group creation and status updates. > For bulk product group management use [Bulk Update (One File)](#tag
  name: Skai (Kenshoo) Product Groups API
  phrasing_intents:
  - id: createProductGroups
    intent: Create product groups in a Shopping ad group
    question: How do I create product groups for a Shopping campaign ad group?
  phrasing_ops: 1
  slug: skai-kenshoo-product-groups-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: '<dl> <span>Publishers:</span> <span style="color: white; padding: 8px; background-color: #4CAF50;" >Search</span> <span style="color: white; padding: 8px; background-color: #2196F3;" >Social (excl. Me'
  name: Skai (Kenshoo) Profile API
  phrasing_intents:
  - id: createProfile
    intent: Copy an existing profile
    question: How do I duplicate a profile and rename it?
  - id: updateProfile
    intent: Edit an existing profile
    question: How do I change the name of an existing profile?
  phrasing_ops: 2
  slug: skai-kenshoo-profile-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Relevant Columns API from Skai (Kenshoo) — 1 operation(s) for relevant columns.
  name: Skai (Kenshoo) Relevant Columns API
  phrasing_intents:
  - id: getRelevantColumns
    intent: List columns relevant to a data request
    question: Which columns are relevant to a particular data request?
  - id: optionsApiV1RelevantColumns
    intent: Describe the relevant columns endpoint
    question: What does the relevant columns endpoint accept for cross-origin requests?
  phrasing_ops: 2
  slug: skai-kenshoo-relevant-columns-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: '<dl> <span>Publishers:</span> <span style="color: white; padding: 8px; background-color: #4CAF50;" >Search</span> <span style="color: white; padding: 8px; background-color: #2196F3;" >Social (incl. Me'
  name: Skai (Kenshoo) Reports API
  phrasing_intents:
  - id: optionsApiV1Reports
    intent: Describe the reports API
    question: What does the reports API endpoint accept for cross-origin requests?
  phrasing_ops: 1
  slug: skai-kenshoo-reports-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Rotations API from Skai (Kenshoo) — 1 operation(s) for rotations.
  name: Skai (Kenshoo) Rotations API
  phrasing_intents:
  - id: getApiV1Rotations
    intent: Get rotation settings for ad groups
    question: What rotation settings are configured for my ad groups?
  - id: postApiV1Rotations
    intent: Save rotation settings in bulk
    question: How do I set rotation settings for many ad groups at once?
  - id: deleteApiV1Rotations
    intent: Delete rotation settings in bulk
    question: Can I remove rotation settings for several ad groups at once?
  - id: optionsApiV1Rotations
    intent: Describe the rotations endpoint
    question: What does the rotations endpoint accept for cross-origin requests?
  phrasing_ops: 4
  slug: skai-kenshoo-rotations-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Spotlight API from Skai (Kenshoo) — 4 operation(s) for spotlight.
  name: Skai (Kenshoo) Spotlight API
  phrasing_intents:
  - id: createSpotlight
    intent: Request spotlight and segments data
    question: How do I request spotlight and segments data for a view?
  - id: optionsApiV1Spotlight
    intent: Describe the spotlight endpoint
    question: What does the spotlight endpoint accept for cross-origin requests?
  - id: markSpotlightRead
    intent: Mark spotlight as read
    question: How do I mark a spotlight as read?
  - id: optionsApiV1SpotlightReadStatus
    intent: Describe the spotlight read status endpoint
    question: What does the spotlight read status endpoint accept for cross-origin requests?
  - id: exportSpotlight
    intent: Export spotlight data
    question: How do I export spotlight data for a view?
  - id: optionsApiV1SpotlightExport
    intent: Describe the spotlight export endpoint
    question: What does a CORS preflight to spotlight export return?
  - id: spotlightPivotDrillDown
    intent: Drill down spotlight data by pivot
    question: How do I drill down spotlight data by a pivot?
  - id: optionsApiV1SpotlightPivotDrillDown
    intent: Describe the spotlight pivot drill down endpoint
    question: What does the spotlight pivot drill down endpoint accept for cross-origin requests?
  phrasing_ops: 8
  slug: skai-kenshoo-spotlight-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Spotlights API from Skai (Kenshoo) — 4 operation(s) for spotlights.
  name: Skai (Kenshoo) Spotlights API
  phrasing_intents:
  - id: askSpotlightAiQuestion
    intent: Ask an AI question about spotlights
    question: Can I ask the spotlight AI a question about my campaigns?
  - id: optionsApiV1SpotlightsAiConversationMessage
    intent: Describe the spotlight AI conversation endpoint
    question: What does the spotlight AI conversation endpoint allow?
  - id: getSpotlightMetrics
    intent: List spotlight and segments metrics
    question: Which metrics and segments are available for spotlights?
  - id: optionsApiV1SpotlightsAvailableMetrics
    intent: Describe the spotlight metrics endpoint
    question: What does the spotlight metrics endpoint allow?
  - id: getSpotlightAiAnswer
    intent: Get an answer from the spotlight AI
    question: Did the spotlight AI give me an answer to my question?
  - id: optionsApiV1SpotlightsAiConversationMessageByMessageId
    intent: Describe a Spotlights AI message
    question: How do I check what an AI message in Spotlights says?
  - id: createSpotlightAiConversation
    intent: Start a spotlight AI conversation
    question: Can I start a new spotlight AI conversation?
  - id: optionsApiV1SpotlightsAiConversation
    intent: Describe the Spotlights AI conversation
    question: What does the Spotlights AI conversation endpoint say about itself?
  phrasing_ops: 8
  slug: skai-kenshoo-spotlights-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Synchronous Reports API from Skai (Kenshoo) — 1 operation(s) for synchronous reports.
  name: Skai (Kenshoo) Synchronous Reports API
  phrasing_intents:
  - id: fetchReport
    intent: Pull reporting data for an entity
    question: How do I pull campaign performance data across all my publisher accounts?
  phrasing_ops: 1
  slug: skai-kenshoo-synchronous-reports-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Tasks API from Skai (Kenshoo) — 1 operation(s) for tasks.
  name: Skai (Kenshoo) Tasks API
  phrasing_intents:
  - id: getActivationInstructionsTask
    intent: Poll activation instructions for a task
    question: How do I check the activation instructions for a task?
  - id: optionsApiV1TasksByTaskId
    intent: Describe the task API
    question: What does the task endpoint accept for cross-origin requests?
  phrasing_ops: 2
  slug: skai-kenshoo-tasks-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Templates API from Skai (Kenshoo) — 2 operation(s) for templates.
  name: Skai (Kenshoo) Templates API
  phrasing_intents:
  - id: getTemplate
    intent: Get a template
    question: How do I fetch one template of a given type?
  - id: listTemplates
    intent: List templates of a type
    question: Which templates of a given type exist?
  - id: updateTemplate
    intent: Replace a template
    question: How do I overwrite a template's full definition?
  - id: createTemplate
    intent: Create a template
    question: How do I create a new template of a given type?
  - id: patchTemplate
    intent: Partially update a template
    question: How do I change just one field of a template?
  phrasing_ops: 5
  slug: skai-kenshoo-templates-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Tests API from Skai (Kenshoo) — 2 operation(s) for tests.
  name: Skai (Kenshoo) Tests API
  phrasing_intents:
  - id: getActivationInstructions
    intent: Get activation instructions for a test
    question: What activation instructions does a test need to start?
  - id: updateActivationInstructions
    intent: Create activation instructions for a test
    question: How do I set up the activation instructions for a test?
  - id: optionsApiV1TestsByTestIdActivationInstructions
    intent: Describe activation instructions for a test
    question: What methods does the activation instructions endpoint for a test support?
  - id: endTest
    intent: End a test
    question: How do I end a test early?
  phrasing_ops: 4
  slug: skai-kenshoo-tests-api
- baseURL: https://services.kenshoo.com
  baseurl_source: declared
  description: The Token API from Skai (Kenshoo) — 1 operation(s) for token.
  name: Skai (Kenshoo) Token API
  phrasing_intents:
  - id: getAccessToken
    intent: Get an API access token
    question: How do I get a new access token for the Skai API?
  phrasing_ops: 1
  slug: skai-kenshoo-token-api
artifact_total: 65
collections:
- collection_type: open
  name: Skai API
  slug: open-skai-kenshoo-api
common:
- group: other
  href: https://artifacts.apis.io/skai-kenshoo/capabilities/skai-kenshoo-capability-edges.yml
  title: Skai (Kenshoo) Business Capability Map
  type: CapabilityMap
  url: capabilities/skai-kenshoo-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://skai.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.skai.io/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.skai.io/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.kenshoo.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.skai.io/#section/Authentication
- group: commercial
  title: ''
  type: Pricing
  url: https://skai.io/pricing/
- group: company
  title: ''
  type: Blog
  url: https://skai.io/blog/
- group: operate
  title: ''
  type: Support
  url: https://skai.io/contact-us/
- group: start
  title: ''
  type: Login
  url: https://app.kenshoo.com/portal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://skai.io/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://skai.io/legal/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kenshoo
- group: operate
  title: ''
  type: StatusPage
  url: https://status.skai.io/
- group: auth
  title: ''
  type: TrustCenter
  url: https://skai.io/skai-information-security-and-privacy-center/
- group: auth
  title: ''
  type: Compliance
  url: https://skai.io/skai-information-security-and-privacy-center/
- group: auth
  title: ''
  type: Security
  url: https://skai.io/skai-information-security-and-privacy-center/
- group: design
  href: https://artifacts.apis.io/skai-kenshoo/conformance/skai-kenshoo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/skai-kenshoo-conformance.yml
- group: auth
  href: https://artifacts.apis.io/skai-kenshoo/security/skai-kenshoo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/skai-kenshoo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/skai-kenshoo/security/skai-kenshoo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skai-kenshoo-domain-security.yml
- group: design
  href: https://artifacts.apis.io/skai-kenshoo/lifecycle/skai-kenshoo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/skai-kenshoo-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/skai-kenshoo/authentication/skai-kenshoo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skai-kenshoo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/skai-kenshoo/scopes/skai-kenshoo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/skai-kenshoo-scopes.yml
- group: design
  href: https://artifacts.apis.io/skai-kenshoo/conventions/skai-kenshoo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skai-kenshoo-conventions.yml
- group: design
  href: https://artifacts.apis.io/skai-kenshoo/errors/skai-kenshoo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/skai-kenshoo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/skai-kenshoo/data-model/skai-kenshoo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/skai-kenshoo-data-model.yml
- group: operate
  href: https://artifacts.apis.io/skai-kenshoo/rate-limits/skai-kenshoo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/skai-kenshoo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/skai-kenshoo/plans/skai-kenshoo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/skai-kenshoo-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/skai-kenshoo/packages/skai-kenshoo-packages.yml
  title: ''
  type: Packages
  url: packages/skai-kenshoo-packages.yml
- group: design
  href: https://artifacts.apis.io/skai-kenshoo/components/skai-kenshoo-components.yml
  title: ''
  type: Components
  url: components/skai-kenshoo-components.yml
- group: agent
  href: https://artifacts.apis.io/skai-kenshoo/well-known/skai-kenshoo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skai-kenshoo-well-known.yml
- group: agent
  href: https://artifacts.apis.io/skai-kenshoo/llms/skai-kenshoo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skai-kenshoo-llms.txt
- group: agent
  href: https://artifacts.apis.io/skai-kenshoo/mcp/skai-kenshoo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skai-kenshoo-mcp.yml
- group: build
  href: https://artifacts.apis.io/skai-kenshoo/mcp/skai-kenshoo-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/skai-kenshoo-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/skai-kenshoo/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/skai-kenshoo/overlays/skai-kenshoo-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/skai-kenshoo-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/skai-kenshoo/privacy/skai-kenshoo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/skai-kenshoo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/skai-kenshoo/compliance/skai-kenshoo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/skai-kenshoo-compliance.yml
created: '2026-07-17'
description: Skai (formerly Kenshoo) is an AI-powered commerce media platform that helps brands and agencies centralize retail media, paid search, and paid social data, then plan, activate, optimize, and measure omnichannel marketing campaigns across Amazon, Google, Microsoft, Meta, Walmart, Instacart, Kroger, Target and 120+ other publishers and marketplaces. Skai publishes a real, anonymously readable OpenAPI 3.0.0 contract — 117 paths, 158 operations, 155 schemas — served through a Redoc developer hub at developers.skai.io and callable at services.kenshoo.com, covering reporting (synchronous and asynchronous), bulk entity management, campaigns, ad groups, ads, portfolios, product groups, custom columns, incrementality testing and budget pacing. Alongside the REST API, Skai runs first-party hosted MCP servers at mcp.kenshoo.com — a read-only Reporting MCP and a write-access Operations MCP for bid, budget and status changes with preview and approval — authenticated with OAuth 2.0 or a 90-day
  personal access token. Products include Celeste AI (a GenAI commerce-media agent), the Skai Data Hub, Retail Media, Search & Social, Omnichannel Planning, and Digital Shelf Optimization.
finops:
- has_sources: true
  method: derived
  name: Skai (Kenshoo) Finops
  primary_unit: subscription
  service_category: ''
  slug: skai-kenshoo-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/skai-kenshoo.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.kenshoo.com.
  name: Skai (Kenshoo) MCP Server
  slug: skai-kenshoo-mcp-yml
modified: '2026-08-12'
name: Skai (Kenshoo)
nav: Providers
network: true
overview: 'Skai (Kenshoo) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 50 APIs, including Accounts API, Ad Groups API, Add Ons API, and 47 more. Tagged areas include Company, Commerce, Advertising, Marketing, and Retail Media.


  The Skai (Kenshoo) catalog on APIs.io includes 1 Spectral governance ruleset.


  Skai (Kenshoo)''s developer surface includes documentation, API reference, getting-started guide, pricing, engineering blog, support, authentication, and 31 more developer resources.'
plans:
- name: Skai (Kenshoo) Plans Pricing
  plan_count: 5
  slug: skai-kenshoo-plans-pricing
- name: Skai (Kenshoo) Price Estimates
  plan_count: 0
  slug: skai-kenshoo-price-estimates
random_paper: 28
rate_limits:
- limit_count: 2
  name: Skai (Kenshoo) Rate Limits
  slug: skai-kenshoo-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Skai (Kenshoo) API Rules
  rule_count: 51
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 10
  slug: skai-kenshoo-rules
score:
  band: strong
  composite: 60.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.29
      facet: regulatory
      mean: 15.1
      score: 43.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.26
  coverage:
    artifact_dirs: 35
    catalog_earned: 64.5
    catalog_earned_first_party: 20.0
    catalog_gap: 50.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 31.8
    contract_quality: 46.5
    developer_ergonomics: 51.7
    discoverability: 68.3
    operational_transparency: 47.6
  previous_composite: 60.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 49
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 43.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/skai-kenshoo/skai-kenshoo-2026-08-17T081910.png
security:
- kind: authentication
  name: Skai (Kenshoo) Authentication
  slug: skai-kenshoo-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Skai (Kenshoo) Domain Security
  slug: skai-kenshoo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Skai (Kenshoo) Vulnerability Disclosure
  slug: skai-kenshoo-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Skai (Kenshoo) Trust Center
  slug: skai-kenshoo-trust-center
  summary_line: ISO/IEC 27001:2013, SOC 2 Type 2, ISO 9001:2015
skill_count: 4
skills:
- name: skai-authenticate
  slug: skai-kenshoo-authenticate
  url: https://artifacts.apis.io/skai-kenshoo/skills/skai-kenshoo-authenticate.md
- name: skai-bulk-update-entities
  slug: skai-kenshoo-bulk-update-entities
  url: https://artifacts.apis.io/skai-kenshoo/skills/skai-kenshoo-bulk-update-entities.md
- name: skai-connect-mcp
  slug: skai-kenshoo-connect-mcp
  url: https://artifacts.apis.io/skai-kenshoo/skills/skai-kenshoo-connect-mcp.md
- name: skai-pull-performance-report
  slug: skai-kenshoo-pull-performance-report
  url: https://artifacts.apis.io/skai-kenshoo/skills/skai-kenshoo-pull-performance-report.md
slug: skai-kenshoo
tags:
- Company
- Commerce
- Advertising
- Marketing
- Retail Media
- Paid Search
- Paid Social
- Marketing Analytics
- AdTech
- Campaign Management
- Commerce Media
- Reporting
- MCP
- Agent-Native
- Omnichannel
website: https://skai.io/
---
