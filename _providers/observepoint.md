---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.6
  scored_at: '2026-12-26'
api_count: 3
apis:
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Endpoints for managing account settings, configurations, and account-level information
  name: ObservePoint Account API
  phrasing_intents:
  - id: getAccount
    intent: Get the current user's account
    question: Which account is the current user signed in to?
  phrasing_ops: 1
  slug: observepoint-account-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Account-level triggered alerts
  name: ObservePoint Account Triggered Alerts API
  phrasing_intents:
  - id: getAccountTriggeredAlertsSummary
    intent: Summarize triggered alerts
    question: How many triggered alerts did my account have in a date range?
  - id: getAccountTriggeredAlerts
    intent: List triggered alerts
    question: Which triggered alerts are in my account?
  - id: getAccountTriggeredSpecificAlert
    intent: Get one triggered alert
    question: What happened in a specific triggered alert?
  phrasing_ops: 3
  slug: observepoint-account-triggered-alerts-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Alerts related to account usage
  name: ObservePoint Account Usage Alerts API
  phrasing_intents:
  - id: getAccountUsageAlertSummaryAlerts
    intent: Get account usage alert summary
    question: What alert summary data is available for my account usage?
  phrasing_ops: 1
  slug: observepoint-account-usage-alerts-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Export account usage data
  name: ObservePoint Account Usage Export API
  phrasing_intents:
  - id: requestUsageExport
    intent: Export account usage data
    question: How do I export my account's usage data?
  phrasing_ops: 1
  slug: observepoint-account-usage-export-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Account usage data
  name: ObservePoint Account Usage V2 API
  phrasing_intents:
  - id: getAccountUsageV2Overview
    intent: Get a brief usage overview for the account
    question: How many data sources and scans does my ObservePoint account have in total?
  - id: getAccountUsageV2NotFilterableSummary
    intent: Get a usage summary not filterable by item type
    question: What is the total usage across all item types without filtering?
  - id: getAccountUsageV2SpecificItemTypeSummary
    intent: Get a filtered usage summary for one item type
    question: How much usage does one item type account for, filtered by data sources?
  - id: getAccountUsageV2Trends
    intent: Get usage trends for an item type
    question: How has usage of one item type changed over time?
  - id: getAccountUsageV2DailyTrends
    intent: Get a rolling-week usage trend for an item type
    question: What has been the daily usage trend for an item type over the last week?
  phrasing_ops: 5
  slug: observepoint-account-usage-v2-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: APIs for managing Action Set Action Rules
  name: ObservePoint Action Set Action Rules API
  phrasing_intents:
  - id: getActionSetActionRules
    intent: Get the rules on an action in an action set
    question: Which rules are attached to a specific action in an action set?
  - id: updateActionSetActionRules
    intent: Replace the rules on an action in an action set
    question: How do I change the rules attached to an action in an action set?
  phrasing_ops: 2
  slug: observepoint-action-set-action-rules-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: APIs for managing Action Set Actions
  name: ObservePoint Action Set Actions API
  phrasing_intents:
  - id: getActionSetAction
    intent: Get one action in an action set
    question: How do I see the details of a single action in an action set?
  - id: updateActionSetAction
    intent: Update an action in an action set
    question: How do I change the sequence of an action in an action set?
  phrasing_ops: 2
  slug: observepoint-action-set-actions-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: APIs for managing Action Sets
  name: ObservePoint Action Sets API
  phrasing_intents:
  - id: getActionSets
    intent: List action sets
    question: Which action sets exist in my account?
  - id: createActionSet
    intent: Create an action set
    question: How do I group actions into an action set?
  - id: getActionSet
    intent: Get an action set
    question: What actions are in a particular action set?
  - id: updateActionSet
    intent: Update an action set
    question: Can I change the actions in an existing action set?
  - id: deleteActionSet
    intent: Delete an action set
    question: How do I remove an action set?
  phrasing_ops: 5
  slug: observepoint-action-sets-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Export alert data
  name: ObservePoint Alert Export API
  phrasing_intents:
  - id: requestAlertExport
    intent: Export alert data
    question: How do I export the alert data for a report?
  phrasing_ops: 1
  slug: observepoint-alert-export-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Alert Summary report endpoints
  name: ObservePoint Alert Summary Report API
  phrasing_intents:
  - id: getAuditRunAlertSummaryAlertsOverview
    intent: Get alert statuses for an audit run
    question: How many alerts failed in a particular web audit run?
  - id: getAuditRunAlertSummaryAlerts
    intent: List alert summary data for an audit run
    question: What alert summary data was returned for a web audit run?
  - id: getAuditRunAlertSummaryAlertById
    intent: Get one alert's config and result
    question: What configuration and result does a specific alert in an audit run have?
  phrasing_ops: 3
  slug: observepoint-alert-summary-report-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Alert management and configuration
  name: ObservePoint Alerts API
  phrasing_intents:
  - id: createAlert
    intent: Create an alert
    question: How do I create an alert that triggers when a metric crosses a threshold?
  - id: getAlertById
    intent: Get an alert
    question: How do I look up one alert by its ID?
  - id: updateAlertById
    intent: Update an alert
    question: How do I change the metric or comparator on an existing alert?
  - id: deleteAlertById
    intent: Delete an alert
    question: How do I delete an alert I no longer need?
  - id: updateAlertLabels
    intent: Update an alert's labels
    question: How do I add or remove labels from an alert?
  - id: getAlertsForLibrary
    intent: Search the alerts library
    question: Which alerts are in the library for a given metric?
  - id: getAlertsByMetric
    intent: List alerts for a metric
    question: What alerts are already set up for a particular metric?
  - id: searchTargetItemsForAlert
    intent: Find audits or journeys an alert could be assigned to
    question: Which audits or journeys could I assign an alert to?
  phrasing_ops: 11
  slug: observepoint-alerts-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: APIs for managing audit actions
  name: ObservePoint Audit Actions API
  phrasing_intents:
  - id: getAuditActions
    intent: List actions configured for a web audit
    question: What actions are configured for a web audit?
  - id: updateAuditActions
    intent: Update actions configured for a web audit
    question: How do I change the actions configured for a web audit?
  phrasing_ops: 2
  slug: observepoint-audit-actions-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: APIs for managing audit request blocking configuration
  name: ObservePoint Audit Blocking Config API
  phrasing_intents:
  - id: getAuditBlockingConfig
    intent: Get an audit's blocking configuration
    question: Which tags are currently blocked in a web audit?
  - id: createAuditBlockingConfig
    intent: Block tags or categories in a web audit
    question: How do I block specific tags in a web audit?
  phrasing_ops: 2
  slug: observepoint-audit-blocking-config-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: APIs for managing audit login actions
  name: ObservePoint Audit Login Actions API
  phrasing_intents:
  - id: getAuditLoginActions
    intent: List login actions configured for a web audit
    question: Which login actions are configured for a web audit?
  - id: updateAuditLoginActions
    intent: Update login actions for a web audit
    question: How do I change the login actions on a web audit?
  phrasing_ops: 2
  slug: observepoint-audit-login-actions-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Export audit run data
  name: ObservePoint Audit Run Export API
  phrasing_intents:
  - id: requestAuditRunExport
    intent: Export a web audit run
    question: How do I export all the data from a web audit run?
  phrasing_ops: 1
  slug: observepoint-audit-run-export-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Audit Summary report endpoints
  name: ObservePoint Audit Summary Report API
  phrasing_intents:
  - id: getAuditRunAuditSummary
    intent: Get the audit summary for a run
    question: How do I see the overall audit summary for one run of a web audit?
  - id: getAuditRunAuditSummaryTrends
    intent: Compare a run's audit summary to previous runs
    question: How has the audit summary for a run changed compared with earlier runs?
  - id: getAuditSummaryTrend
    intent: Get a trend value for an audit summary report
    question: How has a specific audit summary trend changed over the last 30 days?
  - id: getAuditRunAuditSummaryPrimaryTags
    intent: Get primary tag data for a run
    question: How do I see only the primary tags detected in a run?
  - id: getAuditRunAuditSummaryDetectedTags
    intent: Get all detected tags for a run
    question: Which tags were detected across pages in a run?
  - id: getAuditRunAuditSummaryScores
    intent: Get scores for a run
    question: What are the scores for a specific run of a web audit?
  - id: getAuditRunAuditSummaryScoresTrends
    intent: Get scores trends for an audit run
    question: How are the scores of one audit run trending compared to the latest run?
  - id: getAuditRunAuditScoreTrend
    intent: Get a named audit score trend over recent days
    question: How has one named audit score trended over the past few weeks for a web audit?
  phrasing_ops: 8
  slug: observepoint-audit-summary-report-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Endpoints for managing audits including creation, configuration, execution, and retrieving audit results and runs
  name: ObservePoint Audits API
  phrasing_intents:
  - id: getAllWebAudits
    intent: List web audits
    question: Which web audits are configured in my account?
  - id: createWebAudit
    intent: Create a web audit
    question: How do I set up a new web audit for a domain?
  - id: getWebAuditAvailableFrequencies
    intent: List web audit frequencies
    question: What frequency options exist for web audits?
  - id: getWebAuditAvailableLocations
    intent: List web audit locations
    question: From which locations can web audits run?
  - id: getWebAuditAvailableUserAgents
    intent: List web audit user agents
    question: Which user agents can web audits use?
  - id: getAuditLabels
    intent: Get labels on a web audit
    question: What labels are attached to a web audit?
  - id: createAuditLabels
    intent: Add labels to a web audit
    question: How do I attach labels to a web audit?
  - id: deleteWebAuditLabels
    intent: Remove labels from a web audit
    question: How do I remove labels from a web audit?
  phrasing_ops: 21
  slug: observepoint-audits-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: APIs for managing audit consent categories
  name: ObservePoint Audits Consent Category API
  phrasing_intents:
  - id: getAuditConsentCategories
    intent: List consent categories assigned to an audit
    question: Which consent categories are assigned to a web audit?
  - id: patchAuditConsentCategories
    intent: Update consent categories on an audit
    question: How do I change the consent categories an audit uses?
  - id: getAuditRunConsentCategories
    intent: List consent categories applied in a run
    question: Which consent categories were applied in a specific audit run?
  - id: reprocessConsentCategories
    intent: Reprocess consent categories for a run
    question: How do I reprocess consent categories for a journey run?
  phrasing_ops: 4
  slug: observepoint-audits-consent-category-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: APIs for managing audits
  name: ObservePoint Audits Management API
  phrasing_intents:
  - id: getWebAudits
    intent: List web audits
    question: Which web audits have I set up for my accounts?
  - id: getWebAuditLatestRuns
    intent: Get the latest run of each web audit
    question: What was the most recent run result for each of my web audits?
  - id: undeleteWebAudit
    intent: Restore an archived web audit
    question: How do I bring back a web audit I archived?
  - id: getWebAuditNotes
    intent: Get notes on a web audit
    question: What notes have been added to a web audit?
  - id: updateWebAuditNotes
    intent: Update notes on a web audit
    question: How do I edit the notes on a web audit?
  - id: runAuditNow
    intent: Run a web audit immediately
    question: How do I trigger a web audit run right now?
  - id: getAuditRunInfo
    intent: Get the configuration of an audit run
    question: What configuration was used in a specific web audit run?
  - id: getAuditConsentCategories
    intent: List consent categories on a web audit
    question: Which consent categories are assigned to a web audit?
  phrasing_ops: 11
  slug: observepoint-audits-management-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Browser Logs report endpoints
  name: ObservePoint Browser Logs Report API
  phrasing_intents:
  - id: getAuditRunBrowserLogsSummary
    intent: Get browser logs summary for an audit run
    question: What browser errors and load times did my audit run report?
  - id: getAuditRunBrowserLogsTrends
    intent: Compare browser logs trends to an audit run
    question: How have browser errors trended across my audit runs compared to a specific run?
  - id: getAuditRunBrowserLogsTrend
    intent: Get a browser logs trend for an audit
    question: What is the current value of a browser logs trend for my audit?
  - id: getAuditRunBrowserLogsMessages
    intent: List browser log messages for an audit run
    question: Which browser messages occurred most often in my audit run?
  - id: getAuditRunBrowserLogsPages
    intent: List pages with browser logs for an audit run
    question: Which pages had browser messages in my audit run?
  phrasing_ops: 5
  slug: observepoint-browser-logs-report-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: APIs for managing Consent Categories
  name: ObservePoint Consent Categories API
  phrasing_intents:
  - id: getAuditConsentCategories
    intent: List consent categories assigned to a web audit
    question: Which consent categories are assigned to a web audit?
  - id: patchAuditConsentCategories
    intent: Update consent categories on a web audit
    question: How do I change the consent categories on a web audit?
  - id: getAuditRunConsentCategories
    intent: List consent categories applied to an audit run
    question: What consent categories were applied in a specific run of a web audit?
  - id: uploadConsentCategories
    intent: Create or update consent categories from a file
    question: How do I bulk create or update consent categories from a file?
  - id: uploadConsentCategoriesPreview
    intent: Preview consent category changes before saving
    question: Can I preview consent category changes before uploading them?
  - id: getConsentCategoryLibrary
    intent: List all consent categories in the account
    question: What consent categories exist in my account?
  - id: exportConsentCategories
    intent: Export all consent categories
    question: How do I export every consent category in my account?
  - id: createConsentCategories
    intent: Create a consent category
    question: How do I create a new consent category?
  phrasing_ops: 23
  slug: observepoint-consent-categories-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Export consent category data
  name: ObservePoint Consent Category Export API
  phrasing_intents:
  - id: requestConsentCategoryExport
    intent: Export consent category data
    question: Can I export my consent category data for a privacy report?
  phrasing_ops: 1
  slug: observepoint-consent-category-export-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Cookie Inventory report endpoints
  name: ObservePoint Cookie Inventory Report API
  phrasing_intents:
  - id: getAuditRunCookieInventorySummary
    intent: Get a cookie inventory summary for an audit run
    question: How many cookies were set across all pages in an audit run?
  - id: getAuditRunCookieInventoryTrends
    intent: Get cookie inventory trends for an audit run
    question: How has the cookie inventory changed over time in an audit run?
  - id: getAuditRunCookieInventoryTrend
    intent: Get a cookie inventory trend for an audit
    question: How has a cookie inventory trend changed over the last 30 days on a web audit?
  - id: getAuditRunCookieInventoryCookies
    intent: List cookies found in an audit run
    question: Which cookies were set on a page in an audit run?
  - id: getAuditRunCookieInventoryPages
    intent: List pages that set cookies in an audit run
    question: Which pages set cookies in an audit run?
  - id: getAuditRunCookieInventoryCookiePages
    intent: List pages where a specific cookie was set
    question: On which pages was a particular cookie set in an audit run?
  - id: getAuditRunCookieInventoryCookieDomains
    intent: List cookie domains in an audit run
    question: Which cookie domains were found in an audit run?
  phrasing_ops: 7
  slug: observepoint-cookie-inventory-report-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Cookie privacy report
  name: ObservePoint Cookie Privacy Report API
  phrasing_intents:
  - id: getAuditRunCookiePrivacySummary
    intent: Summarize cookie privacy for an audit run
    question: How many cookies were blocked on a page in my audit run?
  - id: getAuditRunCookiePrivacyTrends
    intent: Compare cookie privacy trends across audit runs
    question: How has cookie privacy changed across my audit runs over time?
  - id: getAuditRunCookiePrivacyTrend
    intent: Get a cookie privacy trend for a day
    question: What does the cookie privacy trend look like for the current day?
  - id: getAuditRunCookiePrivacyCompliance
    intent: Get cookie privacy compliance for an audit run
    question: Which cookies on my pages are compliant with consent categories?
  - id: getAuditRunCookiePrivacyPages
    intent: List pages with cookie privacy data
    question: Which pages in my audit run had cookies set without consent?
  - id: getAuditRunCookiePrivacyCookiePages
    intent: List pages where a cookie was set
    question: On which pages was a specific cookie set during my audit run?
  phrasing_ops: 6
  slug: observepoint-cookie-privacy-report-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: APIs for managing custom HTTP header groups
  name: ObservePoint Custom Headers API
  phrasing_intents:
  - id: getCustomHeaderGroupSummary
    intent: List custom header groups
    question: Which custom header groups are configured for my audits?
  - id: createCustomHeaderGroup
    intent: Create a custom header group
    question: How do I group custom headers for audits or web journeys?
  - id: getCustomHeaderGroupById
    intent: Get a custom header group
    question: What headers and assignments does a custom header group contain?
  - id: updateCustomHeaderGroup
    intent: Update a custom header group
    question: Can I change the headers or assignments of an existing custom header group?
  - id: deleteCustomHeaderGroupById
    intent: Delete a custom header group
    question: How do I remove a custom header group?
  - id: searchCustomHeaderTargetItems
    intent: Search audits or web journeys for custom header assignment
    question: Which audits or web journeys can I assign a custom header group to?
  phrasing_ops: 6
  slug: observepoint-custom-headers-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: APIs for managing Data Sources
  name: ObservePoint Data Sources API
  phrasing_intents:
  - id: getDataSources
    intent: List data sources in the account
    question: Which data sources are set up in my ObservePoint account?
  - id: getDataSourcesWithItemIds
    intent: Search data sources by item IDs
    question: How do I fetch data sources by a list of item IDs?
  - id: searchDataSourcesTargetItems
    intent: Search audit or web journey items for data sources
    question: Which audits or web journeys can I assign a data source to?
  phrasing_ops: 3
  slug: observepoint-data-sources-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: OpAdmin-only APIs for finding email inboxes and messages by search string
  name: ObservePoint Email Finder API
  phrasing_intents:
  - id: findEmail
    intent: Find email inboxes and messages
    question: Can I search email inboxes and received messages by keyword?
  phrasing_ops: 1
  slug: observepoint-email-finder-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: APIs for managing email inbox configurations and setting
  name: ObservePoint Email Inbox Configuration API
  phrasing_intents:
  - id: addEmailInbox
    intent: Create an email inbox
    question: How do I create a new inbox to receive email audit results?
  - id: updateEmailInbox
    intent: Update an email inbox
    question: Can I change the name or subscribers of an existing email inbox?
  - id: deleteEmailInbox
    intent: Delete an email inbox
    question: How do I delete an email inbox I no longer use?
  - id: addEmailInboxConfigurations
    intent: Associate audit configs with an email inbox
    question: How do I attach several audit configurations to an email inbox at once?
  - id: addEmailInboxConfiguration
    intent: Add one audit config to an email inbox
    question: Can I attach a single audit configuration to an email inbox?
  - id: deleteEmailInboxConfiguration
    intent: Remove an audit config from an email inbox
    question: How do I stop an email inbox from receiving results from one audit?
  - id: upsertInboxLabels
    intent: Set labels on an email inbox
    question: How do I tag an email inbox with labels?
  - id: updateEmailInboxNotes
    intent: Add or replace notes on an email inbox
    question: Can I add notes to an email inbox?
  phrasing_ops: 9
  slug: observepoint-email-inbox-configuration-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Email inbox message alerts
  name: ObservePoint Email Inbox Message Alerts API
  phrasing_intents:
  - id: getEmailInboxMessageAlerts
    intent: Get email inbox alerts for messages
    question: Which email inbox message alerts were sent for a set of messages?
  phrasing_ops: 1
  slug: observepoint-email-inbox-message-alerts-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Get Email Inbox message details
  name: ObservePoint Email Inbox Messages API
  phrasing_intents:
  - id: getEmailInboxMessageDetails
    intent: Get the details of an email inbox message
    question: What did a specific email inbox message contain?
  phrasing_ops: 1
  slug: observepoint-email-inbox-messages-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: APIs for getting email messages and results from email inboxes
  name: ObservePoint Email Inboxes API
  phrasing_intents:
  - id: getEmailInboxes
    intent: List email inboxes
    question: Which email inboxes are set up for audit notifications?
  - id: getEmailInbox
    intent: Get an email inbox
    question: How do I look up one email inbox by its id?
  - id: getEmailInboxConfigurations
    intent: Read an email inbox's audit configurations
    question: How do I read the audit configurations of an email inbox?
  - id: getEmailInboxMessages
    intent: List messages in an email inbox
    question: What emails have been sent to a particular email inbox?
  - id: getEmailInboxMessagesStatuses
    intent: Check statuses of an email inbox's messages
    question: How do I check whether the emails sent to an email inbox were delivered?
  phrasing_ops: 5
  slug: observepoint-email-inboxes-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Access requested exports status/information
  name: ObservePoint Exports API
  phrasing_intents:
  - id: getExportCenterExports
    intent: List exports from the export center
    question: Which exports have been requested in my ObservePoint account?
  - id: getExportDownload
    intent: Download an export file
    question: How do I download an export file I requested?
  phrasing_ops: 2
  slug: observepoint-exports-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: File changes report endpoints
  name: ObservePoint File Changes Report API
  phrasing_intents:
  - id: getAuditRunFileChangesSummary
    intent: Summarize files changed in a run
    question: Which files changed between the initial and final crawl of a run?
  - id: getAuditRunFileChangesFiles
    intent: List files with changes in an audit run
    question: Which files changed between the first and last page load of an audit run?
  - id: getAuditRunFileChangesPages
    intent: List pages with file changes
    question: Which pages had file changes in a run?
  - id: getAuditRunFileChangesPagesForFile
    intent: List pages that changed a specific file
    question: Which pages changed a particular file in an audit run?
  phrasing_ops: 4
  slug: observepoint-file-changes-report-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Endpoints for managing folders including creation, organization, access control, and folder-based resource management
  name: ObservePoint Folders API
  phrasing_intents:
  - id: getFolders
    intent: List all folders
    question: What folders exist in my account?
  - id: createFolder
    intent: Create a folder
    question: How do I create a new folder?
  - id: findFolder
    intent: Get a folder by id
    question: How do I look up one folder by its id?
  - id: updateFolder
    intent: Rename a folder
    question: Can I rename an existing folder?
  - id: deleteFolder
    intent: Delete a folder
    question: How do I delete a folder?
  - id: GetUsersWithFolderId
    intent: List users with a folder
    question: Who has access to a given folder?
  - id: addUsers
    intent: Add users to a folder
    question: How do I share a folder with other users?
  phrasing_ops: 7
  slug: observepoint-folders-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: APIs for geo locations
  name: ObservePoint Geo Locations API
  phrasing_intents:
  - id: getGeoLocationCountries
    intent: List countries for geo-location filtering
    question: Which countries can I filter geo-location reports by?
  phrasing_ops: 1
  slug: observepoint-geo-locations-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Endpoints for managing labels including creation, assignment, and retrieval for organizing audits, journeys, and other resources
  name: ObservePoint Labels API
  phrasing_intents:
  - id: getLabels
    intent: List all labels
    question: What labels exist in my account?
  - id: createNewLabel
    intent: Create a label
    question: How do I create a new label for audits?
  - id: updateLabel
    intent: Rename a label
    question: Can I rename an existing label?
  - id: deleteALabel
    intent: Delete a label
    question: How do I delete a label?
  phrasing_ops: 4
  slug: observepoint-labels-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Export manual journey run data
  name: ObservePoint Manual Journey Run Export API
  phrasing_intents:
  - id: requestManualJourneyRunExport
    intent: Export a manual journey run
    question: How do I export the results of a manual journey run?
  phrasing_ops: 1
  slug: observepoint-manual-journey-run-export-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Endpoints for managing manual journeys including real device testing, HAR file ingestion, and journey execution control. These endpoints power Live Connect and HAR Analyzer features in the ObservePoin
  name: ObservePoint Manual Journeys API
  phrasing_intents:
  - id: allJourneys
    intent: List all manual journeys
    question: Which manual journeys have I set up for real-device testing?
  - id: createJourney
    intent: Create a manual journey
    question: How do I create a new manual journey for a specific device?
  - id: observepoint$api$manualjourney$ManualJourneyRoute$$getDefaultCertificate
    intent: Get the default certificate for manual journeys
    question: What certificate does a new manual journey use by default?
  - id: journey
    intent: Get a manual journey
    question: What device and OS does a particular manual journey use?
  - id: initialize
    intent: Initialize a manual journey run
    question: How do I start a new run of a manual journey?
  - id: updateJourney
    intent: Update a manual journey
    question: How do I change the device or OS of an existing manual journey?
  - id: deleteJourney
    intent: Delete a manual journey
    question: How do I delete a manual journey I no longer need?
  - id: deleteJourneyViaPost
    intent: Delete a manual journey via POST
    question: Is there a POST endpoint for deleting a manual journey?
  phrasing_ops: 29
  slug: observepoint-manual-journeys-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Find and manage email subscriptions
  name: ObservePoint Notification Center API
  phrasing_intents:
  - id: getNotificationCenterEmails
    intent: List all notification emails
    question: Which emails receive notifications across my account?
  - id: getNotificationCenterEmailsSubscribedToItems
    intent: List emails subscribed to items
    question: Which emails are subscribed to a given audit or journey?
  - id: searchTargetItemsForEmails
    intent: Find items assigned to an email
    question: Which audits or journeys are assigned to a particular email?
  phrasing_ops: 3
  slug: observepoint-notification-center-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Detailed information about specific pages including tags, cookies, request logs, and console logs
  name: ObservePoint Page Details Report API
  phrasing_intents:
  - id: getPageInfo
    intent: Get information about a page in an audit run
    question: What does a page look like in a specific audit run?
  - id: getPageLinks
    intent: List page links in one direction
    question: Which links point to a page in an audit run?
  - id: downloadPageLinks
    intent: Download all page links in one direction
    question: How do I export every link to or from a page in an audit run?
  - id: getFileMapping
    intent: Get remote file mapping for a page
    question: Which remote files were mapped on a page in an audit run?
  - id: getPageTags
    intent: Get tags on a page in an audit run
    question: Which tags fired on a page in an audit run?
  - id: getPageCookies
    intent: Get cookies on a page in an audit run
    question: Which cookies were set on a page in an audit run?
  - id: getPageRequestLog
    intent: Get network requests fired on a page
    question: Which network requests fired on a page in an audit run?
  - id: getPageInitiators
    intent: Find what initiated requests on a page
    question: What initiated a request on a page in an audit run?
  phrasing_ops: 16
  slug: observepoint-page-details-report-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Page Summary report endpoints
  name: ObservePoint Page Summary Report API
  phrasing_intents:
  - id: getPageSummary
    intent: Search pages in a web audit run's page summary
    question: How fast did pages load on a particular web audit run?
  - id: getPageSummaryByPage
    intent: List pages in a run's page summary
    question: Can I page through the individual pages in a web audit run's page summary?
  - id: getPageSummaryTrends
    intent: Get page summary trends across runs
    question: How has page performance changed across all runs of a web audit?
  - id: getPageSummaryWebVitalsTrends
    intent: Get Web Vitals trends for an audit run
    question: How do Core Web Vitals scores trend across all runs of a web audit?
  - id: getPageSummaryTrend
    intent: Get a page trend across audit runs
    question: How has a specific page performed across every run of a web audit?
  - id: getPageSummaryWebVitalsTrend
    intent: Get Web Vitals trend for a page
    question: How has a single page's Core Web Vitals trended over time?
  phrasing_ops: 6
  slug: observepoint-page-summary-report-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: APIs for managing Remote File Mappings
  name: ObservePoint Remote File Mappings API
  phrasing_intents:
  - id: getRemoteFileMappings
    intent: List remote file mappings
    question: Which remote file mappings are configured for my account?
  - id: createRemoteFileMapping
    intent: Create a remote file mapping
    question: How do I map a replacement file to URLs that match a pattern?
  - id: getRemoteFileMapping
    intent: Get a remote file mapping
    question: What file and match settings does one remote file mapping use?
  - id: updateRemoteFileMapping
    intent: Update a remote file mapping
    question: How do I change the replacement file used by an existing remote file mapping?
  - id: deleteRemoteFileMapping
    intent: Delete a remote file mapping
    question: How do I remove a remote file mapping I no longer use?
  phrasing_ops: 5
  slug: observepoint-remote-file-mappings-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: The Reports API from ObservePoint — 6 operation(s) for reports.
  name: ObservePoint Reports API
  phrasing_intents:
  - id: getGridData
    intent: Request a grid of collected data
    question: How do I get row and column data for entities ObservePoint collected about my site?
  - id: getGridSchema
    intent: List available grid columns
    question: Which columns and filter operators are available for a collected entity type?
  - id: createSavedReport
    intent: Save a report with a query definition
    question: How do I save a report with its own query definition?
  - id: getSavedReportsList
    intent: List saved reports
    question: Which saved reports do I have access to?
  - id: getSavedReportById
    intent: Get a saved report
    question: What query and permissions does a saved report have?
  - id: updateSavedReport
    intent: Update a saved report
    question: How do I change the query definition of a saved report?
  - id: deleteSavedReport
    intent: Delete a saved report
    question: How do I delete a saved report?
  - id: addSavedReportToFavorites
    intent: Favorite a saved report
    question: How do I mark a saved report as a favorite?
  phrasing_ops: 10
  slug: observepoint-reports-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Request Privacy report endpoints
  name: ObservePoint Request Privacy Report API
  phrasing_intents:
  - id: getAuditRunRequestPrivacySummary
    intent: Get a Request Privacy summary for a run
    question: How many requests failed privacy checks in a web audit run?
  - id: getAuditRunRequestPrivacyTrends
    intent: Get request privacy trends for a run
    question: What is the request privacy trend for a web audit run?
  - id: getAuditRunRequestPrivacyTrend
    intent: Get a Request Privacy trend over recent days
    question: How has a specific Request Privacy trend changed over the last several days for a web audit?
  - id: getAuditRunRequestPrivacyLocations
    intent: Get Request Privacy locations for a run
    question: Which locations did privacy requests fail in a web audit run?
  - id: getAuditRunRequestPrivacyCompliance
    intent: Get Request Privacy compliance for a run
    question: Is my web audit run compliant with Request Privacy rules?
  - id: getAuditRunRequestPrivacyPages
    intent: List pages with request privacy violations
    question: Which pages in a run violated request privacy rules?
  - id: getAuditRunRequestPrivacyRequestPages
    intent: List pages that made requests to a domain
    question: Which pages in an audit run made network requests to a particular domain?
  phrasing_ops: 7
  slug: observepoint-request-privacy-report-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Rule Summary report endpoints
  name: ObservePoint Rule Summary Report API
  phrasing_intents:
  - id: getAuditRunRuleResultsSummary
    intent: Get a rule summary for an audit run
    question: How do I get a summary of rule results for one audit run?
  - id: getAuditRunRuleResultsTrends
    intent: Get rule status trends for an audit run
    question: How has the status of rules in an audit run changed over time?
  - id: getAuditRunRuleResultsTrend
    intent: Get rule results trend values for an audit run
    question: How have rule results changed over the last N days for an audit run?
  - id: getAuditRunRuleResultsPageCountTrend
    intent: Get page count trends for an audit run
    question: How has the number of pages scanned per rule changed over time?
  - id: getAuditRunAllRuleResultsOverview
    intent: Get an overview of all rules in an audit run
    question: What does an overview of every rule look like for one audit run?
  - id: getAuditRunSpecificRuleResults
    intent: Get details for one rule in an audit run
    question: How do I see the details of a single rule within an audit run?
  - id: getAuditRunPageRuleResults
    intent: List pages that failed a rule in an audit run
    question: Which pages failed a particular rule in an audit run?
  - id: getAuditRunSpecificRulePageRuleResults
    intent: List pages failing a specific rule in an audit run
    question: Which pages failed a specific rule within an audit run?
  phrasing_ops: 8
  slug: observepoint-rule-summary-report-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Endpoints for managing rules including creation, configuration, assignment, and rule-based validation logic
  name: ObservePoint Rules API
  phrasing_intents:
  - id: createRule
    intent: Create a rule
    question: How do I create a new rule that runs on a schedule?
  - id: getRulePreviews
    intent: Preview rules before creating them
    question: Can I see what a rule would match before I create it?
  - id: getOriginalRulePageFilterIdFromSnapshot
    intent: Find the original page filter of a rule snapshot
    question: How do I get the original page filter ID from a rule snapshot?
  - id: getOriginalRuleTagVariableIdFromSnapshot
    intent: Find the original tag variable of a rule snapshot
    question: How do I get the original tag variable ID from a rule snapshot?
  - id: getOriginalRuleTagIdFromSnapshot
    intent: Find the rule tag an audit tag was copied from
    question: Which rule tag did a copied audit tag version come from?
  - id: getOriginalRuleIdFromSnapshot
    intent: Find the rule an audit rule was copied from
    question: Which rule was copied to make an audit rule version?
  - id: getRule
    intent: Get a rule by ID
    question: How do I look up one rule by its ID?
  - id: updateRule
    intent: Update a rule
    question: How do I change the filters on an existing rule?
  phrasing_ops: 11
  slug: observepoint-rules-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Manage scheduled grid report data exports
  name: ObservePoint Scheduled Exports API
  phrasing_intents:
  - id: getScheduledExports
    intent: List scheduled exports
    question: Which scheduled exports are set up to email reports?
  - id: createScheduledExport
    intent: Schedule a report export
    question: How do I get a scheduled export emailed to me?
  - id: getScheduledExportById
    intent: Get a scheduled export
    question: What schedule and recipients does a particular scheduled export have?
  - id: updateScheduledExportById
    intent: Update a scheduled export
    question: How do I change the schedule of an existing export?
  - id: deleteScheduledExportById
    intent: Delete a scheduled export
    question: How do I stop a scheduled export permanently?
  phrasing_ops: 5
  slug: observepoint-scheduled-exports-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: APIs for item schedules and calendars
  name: ObservePoint Schedules API
  phrasing_intents:
  - id: getSchedulePresets
    intent: List schedule presets
    question: What schedule presets are available for recurring scans?
  - id: createRecurrenceRuleDescription
    intent: Describe a recurrence rule
    question: How do I get a human-readable description of a cron-style recurrence rule?
  - id: calendarGet
    intent: Calculate future schedule occurrences
    question: When will my scheduled scans run next?
  - id: calendarPut
    intent: Update scheduled scan occurrences
    question: How do I change the schedule of existing calendar items?
  phrasing_ops: 4
  slug: observepoint-schedules-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: APIs for managing Site Census
  name: ObservePoint Site Censuses API
  phrasing_intents:
  - id: getSiteCensuses
    intent: List site censuses
    question: Which site censuses exist in my ObservePoint account?
  - id: createSiteCensus
    intent: Create a site census
    question: How do I set up a new site census to crawl my URLs?
  - id: getSiteCensusById
    intent: Get a site census
    question: What are the settings of a particular site census?
  - id: updateSiteCensusById
    intent: Archive or restore a site census
    question: How do I archive a census so it can't be edited?
  - id: deleteSiteCensusById
    intent: Delete a site census
    question: How do I delete a site census I no longer need?
  - id: getSiteCensusCurrentResults
    intent: Summarize a census's current results
    question: What does my census look like right now, before it finishes?
  - id: getSiteCensusUrlFolders
    intent: Browse a census's folder tree
    question: How do I browse the folder tree of a census?
  - id: getSiteCensusFolderSummary
    intent: Summarize a census folder's counts
    question: How many included and ignored URLs does a census folder contain?
  phrasing_ops: 13
  slug: observepoint-site-censuses-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Endpoints for managing sub-folders including creation, configuration, and sub-folder-based audit and journey management
  name: ObservePoint Sub Folders API
  phrasing_intents:
  - id: getDomains
    intent: List sub-folders
    question: Which sub-folders are set up in my account?
  - id: createDomain
    intent: Create a sub-folder
    question: How do I add a new sub-folder for a domain?
  - id: getDomain
    intent: Get a sub-folder
    question: What are the details of one sub-folder?
  - id: updateDomain
    intent: Update a sub-folder
    question: How do I rename or reassign an existing sub-folder?
  - id: deleteDomain
    intent: Delete a sub-folder
    question: How do I remove a sub-folder?
  - id: getAudits
    intent: List web audits for a sub-folder
    question: What web audits have been run for a sub-folder?
  - id: getWebJourneys
    intent: List web journeys for a sub-folder
    question: Which web journeys are tracked for a sub-folder?
  phrasing_ops: 7
  slug: observepoint-sub-folders-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Tag Duplicates and Multiples report endpoints
  name: ObservePoint Tag Duplicates And Multiples Report API
  phrasing_intents:
  - id: getAuditRunTagDuplicatesAndMultiplesSummary
    intent: Summarize tag duplicates and multiples for a run
    question: How many tags are duplicated or multiple on a page in a run?
  - id: getAuditRunTagDuplicatesAndMultiplesTrends
    intent: Compare tag duplicates and multiples to previous runs
    question: How has the number of tag duplicates changed across audit runs?
  - id: getAuditRunTagDuplicatesAndMultiplesTrend
    intent: Get a tag duplicates trend value for a date range
    question: What is the tag duplicates trend value for a specific trend name over a number of days?
  - id: getAuditRunTagDuplicatesAndMultiplesSummaryTags
    intent: List tag duplicates and multiples per tag
    question: Which tags are duplicated or multiple on a page in a run?
  - id: getAuditRunTagDuplicatesAndMultiplesSummaryTagAccounts
    intent: List tag accounts with duplicate tags in a run
    question: Which accounts have the same tag running more than once in a run?
  - id: getAuditRunTagDuplicatesAndMultiplesPages
    intent: List pages with tag duplicates and multiples
    question: Which pages have duplicate or multiple tags in a run?
  phrasing_ops: 6
  slug: observepoint-tag-duplicates-and-multiples-report-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Tag Health report endpoints
  name: ObservePoint Tag Health Report API
  phrasing_intents:
  - id: getAuditRunTagHealthSummary
    intent: Get tag health summary for an audit run
    question: How do I see tag health for a single page in an audit run?
  - id: getAuditRunTagHealthTrends
    intent: Get tag health trends for an audit run
    question: How has tag health changed over time for an audit run?
  - id: getAuditRunTagHealthTrend
    intent: Get tag health trend values for a run
    question: How is a tag's health trending over a number of days in a web audit run?
  - id: getAuditRunTagHealthTags
    intent: List tags in tag health for an audit run
    question: Which tags are included in the tag health report for an audit run?
  - id: getAuditRunTagHealthTagAccounts
    intent: List accounts for a tag in tag health
    question: Which accounts are associated with a tag in an audit run's tag health report?
  - id: getAuditRunTagHealthPages
    intent: List pages with tag health for a run
    question: Which pages in a web audit run failed tag health checks?
  phrasing_ops: 6
  slug: observepoint-tag-health-report-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Tag Inventory report endpoints
  name: ObservePoint Tag Inventory Report API
  phrasing_intents:
  - id: getAuditRunTagInventorySummary
    intent: Summarize tag inventory for an audit run
    question: How many tags fired on a page in a web audit run?
  - id: getAuditRunTagInventoryTagCategories
    intent: Summarize tag categories in an audit run
    question: Which tag categories are most common across pages in an audit run?
  - id: getAuditRunTagInventoryTrends
    intent: Compare tag inventory trends to a run
    question: How has tag presence changed between this run and the previous one?
  - id: getAuditRunTagInventoryTrend
    intent: Get a tag inventory trend for a time period
    question: What does the tag inventory trend look like for the last 30 days?
  - id: getAuditRunTagInventoryTagPresence
    intent: List which tags fired on pages in an audit run
    question: Which tags fired on each page of a web audit run?
  - id: getAuditRunTagInventoryTagAccountPresence
    intent: List tag accounts firing on pages in an audit run
    question: Which tag accounts fired on pages in an audit run?
  - id: getAuditRunTagInventoryPages
    intent: List pages and tags in an audit run
    question: Which pages had a given tag in a web audit run?
  phrasing_ops: 7
  slug: observepoint-tag-inventory-report-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Tag privacy report endpoints
  name: ObservePoint Tag Privacy Report API
  phrasing_intents:
  - id: getAuditRunTagPrivacySummary
    intent: Summarize tag privacy for an audit run
    question: How many tags on a page are missing consent in an audit run?
  - id: getAuditRunTagPrivacyTrends
    intent: Get tag privacy trends for an audit run
    question: How has tag privacy performance trended on an audit run over time?
  - id: getAuditRunTagPrivacyTrend
    intent: Get a tag privacy trend value for the current day
    question: What is the tag privacy compliance trend for today?
  - id: getAuditRunTagPrivacyCompliance
    intent: Get tag privacy compliance for an audit run
    question: Which tags on a page are not compliant with consent in an audit run?
  - id: getAuditRunTagPrivacyPages
    intent: List pages with tag privacy data for an audit run
    question: Which pages in an audit run have tag privacy issues?
  - id: getAuditRunTagPrivacyTagPages
    intent: List pages where one tag fires
    question: On which pages does a specific tag fire in an audit run?
  phrasing_ops: 6
  slug: observepoint-tag-privacy-report-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Endpoints for managing tags and tag-related operations including tag metadata and configuration
  name: ObservePoint Tags API
  phrasing_intents:
  - id: getAllTags
    intent: List all tags
    question: What tags are defined in my account?
  - id: getTag
    intent: Get a tag by ID
    question: How do I look up one tag by its ID?
  phrasing_ops: 2
  slug: observepoint-tags-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: APIs for managing User Events
  name: ObservePoint User Events API
  phrasing_intents:
  - id: getUserEvents
    intent: List user activity changes in the account
    question: Who changed what in our ObservePoint account recently?
  phrasing_ops: 1
  slug: observepoint-user-events-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Endpoints for managing users including creation, authentication, permissions, and user account management
  name: ObservePoint Users API
  phrasing_intents:
  - id: getUsers
    intent: List users in the account
    question: Which users are in my account?
  - id: getUser
    intent: Get a user's profile
    question: What are the details of a specific user?
  - id: updateUser
    intent: Update a user's profile
    question: How do I change a user's email or permissions?
  - id: deleteUser
    intent: Delete a user
    question: How do I remove a user from the account?
  - id: getUserFolders
    intent: List folders shared with a user
    question: Which folders are shared with a particular user?
  - id: addUserFolders
    intent: Share more folders with a user
    question: Can I add additional folders to a user's shared folders?
  - id: setUserFolders
    intent: Replace a user's shared folders
    question: How do I clear all shared folders for a user and replace them?
  phrasing_ops: 7
  slug: observepoint-users-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Variable Inventory report endpoints
  name: ObservePoint Variable Inventory Report API
  slug: observepoint-variable-inventory-report-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Retrieve audit run data including pages, cookies, geo-locations, network requests, JS variables and failures for web audit runs
  name: ObservePoint Web Audits API
  phrasing_intents:
  - id: getAuditRunScores
    intent: Get scores for a web audit run
    question: How did a specific web audit run score across its pages?
  - id: getAuditRunPages
    intent: List pages found in a web audit run
    question: Which pages were found in a web audit run?
  - id: getCookies
    intent: List unique cookies found in a web audit run
    question: Which cookies were set across the pages of a web audit run?
  - id: getGeoLocation
    intent: List unique geo-locations found in a web audit run
    question: In which geo-locations did a web audit run find activity?
  - id: getRequestDomain
    intent: List unique request domains in a web audit run
    question: Which domains did a web audit run request during its pages?
  - id: getJavaScriptVariables
    intent: List pages with JavaScript variables found
    question: Which pages in a web audit run had JavaScript variables?
  - id: getAuditFailureResults
    intent: Summarize failures in a web audit run
    question: What failed in a web audit run, like pre-audit actions or navigation?
  - id: generateAuditRunPageScreenshot
    intent: Get a screenshot URL for a web audit run page
    question: Can I get a screenshot of a single page from a web audit run?
  phrasing_ops: 8
  slug: observepoint-web-audits-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: APIs for managing web journey request blocking configuration
  name: ObservePoint Web Journey Blocking Config API
  phrasing_intents:
  - id: getWebJourneyBlockingConfig
    intent: Get a web journey's blocking configuration
    question: Which tags are blocked on a particular web journey?
  - id: createWebJourneyBlockingConfig
    intent: Block tags on a web journey
    question: How do I block specific tags on a web journey?
  phrasing_ops: 2
  slug: observepoint-web-journey-blocking-config-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Cookie analysis and reporting for web journeys
  name: ObservePoint Web Journey Cookie Report API
  phrasing_intents:
  - id: getWebJourneyActionCookies
    intent: List cookies set by a web journey action
    question: Which cookies were set by a specific action in a web journey run?
  - id: getWebJourneyRunCookieOriginStory
    intent: Trace a cookie's origin across a whole journey run
    question: Where did a cookie come from across a whole web journey run?
  - id: getWebJourneyActionCookieOriginStory
    intent: Trace a cookie's origin at one action
    question: Which action set a particular cookie in a web journey run?
  phrasing_ops: 3
  slug: observepoint-web-journey-cookie-report-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: APIs for managing web journey custom headers
  name: ObservePoint Web Journey Custom Headers API
  phrasing_intents:
  - id: getWebJourneyCustomHeaders
    intent: Get custom headers for a web journey
    question: Which custom HTTP headers are set on a web journey?
  - id: updateWebJourneyCustomHeaders
    intent: Update custom headers for a web journey
    question: How do I change the custom headers on a web journey?
  phrasing_ops: 2
  slug: observepoint-web-journey-custom-headers-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: Export web journey run data
  name: ObservePoint Web Journey Run Export API
  phrasing_intents:
  - id: requestWebJourneyRunExport
    intent: Export a web journey run
    question: Can I export the results of a web journey run?
  phrasing_ops: 1
  slug: observepoint-web-journey-run-export-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: The web-journeys-internal API from ObservePoint — 2 operation(s) for web-journeys-internal.
  name: ObservePoint Web Journeys Internal API
  phrasing_intents:
  - id: snapshotRunActionsOnly
    intent: Create a snapshot of a journey run's actions
    question: How do I capture the actions a journey run took, expanded out of ActionSets?
  - id: fullSnapshotRun
    intent: Create a full snapshot of a journey run's configuration
    question: How do I capture the complete configuration of a journey run, including RFM and custom headers?
  phrasing_ops: 2
  slug: observepoint-web-journeys-internal-api
