---
access_model:
  confidence: high
  label: Book a demo; credentials issued by Heron
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans/heron-plans-pricing.yml
  - authentication/heron-authentication.yml
  trial: true
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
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
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The Analytics API from Heron — 1 operation(s) for analytics.
  name: Heron Analytics API
  phrasing_intents:
  - id: getApiAnalyticsDecline
    intent: Get end-user decline analytics
    question: How many end users were declined versus passed in a date range?
  phrasing_ops: 1
  slug: heron-analytics-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The Authentication API from Heron — 1 operation(s) for authentication.
  name: Heron Authentication API
  phrasing_intents:
  - id: getApiAuthEnvironments
    intent: List API authentication environments
    question: Which API authentication environments can I use?
  phrasing_ops: 1
  slug: heron-authentication-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The Broker Funder Policies API from Heron — 10 operation(s) for broker funder policies.
  name: Heron Broker Funder Policies API
  phrasing_intents:
  - id: getApiBrokerFunderPolicies
    intent: List broker funder policies
    question: Which funders does my broker policy apply to?
  - id: patchApiBrokerFunderPolicies
    intent: Create or update broker funder policies
    question: How do I add a funder to my broker's funder policies?
  - id: getApiBrokerFunderPoliciesExport
    intent: Export broker funder policies as Excel
    question: Can I download my broker funder policies as an Excel file?
  - id: postApiBrokerFunderPoliciesFunders
    intent: Add a funder to broker's policies
    question: Can I add a single funder to my broker's policy table by its Heron ID?
  - id: deleteApiBrokerFunderPoliciesFundersByFunderHeronId
    intent: Remove a funder from broker funder policies
    question: How do I remove a funder from my broker funder policies?
  - id: postApiBrokerFunderPoliciesUpload
    intent: Upload a funder policy file
    question: How do I upload a spreadsheet of funder policies?
  - id: getApiBrokerFunderPoliciesUploadStatus
    intent: Check the funder policy upload job status
    question: Has my funder policy upload finished?
  - id: getApiBrokerFunderPoliciesUploadByJobHeronId
    intent: Get a funder policy upload job
    question: What did a specific funder policy upload job contain?
  phrasing_ops: 11
  slug: heron-broker-funder-policies-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The BrokerSubmissions API from Heron — 6 operation(s) for brokersubmissions.
  name: Heron Broker Submissions API
  phrasing_intents:
  - id: postApiBrokerSubmissions
    intent: Create a broker submission
    question: How do I create a new broker submission with end user details?
  - id: getApiBrokerSubmissionsApiKeys
    intent: List my broker API keys
    question: Which broker API keys are linked to my funder account?
  - id: postApiBrokerSubmissionsApiKeysGenerate
    intent: Generate a broker API key
    question: How do I generate a new API key for a broker?
  - id: deleteApiBrokerSubmissionsApiKeysByBrokerFunderApiKeyHeronId
    intent: Delete a broker API key
    question: How do I revoke a broker's API key?
  - id: postApiBrokerSubmissionsBySubmissionHeronIdFiles
    intent: Upload PDF files to a broker submission
    question: How do I upload PDF files for a broker submission?
  - id: postApiBrokerSubmissionsBySubmissionHeronIdUpdateInformation
    intent: Add company and owner details to a broker submission
    question: How do I add company and owner details to a broker submission?
  phrasing_ops: 6
  slug: heron-brokersubmissions-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The Categories API from Heron — 1 operation(s) for categories.
  name: Heron Categories API
  phrasing_intents:
  - id: getApiCategories
    intent: List data categories
    question: What data categories are available for categorizing records?
  phrasing_ops: 1
  slug: heron-categories-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The Clear API from Heron — 2 operation(s) for clear.
  name: Heron Clear API
  phrasing_intents:
  - id: postApiAdminClearReport
    intent: Pull a CLEAR report for an entity
    question: How do I pull a CLEAR report for a specific entity without an end user?
  - id: postApiAdminClearSearch
    intent: Search CLEAR records without an end user
    question: How do I search CLEAR records for a subject type without an end user?
  phrasing_ops: 2
  slug: heron-clear-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The Credentials API from Heron — 4 operation(s) for credentials.
  name: Heron Credentials API
  phrasing_intents:
  - id: getApiCredentialsKeys
    intent: List my API keys
    question: Which API keys have I created and what are their status and last used time?
  - id: postApiCredentialsKeys
    intent: Create an API key
    question: How do I generate a new API key for my account?
  - id: deleteApiCredentialsKeysByHeronId
    intent: Delete an API key
    question: How do I permanently delete an API key I no longer need?
  - id: putApiCredentialsKeysByHeronIdActivate
    intent: Re-activate a deactivated API key
    question: How do I turn a deactivated API key back on?
  - id: putApiCredentialsKeysByHeronIdDeactivate
    intent: Deactivate an API key
    question: How do I stop an API key from working without deleting it?
  phrasing_ops: 5
  slug: heron-credentials-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The CrmIntegrations API from Heron — 2 operation(s) for crmintegrations.
  name: Heron CRM Integrations API
  phrasing_intents:
  - id: getApiCrmIntegrations
    intent: List CRM integrations
    question: Which CRM integrations are set up in Heron?
  - id: postApiCrmIntegrations
    intent: Connect a CRM integration
    question: How do I connect Salesforce as a CRM integration?
  - id: patchApiCrmIntegrationsByHeronId
    intent: Update a CRM integration
    question: Can I disable a CRM integration without deleting it?
  phrasing_ops: 3
  slug: heron-crmintegrations-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The End Users API from Heron — 3 operation(s) for end users.
  name: Heron End Users API
  phrasing_intents:
  - id: getApiEndUsersByEndUserHeronIdDealLink
    intent: List end users on the same deal
    question: Which end users share the same CRM opportunity as this one?
  - id: getApiEndUsersByEndUserHeronIdFunderPolicyEvaluations
    intent: List funder policy evaluations
    question: What did each funder decide about this end user?
  - id: postApiEndUsersByEndUserHeronIdFunderSubmissionsBySubmissionHeronIdSubmitToFunder
    intent: Submit an end user to a funder
    question: How do I send an end user to a specific funder?
  - id: getApiEndUserEmails
    intent: List end user emails
    question: What emails are linked to my end users?
  - id: getApiEndUsers
    intent: List end users
    question: Who are my end users?
  - id: postApiEndUsers
    intent: Create an end user
    question: How do I add a new end user?
  - id: putApiEndUsers
    intent: Confirm an end user is ready
    question: How do I mark an end user as ready for processing?
  - id: getApiEndUsersSummary
    intent: List end users with summary info
    question: What summary information is available for my end users?
  phrasing_ops: 30
  slug: heron-end-users-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The EndUserAttributes API from Heron — 1 operation(s) for enduserattributes.
  name: Heron End User Attributes API
  phrasing_intents:
  - id: getApiEndUsersByEndUserHeronIdCompanyAttributes
    intent: Get an end user's calculated company attributes
    question: What calculated company attributes are on a given end user?
  phrasing_ops: 1
  slug: heron-enduserattributes-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The EndUserCalculations API from Heron — 18 operation(s) for endusercalculations.
  name: Heron End User Calculations API
  phrasing_intents:
  - id: getApiEndUsersBalance
    intent: Get an end user's balance
    question: What is the current balance of an end user?
  - id: getApiEndUsersForecast
    intent: Forecast an end user's spending
    question: How much will an end user spend in a given category over the next few months?
  - id: getApiEndUsersStatistics
    intent: Summarize an end user's transactions
    question: What are the total transaction amounts for an end user over a date range?
  - id: getApiEndUsersByEndUserIdOrHeronIdAnomalies
    intent: Find anomalies for an end user
    question: Are there any anomalies in an end user's transactions for a category?
  - id: getApiEndUsersByEndUserIdOrHeronIdBankStatementSummary
    intent: Summarize an end user's bank statement by month
    question: What does an end user's bank statement look like month by month?
  - id: getApiEndUsersByEndUserIdOrHeronIdBenchmarks
    intent: Get an end user's metric benchmarks
    question: What are the benchmark values for an end user's metrics?
  - id: getApiEndUsersByEndUserIdOrHeronIdDebtCandidates
    intent: Identify potential debt candidates
    question: Who are the potential debt candidates among my end users?
  - id: getApiEndUsersByEndUserIdOrHeronIdExportSpreadsheet
    intent: Export an end user's metrics as a spreadsheet
    question: Can I download an end user's key metrics and reports as a spreadsheet?
  phrasing_ops: 18
  slug: heron-endusercalculations-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The EndUserDataSourceAccounts API from Heron — 3 operation(s) for enduserdatasourceaccounts.
  name: Heron End User Data Source Accounts API
  phrasing_intents:
  - id: postApiDataSourceAccountsByDsaHeronIdToUpdateUpdateNumber
    intent: Update a data source account's number
    question: How do I change the account number on a data source account?
  - id: putApiDataSourceAccountsByHeronId
    intent: Enable or disable a data source account
    question: How do I disable a data source account so its transactions stop showing in analytics?
  - id: postApiEndUsersByEndUserIdOrHeronIdDataSourceAccountsDisableDuplicates
    intent: Disable duplicate data source accounts
    question: How do I stop duplicate data source accounts from showing up for an end user?
  phrasing_ops: 3
  slug: heron-enduserdatasourceaccounts-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The EndUserDataSources API from Heron — 3 operation(s) for enduserdatasources.
  name: Heron End User Data Sources API
  phrasing_intents:
  - id: putApiDataSourcesByHeronId
    intent: Enable or disable a data source
    question: How do I stop a data source from showing up in analytics?
  - id: getApiEndUsersByEndUserIdOrHeronIdDataSourceAccountSummary
    intent: Summarize data source accounts for a company
    question: What data sources are connected to a company and how are they summarised?
  - id: getApiEndUsersByEndUserIdOrHeronIdDataSources
    intent: List a company's data sources
    question: Which data sources are connected to a company?
  phrasing_ops: 3
  slug: heron-enduserdatasources-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The EndUserEmails API from Heron — 1 operation(s) for enduseremails.
  name: Heron End User Emails API
  phrasing_intents:
  - id: getApiEndUserEmailsByHeronIdExport
    intent: Export an end user email as EML
    question: How do I download an end user email as an EML file?
  phrasing_ops: 1
  slug: heron-enduseremails-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The EndUserEnrichers API from Heron — 5 operation(s) for enduserenrichers.
  name: Heron End User Enrichers API
  phrasing_intents:
  - id: postApiEndUserEnrichersDefinitionsByEnricherDefinitionNameStartEnrich
    intent: Start an enricher definition for a user
    question: How do I kick off an enricher definition for a specific end user asynchronously?
  - id: getApiEndUserEnrichersFields
    intent: List enricher fields
    question: Which fields do the enrichers return for a user?
  - id: postApiEndUserEnrichersByEndUserHeronIdEnrich
    intent: Run an enricher for a user
    question: How do I run a specific enricher on an end user and save the result?
  - id: getApiEndUserEnrichersByEndUserHeronIdEnricherResults
    intent: Get all enrichments for a user
    question: What enrichments has a given end user received?
  - id: getApiEndUserEnrichersByEndUserHeronIdEnricherResultsByEnricherName
    intent: Get one enricher result for a user
    question: What did a specific enricher return for an end user?
  phrasing_ops: 5
  slug: heron-enduserenrichers-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The EndUserEntity API from Heron — 14 operation(s) for enduserentity.
  name: Heron End User Entity API
  phrasing_intents:
  - id: getApiEndUserEntities
    intent: List end user entity definitions
    question: What end user entity definitions exist in my Heron account?
  - id: postApiEndUserEntities
    intent: Create an end user entity
    question: How do I create a new end user entity like Company or Person?
  - id: getApiEndUserEntitiesAttributeValuesExport
    intent: Export end user attribute values to Excel
    question: Can I export every saved attribute value for all end users into a spreadsheet?
  - id: patchApiEndUserEntitiesReorder
    intent: Reorder end user entities
    question: How do I change the display order of my end user entities?
  - id: postApiEndUserEntitiesByEntityHeronIdAttributes
    intent: Create an attribute on an end user entity
    question: How do I add a new attribute like Email to an existing end user entity?
  - id: patchApiEndUserEntitiesByEntityHeronIdAttributesReorder
    intent: Reorder attributes on an end user entity
    question: How do I change the display order of attributes on an end user entity?
  - id: deleteApiEndUserEntitiesByEntityHeronIdAttributesByAttributeHeronId
    intent: Delete an end user entity attribute
    question: How do I remove an attribute from an end user entity?
  - id: patchApiEndUserEntitiesByEntityHeronIdAttributesByAttributeHeronId
    intent: Update an end user entity attribute
    question: How do I rename an existing end user entity attribute?
  phrasing_ops: 18
  slug: heron-enduserentity-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The EndUserFiles API from Heron — 18 operation(s) for enduserfiles.
  name: Heron End User Files API
  phrasing_intents:
  - id: getApiEndUserFiles
    intent: List all end user files
    question: Which files have my users uploaded to Heron?
  - id: postApiEndUserFilesProcessStandalone
    intent: Parse a file without saving it
    question: Can I classify and parse a file without saving it as an end user file?
  - id: getApiEndUserFilesRecentByFileClass
    intent: Get recent files of a class
    question: What's the most recent bank statement my users uploaded?
  - id: getApiEndUserFilesRenameRules
    intent: List file rename rules
    question: What file rename rules are set up for my users?
  - id: postApiEndUserFilesRenameRules
    intent: Create a file rename rule
    question: How do I rename files automatically when they're uploaded?
  - id: getApiEndUserFilesRenameRulesSlugs
    intent: List rename rule variable slugs
    question: Which variables can I use in file rename rules?
  - id: patchApiEndUserFilesRenameRulesByHeronId
    intent: Update a file rename rule
    question: Can I change the template or disable an existing rename rule?
  - id: deleteApiEndUserFilesByHeronId
    intent: Delete an end user file
    question: Can I delete an end user file I no longer need?
  phrasing_ops: 22
  slug: heron-enduserfiles-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The EndUserFinancials API from Heron — 1 operation(s) for enduserfinancials.
  name: Heron End User Financials API
  phrasing_intents:
  - id: getApiEndUsersByEndUserIdOrHeronIdCombinedFinancials
    intent: Get an end user's combined P&L and balance sheet
    question: Can I see an end user's profit and loss and balance sheet together?
  phrasing_ops: 1
  slug: heron-enduserfinancials-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The EndUserIntegrations API from Heron — 15 operation(s) for enduserintegrations.
  name: Heron End User Integrations API
  phrasing_intents:
  - id: postApiEndUsersByEndUserIdOrHeronIdDecisionLogic
    intent: Upload DecisionLogic XML for an end user
    question: How do I load a DecisionLogic XML file for a customer?
  - id: postApiEndUsersByEndUserIdOrHeronIdInscribe
    intent: Upload Inscribe JSON for an end user
    question: How do I load Inscribe JSON for a customer?
  - id: getApiEndUsersByEndUserIdOrHeronIdIntegrationLinks
    intent: List integration links for an end user
    question: Which integration links exist for a customer?
  - id: postApiEndUsersByEndUserIdOrHeronIdOcrolus
    intent: Upload Ocrolus JSON for an end user
    question: How do I load Ocrolus JSON for a customer?
  - id: getApiEndUsersByEndUserIdOrHeronIdPdfs
    intent: List PDFs for an end user
    question: Which PDFs have been uploaded for a customer?
  - id: postApiEndUsersByEndUserIdOrHeronIdPdfsParse
    intent: Start parsing all PDFs for an end user
    question: How do I kick off parsing for every PDF a customer uploaded?
  - id: postApiEndUsersByEndUserIdOrHeronIdPdfsV1
    intent: Upload a PDF for an end user
    question: How do I upload a PDF of a customer's bank statement?
  - id: postApiEndUsersByEndUserIdOrHeronIdPlaidAssets
    intent: Upload Plaid asset data for an end user
    question: How do I load Plaid asset data for a customer?
  phrasing_ops: 16
  slug: heron-enduserintegrations-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The EndUserQueries API from Heron — 1 operation(s) for enduserqueries.
  name: Heron End User Queries API
  phrasing_intents:
  - id: postApiEndUserQueriesExecute
    intent: Run saved end user queries
    question: How do I run a saved SQL query for an end user?
  phrasing_ops: 1
  slug: heron-enduserqueries-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The EndUserRules API from Heron — 1 operation(s) for enduserrules.
  name: Heron End User Rules API
  phrasing_intents:
  - id: getApiEndUsersByEndUserIdOrHeronIdEvaluateRules
    intent: Evaluate all rules for an end user
    question: How do I check whether an end user breaks any of our data rules?
  phrasing_ops: 1
  slug: heron-enduserrules-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The EnrichedTransactions API from Heron — 2 operation(s) for enrichedtransactions.
  name: Heron Enriched Transactions API
  phrasing_intents:
  - id: getApiEndUsersByEndUserIdOrHeronIdTransactions
    intent: List a user's enriched transactions
    question: How do I see all the transactions for one end user?
  - id: getApiTransactionsByReferenceIdOrHeronId
    intent: Look up an enriched transaction
    question: How do I look up one enriched transaction by its reference or Heron ID?
  phrasing_ops: 2
  slug: heron-enrichedtransactions-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The EnrichmentFeedback API from Heron — 4 operation(s) for enrichmentfeedback.
  name: Heron Enrichment Feedback API
  phrasing_intents:
  - id: postApiEndUsersByEndUserIdOrHeronIdBulkCategoryFeedback
    intent: Give bulk category feedback on a user's transactions
    question: How do I correct the categories on several of a user's transactions at once?
  - id: postApiEndUsersByEndUserIdOrHeronIdMerchantFeedback
    intent: Give merchant feedback on transactions
    question: Can I give feedback about the merchants on several transactions at once?
  - id: postApiEndUsersByEndUserIdOrHeronIdMerchantFeedbackRevert
    intent: Revert merchant feedback annotations
    question: How do I undo merchant feedback annotations made by my client?
  - id: putApiTransactionsByHeronIdFeedback
    intent: Give category and merchant feedback on one transaction
    question: How do I correct both the category and merchant on a single transaction?
  phrasing_ops: 4
  slug: heron-enrichmentfeedback-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The FileClass API from Heron — 4 operation(s) for fileclass.
  name: Heron File Class API
  phrasing_intents:
  - id: getApiEndUserFilesFileClasses
    intent: List all file classes
    question: What file classes are available for end users?
  - id: getApiUsersFileClassGroups
    intent: List file class groups for a user
    question: Which file class groups are enabled for my user?
  - id: getApiUsersFileClasses
    intent: List a user's classification file classes
    question: Which file classes am I currently using for classification?
  - id: deleteApiUsersFileClassesByFileClassName
    intent: Remove a file class from classification
    question: How do I stop classifying files into a class?
  - id: postApiUsersFileClassesByFileClassName
    intent: Add a file class to classification
    question: How do I add a file class to my classification?
  phrasing_ops: 5
  slug: heron-fileclass-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The Funder Integrations API from Heron — 4 operation(s) for funder integrations.
  name: Heron Funder Integrations API
  phrasing_intents:
  - id: getApiFunderIntegrations
    intent: List linked funder integrations
    question: Which funders have I linked to my broker for self-service?
  - id: postApiFunderIntegrations
    intent: Link a funder to my broker
    question: How do I link a new funder so I can configure it?
  - id: getApiFunderIntegrationsCandidates
    intent: List funders I can link
    question: Which funders are available for me to link but aren't linked yet?
  - id: deleteApiFunderIntegrationsByFunderHeronId
    intent: Remove a funder or delete one environment
    question: How do I remove a funder I linked?
  - id: patchApiFunderIntegrationsByFunderHeronId
    intent: Update a funder's submission channel
    question: How do I change which email a funder submits to?
  - id: putApiFunderIntegrationsByFunderHeronId
    intent: Save staging or production funder config
    question: How do I save the staging or production form values for a funder?
  - id: postApiFunderIntegrationsByFunderHeronIdTest
    intent: Test a funder submission
    question: How do I test a funder submission against staging?
  phrasing_ops: 7
  slug: heron-funder-integrations-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The Funder Submissions API from Heron — 3 operation(s) for funder submissions.
  name: Heron Funder Submissions API
  phrasing_intents:
  - id: postApiFunderSubmissions
    intent: Find or create a funder submission
    question: How do I get a funder to review a customer's application?
  - id: getApiFunderSubmissionsBySubmissionHeronId
    intent: Check a funder submission's status
    question: Has my funder submission been processed yet?
  - id: postApiFunderSubmissionsBySubmissionHeronIdTrigger
    intent: Trigger a funder submission
    question: How do I start an async submission to a funder?
  phrasing_ops: 3
  slug: heron-funder-submissions-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The Funders API from Heron — 4 operation(s) for funders.
  name: Heron Funders API
  phrasing_intents:
  - id: getApiFunders
    intent: Fuzzy-search funders by name
    question: How do I find a funder by name when I only have a partial name?
  - id: getApiFundersLinked
    intent: List funders linked to my user
    question: Which funders have I linked to my account?
  - id: getApiFundersSearch
    intent: Search funders by name for the picker
    question: How do I find a funder by name for the frontend picker?
  - id: getApiFundersByHeronId
    intent: Get a funder by heron_id
    question: How do I look up a funder's details when I know its heron_id?
  phrasing_ops: 4
  slug: heron-funders-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The Ingestion API from Heron — 1 operation(s) for ingestion.
  name: Heron Ingestion API
  phrasing_intents:
  - id: postApiIngestionCrmByCrmIntegrationHeronId
    intent: Ingest end user data from a CRM webhook
    question: How do I sync a customer's end user data from a CRM webhook?
  phrasing_ops: 1
  slug: heron-ingestion-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The Integrations API from Heron — 9 operation(s) for integrations.
  name: Heron Integrations API
  phrasing_intents:
  - id: postApiEndUsersByEndUserIdOrHeronIdFinicityConnect
    intent: Send a Finicity Connect email to an end user
    question: How do I get an end user to connect their bank accounts to Finicity?
  - id: postApiEndUsersByEndUserIdOrHeronIdFinicityRequestCashflowReport
    intent: Request a Finicity cashflow report for an end user
    question: How do I generate a cashflow report for a customer's bank accounts?
  - id: postApiEndUsersByEndUserIdOrHeronIdFinicityRequestStatementReports
    intent: Request Finicity statement reports for an end user
    question: How do I pull bank statement history for a customer?
  - id: postApiEndUsersByEndUserIdOrHeronIdFinicityRequestVoeTransactionsReport
    intent: Request a Finicity VOE transactions report
    question: How do I generate a verification of employment transactions report?
  - id: putApiIntegrationLinksByItemId
    intent: Refresh an integration link's access token
    question: How do I refresh the access token on an existing bank connection?
  - id: getApiIntegrations
    intent: List data integrations
    question: Which data integrations are set up in Heron?
  - id: postApiIntegrations
    intent: Create a data integration
    question: How do I add a new integration like Plaid?
  - id: putApiIntegrationsByHeronId
    intent: Update a data integration
    question: How do I change an existing integration's settings?
  phrasing_ops: 13
  slug: heron-integrations-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The Interaction Logs API from Heron — 1 operation(s) for interaction logs.
  name: Heron Interaction Logs API
  phrasing_intents:
  - id: postApiInteractionLogs
    intent: Log a user interaction from the frontend
    question: How do I record a user action from the frontend?
  phrasing_ops: 1
  slug: heron-interaction-logs-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The ISOApplication API from Heron — 6 operation(s) for isoapplication.
  name: Heron ISO Application API
  phrasing_intents:
  - id: postApiEndUsersByEndUserIdOrHeronIdIsoApplicationForm
    intent: Upload an ISO application for an end user
    question: How do I upload an ISO application PDF for a specific end user?
  - id: getApiEndUsersByEndUserIdOrHeronIdIsoApplications
    intent: List an end user's ISO applications
    question: What ISO applications has a given end user submitted?
  - id: postApiIsoApplications
    intent: Upload an ISO application for fast scrubbing
    question: How do I upload an ISO application PDF so it gets scrubbed in under 15 seconds?
  - id: postApiIsoApplicationsBase64
    intent: Upload an ISO application as base64
    question: Can I upload an ISO application PDF encoded as base64?
  - id: postApiIsoApplicationsReprocessByHeronId
    intent: Reprocess an ISO application
    question: How do I re-run parsing and validation on an ISO application?
  - id: getApiIsoApplicationsByHeronId
    intent: Get scrubbed results of an ISO application
    question: What data was scraped from an ISO application PDF?
  phrasing_ops: 6
  slug: heron-isoapplication-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The Merchants API from Heron — 6 operation(s) for merchants.
  name: Heron Merchants API
  phrasing_intents:
  - id: postApiMerchantsExtract
    intent: Extract a merchant from a transaction description
    question: How do I pull a merchant name out of a transaction description?
  - id: getApiMerchantsGroups
    intent: List merchant groups
    question: What merchant groups are defined in my account?
  - id: getApiMerchantsList
    intent: List merchants
    question: Which merchants are in my account?
  - id: getApiMerchantsSearch
    intent: Search merchants by name
    question: How do I find a merchant by its name?
  - id: getApiMerchantsByHeronId
    intent: Get a merchant by heron ID
    question: How do I look up a merchant by its heron ID?
  - id: patchApiMerchantsByMerchantHeronIdUserMerchantGroup
    intent: Set a merchant's group for the current user
    question: How do I change which merchant group a merchant belongs to for me?
  phrasing_ops: 6
  slug: heron-merchants-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The ParsedEndUserSubmission API from Heron — 1 operation(s) for parsedendusersubmission.
  name: Heron Parsed End User Submission API
  phrasing_intents:
  - id: getApiSubmissionParsersByEndUserHeronId
    intent: List an end user's parsed submissions
    question: What parsed submissions has a given end user submitted?
  phrasing_ops: 1
  slug: heron-parsedendusersubmission-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The Policy API from Heron — 3 operation(s) for policy.
  name: Heron Policy API
  phrasing_intents:
  - id: getApiEndUsersByEndUserIdOrHeronIdPolicyEvaluations
    intent: Evaluate a user's policies
    question: How do I see which policies apply to a given end user?
  - id: getApiPolicies
    intent: List policy definitions
    question: What policies are defined for my user?
  - id: postApiPoliciesProgress
    intent: Progress a user's policies
    question: How do I kick off the policy progression workflow for a user?
  phrasing_ops: 3
  slug: heron-policy-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The Positions API from Heron — 2 operation(s) for positions.
  name: Heron Positions API
  phrasing_intents:
  - id: getApiEndUsersByEndUserIdOrHeronIdPositions
    intent: Get an end user's positions summary
    question: What is the current value of a customer's positions?
  - id: getPositionTransactions
    intent: List transactions for a position
    question: What investment and repayment transactions have happened on a position?
  phrasing_ops: 2
  slug: heron-positions-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The Rules API from Heron — 3 operation(s) for rules.
  name: Heron Rules API
  phrasing_intents:
  - id: getApiRules
    intent: List data processing rules
    question: Which data processing rules are available?
  - id: postApiRules
    intent: Create a data processing rule
    question: How do I get a webhook sent after processing if a condition is true?
  - id: getApiRulesMetrics
    intent: List data processing metrics
    question: What metrics can I base a data processing rule on?
  - id: deleteApiRulesByHeronId
    intent: Delete a data processing rule
    question: How do I remove a data processing rule?
  - id: putApiRulesByHeronId
    intent: Update a data processing rule
    question: How do I change an existing data processing rule?
  phrasing_ops: 5
  slug: heron-rules-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The Tags API from Heron — 4 operation(s) for tags.
  name: Heron Tags API
  phrasing_intents:
  - id: getApiEndUsersByEndUserIdOrHeronIdTags
    intent: List an end user's tags
    question: Which tags are applied to a given end user?
  - id: postApiEndUsersByEndUserIdOrHeronIdTags
    intent: Add tags to an end user
    question: How do I add a tag to an end user without touching their other tags?
  - id: putApiEndUsersByEndUserIdOrHeronIdTags
    intent: Replace an end user's tags
    question: How do I set an end user's tags to exactly a given list?
  - id: deleteApiEndUsersByEndUserIdOrHeronIdTagsByTagHeronId
    intent: Remove a tag from an end user
    question: How do I remove one tag from an end user?
  - id: getApiTags
    intent: List tags on the account
    question: What tags exist on my account?
  - id: postApiTags
    intent: Create a tag
    question: How do I create a new tag with a name and color?
  - id: deleteApiTagsByHeronId
    intent: Delete a tag
    question: How do I delete a tag that is no longer used?
  - id: getApiTagsByHeronId
    intent: Get a tag by heron_id
    question: What name and color does a given tag have?
  phrasing_ops: 9
  slug: heron-tags-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  conformant_ops: 1
  description: The Testing API from Heron — 2 operation(s) for testing.
  name: Heron Testing API
  slug: heron-testing-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The Transactions API from Heron — 2 operation(s) for transactions.
  name: Heron Transactions API
  phrasing_intents:
  - id: postApiEndUsersByEndUserIdOrHeronIdTransactions
    intent: Upload transactions for an end user
    question: How do I upload a batch of transactions for one end user?
  - id: deleteApiTransactions
    intent: Delete transactions
    question: How do I delete transactions by reference ID?
  - id: getApiTransactions
    intent: List transactions
    question: Which transactions did I upload for a given end user?
  - id: postApiTransactions
    intent: Enrich transactions synchronously
    question: Can I get enriched and categorized transactions back in the same request?
  phrasing_ops: 4
  slug: heron-transactions-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The UserMerchantGroups API from Heron — 1 operation(s) for usermerchantgroups.
  name: Heron User Merchant Groups API
  phrasing_intents:
  - id: getApiUserMerchantGroups
    intent: List merchant groups
    question: Which merchant groups are pending or custom?
  phrasing_ops: 1
  slug: heron-usermerchantgroups-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The Users API from Heron — 4 operation(s) for users.
  name: Heron Users API
  phrasing_intents:
  - id: getApiUsersCompanyOverviewLayout
    intent: Get my company overview layout
    question: What does my company overview layout currently show?
  - id: putApiUsersCompanyOverviewLayout
    intent: Save my company overview layout
    question: How do I save a custom layout for the company overview?
  - id: getApiUsersCurrent
    intent: Get the current user
    question: Who am I logged in as?
  - id: putApiUsersCurrentSettings
    intent: Save my user settings
    question: How do I turn off data export for my account?
  - id: putApiUsersByUserIdWorkflowOwners
    intent: Set workflow owners for a user
    question: How do I assign a Slack group as workflow owners for a user?
  phrasing_ops: 5
  slug: heron-users-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The Watermarks API from Heron — 1 operation(s) for watermarks.
  name: Heron Watermarks API
  phrasing_intents:
  - id: getApiWatermarksLogo
    intent: Get my watermark logo
    question: Where can I download the logo file I uploaded for watermarks?
  - id: postApiWatermarksLogo
    intent: Upload a watermark logo
    question: How do I upload a logo to use as a watermark?
  phrasing_ops: 2
  slug: heron-watermarks-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The Webhooks API from Heron — 3 operation(s) for webhooks.
  name: Heron Webhooks API
  phrasing_intents:
  - id: getApiWebhooks
    intent: List my webhooks
    question: Which webhooks have I set up?
  - id: postApiWebhooks
    intent: Create a webhook
    question: How do I get Heron events pushed to my server?
  - id: getApiWebhooksTopics
    intent: List webhook topics
    question: What event topics can I subscribe to?
  - id: deleteApiWebhooksByHeronId
    intent: Delete a webhook
    question: How do I remove a webhook I no longer need?
  - id: putApiWebhooksByHeronId
    intent: Update a webhook
    question: How do I point an existing webhook at a new URL?
  phrasing_ops: 5
  slug: heron-webhooks-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The Workflows API from Heron — 22 operation(s) for workflows.
  name: Heron Workflows API
  phrasing_intents:
  - id: getApiWorkflowExecutionsStatusByWorkflowExecutionHeronId
    intent: Get the status of a workflow execution
    question: How do I see which nodes succeeded or failed in a workflow run?
  - id: postApiWorkflowNodeExecute
    intent: Run one workflow node in isolation
    question: How do I test a single node of a workflow without starting the whole workflow?
  - id: getApiWorkflowNodeExecutionsByWorkflowExecutionHeronId
    intent: Get a single node's execution status
    question: What is the current status and result of one node in a workflow run?
  - id: getApiWorkflowNodes
    intent: List the nodes a workflow can use
    question: Which nodes are available for building workflows?
  - id: postApiWorkflowStart
    intent: Start a workflow for an end user
    question: How do I kick off a workflow for a customer?
  - id: postApiWorkflowStartByHeronId
    intent: Start a workflow by Heron ID for an end user
    question: Can I begin a workflow run by giving its Heron ID and an end user?
  - id: postApiWorkflowStartByName
    intent: Start a workflow by name for an end user
    question: Can I launch a workflow using its name rather than its Heron ID?
  - id: getApiWorkflowUserWorkflows
    intent: List workflows owned by the current user
    question: Which workflows have I created?
  phrasing_ops: 26
  slug: heron-workflows-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The App Store API from Heron — 1 operation(s) for app store.
  name: Heron App Store API
  phrasing_intents:
  - id: getApiAppStoreList
    intent: List apps in the app store
    question: Which apps are available in the Heron app store?
  phrasing_ops: 1
  slug: heron-app-store-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The Email Templates API from Heron — 2 operation(s) for email templates.
  name: Heron Email Templates API
  phrasing_intents:
  - id: getApiEmailTemplates
    intent: List email templates
    question: Which email templates are available to send conditional emails?
  - id: postApiEmailTemplates
    intent: Create an email template
    question: How do I create an email template for policy evaluation emails?
  - id: patchApiEmailTemplatesByHeronId
    intent: Update an email template
    question: Can I change the HTML body of an existing email template?
  phrasing_ops: 3
  slug: heron-email-templates-api
