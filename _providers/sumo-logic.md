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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: true
    oss_license_coverage: most
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 225
  human_in_the_loop: 9
  name: Sumo Logic Agentic Access
  operation_count: 431
  slug: sumo-logic-agentic-access
  summary_line: 431 operations · 225 acting · 9 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: Access Key management API. Access Keys allow you to securely register new Collectors and access Sumo Logic APIs. For more information, see [Access Keys](https://help.sumologic.com/?cid=6690).
  name: Sumo Logic Access Key Management API
  phrasing_intents:
  - id: listAccessKeys
    intent: List all access keys in the account
    question: Which access keys exist across my whole account?
  - id: createAccessKey
    intent: Create an access key
    question: How do I generate a new access key for my account?
  - id: listPersonalAccessKeys
    intent: List my personal access keys
    question: What access keys belong to my user?
  - id: listScopes
    intent: List scopes available for access keys
    question: Which scopes can I assign to an access key?
  - id: updateAccessKey
    intent: Enable, disable or rotate CORS on an access key
    question: How do I disable an access key I no longer use?
  - id: deleteAccessKey
    intent: Delete an access key
    question: How do I permanently remove an access key?
  - id: rotateAccessKeySecret
    intent: Rotate an access key's secret
    question: How do I rotate an access key's secret while keeping the same access ID?
  phrasing_ops: 7
  slug: sumo-logic-accesskeymanagement-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: App installation API (V2). View and install Sumo Logic Applications that deliver out-of-the-box dashboards, saved searches, and field extraction for popular data sources. For more information, see [Su
  name: Sumo Logic App Management V2 API
  phrasing_intents:
  - id: asyncInstallApp
    intent: Install an app from the catalog
    question: How do I install an app from the App Catalog into my account?
  - id: getAsyncInstallAppStatus
    intent: Check an app install job
    question: Has my app install finished yet?
  - id: asyncUninstallApp
    intent: Uninstall an app
    question: How do I remove an app I no longer use?
  - id: getAsyncUninstallAppStatus
    intent: Check an app uninstall job
    question: Did my app uninstall complete?
  - id: asyncUpgradeApp
    intent: Upgrade an installed app
    question: How do I upgrade an app to a newer version?
  - id: getAsyncUpgradeAppStatus
    intent: Check an app upgrade job
    question: Has my app upgrade finished?
  - id: listAppsV2
    intent: List apps from the App Catalog
    question: Which apps are available in the App Catalog?
  - id: getAppDetails
    intent: Get details of an app version
    question: What does an app's manifest contain?
  phrasing_ops: 11
  slug: sumo-logic-appmanagementv2-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: Archive Ingestion Management API. Archive Ingestion allows you to ingest data from Archive destinations. You can use this API to ingest data from your Archive with an existing AWS S3 Archive Source. Y
  name: Sumo Logic Archive Management API
  phrasing_intents:
  - id: listArchiveJobsBySourceId
    intent: List archive ingestion jobs for a source
    question: Which archive jobs have run on a particular archive source?
  - id: createArchiveJob
    intent: Create an archive ingestion job
    question: How do I pull archived log data from my S3 bucket into Sumo Logic?
  - id: deleteArchiveJob
    intent: Delete an archive ingestion job
    question: Can I delete an archive job that already failed?
  - id: listArchiveJobsCountPerSource
    intent: Count archive jobs per source
    question: How many archive jobs are in progress or failed across all archive sources?
  phrasing_ops: 4
  slug: sumo-logic-archivemanagement-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: Dashboard (New) management API. Dashboard (New) allows you to analyze metric and log data on the same dashboard, in a seamless view. This gives you control over the visual display of metric and log da
  name: Sumo Logic Dashboard Management API
  phrasing_intents:
  - id: listDashboards
    intent: List dashboards
    question: Which dashboards do I have access to in Sumo Logic?
  - id: createDashboard
    intent: Create a dashboard
    question: How do I create a new dashboard with a time range and panels?
  - id: getDashboard
    intent: Get a dashboard
    question: How do I view the panels and layout of one dashboard?
  - id: updateDashboard
    intent: Update a dashboard
    question: Can I change the panels or theme of an existing dashboard?
  - id: deleteDashboard
    intent: Delete a dashboard
    question: How do I delete a dashboard I no longer need?
  - id: generateDashboardReport
    intent: Generate a dashboard report
    question: How do I generate a PDF report of a dashboard?
  - id: getAsyncReportGenerationStatus
    intent: Check a dashboard report job
    question: Has my dashboard report finished generating?
  - id: getAsyncReportGenerationResult
    intent: Get a dashboard report
    question: Where do I download the generated dashboard report?
  phrasing_ops: 17
  slug: sumo-logic-dashboardmanagement-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: Data Deletion Rules (Beta) API. Data Deletion Rules allow creating and managing requests to delete log messages satisfying parameters ( query, timerange, etc...). For more information, see [Deletion R
  name: Sumo Logic Data Deletion Rules API
  phrasing_intents:
  - id: listDeletionRules
    intent: List data deletion rules
    question: Which data deletion rules exist in my organization?
  - id: createDataDeletionRule
    intent: Delete logs matching a query
    question: How do I delete logs older than a certain date?
  - id: getDataDeletionRule
    intent: Get a data deletion rule
    question: What are the details of a specific data deletion rule?
  - id: cancelDataDeletionRule
    intent: Cancel a waiting deletion rule
    question: Can I cancel a deletion rule that is still waiting for approval?
  - id: deleteDataDeletionRule
    intent: Delete a cancelled deletion rule
    question: Can I permanently delete a deletion rule after cancelling it?
  phrasing_ops: 5
  slug: sumo-logic-datadeletionrules-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: Data Masking Rules management API. Data Masking Rules allow you to define regex patterns that mask sensitive data in log messages at query time.
  name: Sumo Logic Data Masking Management API
  phrasing_intents:
  - id: listDataMaskingRules
    intent: List data masking rules
    question: Which data masking rules are applied to my search results?
  - id: createDataMaskingRule
    intent: Create a data masking rule
    question: How do I mask credit card numbers in search results with a regex?
  - id: getDataMaskingRule
    intent: Get a data masking rule
    question: What regex pattern and mask string does a specific data masking rule use?
  - id: updateDataMaskingRule
    intent: Update a data masking rule
    question: Can I change the regex pattern on an existing data masking rule?
  - id: deleteDataMaskingRule
    intent: Delete a data masking rule
    question: How do I remove a data masking rule I no longer need?
  phrasing_ops: 5
  slug: sumo-logic-datamaskingmanagement-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: Dynamic Parsing management API. Dynamic Parsing allows automatic field extraction from your log messages when you run a search. This allows you to view fields from logs without having to manually spec
  name: Sumo Logic Dynamic Parsing Rule Management API
  phrasing_intents:
  - id: listDynamicParsingRules
    intent: List dynamic parsing rules
    question: Which dynamic parsing rules are configured for extracting fields from logs?
  - id: createDynamicParsingRule
    intent: Create a dynamic parsing rule
    question: How do I create a dynamic parsing rule to extract fields from logs?
  - id: getDynamicParsingRule
    intent: Get a dynamic parsing rule
    question: What scope and enabled state does one dynamic parsing rule have?
  - id: updateDynamicParsingRule
    intent: Update a dynamic parsing rule
    question: How do I change the scope of an existing dynamic parsing rule?
  - id: deleteDynamicParsingRule
    intent: Delete a dynamic parsing rule
    question: How do I remove a dynamic parsing rule I no longer need?
  phrasing_ops: 5
  slug: sumo-logic-dynamicparsingrulemanagement-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: 'Field Extraction Rule management API. Field Extraction Rules allow you to parse fields from your log messages at the time the messages are ingested eliminating the need to parse fields in your query. '
  name: Sumo Logic Extraction Rule Management API
  phrasing_intents:
  - id: listExtractionRules
    intent: List field extraction rules
    question: What field extraction rules are defined for my logs?
  - id: createExtractionRule
    intent: Create a field extraction rule
    question: How do I extract fields from log messages with a custom parse expression?
  - id: getExtractionRule
    intent: Get a field extraction rule
    question: What scope and parse expression does one extraction rule use?
  - id: updateExtractionRule
    intent: Update a field extraction rule
    question: How do I change the parse expression of an existing extraction rule?
  - id: deleteExtractionRule
    intent: Delete a field extraction rule
    question: How do I remove a field extraction rule I no longer need?
  phrasing_ops: 5
  slug: sumo-logic-extractionrulemanagement-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: Field management API. Fields allow you to reference log data based on meaningful associations. They act as metadata tags that are assigned to your logs so you can search with them. Each field contains
  name: Sumo Logic Field Management V1 API
  phrasing_intents:
  - id: listCustomFields
    intent: List custom fields
    question: Which custom fields have I defined in my account?
  - id: createField
    intent: Create a custom field
    question: How do I define a new field for my logs?
  - id: getCustomField
    intent: Get a custom field
    question: What are the details of one custom field?
  - id: deleteField
    intent: Delete a custom field
    question: How do I delete a custom field I no longer need?
  - id: enableField
    intent: Enable a custom field
    question: How do I make a custom field usable on my data?
  - id: disableField
    intent: Disable a custom field
    question: What happens to incoming values when I disable a field?
  - id: listDroppedFields
    intent: List fields dropped for lack of a schema
    question: Which fields are being dropped because they aren't defined in my schema?
  - id: listBuiltInFields
    intent: List built-in fields
    question: What built-in fields does Sumo Logic create automatically?
  phrasing_ops: 10
  slug: sumo-logic-fieldmanagementv1-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: Folder management API. You can add folders and subfolders to the Library in order to organize your content for easy access or to share content. For more information, see [Add Folders to the Library](h
  name: Sumo Logic Folder Management API
  phrasing_intents:
  - id: createFolder
    intent: Create a folder under a parent
    question: How do I create a new folder inside another folder?
  - id: getFolder
    intent: Get a folder by id
    question: How do I look up a folder's details by its id?
  - id: updateFolder
    intent: Rename or redescribe a folder
    question: How do I rename an existing folder?
  - id: getPersonalFolder
    intent: Get my personal folder
    question: Where is my personal folder?
  - id: getGlobalFolderAsync
    intent: Schedule a global view of all content
    question: How do I get a list of every content item I can see organization-wide?
  - id: getGlobalFolderAsyncStatus
    intent: Check a global view job
    question: Has my global view job finished?
  - id: getGlobalFolderAsyncResult
    intent: Get the result of a global view job
    question: What content items does my global view include?
  - id: getAdminRecommendedFolderAsync
    intent: Schedule a job for Admin Recommended items
    question: How do I get the top-level Admin Recommended content items?
  phrasing_ops: 13
  slug: sumo-logic-foldermanagement-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: 'Health Events management API. Health Events allow you to keep track of the health of your Collectors and Sources. You can use them to find and investigate common errors and warnings that are known to '
  name: Sumo Logic Health Events API
  phrasing_intents:
  - id: listAllHealthEvents
    intent: List unresolved health events
    question: What unresolved health events are open in my account?
  - id: listAllHealthEventsForResources
    intent: List health events for specific resources
    question: Which health events affect a particular set of resources?
  phrasing_ops: 2
  slug: sumo-logic-healthevents-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: Ingest Budget management API V2. Ingest Budgets V2 provide you the ability to create and assign budgets to your log data by Fields instead of using a Field Value. For more information, see [Metadata I
  name: Sumo Logic Ingest Budget Management V2 API
  phrasing_intents:
  - id: listIngestBudgetsV2
    intent: List ingest budgets
    question: Which ingest budgets have I set up?
  - id: createIngestBudgetV2
    intent: Create an ingest budget
    question: How do I cap how much data my collectors ingest?
  - id: getIngestBudgetV2
    intent: Get an ingest budget
    question: What capacity and action does a particular ingest budget have?
  - id: updateIngestBudgetV2
    intent: Update an ingest budget
    question: How do I change the capacity of an existing ingest budget?
  - id: deleteIngestBudgetV2
    intent: Delete an ingest budget
    question: How do I remove an ingest budget I no longer need?
  - id: resetUsageV2
    intent: Reset an ingest budget's usage
    question: Can I zero out an ingest budget's usage before its reset time?
  phrasing_ops: 6
  slug: sumo-logic-ingestbudgetmanagementv2-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: Logs Data Forwarding management API. Logs Data Forwarding allows you to forward log data from a Partition or Scheduled View to an S3 bucket. For more information, see [Forwarding Data to S3](https://h
  name: Sumo Logic Logs Data Forwarding Management API
  phrasing_intents:
  - id: getDataForwardingBuckets
    intent: List S3 data forwarding destinations
    question: Which S3 buckets are my logs being forwarded to?
  - id: createDataForwardingBucket
    intent: Create an S3 data forwarding destination
    question: How do I forward logs to an S3 bucket?
  - id: getDataForwardingDestination
    intent: Get an S3 data forwarding destination
    question: What are the settings of one S3 forwarding destination?
  - id: UpdateDataForwardingBucket
    intent: Update an S3 data forwarding destination
    question: Can I change the role an existing S3 destination uses?
  - id: deleteDataForwardingBucket
    intent: Delete an S3 data forwarding destination
    question: How do I stop forwarding logs to an S3 bucket?
  - id: getRulesAndBuckets
    intent: List S3 data forwarding rules
    question: Which partitions or scheduled views are sending data to S3?
  - id: createDataForwardingRule
    intent: Forward a partition or scheduled view to S3
    question: How do I send a scheduled view's output to S3?
  - id: getDataForwardingRule
    intent: Get an S3 data forwarding rule
    question: What destination and format does a forwarding rule use?
  phrasing_ops: 10
  slug: sumo-logic-logsdataforwardingmanagement-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: Log Search Estimated Usage API. Gets the estimated volume of data that would be scanned for a given log search in the Infrequent data tier, over a particular time range. In the Infrequent Data Tier, y
  name: Sumo Logic Log Searches Estimated Usage API
  phrasing_intents:
  - id: getLogSearchEstimatedUsage
    intent: Estimate data scanned for a log search
    question: How much data would a given log search scan in the Infrequent tier?
  - id: getLogSearchEstimatedUsageByTier
    intent: Estimate data scanned per data tier
    question: How much data would a log search scan in each data tier?
  - id: getLogSearchEstimatedUsageByMeteringType
    intent: Estimate usage per metering type
    question: How much data would a search scan under each metering type?
  - id: logSearchesEstimatedUsageByView
    intent: Estimate usage per view
    question: How much data would a search scan in each view?
  phrasing_ops: 4
  slug: sumo-logic-logsearchesestimatedusage-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: Log Searches Management API. Whether you are running ad hoc searches during a forensic investigation or running standard searches for health checks, you can save any search to run again later. When yo
  name: Sumo Logic Log Searches Management API
  phrasing_intents:
  - id: listLogSearches
    intent: List saved log searches
    question: Which saved log searches do I have in my content library?
  - id: createLogSearch
    intent: Save a log search to the content library
    question: How do I save a log search so I can reuse it later?
  - id: getLogSearch
    intent: Get a saved log search
    question: What query and schedule does a saved log search have?
  - id: updateLogSearch
    intent: Update a saved log search
    question: How do I rename a saved log search?
  - id: deleteLogSearch
    intent: Delete a saved log search
    question: Can I delete a saved log search I no longer use?
  phrasing_ops: 5
  slug: sumo-logic-logsearchesmanagement-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: 'Lookup Table management API. A Lookup Table is a table of data hosted on Sumo Logic that you can use to enrich the log and event data received by Sumo Logic. You must create a table schema before you '
  name: Sumo Logic Lookup Management API
  phrasing_intents:
  - id: createTable
    intent: Create a lookup table
    question: How do I create a lookup table from a CSV of postal codes?
  - id: lookupTableById
    intent: Get a lookup table
    question: What fields and TTL does a lookup table have?
  - id: updateTable
    intent: Update a lookup table
    question: How do I change the TTL on an existing lookup table?
  - id: deleteTable
    intent: Delete a lookup table
    question: How do I delete a lookup table completely?
  - id: uploadFile
    intent: Upload a CSV to populate a lookup table
    question: How do I load a CSV file into a lookup table?
  - id: requestJobStatus
    intent: Check the status of an async lookup table job
    question: Did my lookup table upload job succeed?
  - id: truncateTable
    intent: Empty a lookup table's data
    question: How do I clear all data from a lookup table?
  - id: updateTableRow
    intent: Insert or update a lookup table row
    question: How do I add a row to a lookup table?
  phrasing_ops: 9
  slug: sumo-logic-lookupmanagement-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: Macro Management APIs. Macros allow you to reference a predefined set of query language syntax across multiple queries. This enables reuse of commonly used logic, improves consistency, and reduces dup
  name: Sumo Logic Macro Management API
  phrasing_intents:
  - id: listMacros
    intent: List saved macros
    question: Which saved macros are available to me?
  - id: createMacro
    intent: Create a saved macro
    question: How do I save a frequently used log search as a macro?
  - id: getMacro
    intent: Get a saved macro
    question: What definition does a particular macro have?
  - id: editMacro
    intent: Edit a saved macro
    question: Can I change the definition of an existing macro?
  - id: deleteMacro
    intent: Delete a saved macro
    question: How do I remove a macro I no longer use?
  phrasing_ops: 5
  slug: sumo-logic-macromanagement-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: Metrics Query API. The Metrics Query API allows you to execute queries on various metrics and retrieve multiple time-series (data-points) over time range(s). For more information, see [Metrics - Class
  name: Sumo Logic Metrics Query API
  phrasing_intents:
  - id: runMetricsQueries
    intent: Run multiple metrics queries over a time range
    question: How do I run several metrics queries at once over a time range?
  phrasing_ops: 1
  slug: sumo-logic-metricsquery-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: Metrics Search management API. Save metrics searches in the content library and organize them in a folder hierarchy. Share useful queries with users in your organization. For more information, see [Sh
  name: Sumo Logic Metrics Searches Management API
  phrasing_intents:
  - id: createMetricsSearch
    intent: Save a metrics search to the content library
    question: How do I save a custom metrics search with queries and a time range?
  - id: getMetricsSearch
    intent: Get a saved metrics search
    question: What queries and time range does a saved metrics search use?
  - id: updateMetricsSearch
    intent: Update a saved metrics search
    question: Can I change the queries or time range of a saved metrics search?
  - id: deleteMetricsSearch
    intent: Delete a metrics search
    question: How do I remove a saved metrics search from the content library?
  phrasing_ops: 4
  slug: sumo-logic-metricssearchesmanagement-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: New Metrics Searches Management API. Save metrics searches in the content library and organize them in a folder hierarchy. Allows you to list metrics searches under your personal folder.
  name: Sumo Logic Metrics Searches Management V2 API
  phrasing_intents:
  - id: ListMetricsSearches
    intent: List my metrics search pages
    question: Which metrics search pages have I saved?
  - id: createMetricsSearches
    intent: Create a metrics search page
    question: How do I save a new metrics search page?
  - id: getMetricsSearches
    intent: Get a metrics search page
    question: How do I view the queries and time range of one metrics search page?
  - id: updateMetricsSearches
    intent: Update a metrics search page
    question: Can I change the queries or time range of an existing metrics search page?
  - id: deleteMetricsSearches
    intent: Delete a metrics search page
    question: How do I delete a metrics search page I no longer need?
  phrasing_ops: 5
  slug: sumo-logic-metricssearchesmanagementv2-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: Monitor Management API. Monitors continuously query your data to monitor and send notifications when specific events occur. For more information see [Monitors](https://help.sumologic.com/?cid=10020).
  name: Sumo Logic Monitors Library Management API
  phrasing_intents:
  - id: getMonitorUsageInfo
    intent: Check log and metrics monitor limits
    question: How many log and metrics monitors am I allowed to have?
  - id: disableMonitorByIds
    intent: Disable several monitors at once
    question: Can I disable a batch of monitors by their IDs?
  - id: getMonitorPlaybooks
    intent: List playbooks available to run
    question: Which playbooks can I run against my monitors?
  - id: getPlaybooksDetails
    intent: Get details of specific playbooks
    question: What are the details of the playbooks I identified?
  - id: monitorsReadByIds
    intent: Read several monitors or folders by ID
    question: Can I fetch multiple monitors or folders by their identifiers?
  - id: monitorsCreate
    intent: Create a monitor or folder in the library
    question: How do I create a new monitor or folder in the monitors library?
  - id: monitorsDeleteByIds
    intent: Delete several monitors or folders at once
    question: Can I delete a batch of monitors or folders by their IDs?
  - id: getMonitorsLibraryRoot
    intent: Get the root folder of the monitors library
    question: Where is the root folder of my monitors library?
  phrasing_ops: 22
  slug: sumo-logic-monitorslibrarymanagement-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: Muting Schedules Management API. Muting Schedule allows you to pause alert notifications from monitors. When a muting schedule is active on a monitor, the monitor will still generate alerts, but no no
  name: Sumo Logic Muting Schedules Library Management API
  phrasing_intents:
  - id: mutingSchedulesReadByIds
    intent: Read muting schedules or folders by ID
    question: Can I fetch several muting schedules or folders at once by their IDs?
  - id: mutingSchedulesCreate
    intent: Create a muting schedule or folder
    question: How do I create a new muting schedule in a folder?
  - id: mutingSchedulesDeleteByIds
    intent: Delete muting schedules or folders by ID
    question: Can I delete several muting schedules or folders at once?
  - id: getMutingSchedulesLibraryRoot
    intent: Get the root of the muting schedules library
    question: Where is the root folder of the muting schedules library?
  - id: mutingSchedulesSearch
    intent: Search muting schedules or folders
    question: How do I find a muting schedule by name?
  - id: mutingSchedulesReadById
    intent: Get one muting schedule or folder
    question: What are the details of a single muting schedule?
  - id: mutingSchedulesUpdateById
    intent: Update a muting schedule or folder
    question: How do I rename a muting schedule?
  - id: mutingSchedulesDeleteById
    intent: Delete a muting schedule or folder
    question: How do I delete one muting schedule?
  phrasing_ops: 12
  slug: sumo-logic-mutingscheduleslibrarymanagement-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: '** Only available to Beta customers. During Beta endpoints are subject to backwards incompatible changes. ** APIs to manage OAuth Clients'
  name: Sumo Logic OAUTH Management API
  phrasing_intents:
  - id: listOAuthScopes
    intent: List OAuth scopes available for clients
    question: Which OAuth scopes can I assign to a client?
  - id: listOAuthClients
    intent: List OAuth clients
    question: Which OAuth clients are registered in my organization?
  - id: createOAuthClient
    intent: Create an OAuth client
    question: How do I register a new OAuth client with its own client ID and secret?
  - id: getOAuthClientById
    intent: Get an OAuth client
    question: How do I look up one OAuth client by its ID?
  - id: updateOAuthClient
    intent: Update an OAuth client
    question: How do I change the scopes on an existing OAuth client?
  - id: deleteOAuthClient
    intent: Delete an OAuth client
    question: How do I revoke an OAuth client by its ID?
  - id: rotateOauthSecret
    intent: Rotate an OAuth client's secret
    question: How do I rotate the secret of an OAuth client without changing its ID?
  - id: listOAuthConsents
    intent: List OAuth consents
    question: Which OAuth consents have been granted in my organization?
  phrasing_ops: 9
  slug: sumo-logic-oauthmanagement-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: Organizations Management API.
  name: Sumo Logic Orgs Management API
  phrasing_intents:
  - id: getChildUsages
    intent: Get credit usage for child organizations
    question: How much credit have my child organizations used?
  phrasing_ops: 1
  slug: sumo-logic-orgsmanagement-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: OT Collector Management API External.
  name: Sumo Logic otCollectorManagementExternal API
  phrasing_intents:
  - id: getPaginatedOTCollectors
    intent: List OpenTelemetry collectors
    question: Which OpenTelemetry collectors are reporting metrics in my account?
  - id: getOTCollector
    intent: Get an OpenTelemetry collector
    question: What is the status of one OpenTelemetry collector?
  - id: deleteOTCollector
    intent: Delete an OpenTelemetry collector
    question: How do I remove an OpenTelemetry collector?
  - id: getOTCollectorsCount
    intent: Count OpenTelemetry collectors
    question: How many OpenTelemetry collectors does my account have?
  - id: getOTCollectorsByNames
    intent: Look up OpenTelemetry collectors by name
    question: How do I get the metadata for several OpenTelemetry collectors at once?
  - id: deleteOfflineOTCollectors
    intent: Delete all offline OT collectors
    question: How do I clean up OpenTelemetry collectors that are offline?
  phrasing_ops: 6
  slug: sumo-logic-otcollectormanagementexternal-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: Parsers Library Management API Customize the Parsers via this API. The Parsers Library contains the Parsers used in the "_parser" field for collector, FER or query. For more information on customizing
  name: Sumo Logic Parsers Library Management API
  phrasing_intents:
  - id: getParsersLibraryRoot
    intent: Get the root folder of the parsers library
    question: Where is the root folder of the parsers library?
  - id: parsersReadByIds
    intent: Read several folders and parsers at once
    question: Can I fetch multiple folders and parsers by their IDs in one call?
  - id: parsersCreate
    intent: Create a folder or parser
    question: How do I create a new folder in the parsers library?
  - id: parsersDeleteByIds
    intent: Delete several folders and parsers at once
    question: Can I delete multiple folders and parsers by their IDs?
  - id: parsersReadById
    intent: Read one folder or parser
    question: How do I read a single folder or parser by its ID?
  - id: parsersUpdateById
    intent: Update a folder or parser
    question: How do I rename or redescribe an existing parser?
  - id: parsersDeleteById
    intent: Delete one folder or parser
    question: How do I delete a single folder or parser?
  - id: getParsersFullPath
    intent: Get the full path of a folder or parser
    question: What is the full path of a folder or parser?
  phrasing_ops: 18
  slug: sumo-logic-parserslibrarymanagement-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: Partition management API. Creating a Partition allows you to improve search performance by searching over a smaller number of messages. For more information, see [Manage Partitions](https://help.sumol
  name: Sumo Logic Partition Management API
  phrasing_intents:
  - id: listPartitions
    intent: List data partitions
    question: Which data partitions exist in my organization?
  - id: createPartition
    intent: Create a data partition
    question: How do I create a partition that holds only logs matching a certain query?
  - id: getPartition
    intent: Get a data partition
    question: What routing expression and retention does a specific partition have?
  - id: updatePartition
    intent: Update a data partition
    question: How do I shorten the retention period of an existing partition?
  - id: decommissionPartition
    intent: Decommission a data partition
    question: How do I decommission a partition I no longer need?
  - id: cancelRetentionUpdate
    intent: Cancel a pending retention change on a partition
    question: A retention update on my partition was rolled back — how do I cancel it?
  - id: getPartitionsQuota
    intent: Check data partition quota
    question: How many data partitions can my account have?
  phrasing_ops: 7
  slug: sumo-logic-partitionmanagement-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: Policies management API. Policies control the security and share settings of your organization. For more information, see [Security](https://help.sumologic.com/?cid=4041).
  name: Sumo Logic Policies Management API
  phrasing_intents:
  - id: getAuditPolicy
    intent: Get the audit record policy
    question: Is audit record collection turned on for my account?
  - id: setAuditPolicy
    intent: Turn audit record collection on or off
    question: How do I stop collecting audit records for my account?
  - id: getSearchAuditPolicy
    intent: Get the search audit policy
    question: Is search audit collection enabled for my account?
  - id: setSearchAuditPolicy
    intent: Turn search audit collection on or off
    question: How do I stop collecting search audit records?
  - id: getShareDashboardsOutsideOrganizationPolicy
    intent: Get the dashboard sharing policy
    question: Can users share dashboards with people outside our organization?
  - id: setShareDashboardsOutsideOrganizationPolicy
    intent: Turn dashboard sharing outside the org on or off
    question: How do I stop users from sharing dashboards with external people?
  - id: getDataAccessLevelPolicy
    intent: Get the dashboard data access policy
    question: What default data access level do new dashboards get?
  - id: setDataAccessLevelPolicy
    intent: Turn dashboard data access on or off
    question: How do I make new dashboards default to the viewer's role access filter?
  phrasing_ops: 16
  slug: sumo-logic-policiesmanagement-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: 'Role management API (V2). Roles determine the functions that users are able to perform in Sumo Logic. It also allows to configure access on partitions. To manage roles, you must have an administrator '
  name: Sumo Logic Role Management V2 API
  phrasing_intents:
  - id: listRolesV2
    intent: List roles in the organization
    question: Which roles exist in my Sumo Logic organization?
  - id: createRoleV2
    intent: Create a role
    question: How do I create a new role with a log analytics filter?
  - id: getRoleV2
    intent: Get a role
    question: What filters and capabilities does a particular role have?
  - id: updateRoleV2
    intent: Update a role
    question: How do I change the capabilities of an existing role?
  - id: deleteRoleV2
    intent: Delete a role
    question: How do I delete a role I no longer need?
  - id: assignRoleToUserV2
    intent: Assign a role to a user
    question: How do I give a user a role?
  - id: removeRoleFromUserV2
    intent: Remove a role from a user
    question: How do I take a role away from a user?
  phrasing_ops: 7
  slug: sumo-logic-rolemanagementv2-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: SAML configuration management API Organizations with Enterprise accounts can provision Security Assertion Markup Language (SAML) 2.0 to enable Single Sign-On (SSO) for user access to Sumo Logic. For m
  name: Sumo Logic Saml Configuration Management API
  phrasing_intents:
  - id: getIdentityProviders
    intent: List SAML configurations
    question: Which SAML configurations are set up in my organization?
  - id: createIdentityProvider
    intent: Create a SAML configuration
    question: How do I set up SAML single sign-on for my organization?
  - id: updateIdentityProvider
    intent: Update a SAML configuration
    question: Can I rotate the certificate on an existing SAML configuration?
  - id: deleteIdentityProvider
    intent: Delete a SAML configuration
    question: How do I remove a SAML identity provider configuration?
  - id: getAllowlistedUsers
    intent: List users allowed to sign in with a password
    question: Which users are still allowed to sign in with a password?
  - id: createAllowlistedUser
    intent: Allowlist a user for password sign-in
    question: How do I let a user sign in with a password even after SAML lockdown is on?
  - id: deleteAllowlistedUser
    intent: Remove a user from the SAML allowlist
    question: How do I stop a user from signing in with a password?
  - id: enableSamlLockdown
    intent: Require SAML for sign-in
    question: How do I force everyone to sign in with SAML?
  phrasing_ops: 10
  slug: sumo-logic-samlconfigurationmanagement-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: Scheduled View management API. Scheduled Views speed the search process for small and historical subsets of your data by functioning as a pre-aggregated index. For more information, see [Manage Schedu
  name: Sumo Logic Scheduled View Management API
  phrasing_intents:
  - id: listScheduledViews
    intent: List scheduled views
    question: Which scheduled views exist in my organization?
  - id: createScheduledView
    intent: Create a scheduled view
    question: How do I schedule a query to run on a recurring basis?
  - id: getScheduledView
    intent: Get a scheduled view
    question: What query and retention does a scheduled view run?
  - id: updateScheduledView
    intent: Update a scheduled view
    question: How do I change the retention period of an existing scheduled view?
  - id: disableScheduledView
    intent: Disable a scheduled view
    question: How do I stop a scheduled view from running permanently?
  - id: pauseScheduledView
    intent: Pause a scheduled view
    question: How do I temporarily stop a scheduled view without deleting it?
  - id: startScheduledView
    intent: Start a scheduled view
    question: How do I restart a scheduled view I paused?
  - id: getScheduledViewsQuota
    intent: Check scheduled views quota
    question: How many scheduled views am I allowed to create?
  phrasing_ops: 8
  slug: sumo-logic-scheduledviewmanagement-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: Schema Base Management APIs.
  name: Sumo Logic Schema Base Management API
  phrasing_intents:
  - id: getSchemaIdentitiesGrouped
    intent: List schema base identities by type
    question: Which schema base identities exist and what versions do they have?
  phrasing_ops: 1
  slug: sumo-logic-schemabasemanagement-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: APIs to manage service accounts
  name: Sumo Logic Service Account Management API
  phrasing_intents:
  - id: listServiceAccounts
    intent: List service accounts
    question: Which service accounts exist in my organization?
  - id: createServiceAccount
    intent: Create a service account
    question: How do I create a service account for an integration?
  - id: getServiceAccount
    intent: Get a service account
    question: What roles and status does a particular service account have?
  - id: updateServiceAccount
    intent: Update a service account
    question: Can I deactivate a service account without deleting it?
  - id: deleteServiceAccount
    intent: Delete a service account
    question: How do I delete a service account and move its content?
  - id: listAccessKeysForServiceAccount
    intent: List access keys of a service account
    question: Which access keys exist for a service account?
  - id: createAccessKeyForServiceAccount
    intent: Create an access key for a service account
    question: How do I generate a new API key for a service account?
  - id: getAccessKeyByIdOfAServiceAccount
    intent: Get an access key of a service account
    question: What scopes and CORS headers does a specific service account key have?
  phrasing_ops: 10
  slug: sumo-logic-serviceaccountmanagement-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: Service Allowlist management API Service Allowlist Settings allow you to explicitly grant access to specific IP addresses and/or CIDR notations for logins, APIs, and dashboard access. For more informa
  name: Sumo Logic Service Allowlist Management API
  phrasing_intents:
  - id: listAllowlistedCidrs
    intent: List allowlisted CIDRs and IPs
    question: Which IP ranges are currently allowlisted for my organization?
  - id: addAllowlistedCidrs
    intent: Add CIDRs or IPs to the allowlist
    question: How do I allowlist a new IP range so it can reach my Sumo Logic account?
  - id: deleteAllowlistedCidrs
    intent: Remove CIDRs or IPs from the allowlist
    question: How do I revoke access for an IP range that was allowlisted?
  - id: enableAllowlisting
    intent: Enable service allowlisting
    question: How do I restrict login to only allowlisted IPs?
  - id: disableAllowlisting
    intent: Disable service allowlisting
    question: How do I turn off service allowlisting for login?
  - id: getAllowlistingStatus
    intent: Check the service allowlisting status
    question: Is service allowlisting currently enabled for login or content?
  phrasing_ops: 6
  slug: sumo-logic-serviceallowlistmanagement-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: Service Map API The Service Map API allows you to fetch a graph representation of the Services Map, which is a high-level view of your application environment, automatically derived from tracing data.
  name: Sumo Logic Service Map API
  phrasing_intents:
  - id: getServiceMap
    intent: Get a service map of services and connections
    question: How do I see the services and connections in my tracing data?
  phrasing_ops: 1
  slug: sumo-logic-servicemap-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: SLO Management API. SLOs are used to monitor and alert on KPIs for your most important services or user experience.
  name: Sumo Logic Slos Library Management API
  phrasing_intents:
  - id: sli
    intent: Get SLI values and error budget for SLOs
    question: How much error budget remains on my SLOs for the current compliance period?
  - id: getSloUsageInfo
    intent: Check log and metrics SLO usage
    question: How many log and metrics SLOs have I used versus the allowed limit?
  - id: slosReadByIds
    intent: Read several SLOs or folders by ID
    question: Can I fetch a list of SLOs and folders by their identifiers?
  - id: slosCreate
    intent: Create an SLO or folder in the library
    question: How do I create a new SLO in the SLOs library?
  - id: slosDeleteByIds
    intent: Delete several SLOs or folders by ID
    question: Can I delete multiple SLOs or folders at once?
  - id: getSlosLibraryRoot
    intent: Get the root of the SLOs library
    question: Where is the root folder of the SLOs library?
  - id: slosGetByPath
    intent: Read an SLO or folder by its path
    question: How do I find an SLO or folder using its path in the library?
  - id: slosSearch
    intent: Search the SLOs library
    question: Can I search the SLOs library for an SLO by name?
  phrasing_ops: 16
  slug: sumo-logic-sloslibrarymanagement-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: Source Template Management APIs.
  name: Sumo Logic Source Template Management External API
  phrasing_intents:
  - id: getSourceTemplatesV2
    intent: List source templates (v1)
    question: Which source templates are available for my collectors?
  - id: createSourceTemplateV2
    intent: Create a source template
    question: How do I create a source template from a source schema?
  - id: getSourceTemplateV2
    intent: Get a source template (v1)
    question: What schema and input does a particular source template use?
  - id: updateSourceTemplateV2
    intent: Update a source template (v1)
    question: How do I change the input schema of an existing source template?
  - id: deleteSourceTemplateV2
    intent: Delete a source template (v1)
    question: How do I remove a source template I no longer use?
  - id: updateSourceTemplateStatusV2
    intent: Enable or disable a source template (v1)
    question: How do I temporarily disable a source template?
  - id: upgradeSourceTemplateV2
    intent: Upgrade a source template (v1)
    question: How do I upgrade an existing source template to a new schema?
  - id: getLinkedSourceTemplatesImpact
    intent: Preview source template linking changes (v1)
    question: Which source templates would be linked or unlinked if I change a collector's tags?
  phrasing_ops: 16
  slug: sumo-logic-sourcetemplatemanagementexternal-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: Span Analytics API The Span Analytics API allows you to browse spans collected in the system. You can execute queries to find individual spans matching provided search criteria as well as run aggregat
  name: Sumo Logic Span Analytics API
  phrasing_intents:
  - id: createSpanQuery
    intent: Run a tracing span analytics query
    question: How do I run a span analytics query across my traces?
  - id: cancelSpanQuery
    intent: Cancel a span analytics query
    question: Can I stop a long-running tracing span query?
  - id: getSpanQueryStatus
    intent: Check a span analytics query status
    question: Has my span analytics query finished yet?
  - id: pauseSpanQuery
    intent: Pause a span analytics query
    question: Can I temporarily pause a tracing span query?
  - id: resumeSpanQuery
    intent: Resume a span analytics query
    question: Can I restart a paused span analytics query?
  - id: getSpanQueryResult
    intent: Get spans from a span analytics query
    question: How do I fetch the actual spans a tracing query matched?
  - id: getSpanQueryFacets
    intent: Get facets of a span analytics query
    question: Which fields can I facet a tracing span query on?
  - id: getSpanQueryAggregates
    intent: Get aggregated results of a span analytics query
    question: Can I see aggregated totals for a tracing span query?
  phrasing_ops: 10
  slug: sumo-logic-spananalytics-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: 'Threat Intel Datastore Management API The Threat Intel Datastore Management API allows you to: * Get information about the threat indicator datastore and sources. * Delete the threat indicator databas'
  name: Sumo Logic Threat Intel Ingest API
  phrasing_intents:
  - id: datastoreGet
    intent: Get threat intelligence database info
    question: How many threat indicators are stored in my tenant's threat intel database?
  - id: removeDatastore
    intent: Remove the threat intelligence database
    question: Can I delete my tenant's threat intelligence database and all its indicators?
  - id: retentionPeriod
    intent: Get threat intelligence retention period
    question: How long are threat indicators kept before they expire?
  - id: setRetentionPeriod
    intent: Set threat intelligence retention period
    question: How do I change how long threat indicators are retained?
  - id: dataSourcePropertiesUpdate
    intent: Update a threat intel data source
    question: How do I disable a threat intel data source?
  phrasing_ops: 5
  slug: sumo-logic-threatintelingest-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: 'Threat Intel Ingestion API The Threat Intel Ingestion API allows you to: * Upload threat intel indicators in STIX 2.x or Sumo normalized format. * Delete indicators by ID or source. For more informati'
  name: Sumo Logic Threat Intel Ingest Producer API
  phrasing_intents:
  - id: uploadNormalizedIndicators
    intent: Upload normalized threat intelligence indicators
    question: How do I push indicators in Sumo's normalized format?
  - id: uploadStixIndicators
    intent: Upload STIX 2.x threat intelligence indicators
    question: How do I upload STIX 2.x indicators to the threat intel datastore?
  - id: removeIndicators
    intent: Remove threat intelligence indicators by ID
    question: How do I delete threat intel indicators by their IDs?
  phrasing_ops: 3
  slug: sumo-logic-threatintelingestproducer-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: Tokens management API. Tokens are associated with your organization to authorize specific operations. Currently, we support collector registration tokens, which can be used to register Installed Colle
  name: Sumo Logic Tokens Library Management API
  phrasing_intents:
  - id: listTokens
    intent: List tokens in the token library
    question: Which tokens are in my token library?
  - id: createToken
    intent: Create a token in the token library
    question: How do I add a new collector registration token?
  - id: getToken
    intent: Get a token by id
    question: What are the details of one token?
  - id: updateToken
    intent: Update a token
    question: How do I rename or deactivate an existing token?
  - id: deleteToken
    intent: Delete a token
    question: How do I remove a token from the library?
  phrasing_ops: 5
  slug: sumo-logic-tokenslibrarymanagement-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: Traces API The Traces API allows you to browse traces collected in the system. You can execute queries to find traces matching provided search criteria as well as gather detailed information about ind
  name: Sumo Logic Traces API
  phrasing_intents:
  - id: createTraceQuery
    intent: Run a trace search query asynchronously
    question: How do I run a trace search and get the results later?
  - id: cancelTraceQuery
    intent: Cancel a running trace search query
    question: Can I stop a trace search query that is still processing?
  - id: getTraceQueryStatus
    intent: Check the status of a trace search query
    question: Has my trace search query finished yet?
  - id: getTraceQueryResult
    intent: Get the traces from a trace search query
    question: What traces matched my trace search query?
  - id: getMetrics
    intent: List metrics available for trace searches
    question: Which metrics can I use in a trace search query?
  - id: getTraceQueryFields
    intent: List fields I can filter a trace search by
    question: What fields can I filter a trace search query on?
  - id: getTraceQueryFieldValues
    intent: List values for a trace query filter field
    question: What values can I pick for a trace search filter field?
  - id: getTrace
    intent: Get details of a trace
    question: What are the details of a specific trace?
  phrasing_ops: 15
  slug: sumo-logic-traces-api
- baseURL: https://api.au.sumologic.com/api
  baseurl_source: contract
  description: Transformation Rule management API. Metrics Transformation Rules allow you control how long raw metrics are retained. You can also aggregate metrics at collection time and specify a separate retention
  name: Sumo Logic Transformation Rule Management API
  phrasing_intents:
  - id: getTransformationRules
    intent: List log transformation rules
    question: Which parsing rules are applied to my log sources?
  - id: createRule
    intent: Create a log transformation rule
    question: How do I add a new parsing rule for my logs?
  - id: getTransformationRule
    intent: Get a transformation rule
    question: What does one transformation rule contain?
  - id: updateTransformationRule
    intent: Update a transformation rule
    question: How do I change the definition of an existing transformation rule?
  - id: deleteRule
    intent: Delete a transformation rule
    question: How do I remove a parsing rule I no longer use?
  phrasing_ops: 5
  slug: sumo-logic-transformationrulemanagement-api
- baseURL: https://api.sumologic.com/api
  baseurl_source: declared
  description: The Collectors API from Sumo Logic — 2 operation(s) for collectors.
  name: Sumo Logic Collectors API
  phrasing_intents:
  - id: listCollectors
    intent: List log collectors
    question: Which collectors are sending logs to my account?
  - id: createCollector
    intent: Create a log collector
    question: How do I add a new collector to send logs?
  - id: getCollector
    intent: Get a collector
    question: What are the settings of one collector?
  - id: updateCollector
    intent: Update a collector
    question: How do I change an existing collector's settings?
  - id: deleteCollector
    intent: Delete a collector
    question: How do I stop a collector sending logs by deleting it?
  phrasing_ops: 5
  slug: sumo-logic-collectors-api
- baseURL: https://api.sumologic.com/api
  baseurl_source: declared
  description: The Content API from Sumo Logic — 2 operation(s) for content.
  name: Sumo Logic Content API
  phrasing_intents:
  - id: getContentItem
    intent: Get a content item
    question: Can I fetch a saved search or dashboard by its ID?
  - id: deleteContentItem
    intent: Delete a content item
    question: How do I delete a saved search or dashboard?
  phrasing_ops: 2
  slug: sumo-logic-content-api
- baseURL: https://api.sumologic.com/api
  baseurl_source: declared
  description: The Search Jobs API from Sumo Logic — 4 operation(s) for search jobs.
  name: Sumo Logic Search Jobs API
  phrasing_intents:
  - id: createSearchJob
    intent: Start a search job
    question: How do I kick off a long-running search over my logs?
  - id: getSearchJobStatus
    intent: Check a search job's status
    question: Has my search job finished yet?
  - id: deleteSearchJob
    intent: Delete a search job
    question: How do I clean up a search job I no longer need?
  - id: getSearchJobMessages
    intent: Page through a search job's messages
    question: Where do I see the messages a search job produced?
  - id: getSearchJobRecords
    intent: Page through a search job's records
    question: How do I fetch the actual log records from a search job?
  phrasing_ops: 5
  slug: sumo-logic-search-jobs-api
- baseURL: https://api.au.sumologic.com/api/
  baseurl_source: declared
  description: Account Management API. Manage the custom subdomain for the URL used to access your Sumo Logic account. For more information, see Manage Organization.
  name: Sumo Logic Account Management API
  phrasing_intents:
  - id: getAccountOwner
    intent: Get the account owner
    question: Who owns this Sumo Logic account?
  - id: getStatus
    intent: Check the account plan and payment status
    question: Is my account on a paid plan, and when does it expire?
  - id: getSubdomain
    intent: Get the account subdomain
    question: What subdomain is configured for my account?
  - id: updateSubdomain
    intent: Change the account subdomain
    question: Can I change my account's subdomain?
  - id: createSubdomain
    intent: Create a subdomain for the account
    question: How do I create a subdomain for my account?
  - id: deleteSubdomain
    intent: Delete the configured subdomain
    question: Can I remove the subdomain from my account?
  - id: recoverSubdomains
    intent: Recover subdomain details for a user
    question: Can I get my subdomain details emailed to me?
  - id: exportUsageReport
    intent: Export credit usage as a CSV
    question: Can I export my credit usage as a CSV?
  phrasing_ops: 12
  slug: sumo-logic-account-management-api
- baseURL: https://api.au.sumologic.com/api/
  baseurl_source: declared
  description: App installation API. View and install Sumo Logic Applications that deliver out-of-the-box dashboards, saved searches, and field extraction for popular data sources. For more information, see Sumo Log
  name: Sumo Logic App Management API
  phrasing_intents:
  - id: listApps
    intent: List apps in the app catalog
    question: Which apps are available to install from the app catalog?
  - id: getApp
    intent: Get an app by UUID
    question: What does a specific app in the catalog include, like its description and version?
  - id: installApp
    intent: Install an app into a folder
    question: How do I install an app into a specific folder?
  - id: getAsyncInstallStatus
    intent: Check an app install job
    question: Has my app install finished?
  phrasing_ops: 4
  slug: sumo-logic-app-management-api
- baseURL: https://api.au.sumologic.com/api/
  baseurl_source: declared
  description: Budget Management API.
  name: Sumo Logic budget management API
  phrasing_intents:
  - id: getBudgets
    intent: List cost budgets
    question: Which cost budgets are defined in my account?
  - id: createBudget
    intent: Create a budget
    question: How do I set a daily, weekly or monthly budget in Sumo Logic?
  - id: getBudget
    intent: Get a cost budget
    question: What capacity and status does one budget have?
  - id: updateBudget
    intent: Update a budget
    question: Can I change the capacity or action on a budget I already defined?
  - id: deleteBudget
    intent: Delete a cost budget
    question: How do I remove a budget I no longer need?
  - id: getBudgetUsages
    intent: List budget usage across the account
    question: How much of each budget have we used across the account?
  - id: getBudgetUsage
    intent: Get usage for one budget
    question: What is the current usage of a single budget?
  phrasing_ops: 7
  slug: sumo-logic-budget-management-api
- baseURL: https://api.au.sumologic.com/api/
  baseurl_source: declared
  description: Connection management API. Set up connections to send alerts to other tools. For more information, see Connections and Integrations.
  name: Sumo Logic Connection Management API
  phrasing_intents:
  - id: listConnections
    intent: List connections in the organization
    question: Which webhook and ServiceNow connections exist in my organization?
  - id: createConnection
    intent: Create a webhook or ServiceNow connection
    question: How do I create a webhook connection to send alerts to ServiceNow?
  - id: testConnection
    intent: Test a connection's URL
    question: Can I check that a webhook URL actually accepts requests before saving it?
  - id: getIncidentTemplates
    intent: Get incident templates for CloudSOAR connections
    question: What incident templates does CloudSOAR use for my connections?
  - id: getConnection
    intent: Get a connection
    question: How do I look up one webhook connection by ID?
  - id: updateConnection
    intent: Update a connection
    question: How do I rename an existing webhook connection?
  - id: deleteConnection
    intent: Delete a connection
    question: How do I delete a webhook connection?
  phrasing_ops: 7
  slug: sumo-logic-connection-management-api
- baseURL: https://api.au.sumologic.com/api/
  baseurl_source: declared
  description: Content management API. You can export, import, delete and copy content in your organization’s Library. For more information, see Library. You can perform the request as a Content Administrator by usi
  name: Sumo Logic Content Management API
  phrasing_intents:
  - id: getItemByPath
    intent: Get a content item by its path
    question: How do I look up a dashboard or folder in the content library by its path?
  - id: getPathById
    intent: Get the path of a content item
    question: What is the full path of a dashboard or folder in the content library?
  - id: beginAsyncExport
    intent: Export a content item to a file
    question: How do I export a dashboard or folder to a file for backup?
  - id: getAsyncExportStatus
    intent: Check an export job's status
    question: Has my content export finished yet?
  - id: getAsyncExportResult
    intent: Download an exported content file
    question: Where do I download the file from an export job?
  - id: beginAsyncImport
    intent: Import content into a folder
    question: How do I import dashboards into a folder from a file?
  - id: getAsyncImportStatus
    intent: Check an import job's status
    question: Is my content import still running?
  - id: getAsyncImportResult
    intent: Get an import job's summary
    question: What did my import job actually create or update?
  phrasing_ops: 13
  slug: sumo-logic-content-management-api
- baseURL: https://api.au.sumologic.com/api/
  baseurl_source: declared
  description: Content permissions API. You can share your folders, searches, and dashboards with specific users or roles. For more information, see Share Content. You can perform the request as a Content Administra
  name: Sumo Logic Content Permissions API
  phrasing_intents:
  - id: getContentPermissions
    intent: Get who has access to a content item
    question: Who currently has access to a saved search or dashboard?
  - id: addContentPermissions
    intent: Share a content item with users or groups
    question: How do I share a dashboard with a group of analysts?
  - id: removeContentPermissions
    intent: Revoke access to a content item
    question: How do I stop a user from viewing a dashboard?
  phrasing_ops: 3
  slug: sumo-logic-content-permissions-api
- baseURL: https://api.au.sumologic.com/api/
  baseurl_source: declared
  description: Event Analytics (Beta) API. APIs for interacting with events in Sumo Logic.
  name: Sumo Logic event analytics API
  phrasing_intents:
  - id: getEventExtractionRules
    intent: List event extraction rules
    question: Which event extraction rules are defined in my account?
  - id: createEventExtractionRule
    intent: Create an event extraction rule
    question: How do I turn a log query into an event extraction rule?
  - id: getEventExtractionRulesQuota
    intent: Check event extraction rule quota
    question: How many event extraction rules am I allowed to create?
  - id: getEventExtractionRule
    intent: Get an event extraction rule
    question: What query and configuration does a specific event extraction rule use?
  - id: updateEventExtractionRule
    intent: Update an event extraction rule
    question: Can I change the query of an existing event extraction rule?
  - id: deleteEventExtractionRule
    intent: Delete an event extraction rule
    question: How do I remove an event extraction rule I no longer need?
  phrasing_ops: 6
  slug: sumo-logic-event-analytics-api
- baseURL: https://api.au.sumologic.com/api/
  baseurl_source: declared
  description: Password Policy Management API The password policy controls how user passwords are managed. The "Manage Password Policy" role capability is required to update the password policy. For more information
  name: Sumo Logic Password Policy API
  phrasing_intents:
  - id: getPasswordPolicy
    intent: Get the password policy
    question: What is the current password policy for my account?
  - id: setPasswordPolicy
    intent: Update the password policy
    question: How do I require MFA for all users?
  phrasing_ops: 2
  slug: sumo-logic-password-policy-api
- baseURL: https://api.au.sumologic.com/api/
  baseurl_source: declared
  description: Role management API. Roles determine the functions that users are able to perform in Sumo Logic. To manage roles, you must have an administrator role or your role must have been assigned the manage us
  name: Sumo Logic Role Management API
  phrasing_intents:
  - id: listRoles
    intent: List roles in the organization
    question: Which roles exist in my Sumo Logic organization?
  - id: createRole
    intent: Create a role
    question: How do I create a new role with a log filter?
  - id: getRole
    intent: Get a role
    question: What are the capabilities of a given role?
  - id: updateRole
    intent: Update a role
    question: How do I change the filter on an existing role?
  - id: deleteRole
    intent: Delete a role
    question: How do I delete a role I no longer need?
  - id: assignRoleToUser
    intent: Assign a role to a user
    question: How do I give a user a role?
  - id: removeRoleFromUser
    intent: Remove a role from a user
    question: How do I take a role away from a user?
  phrasing_ops: 7
  slug: sumo-logic-role-management-api
- baseURL: https://api.au.sumologic.com/api/
  baseurl_source: declared
  description: APIs to manage scim based users.
  name: Sumo Logic SCIM User Management API
  phrasing_intents:
  - id: listSCIMUsers
    intent: List SCIM users
    question: Which users exist in the SCIM directory?
  - id: createSCIMUser
    intent: Create a SCIM user
    question: How do I provision a new user into the SCIM directory?
  - id: getSCIMUserById
    intent: Get a SCIM user
    question: What are the details of one SCIM user?
  - id: updateSCIMUser
    intent: Replace a SCIM user's attributes
    question: How do I fully replace a SCIM user's attributes?
  - id: deleteSCIMUserById
    intent: Delete a SCIM user
    question: How do I remove a user from the SCIM directory?
  - id: patchSCIMUser
    intent: Patch specific attributes of a SCIM user
    question: Can I change just one attribute of a SCIM user without resending the rest?
  phrasing_ops: 6
  slug: sumo-logic-scim-user-management-api
- baseURL: https://api.au.sumologic.com/api/
  baseurl_source: declared
  description: User management API. To manage users, you must have the administrator role or your role must have been assigned the manage users and roles capability. For more information, see Manage Users.
  name: Sumo Logic User Management API
  phrasing_intents:
  - id: listUsers
    intent: List users in the organization
    question: Which users are in my Sumo Logic organization?
  - id: createUser
    intent: Create a new user
    question: How do I add a new user to my organization?
  - id: getUser
    intent: Get a user
    question: What role and status does a particular user have?
  - id: updateUser
    intent: Update a user's details or roles
    question: How do I deactivate a user or change their roles?
  - id: deleteUser
    intent: Delete a user and transfer their content
    question: How do I remove a user and move their content?
  - id: requestChangeEmail
    intent: Request a user's email change
    question: How do I change a user's email address?
  - id: resetPassword
    intent: Reset a user's password
    question: How do I reset a user's password?
  - id: unlockUser
    intent: Unlock another user's account
    question: How do I unlock a user who is locked out?
  phrasing_ops: 10
  slug: sumo-logic-user-management-api
artifact_total: 365
asyncapis:
- description: 'AsyncAPI description of Sumo Logic''s outbound webhook surfaces. Sumo Logic delivers alert and recovery notifications via HTTP POST to user-configured webhook connections. Each connection type targets '
  name: Sumo Logic Webhook Connections
  slug: sumo-logic-asyncapi
collections:
- collection_type: open
  name: Sumo Logic accessKeyManagement API
  slug: open-sumo-logic-accesskeymanagement-api
- collection_type: open
  name: Sumo Logic accessKeyManagement accountManagement API
  slug: open-sumo-logic-accountmanagement-api
- collection_type: open
  name: Sumo Logic accessKeyManagement appManagement API
  slug: open-sumo-logic-appmanagement-api
- collection_type: open
  name: Sumo Logic accessKeyManagement appManagementV2 API
  slug: open-sumo-logic-appmanagementv2-api
- collection_type: open
  name: Sumo Logic accessKeyManagement archiveManagement API
  slug: open-sumo-logic-archivemanagement-api
- collection_type: open
  name: Sumo Logic accessKeyManagement budgetManagement API
  slug: open-sumo-logic-budgetmanagement-api
- collection_type: open
  name: Sumo Logic REST Collectors API
  slug: open-sumo-logic-collectors-api
- collection_type: open
  name: Sumo Logic accessKeyManagement connectionManagement API
  slug: open-sumo-logic-connectionmanagement-api
- collection_type: open
  name: Sumo Logic REST Collectors Content API
  slug: open-sumo-logic-content-api
- collection_type: open
  name: Sumo Logic accessKeyManagement contentManagement API
  slug: open-sumo-logic-contentmanagement-api
- collection_type: open
  name: Sumo Logic accessKeyManagement contentPermissions API
  slug: open-sumo-logic-contentpermissions-api
- collection_type: open
  name: Sumo Logic accessKeyManagement dashboardManagement API
  slug: open-sumo-logic-dashboardmanagement-api
- collection_type: open
  name: Sumo Logic REST Collectors Dashboards API
  slug: open-sumo-logic-dashboards-api
- collection_type: open
  name: Sumo Logic accessKeyManagement dataDeletionRules API
  slug: open-sumo-logic-datadeletionrules-api
- collection_type: open
  name: Sumo Logic accessKeyManagement dataMaskingManagement API
  slug: open-sumo-logic-datamaskingmanagement-api
- collection_type: open
  name: Sumo Logic accessKeyManagement dynamicParsingRuleManagement API
  slug: open-sumo-logic-dynamicparsingrulemanagement-api
- collection_type: open
  name: Sumo Logic accessKeyManagement eventAnalytics API
  slug: open-sumo-logic-eventanalytics-api
- collection_type: open
  name: Sumo Logic accessKeyManagement extractionRuleManagement API
  slug: open-sumo-logic-extractionrulemanagement-api
- collection_type: open
  name: Sumo Logic accessKeyManagement fieldManagementV1 API
  slug: open-sumo-logic-fieldmanagementv1-api
- collection_type: open
  name: Sumo Logic accessKeyManagement folderManagement API
  slug: open-sumo-logic-foldermanagement-api
- collection_type: open
  name: Sumo Logic accessKeyManagement healthEvents API
  slug: open-sumo-logic-healthevents-api
- collection_type: open
  name: Sumo Logic accessKeyManagement ingestBudgetManagementV2 API
  slug: open-sumo-logic-ingestbudgetmanagementv2-api
- collection_type: open
  name: Sumo Logic accessKeyManagement logsDataForwardingManagement API
  slug: open-sumo-logic-logsdataforwardingmanagement-api
- collection_type: open
  name: Sumo Logic accessKeyManagement logSearchesEstimatedUsage API
  slug: open-sumo-logic-logsearchesestimatedusage-api
- collection_type: open
  name: Sumo Logic accessKeyManagement logSearchesManagement API
  slug: open-sumo-logic-logsearchesmanagement-api
- collection_type: open
  name: Sumo Logic accessKeyManagement lookupManagement API
  slug: open-sumo-logic-lookupmanagement-api
- collection_type: open
  name: Sumo Logic accessKeyManagement macroManagement API
  slug: open-sumo-logic-macromanagement-api
- collection_type: open
  name: Sumo Logic accessKeyManagement metricsQuery API
  slug: open-sumo-logic-metricsquery-api
- collection_type: open
  name: Sumo Logic accessKeyManagement metricsSearchesManagement API
  slug: open-sumo-logic-metricssearchesmanagement-api
- collection_type: open
  name: Sumo Logic accessKeyManagement metricsSearchesManagementV2 API
  slug: open-sumo-logic-metricssearchesmanagementv2-api
- collection_type: open
  name: Sumo Logic REST Collectors Monitors API
  slug: open-sumo-logic-monitors-api
- collection_type: open
  name: Sumo Logic accessKeyManagement monitorsLibraryManagement API
  slug: open-sumo-logic-monitorslibrarymanagement-api
- collection_type: open
  name: Sumo Logic accessKeyManagement mutingSchedulesLibraryManagement API
  slug: open-sumo-logic-mutingscheduleslibrarymanagement-api
- collection_type: open
  name: Sumo Logic accessKeyManagement oauthManagement API
  slug: open-sumo-logic-oauthmanagement-api
- collection_type: open
  name: Sumo Logic accessKeyManagement orgsManagement API
  slug: open-sumo-logic-orgsmanagement-api
- collection_type: open
  name: Sumo Logic accessKeyManagement otCollectorManagementExternal API
  slug: open-sumo-logic-otcollectormanagementexternal-api
- collection_type: open
  name: Sumo Logic accessKeyManagement parsersLibraryManagement API
  slug: open-sumo-logic-parserslibrarymanagement-api
- collection_type: open
  name: Sumo Logic accessKeyManagement partitionManagement API
  slug: open-sumo-logic-partitionmanagement-api
- collection_type: open
  name: Sumo Logic accessKeyManagement passwordPolicy API
  slug: open-sumo-logic-passwordpolicy-api
- collection_type: open
  name: Sumo Logic accessKeyManagement policiesManagement API
  slug: open-sumo-logic-policiesmanagement-api
- collection_type: open
  name: Sumo Logic accessKeyManagement roleManagement API
  slug: open-sumo-logic-rolemanagement-api
- collection_type: open
  name: Sumo Logic accessKeyManagement roleManagementV2 API
  slug: open-sumo-logic-rolemanagementv2-api
- collection_type: open
  name: Sumo Logic REST Collectors Roles API
  slug: open-sumo-logic-roles-api
- collection_type: open
  name: Sumo Logic accessKeyManagement samlConfigurationManagement API
  slug: open-sumo-logic-samlconfigurationmanagement-api
- collection_type: open
  name: Sumo Logic accessKeyManagement scheduledViewManagement API
  slug: open-sumo-logic-scheduledviewmanagement-api
- collection_type: open
  name: Sumo Logic accessKeyManagement schemaBaseManagement API
  slug: open-sumo-logic-schemabasemanagement-api
- collection_type: open
  name: Sumo Logic accessKeyManagement scimUserManagement API
  slug: open-sumo-logic-scimusermanagement-api
- collection_type: open
  name: Sumo Logic REST Collectors Search Jobs API
  slug: open-sumo-logic-search-jobs-api
- collection_type: open
  name: Sumo Logic accessKeyManagement serviceAccountManagement API
  slug: open-sumo-logic-serviceaccountmanagement-api
- collection_type: open
  name: Sumo Logic accessKeyManagement serviceAllowlistManagement API
  slug: open-sumo-logic-serviceallowlistmanagement-api
- collection_type: open
  name: Sumo Logic accessKeyManagement serviceMap API
  slug: open-sumo-logic-servicemap-api
- collection_type: open
  name: Sumo Logic accessKeyManagement slosLibraryManagement API
  slug: open-sumo-logic-sloslibrarymanagement-api
- collection_type: open
  name: Sumo Logic accessKeyManagement sourceTemplateManagementExternal API
  slug: open-sumo-logic-sourcetemplatemanagementexternal-api
- collection_type: open
  name: Sumo Logic accessKeyManagement spanAnalytics API
  slug: open-sumo-logic-spananalytics-api
- collection_type: open
  name: Sumo Logic accessKeyManagement threatIntelIngest API
  slug: open-sumo-logic-threatintelingest-api
- collection_type: open
  name: Sumo Logic accessKeyManagement threatIntelIngestProducer API
  slug: open-sumo-logic-threatintelingestproducer-api
- collection_type: open
  name: Sumo Logic accessKeyManagement tokensLibraryManagement API
  slug: open-sumo-logic-tokenslibrarymanagement-api
- collection_type: open
  name: Sumo Logic accessKeyManagement traces API
  slug: open-sumo-logic-traces-api
- collection_type: open
  name: Sumo Logic accessKeyManagement transformationRuleManagement API
  slug: open-sumo-logic-transformationrulemanagement-api
- collection_type: open
  name: Sumo Logic accessKeyManagement userManagement API
  slug: open-sumo-logic-usermanagement-api
- collection_type: open
  name: Sumo Logic REST Collectors Users API
  slug: open-sumo-logic-users-api
- collection_type: open
  name: Sumo Logic API
  slug: open-sumo-logic
- collection_type: open
  name: Sumo Logic REST API
  slug: open-sumologic
common:
- group: agent
  href: https://artifacts.apis.io/sumo-logic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sumo-logic/rules/sumo-logic-rules.yml
  title: ''
  type: Spectral
  url: rules/sumo-logic-rules.yml
- group: design
  href: https://artifacts.apis.io/sumo-logic/rules/sumo-logic-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sumo-logic-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sumo-logic/rules/sumo-logic-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sumo-logic-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sumo-logic/json-ld/sumo-logic-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sumo-logic-context.jsonld
- group: design
  href: https://artifacts.apis.io/sumo-logic/vocabulary/sumo-logic-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sumo-logic-vocabulary.yml
- group: docs
  href: https://artifacts.apis.io/sumo-logic/asyncapi/sumo-logic-asyncapi.yml
  title: ''
  type: AsyncAPI
  url: asyncapi/sumo-logic-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/sumo-logic/data-model/sumo-logic-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sumo-logic-data-model.yml
- group: operate
  href: https://artifacts.apis.io/sumo-logic/changelog/sumo-logic-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sumo-logic-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.sumologic.com/
- group: design
  href: https://artifacts.apis.io/sumo-logic/errors/sumo-logic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sumo-logic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sumo-logic/conformance/sumo-logic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sumo-logic-conformance.yml
- group: other
  href: https://artifacts.apis.io/sumo-logic/overlays/sumo-logic-accesskeymanagement-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sumo-logic-accesskeymanagement-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sumo-logic/llms/sumo-logic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sumo-logic-llms.txt
- group: agent
  href: https://artifacts.apis.io/sumo-logic/mcp/sumo-logic-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sumo-logic-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sumo-logic/well-known/sumo-logic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sumo-logic-well-known.yml
- group: other
  href: https://artifacts.apis.io/sumo-logic/hosts/sumo-logic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sumo-logic-hosts.yml
- group: build
  href: https://artifacts.apis.io/sumo-logic/integrations/sumo-logic-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sumo-logic-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sumo-logic/vendors/sumo-logic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sumo-logic-vendors.yml
- group: build
  href: https://artifacts.apis.io/sumo-logic/packages/sumo-logic-packages.yml
  title: ''
  type: SDKs
  url: packages/sumo-logic-packages.yml
- group: build
  href: https://artifacts.apis.io/sumo-logic/packages/sumo-logic-packages.yml
  title: ''
  type: Packages
  url: packages/sumo-logic-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sumologic.com/legal/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.sumologic.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.sumologic.com/sign-up
- group: auth
  title: ''
  type: Security
  url: https://www.sumologic.com/platform/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sumologic.com/legal/privacy-statement
- group: company
  title: ''
  type: Newsroom
  url: https://www.sumologic.com/company/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.sumologic.com/company/leadership
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.sumologic.com/help/docs/release-notes/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sumologic.com/pricing
- group: other
  href: https://artifacts.apis.io/sumo-logic/capabilities/sumo-logic-capability-edges.yml
  title: Sumo Logic Business Capability Map
  type: CapabilityMap
  url: capabilities/sumo-logic-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sumo-logic/agentic-access/sumo-logic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sumo-logic-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sumo-logic/security/sumo-logic-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/sumo-logic-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/sumo-logic/security/sumo-logic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sumo-logic-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sumo-logic/authentication/sumo-logic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sumo-logic-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sumologic
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sumo-logic
- group: start
  title: ''
  type: Portal
  url: https://developer.sumologic.com/
- group: docs
  title: ''
  type: Documentation
  url: https://help.sumologic.com/docs/api/
- group: docs
  title: ''
  type: Reference
  url: https://api.sumologic.com/docs/
- group: company
  title: ''
  type: Website
  url: https://www.sumologic.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.sumologic.com/docs/api/about-apis/getting-started/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sumologic.com
- group: build
  title: ''
  type: Integrations
  url: https://www.sumologic.com/partners
- group: company
  title: ''
  type: Blog
  url: https://www.sumologic.com/blog/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/SumoLogic
- group: operate
  title: ''
  type: Status
  url: https://status.sumologic.com/
- group: commercial
  href: https://artifacts.apis.io/sumo-logic/plans/sumo-logic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sumo-logic-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sumo-logic/rate-limits/sumo-logic-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sumo-logic-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sumo-logic/finops/sumo-logic-finops.yml
  title: ''
  type: FinOps
  url: finops/sumo-logic-finops.yml
- group: other
  href: https://artifacts.apis.io/sumo-logic/compliance/sumo-logic-compliance.yml
  title: ''
  type: Attestations
  url: compliance/sumo-logic-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/sumologic/sumologic-ai-plugins
created: '2025-01-08'
description: Sumo Logic is a cloud-native, machine data analytics platform delivering real-time, continuous intelligence for operations, security, and business insights. It provides a comprehensive REST API with 289 endpoints spanning log analytics, dashboards, monitors, roles, users, metrics, traces, and more. The platform enables organizations to collect, store, and analyze massive volumes of log and event data, offering powerful search, visualization, and alerting capabilities that help teams monitor infrastructure, detect security threats, and gain operational insights across hybrid cloud environments.
examples:
- key_count: 4
  name: Sumo Logic Create Monitor Example
  slug: sumo-logic-create-monitor-example
- key_count: 4
  name: Sumo Logic List Users Example
  slug: sumo-logic-list-users-example
finops:
- has_sources: true
  method: derived
  name: Sumo Logic Finops
  primary_unit: ''
  service_category: ''
  slug: sumo-logic-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sumo-logic.png
json_schemas:
- name: AccessKeyCreateRequest
  property_count: 3
  slug: sumo-logic-access-key-create-request
- name: AccessKeyPublic
  property_count: 12
  slug: sumo-logic-access-key-public
- name: AccessKey
  property_count: 13
  slug: sumo-logic-access-key
- name: AccessKeyUpdateRequest
  property_count: 3
  slug: sumo-logic-access-key-update-request
- name: AccessKeysLifetimePolicy
  property_count: 1
  slug: sumo-logic-access-keys-lifetime-policy
- name: AccountStatusResponse
  property_count: 8
  slug: sumo-logic-account-status-response
- name: AllowlistedUserResult
  property_count: 7
  slug: sumo-logic-allowlisted-user-result
- name: AllowlistingStatus
  property_count: 2
  slug: sumo-logic-allowlisting-status
- name: AppInstallRequest
  property_count: 4
  slug: sumo-logic-app-install-request
- name: App
  property_count: 2
  slug: sumo-logic-app
- name: ArchiveJob
  property_count: 10
  slug: sumo-logic-archive-job
- name: AsyncInstallAppJobStatus
  property_count: 5
  slug: sumo-logic-async-install-app-job-status
- name: AsyncInstallAppRequest
  property_count: 2
  slug: sumo-logic-async-install-app-request
- name: AsyncJobStatus
  property_count: 3
  slug: sumo-logic-async-job-status
- name: AsyncUninstallAppJobStatus
  property_count: 2
  slug: sumo-logic-async-uninstall-app-job-status
- name: AsyncUpgradeAppJobStatus
  property_count: 5
  slug: sumo-logic-async-upgrade-app-job-status
- name: AsyncUpgradeAppRequest
  property_count: 2
  slug: sumo-logic-async-upgrade-app-request
- name: BaseDataMaskingRuleDefinition
  property_count: 4
  slug: sumo-logic-base-data-masking-rule-definition
- name: BaseMacroRequest
  property_count: 5
  slug: sumo-logic-base-macro-request
- name: BeginAsyncJobResponse
  property_count: 1
  slug: sumo-logic-begin-async-job-response
- name: BucketDefinition
  property_count: 16
  slug: sumo-logic-bucket-definition
- name: BuiltinField
  property_count: 4
  slug: sumo-logic-builtin-field
- name: ChangeEmailRequest
  property_count: 1
  slug: sumo-logic-change-email-request
- name: ChildUsageDetailsRequest
  property_count: 2
  slug: sumo-logic-child-usage-details-request
- name: ChildUsageDetailsResponse
  property_count: 1
  slug: sumo-logic-child-usage-details-response
- name: CidrList
  property_count: 1
  slug: sumo-logic-cidr-list
- name: ConnectionDefinition
  property_count: 3
  slug: sumo-logic-connection-definition
- name: Connection
  property_count: 8
  slug: sumo-logic-connection
- name: ContentCopyParams
  property_count: 3
  slug: sumo-logic-content-copy-params
- name: ContentList
  property_count: 1
  slug: sumo-logic-content-list
- name: ContentPath
  property_count: 2
  slug: sumo-logic-content-path
- name: ContentPermissionResult
  property_count: 2
  slug: sumo-logic-content-permission-result
- name: ContentPermissionUpdateRequest
  property_count: 3
  slug: sumo-logic-content-permission-update-request
- name: Content
  property_count: 11
  slug: sumo-logic-content
- name: ContentSyncDefinition
  property_count: 2
  slug: sumo-logic-content-sync-definition
- name: CreateArchiveJobRequest
  property_count: 3
  slug: sumo-logic-create-archive-job-request
- name: CreateDataForwardingRule
  property_count: 6
  slug: sumo-logic-create-data-forwarding-rule
- name: CreateDeletionRuleRequest
  property_count: 8
  slug: sumo-logic-create-deletion-rule-request
- name: CreatePartitionDefinition
  property_count: 6
  slug: sumo-logic-create-partition-definition
- name: CreateRoleDefinition
  property_count: 6
  slug: sumo-logic-create-role-definition
- name: CreateRoleDefinitionV2
  property_count: 10
  slug: sumo-logic-create-role-definition-v2
- name: CreateScheduledViewDefinition
  property_count: 7
  slug: sumo-logic-create-scheduled-view-definition
- name: CreateServiceAccountDefinition
  property_count: 3
  slug: sumo-logic-create-service-account-definition
- name: CreateUserDefinition
  property_count: 4
  slug: sumo-logic-create-user-definition
- name: CustomField
  property_count: 4
  slug: sumo-logic-custom-field
- name: DashboardMigrationResult
  property_count: 5
  slug: sumo-logic-dashboard-migration-result
- name: DashboardRequest
  property_count: 15
  slug: sumo-logic-dashboard-request
- name: Dashboard
  property_count: 19
  slug: sumo-logic-dashboard
- name: DataMaskingRuleDefinition
  property_count: 5
  slug: sumo-logic-data-masking-rule-definition
- name: DataMaskingRule
  property_count: 10
  slug: sumo-logic-data-masking-rule
- name: DataSourceProperties
  property_count: 2
  slug: sumo-logic-data-source-properties
- name: DatastoreRetentionPeriod
  property_count: 1
  slug: sumo-logic-datastore-retention-period
- name: DatastoreStatusResponse
  property_count: 4
  slug: sumo-logic-datastore-status-response
- name: DeletionRuleDefinition
  property_count: 16
  slug: sumo-logic-deletion-rule-definition
- name: DisableMfaRequest
  property_count: 2
  slug: sumo-logic-disable-mfa-request
- name: DisableMonitorResponse
  property_count: 2
  slug: sumo-logic-disable-monitor-response
- name: DynamicRuleDefinition
  property_count: 3
  slug: sumo-logic-dynamic-rule-definition
- name: DynamicRule
  property_count: 9
  slug: sumo-logic-dynamic-rule
- name: EventExtractionRule
  property_count: 5
  slug: sumo-logic-event-extraction-rule
- name: EventExtractionRuleWithDetails
  property_count: 12
  slug: sumo-logic-event-extraction-rule-with-details
- name: EventExtractionRulesQuotaUsage
  property_count: 2
  slug: sumo-logic-event-extraction-rules-quota-usage
- name: ExtractionRuleDefinition
  property_count: 4
  slug: sumo-logic-extraction-rule-definition
- name: ExtractionRule
  property_count: 10
  slug: sumo-logic-extraction-rule
- name: FieldName
  property_count: 1
  slug: sumo-logic-field-name
- name: FieldQuotaUsage
  property_count: 2
  slug: sumo-logic-field-quota-usage
- name: FolderDefinition
  property_count: 3
  slug: sumo-logic-folder-definition
- name: Folder
  property_count: 12
  slug: sumo-logic-folder
- name: GenerateReportRequest
  property_count: 4
  slug: sumo-logic-generate-report-request
- name: GetAppDetailsResponse
  property_count: 7
  slug: sumo-logic-get-app-details-response
- name: GetDataForwardingDestinations
  property_count: 2
  slug: sumo-logic-get-data-forwarding-destinations
- name: GetIncidentTemplatesRequest
  property_count: 3
  slug: sumo-logic-get-incident-templates-request
- name: GetIncidentTemplatesResponse
  property_count: 1
  slug: sumo-logic-get-incident-templates-response
- name: GetRoleDefinitionV2
  property_count: 16
  slug: sumo-logic-get-role-definition-v2
- name: GetRulesAndBucketsResult
  property_count: 2
  slug: sumo-logic-get-rules-and-buckets-result
- name: ImportResult
  property_count: 3
  slug: sumo-logic-import-result
- name: IngestBudgetDefinitionV2
  property_count: 8
  slug: sumo-logic-ingest-budget-definition-v2
- name: IngestBudgetV2
  property_count: 16
  slug: sumo-logic-ingest-budget-v2
- name: LinkedSourceTemplatesUpdateRequest
  property_count: 3
  slug: sumo-logic-linked-source-templates-update-request
- name: LinkedSourceTemplatesUpdateResponse
  property_count: 3
  slug: sumo-logic-linked-source-templates-update-response
- name: ListAccessKeysResult
  property_count: 1
  slug: sumo-logic-list-access-keys-result
- name: ListAppsResult
  property_count: 1
  slug: sumo-logic-list-apps-result
- name: ListArchiveJobsCount
  property_count: 1
  slug: sumo-logic-list-archive-jobs-count
- name: ListArchiveJobsResponse
  property_count: 2
  slug: sumo-logic-list-archive-jobs-response
- name: ListBuiltinFieldsResponse
  property_count: 1
  slug: sumo-logic-list-builtin-fields-response
- name: ListConnectionsResponse
  property_count: 2
  slug: sumo-logic-list-connections-response
- name: ListDataMaskingRulesResponse
  property_count: 2
  slug: sumo-logic-list-data-masking-rules-response
- name: ListDeletionRulesResponse
  property_count: 2
  slug: sumo-logic-list-deletion-rules-response
- name: ListDroppedFieldsResponse
  property_count: 1
  slug: sumo-logic-list-dropped-fields-response
- name: ListDynamicRulesResponse
  property_count: 2
  slug: sumo-logic-list-dynamic-rules-response
- name: ListEventExtractionRulesResponse
  property_count: 1
  slug: sumo-logic-list-event-extraction-rules-response
- name: ListExtractionRulesResponse
  property_count: 2
  slug: sumo-logic-list-extraction-rules-response
- name: ListHealthEventResponse
  property_count: 2
  slug: sumo-logic-list-health-event-response
- name: ListIngestBudgetsResponseV2
  property_count: 2
  slug: sumo-logic-list-ingest-budgets-response-v2
- name: ListPartitionsResponse
  property_count: 2
  slug: sumo-logic-list-partitions-response
- name: ListRoleModelsResponse
  property_count: 2
  slug: sumo-logic-list-role-models-response
- name: ListRoleModelsResponseV2
  property_count: 2
  slug: sumo-logic-list-role-models-response-v2
- name: ListScheduledViewsResponse
  property_count: 2
  slug: sumo-logic-list-scheduled-views-response
- name: ListSchemaBaseTypeToVersionsResponse
  property_count: 1
  slug: sumo-logic-list-schema-base-type-to-versions-response
- name: ListSCIMUserModelsResponse
  property_count: 4
  slug: sumo-logic-list-scimuser-models-response
- name: ListTokensBaseResponse
  property_count: 1
  slug: sumo-logic-list-tokens-base-response
- name: ListUserModelsResponse
  property_count: 2
  slug: sumo-logic-list-user-models-response
- name: LogSearchDefinition
  property_count: 10
  slug: sumo-logic-log-search-definition
- name: LogSearchEstimatedUsageRequestV2
  property_count: 6
  slug: sumo-logic-log-search-estimated-usage-request-v2
- name: LogSearchEstimatedUsageRequestV3
  property_count: 7
  slug: sumo-logic-log-search-estimated-usage-request-v3
- name: LogSearch
  property_count: 16
  slug: sumo-logic-log-search
- name: LookupAsyncJobStatus
  property_count: 12
  slug: sumo-logic-lookup-async-job-status
- name: LookupTableDefinition
  property_count: 7
  slug: sumo-logic-lookup-table-definition
- name: LookupTable
  property_count: 14
  slug: sumo-logic-lookup-table
- name: LookupUpdateDefinition
  property_count: 3
  slug: sumo-logic-lookup-update-definition
- name: MacroRequest
  property_count: 7
  slug: sumo-logic-macro-request
- name: Macro
  property_count: 10
  slug: sumo-logic-macro
- name: MaxUserSessionTimeoutPolicy
  property_count: 1
  slug: sumo-logic-max-user-session-timeout-policy
- name: MetricsQueryRequest
  property_count: 2
  slug: sumo-logic-metrics-query-request
- name: MetricsQueryResponse
  property_count: 2
  slug: sumo-logic-metrics-query-response
- name: MetricsSearchInstance
  property_count: 13
  slug: sumo-logic-metrics-search-instance
- name: MetricsSearchRequest
  property_count: 6
  slug: sumo-logic-metrics-search-request
- name: MetricsSearchResponse
  property_count: 7
  slug: sumo-logic-metrics-search-response
- name: MetricsSearchV1
  property_count: 7
  slug: sumo-logic-metrics-search-v1
- name: Sumo Logic Monitor
  property_count: 13
  slug: sumo-logic-monitor
- name: MonitorsLibraryBaseExport
  property_count: 3
  slug: sumo-logic-monitors-library-base-export
- name: MonitorsLibraryBaseResponse
  property_count: 14
  slug: sumo-logic-monitors-library-base-response
- name: MonitorsLibraryBase
  property_count: 3
  slug: sumo-logic-monitors-library-base
- name: MonitorsLibraryBaseUpdate
  property_count: 4
  slug: sumo-logic-monitors-library-base-update
- name: MonitorsLibraryFolderResponse
  property_count: 15
  slug: sumo-logic-monitors-library-folder-response
- name: MutingSchedulesLibraryBaseExport
  property_count: 3
  slug: sumo-logic-muting-schedules-library-base-export
- name: MutingSchedulesLibraryBaseResponse
  property_count: 14
  slug: sumo-logic-muting-schedules-library-base-response
- name: MutingSchedulesLibraryBase
  property_count: 3
  slug: sumo-logic-muting-schedules-library-base
- name: MutingSchedulesLibraryBaseUpdate
  property_count: 4
  slug: sumo-logic-muting-schedules-library-base-update
- name: MutingSchedulesLibraryFolderResponse
  property_count: 15
  slug: sumo-logic-muting-schedules-library-folder-response
- name: OAuthClientCreateRequest
  property_count: 4
  slug: sumo-logic-oauth-client-create-request
- name: OAuthClient
  property_count: 10
  slug: sumo-logic-oauth-client
- name: OAuthClientUpdateRequest
  property_count: 5
  slug: sumo-logic-oauth-client-update-request
- name: OAuthClientWithSecret
  property_count: 11
  slug: sumo-logic-oauth-client-with-secret
- name: OTCollectorCountResponse
  property_count: 1
  slug: sumo-logic-otcollector-count-response
- name: OTCollectorListResponse
  property_count: 1
  slug: sumo-logic-otcollector-list-response
- name: OTCollector
  property_count: 18
  slug: sumo-logic-otcollector
- name: PaginatedListAccessKeysResult
  property_count: 2
  slug: sumo-logic-paginated-list-access-keys-result
- name: PaginatedListOAuthClientsResult
  property_count: 2
  slug: sumo-logic-paginated-list-oauth-clients-result
- name: PaginatedListOAuthConsentsResult
  property_count: 2
  slug: sumo-logic-paginated-list-oauth-consents-result
- name: PaginatedLogSearches
  property_count: 3
  slug: sumo-logic-paginated-log-searches
- name: PaginatedMacros
  property_count: 2
  slug: sumo-logic-paginated-macros
- name: PaginatedMetricsSearches
  property_count: 2
  slug: sumo-logic-paginated-metrics-searches
- name: PaginatedOTCollectorsRequest
  property_count: 6
  slug: sumo-logic-paginated-otcollectors-request
- name: PaginatedOTCollectorsResponse
  property_count: 3
  slug: sumo-logic-paginated-otcollectors-response
- name: ParsersLibraryBaseResponse
  property_count: 14
  slug: sumo-logic-parsers-library-base-response
- name: ParsersLibraryBase
  property_count: 4
  slug: sumo-logic-parsers-library-base
- name: ParsersLibraryBaseUpdate
  property_count: 4
  slug: sumo-logic-parsers-library-base-update
- name: ParsersLibraryExportBase
  property_count: 3
  slug: sumo-logic-parsers-library-export-base
- name: ParsersLibraryFolderResponse
  property_count: 15
  slug: sumo-logic-parsers-library-folder-response
- name: Partition
  property_count: 17
  slug: sumo-logic-partition
- name: PartitionsQuotaUsage
  property_count: 2
  slug: sumo-logic-partitions-quota-usage
- name: PasswordPolicy
  property_count: 14
  slug: sumo-logic-password-policy
- name: PendingUpdateRequest
  property_count: 2
  slug: sumo-logic-pending-update-request
- name: RemoveIndicatorsRequest
  property_count: 2
  slug: sumo-logic-remove-indicators-request
- name: ReportScheduleRequest
  property_count: 9
  slug: sumo-logic-report-schedule-request
- name: ResourceIdentities
  property_count: 1
  slug: sumo-logic-resource-identities
- name: RoleModel
  property_count: 12
  slug: sumo-logic-role-model
- name: RoleModelV2
  property_count: 16
  slug: sumo-logic-role-model-v2
- name: RowDeleteDefinition
  property_count: 1
  slug: sumo-logic-row-delete-definition
- name: RowUpdateDefinition
  property_count: 1
  slug: sumo-logic-row-update-definition
- name: SamlIdentityProviderRequest
  property_count: 17
  slug: sumo-logic-saml-identity-provider-request
- name: SamlIdentityProvider
  property_count: 26
  slug: sumo-logic-saml-identity-provider
- name: SaveLogSearchRequest
  property_count: 11
  slug: sumo-logic-save-log-search-request
- name: SaveMetricsSearchRequest
  property_count: 8
  slug: sumo-logic-save-metrics-search-request
- name: ScanBudgetDefinition
  property_count: 10
  slug: sumo-logic-scan-budget-definition
- name: ScanBudgetList
  property_count: 2
  slug: sumo-logic-scan-budget-list
- name: ScanBudget
  property_count: 20
  slug: sumo-logic-scan-budget
- name: ScanBudgetUsageList
  property_count: 2
  slug: sumo-logic-scan-budget-usage-list
- name: ScanBudgetUsage
  property_count: 3
  slug: sumo-logic-scan-budget-usage
- name: ScheduledView
  property_count: 22
  slug: sumo-logic-scheduled-view
- name: ScheduledViewsQuotaUsage
  property_count: 2
  slug: sumo-logic-scheduled-views-quota-usage
- name: SCIMCreateUserDefinition
  property_count: 5
  slug: sumo-logic-scimcreate-user-definition
- name: SCIMPatchUserDefinition
  property_count: 2
  slug: sumo-logic-scimpatch-user-definition
- name: SCIMUpdateUserDefinition
  property_count: 5
  slug: sumo-logic-scimupdate-user-definition
- name: SCIMUserModel
  property_count: 8
  slug: sumo-logic-scimuser-model
- name: ServiceAccountModel
  property_count: 9
  slug: sumo-logic-service-account-model
- name: ServiceMapResponse
  property_count: 2
  slug: sumo-logic-service-map-response
- name: SlosLibraryBaseExport
  property_count: 3
  slug: sumo-logic-slos-library-base-export
- name: SlosLibraryBaseResponse
  property_count: 14
  slug: sumo-logic-slos-library-base-response
- name: SlosLibraryBase
  property_count: 3
  slug: sumo-logic-slos-library-base
- name: SlosLibraryBaseUpdate
  property_count: 4
  slug: sumo-logic-slos-library-base-update
- name: SlosLibraryFolderResponse
  property_count: 15
  slug: sumo-logic-slos-library-folder-response
- name: SourceTemplateDefinition
  property_count: 12
  slug: sumo-logic-source-template-definition
- name: SourceTemplateRequest
  property_count: 4
  slug: sumo-logic-source-template-request
- name: SourceTemplateUpdateRequest
  property_count: 4
  slug: sumo-logic-source-template-update-request
- name: SourceTemplateUpgradeRequest
  property_count: 2
  slug: sumo-logic-source-template-upgrade-request
- name: SpanQueryFieldsResponse
  property_count: 1
  slug: sumo-logic-span-query-fields-response
- name: SpanQueryRequest
  property_count: 3
  slug: sumo-logic-span-query-request
- name: SpanQueryResponse
  property_count: 4
  slug: sumo-logic-span-query-response
- name: SpanQueryResultSpansResponse
  property_count: 2
  slug: sumo-logic-span-query-result-spans-response
- name: SpanQueryStatusResponse
  property_count: 2
  slug: sumo-logic-span-query-status-response
- name: SubdomainDefinitionResponse
  property_count: 6
  slug: sumo-logic-subdomain-definition-response
- name: TestConnectionResponse
  property_count: 6
  slug: sumo-logic-test-connection-response
- name: TokenBaseDefinition
  property_count: 4
  slug: sumo-logic-token-base-definition
- name: TokenBaseDefinitionUpdate
  property_count: 5
  slug: sumo-logic-token-base-definition-update
- name: TokenBaseResponse
  property_count: 10
  slug: sumo-logic-token-base-response
- name: TraceDetail
  property_count: 8
  slug: sumo-logic-trace-detail
- name: TraceFieldValuesResponse
  property_count: 3
  slug: sumo-logic-trace-field-values-response
- name: TraceQueryStatusResponse
  property_count: 2
  slug: sumo-logic-trace-query-status-response
- name: TraceSpanBillingInfo
  property_count: 2
  slug: sumo-logic-trace-span-billing-info
- name: TraceSpanDetail
  property_count: 22
  slug: sumo-logic-trace-span-detail
- name: TraceSpansResponse
  property_count: 3
  slug: sumo-logic-trace-spans-response
- name: TransformationRuleRequest
  property_count: 2
  slug: sumo-logic-transformation-rule-request
- name: TransformationRuleResponse
  property_count: 7
  slug: sumo-logic-transformation-rule-response
- name: TransformationRulesResponse
  property_count: 2
  slug: sumo-logic-transformation-rules-response
- name: UpdateBucketDefinition
  property_count: 9
  slug: sumo-logic-update-bucket-definition
- name: UpdateDataForwardingRule
  property_count: 5
  slug: sumo-logic-update-data-forwarding-rule
- name: UpdateExtractionRuleDefinition
  property_count: 4
  slug: sumo-logic-update-extraction-rule-definition
- name: UpdateFolderRequest
  property_count: 2
  slug: sumo-logic-update-folder-request
- name: UpdatePartitionDefinition
  property_count: 5
  slug: sumo-logic-update-partition-definition
- name: UpdateRoleDefinition
  property_count: 6
  slug: sumo-logic-update-role-definition
- name: UpdateRoleDefinitionV2
  property_count: 10
  slug: sumo-logic-update-role-definition-v2
- name: UpdateScheduledViewDefinition
  property_count: 4
  slug: sumo-logic-update-scheduled-view-definition
- name: UpdateServiceAccountDefinition
  property_count: 4
  slug: sumo-logic-update-service-account-definition
- name: UpdateUserDefinition
  property_count: 4
  slug: sumo-logic-update-user-definition
- name: UploadNormalizedIndicatorRequest
  property_count: 1
  slug: sumo-logic-upload-normalized-indicator-request
- name: UploadStixIndicatorsRequest
  property_count: 2
  slug: sumo-logic-upload-stix-indicators-request
- name: UploadStixIndicatorsResponse
  property_count: 1
  slug: sumo-logic-upload-stix-indicators-response
- name: UsageForecastResponse
  property_count: 5
  slug: sumo-logic-usage-forecast-response
- name: UsageReportRequest
  property_count: 5
  slug: sumo-logic-usage-report-request
- name: UsageReportStatusResponse
  property_count: 7
  slug: sumo-logic-usage-report-status-response
- name: UserConcurrentSessionsLimitPolicy
  property_count: 2
  slug: sumo-logic-user-concurrent-sessions-limit-policy
- name: UserModel
  property_count: 13
  slug: sumo-logic-user-model
- name: Sumo Logic User
  property_count: 13
  slug: sumo-logic-user
json_structures:
- name: Sumo Logic User Structure
  property_count: 0
  slug: sumo-logic-user-structure
jsonld:
- class_count: 18
  name: Sumo Logic Context
  property_count: 8
  slug: sumo-logic-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.sumologic.com over HTTP.
  name: Sumo Logic MCP Server
  slug: sumo-logic
modified: '2026-08-08'
name: Sumo Logic
nav: Providers
network: true
overview: 'Sumo Logic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 57 APIs, including Access Key Management API, App Management V2 API, Archive Management API, and 54 more. Tagged areas include Logging, Observability, Security, Monitoring, and Analytics.


  The Sumo Logic catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Sumo Logic''s developer surface includes changelog, support, signup flow, pricing, authentication, developer portal, documentation, and 45 more developer resources.'
plans:
- name: Sumo Logic Plans Pricing
  plan_count: 2
  slug: sumo-logic-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 5
  name: Sumo Logic Rate Limits
  slug: sumo-logic-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: Sumo Logic — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 7
  slug: sumo-logic-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sumo Logic — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: sumo-logic-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Sumo Logic API Rules
  rule_count: 9
  severity_counts:
    error: 2
    hint: 0
    info: 2
    warn: 5
  slug: sumo-logic-rules
score:
  band: strong
  composite: 64.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 61.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.88
  coverage:
    artifact_dirs: 44
    catalog_earned: 74.0
    catalog_earned_first_party: 8.0
    catalog_gap: 41.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 31.8
    contract_quality: 74.1
    developer_ergonomics: 64.5
    discoverability: 78.3
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 64.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 57
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/sumo-logic/sumo-logic-2026-06-20T194649.png
security:
- kind: authentication
  name: Sumo Logic Authentication
  slug: sumo-logic-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sumo Logic Domain Security
  slug: sumo-logic-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Sumo Logic Trust Center
  slug: sumo-logic-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA, FedRAMP, GDPR, CSA STAR
skill_count: 5
skills:
- name: sumo-logic-create-and-move-monitor
  slug: sumo-logic-create-and-move-monitor
  url: https://artifacts.apis.io/sumo-logic/skills/sumo-logic-create-and-move-monitor.md
- name: sumo-logic-dashboard-report
  slug: sumo-logic-dashboard-report
  url: https://artifacts.apis.io/sumo-logic/skills/sumo-logic-dashboard-report.md
- name: sumo-logic-log-searches-management
  slug: sumo-logic-log-searches-management
  url: https://artifacts.apis.io/sumo-logic/skills/sumo-logic-log-searches-management.md
- name: sumo-logic-metrics-search-crud
  slug: sumo-logic-metrics-search-crud
  url: https://artifacts.apis.io/sumo-logic/skills/sumo-logic-metrics-search-crud.md
- name: sumo-logic-muting-schedule-crud
  slug: sumo-logic-muting-schedule-crud
  url: https://artifacts.apis.io/sumo-logic/skills/sumo-logic-muting-schedule-crud.md
slug: sumo-logic
tags:
- Logging
- Observability
- Security
- Monitoring
- Analytics
- DevOps
- SIEM
website: https://www.sumologic.com/
---