- baseURL: https://api.observepoint.com
  baseurl_source: declared
  description: APIs for managing Web Journeys
  name: ObservePoint Web Journeys Management API
  phrasing_intents:
  - id: getWebJourneys
    intent: List web journeys
    question: Which web journeys are set up for a domain?
  - id: createWebJourney
    intent: Create a web journey
    question: How do I record a user's journey through a website?
  - id: deleteWebJourneys
    intent: Delete web journeys by domain or folder
    question: How do I delete every web journey in a domain?
  - id: getWebJourney
    intent: Get a web journey
    question: What settings does a specific web journey use?
  - id: updateWebJourney
    intent: Update a web journey
    question: How do I change the frequency or location of an existing journey?
  - id: deleteWebJourney
    intent: Delete a web journey
    question: How do I delete one web journey?
  - id: undeleteWebJourney
    intent: Restore an archived web journey
    question: How do I bring back a journey I archived?
  - id: getWebJourneyStatus
    intent: Get a web journey's status
    question: Is a web journey currently running?
  phrasing_ops: 29
  slug: observepoint-web-journeys-management-api
artifact_total: 79
asyncapis:
- description: ''
  name: Observepoint Webhooks
  slug: observepoint-webhooks
common:
- group: other
  href: https://artifacts.apis.io/observepoint/capabilities/observepoint-capability-edges.yml
  title: ObservePoint Business Capability Map
  type: CapabilityMap
  url: capabilities/observepoint-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/observepoint/overlays/observepoint-v3-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/observepoint-v3-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/observepoint/overlays/observepoint-grid-reports-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/observepoint-grid-reports-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/observepoint/overlays/observepoint-v2-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/observepoint-v2-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/observepoint/security/observepoint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/observepoint-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/observepoint/authentication/observepoint-authentication.yml
  title: ''
  type: Authentication
  url: authentication/observepoint-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.observepoint.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-docs.observepoint.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.observepoint.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.observepoint.com/sections/v3-index