- baseURL: https://app.herondata.io/api
  baseurl_source: declared
  description: The End User Accounts API from Heron — 1 operation(s) for end user accounts.
  name: Heron End User Accounts API
  phrasing_intents:
  - id: getApiEndUsersByEndUserIdOrHeronIdMissingAccounts
    intent: Find accounts a user might be missing
    question: Which accounts might be missing for a given end user?
  phrasing_ops: 1
  slug: heron-end-user-accounts-api
artifact_total: 60
asyncapis:
- description: 'Heron sends webhook notifications about the progress of asynchronous processes (end-user processing/review and PDF document parsing) to a URL you configure in the Heron dashboard (Settings tab). Each '
  name: Heron Webhooks
  slug: heron-webhooks-asyncapi
common:
- group: other
  href: https://artifacts.apis.io/heron/capabilities/heron-capability-edges.yml
  title: Heron Business Capability Map
  type: CapabilityMap
  url: capabilities/heron-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.herondata.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.herondata.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.herondata.io/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.herondata.io/api-reference/authentication
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.herondata.io/
- group: start
  title: ''
  type: Login
  url: https://dashboard.herondata.io/auth/signin
- group: company
  title: ''
  type: Blog
  url: https://www.herondata.io/blog
- group: operate
  title: ''
  type: Support
  url: mailto:hello@herondata.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.herondata.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.herondata.io/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.herondata.io/
- group: auth
  href: https://artifacts.apis.io/heron/security/heron-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/heron-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.herondata.io/security
- group: auth
  title: ''
  type: Security
  url: https://www.herondata.io/disclosure
- group: auth
  href: https://artifacts.apis.io/heron/security/heron-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/heron-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/heron/security/heron-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heron-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/heron-data
- group: docs
  href: https://artifacts.apis.io/heron/openapi/_original/heron-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/_original/heron-openapi.json
- group: other
  href: https://artifacts.apis.io/heron/overlays/heron-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/heron-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/heron/llms/heron-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/heron-llms.txt
- group: auth
  href: https://artifacts.apis.io/heron/authentication/heron-authentication.yml
  title: ''
  type: Authentication
  url: authentication/heron-authentication.yml
- group: design
  href: https://artifacts.apis.io/heron/errors/heron-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/heron-error-codes.yml
- group: design
  href: https://artifacts.apis.io/heron/errors/heron-problem-types.yml
  title: ''
  type: ErrorCodes
  url: errors/heron-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/heron/rate-limits/heron-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/heron-rate-limits.yml
- group: docs
  href: https://artifacts.apis.io/heron/asyncapi/heron-webhooks-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/heron-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/heron/asyncapi/heron-webhooks-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/heron-webhooks-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/heron/conventions/heron-conventions.yml
  title: ''
  type: Conventions
  url: conventions/heron-conventions.yml