- group: start
  title: ''
  type: GettingStarted
  url: https://help.observepoint.com/en/articles/9106323-getting-started-with-the-observepoint-api
- group: operate
  title: ''
  type: Support
  url: https://help.observepoint.com/
- group: company
  title: ''
  type: Blog
  url: https://www.observepoint.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/observepoint
- group: commercial
  title: ''
  type: Pricing
  url: https://www.observepoint.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://app.observepoint.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.observepoint.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.observepoint.com/service-agreement/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.observepoint.com/privacy-policy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://news.observepoint.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.observepoint.com/
- group: agent
  href: https://artifacts.apis.io/observepoint/llms/observepoint-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/observepoint-llms.txt
- group: agent
  href: https://artifacts.apis.io/observepoint/llms/observepoint-site-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/observepoint-site-llms.txt
- group: design
  href: https://artifacts.apis.io/observepoint/conventions/observepoint-conventions.yml
  title: ''
  type: Conventions
  url: conventions/observepoint-conventions.yml
- group: design
  href: https://artifacts.apis.io/observepoint/errors/observepoint-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/observepoint-problem-types.yml
- group: design
  href: https://artifacts.apis.io/observepoint/lifecycle/observepoint-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/observepoint-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/observepoint/conformance/observepoint-conformance.yml
  title: ''
  type: Conformance
  url: conformance/observepoint-conformance.yml