- group: design
  href: https://artifacts.apis.io/heron/conformance/heron-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heron-conformance.yml
- group: design
  href: https://artifacts.apis.io/heron/lifecycle/heron-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/heron-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/heron/changelog/heron-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/heron-changelog.yml
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://docs.herondata.io/miscellaneous/release-notes
- group: agent
  href: https://artifacts.apis.io/heron/mcp/heron-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/heron-mcp.yml
- group: build
  href: https://artifacts.apis.io/heron/mcp/heron-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/heron-tool-crosswalk.yml
- group: other
  href: https://artifacts.apis.io/heron/a2a/heron-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/heron-a2a.yml
- group: build
  href: https://artifacts.apis.io/heron/packages/heron-packages.yml
  title: ''
  type: Packages
  url: packages/heron-packages.yml
- group: build
  href: https://artifacts.apis.io/heron/packages/heron-packages.yml
  title: ''
  type: SDKs
  url: packages/heron-packages.yml
- group: commercial
  href: https://artifacts.apis.io/heron/plans/heron-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/heron-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/heron/sandbox/heron-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/heron-sandbox.yml
- group: design
  href: https://artifacts.apis.io/heron/data-model/heron-data-model.yml
  title: ''
  type: DataModel
  url: data-model/heron-data-model.yml
- group: agent
  href: https://artifacts.apis.io/heron/well-known/heron-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heron-well-known.yml
- group: agent
  href: https://artifacts.apis.io/heron/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/heron/skills/heron-herondata-skill.md
  title: ''
  type: AgentSkill
  url: skills/heron-herondata-skill.md
- group: commercial
  href: https://artifacts.apis.io/heron/terms/heron-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/heron-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/heron/privacy/heron-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/heron-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/heron/compliance/heron-compliance.yml
  title: ''
  type: Attestations
  url: compliance/heron-compliance.yml
- group: commercial
  href: https://artifacts.apis.io/heron/data-license/heron-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/heron-data-license.yml
created: '2026-07-17'
description: Heron (Heron Data) is a financial-services document-automation and cashflow-underwriting platform. Its API and AI platform handle document intake, classification, parsing and validation, enrichment, policy/rule evaluation, and CRM sync across 50+ document types (bank statements, tax returns, financial statements, ACORD forms). Lenders, MCA funders, brokers, and insurers upload documents for an "end user" (company), then read back parsed transactions, a Heron Score, scorecards, cashflow P&L, anomaly/fraud checks, and decline analytics. Heron publishes an OpenAPI 3.0 contract at app.herondata.io/swagger covering 226 paths and 272 operations, a conformant A2A agent card and a published Agent Skill on its documentation host, and a live unauthenticated MCP endpoint for documentation retrieval. The REST API authenticates with an x-api-key header, signals rate limits via x-ratelimit-* headers, and pushes async progress through webhooks. Backed by Insight Partners.
finops:
- has_sources: true
  method: derived
  name: Heron Finops
  primary_unit: ''
  service_category: ''
  slug: heron-finops
  template: true