- group: design
  href: https://artifacts.apis.io/observepoint/data-model/observepoint-data-model.yml
  title: ''
  type: DataModel
  url: data-model/observepoint-data-model.yml
- group: build
  href: https://artifacts.apis.io/observepoint/packages/observepoint-packages.yml
  title: ''
  type: Packages
  url: packages/observepoint-packages.yml
- group: operate
  href: https://artifacts.apis.io/observepoint/rate-limits/observepoint-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/observepoint-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/observepoint/plans/observepoint-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/observepoint-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/observepoint/changelog/observepoint-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/observepoint-changelog.yml
- group: design
  href: https://artifacts.apis.io/observepoint/asyncapi/observepoint-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/observepoint-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/observepoint/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: docs
  href: https://artifacts.apis.io/observepoint/json-schema/observepoint-data-dictionary-schemas.json
  title: ''
  type: JSONSchema
  url: json-schema/observepoint-data-dictionary-schemas.json
- group: agent
  title: MCP Server
  type: MCPServer
  url: https://mcp.observepoint.ai/v1
- group: docs
  title: MCP Documentation
  type: MCPDocumentation
  url: https://help.observepoint.com/en/collections/19738264-observepoint-mcp-server
- group: commercial
  href: https://artifacts.apis.io/observepoint/terms/observepoint-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/observepoint-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/observepoint/privacy/observepoint-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/observepoint-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/observepoint/compliance/observepoint-compliance.yml
  title: ''
  type: Attestations
  url: compliance/observepoint-compliance.yml