image: https://cdn.prod.website-files.com/675862616b5e61c9450cfef0/677e4fc1e48ddcd5917c71ca_home-og-img.jpg
layout: provider
mcp_servers:
- description: Heron ships a hosted, remote MCP server for its DOCUMENTATION, not for its REST API. The three published tools search, read and give feedback on docs.herondata.io — they do not create end users, uploa
  name: Heron MCP Server
  slug: heron
modified: '2026-09-16'
name: Heron
nav: Providers
network: true
overview: 'Heron publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 47 APIs, including Analytics API, Authentication API, Broker Funder Policies API, and 44 more. Tagged areas include Company, Financial Services, Document Automation, Underwriting, and Lending.


  The Heron catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Heron''s developer surface includes documentation, API reference, getting-started guide, engineering blog, support, authentication, changelog, and 40 more developer resources.'
plans:
- name: Heron Plans Pricing
  plan_count: 0
  slug: heron-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: Heron Rate Limits
  slug: heron-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Heron API Rules
  rule_count: 59
  severity_counts:
    error: 46
    hint: 0
    info: 3
    warn: 10
  slug: heron-rules
score:
  band: exemplar
  composite: 66.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.46
      facet: regulatory
      mean: 16.6
      score: 33.0
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 62.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.75
  coverage:
    artifact_dirs: 39
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 31.8
    contract_quality: 62.6
    developer_ergonomics: 76.7
    discoverability: 73.2
    operational_transparency: 73.8
  previous_composite: 66.8
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 47
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 33.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/heron/heron-2026-07-25T221032.png
security:
- kind: authentication
  name: Heron Authentication
  slug: heron-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Heron Domain Security
  slug: heron-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Heron Vulnerability Disclosure
  slug: heron-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Heron Trust Center
  slug: heron-trust-center
  summary_line: SOC 2
skill_count: 3
skills:
- name: Herondata
  slug: heron-herondata-skill
  url: https://artifacts.apis.io/heron/skills/heron-herondata-skill.md
- name: Parse documents and retrieve results
  slug: heron-parse-and-retrieve-documents
  url: https://artifacts.apis.io/heron/skills/heron-parse-and-retrieve-documents.md
- name: Underwrite an end user
  slug: heron-underwrite-end-user
  url: https://artifacts.apis.io/heron/skills/heron-underwrite-end-user.md
slug: heron
tags:
- Company
- Financial Services
- Document Automation
- Underwriting
- Lending
- Cash Flow Analytics
- Fintech
- Data Enrichment
- Bank Statements
- Transaction Enrichment
- A2A
website: https://www.herondata.io/
---