- group: other
  href: https://artifacts.apis.io/observepoint/eligibility/observepoint-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/observepoint-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/observepoint/ai-preferences/observepoint-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/observepoint-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/observepoint/data-license/observepoint-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/observepoint-data-license.yml
created: '2026-08-26'
description: ObservePoint is a web governance and digital data-quality platform that automatically scans websites, mobile web properties and email links to validate analytics tags, marketing pixels, cookies, consent banners, link integrity and WCAG accessibility. Customers configure Audits (large-scale crawls of a site) and Web Journeys (scripted multi-step user paths), run them on a schedule or on demand, and get back structured reports on tags, variables, cookies, network requests, browser logs, privacy exposure and accessibility issues. Everything in the product is available through a public REST API at api.observepoint.com across two supported versions (v2 and v3) plus a Grid Reporting API that returns any report as rows and columns with filtering, sorting, grouping, pagination and export. API access is included with every ObservePoint subscription at no additional cost, and audits and journeys can push completion webhooks (HMAC-SHA256 signed) into CI/CD pipelines, BI tools and ticketing
  systems.
finops:
- has_sources: true
  method: derived
  name: ObservePoint Finops
  primary_unit: ''
  service_category: ''
  slug: observepoint-finops
  template: true
image: https://www.observepoint.com/wp-content/themes/observepoint/assets/images/op-fallback-img.png
json_schemas:
- name: Data Dictionary API by Observepoint
  property_count: 0
  slug: observepoint-data-dictionary-schemas
layout: provider
mcp_servers:
- description: ''
  name: MCP Server
  slug: mcp-server
modified: '2026-09-06'
name: ObservePoint
nav: Providers
network: true
overview: 'ObservePoint publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 65 APIs, including Account API, Account Triggered Alerts API, Account Usage Alerts API, and 62 more. Tagged areas include Company, Web Governance, Tag Management, Analytics Validation, and Privacy Compliance.


  The ObservePoint catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ObservePoint''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 36 more developer resources.'
plans:
- name: ObservePoint Plans Pricing
  plan_count: 0
  slug: observepoint-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 3
  name: ObservePoint Rate Limits
  slug: observepoint-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: ObservePoint API Rules
  rule_count: 68
  severity_counts:
    error: 42
    hint: 0
    info: 5
    warn: 21
  slug: observepoint-rules
score:
  band: strong
  composite: 57.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 54.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.11
  coverage:
    artifact_dirs: 39
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 68.4
    developer_ergonomics: 57.6
    discoverability: 78.6
    operational_transparency: 54.8
  previous_composite: 57.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 86.2
      total: 65
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/observepoint/observepoint-2026-09-02T150820.png
security:
- kind: authentication
  name: ObservePoint Authentication
  slug: observepoint-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: ObservePoint Domain Security
  slug: observepoint-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: observepoint-handle-completion-webhook
  slug: observepoint-handle-completion-webhook
  url: https://artifacts.apis.io/observepoint/skills/observepoint-handle-completion-webhook.md
- name: observepoint-privacy-and-consent-review
  slug: observepoint-privacy-and-consent-review
  url: https://artifacts.apis.io/observepoint/skills/observepoint-privacy-and-consent-review.md
- name: observepoint-query-grid-reports
  slug: observepoint-query-grid-reports
  url: https://artifacts.apis.io/observepoint/skills/observepoint-query-grid-reports.md
- name: observepoint-run-audit-and-collect-results
  slug: observepoint-run-audit-and-collect-results
  url: https://artifacts.apis.io/observepoint/skills/observepoint-run-audit-and-collect-results.md
- name: observepoint-update-audit-configuration
  slug: observepoint-update-audit-configuration
  url: https://artifacts.apis.io/observepoint/skills/observepoint-update-audit-configuration.md
slug: observepoint
tags:
- Company
- Web Governance
- Tag Management
- Analytics Validation
- Privacy Compliance
- Consent Management
- Web Accessibility
- Data Quality
- Marketing Technology
- Website Auditing
- Digital Analytics
- Webhook
website: https://www.observepoint.com/
---
