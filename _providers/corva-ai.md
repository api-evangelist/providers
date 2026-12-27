---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    operation_distinctiveness: mostly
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
  score: 34.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://data.corva.ai
  baseurl_source: declared
  description: The Corva Data API serves the records stored in Corva datasets — one-second operational data, engineering calculations and metrics, time- and depth-based datasets, reference datasets and aggregation q
  name: Corva Data API
  phrasing_intents:
  - id: getDataByProviderAndDataset
    intent: Find data in a dataset
    question: How do I pull records from a dataset for a given asset?
  - id: create_api_v1_data__provider___dataset___post
    intent: Insert documents into a dataset
    question: How do I insert new documents into a dataset?
  - id: replace_api_v1_data__provider___dataset___put
    intent: Insert a single document into a dataset
    question: How do I insert one document into a dataset?
  - id: delete_many_api_v1_data__provider___dataset___delete
    intent: Delete documents from a dataset
    question: How do I delete documents from a dataset?
  - id: count_api_v1_data__provider___dataset__count__get
    intent: Count documents in a dataset
    question: How many documents match a query in a dataset?
  - id: listDataByProviderAndDataset
    intent: Search a dataset with a POST body
    question: How do I search a dataset with a POST body instead of query parameters?
  - id: aggregate_api_v1_data__provider___dataset__aggregate__get
    intent: Run a simple aggregation on a dataset
    question: How do I group and project data from a dataset with a simple aggregation?
  - id: aggregate_pipeline_get_api_v1_data__provider___dataset__aggregate_pipeline__get
    intent: Query data with a GET aggregation pipeline
    question: How do I run a MongoDB aggregation pipeline on data with a GET request?
  phrasing_ops: 29
  slug: corva-data-api
- description: Corva Dev Center is an SDK and app hosting environment for building custom applications on top of Corva data assets. It provides Python and JavaScript SDKs, UI component libraries, app templates (fron
  name: Corva Dev Center
  slug: corva-dev-center-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: Check abilities for user
  name: Corva AI Ability Check API
  phrasing_intents:
  - id: getV2AbilityCheckCheckFeature
    intent: Check whether a feature is enabled for me
    question: Is a particular feature enabled for my user account?
  - id: getV2AbilityCheckCheckPermission
    intent: Check whether I have a permission on a resource
    question: Do I have permission to read a dataset in a resource class?
  phrasing_ops: 2
  slug: corva-ai-abilitycheck-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The AlertRBAC API from Corva AI — 6 operation(s) for alertrbac.
  name: Corva AI Alert RBAC API
  phrasing_intents:
  - id: getV2AlertAbilities
    intent: List assignable alert abilities
    question: What alert abilities can I assign to alert roles?
  - id: getV2CompaniesByCompanyIdAlertRoles
    intent: List a company's alert roles
    question: Which alert roles exist in my company?
  - id: postV2CompaniesByCompanyIdAlertRoles
    intent: Create an alert role
    question: How do I create a new alert role?
  - id: getV2CompaniesByCompanyIdAlertRolesById
    intent: Get an alert role
    question: What abilities does a specific alert role grant?
  - id: patchV2CompaniesByCompanyIdAlertRolesById
    intent: Update an alert role
    question: Can I change the name of an existing alert role?
  - id: deleteV2CompaniesByCompanyIdAlertRolesById
    intent: Delete an alert role
    question: How do I delete an alert role?
  - id: putV2CompaniesByCompanyIdAlertRolesByIdAbilities
    intent: Replace all abilities on an alert role
    question: How do I replace every ability on an alert role at once?
  - id: postV2CompaniesByCompanyIdAlertRbacEnable
    intent: Enable alert RBAC for a company
    question: How do I turn on per-company alert RBAC?
  phrasing_ops: 9
  slug: corva-ai-alertrbac-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: Manage Alerts
  name: Corva AI Alerts API
  phrasing_intents:
  - id: getV2AlertsByAlertIdActivities
    intent: List an alert's activities
    question: What has been recorded on an alert over time?
  - id: getV1AlertsByAlertIdComments
    intent: List comments on an alert (v1)
    question: Can I read the comments on an alert through the v1 API?
  - id: postV1AlertsByAlertIdComments
    intent: Comment on an alert (v1)
    question: How do I add a comment to an alert with the v1 API?
  - id: getV1AlertsByAlertIdCommentsById
    intent: Read one comment on an alert (v1)
    question: Can I fetch a single comment on an alert from the v1 API?
  - id: patchV1AlertsByAlertIdCommentsById
    intent: Edit a comment on an alert (v1)
    question: Can I edit an existing comment on an alert through the v1 API?
  - id: deleteV1AlertsByAlertIdCommentsById
    intent: Delete a comment on an alert (v1)
    question: How do I remove a comment from an alert with the v1 API?
  - id: getV1AlertsByAlertIdCommentsByCommentIdLikes
    intent: List likes on an alert comment (v1)
    question: Who liked a comment on an alert in the v1 API?
  - id: postV1AlertsByAlertIdCommentsByCommentIdLikesToggle
    intent: Like or unlike an alert comment (v1)
    question: How do I like a comment on an alert with the v1 API?
  phrasing_ops: 47
  slug: corva-ai-alerts-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The AlertTags API from Corva AI — 2 operation(s) for alerttags.
  name: Corva AI Alert Tags API
  phrasing_intents:
  - id: getV2AlertTags
    intent: List alert tags
    question: What alert tags are defined in Corva?
  - id: postV2AlertTags
    intent: Create an alert tag
    question: How do I create a new alert tag?
  - id: patchV2AlertTagsById
    intent: Update an alert tag
    question: How do I rename or edit an existing alert tag?
  - id: deleteV2AlertTagsById
    intent: Delete an alert tag
    question: How do I delete an alert tag?
  phrasing_ops: 4
  slug: corva-ai-alerttags-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The App API from Corva AI — 2 operation(s) for app.
  name: Corva AI App API
  phrasing_intents:
  - id: getV2AppsByAppIdMetrics
    intent: Get one app's metric statistics
    question: How do I get the metric value for one app over a time range?
  - id: getV2AppMetricsForSelectedApps
    intent: Get metric statistics for several apps
    question: Can I pull the same metric for several apps at once?
  phrasing_ops: 2
  slug: corva-ai-app-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The AppAssets API from Corva AI — 1 operation(s) for appassets.
  name: Corva AI App Assets API
  phrasing_intents:
  - id: getV2AppsByAppIdAssets
    intent: List an app's assets
    question: Which assets does an app have registered?
  phrasing_ops: 1
  slug: corva-ai-appassets-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The AppConnection API from Corva AI — 3 operation(s) for appconnection.
  name: Corva AI App Connection API
  phrasing_intents:
  - id: postV1AppConnections
    intent: Create an app connection
    question: How do I connect an app to a stream through Corva?
  - id: getV1AppConnectionsById
    intent: Get an app connection
    question: What status is a given app connection in?
  - id: patchV1AppConnectionsById
    intent: Update an app connection
    question: Can I change the settings of an existing app connection?
  - id: deleteV1AppConnectionsById
    intent: Delete an app connection
    question: How do I disconnect an app connection?
  - id: patchV1AppConnectionsByIdUpdatePackage
    intent: Update an app connection's package version
    question: How do I roll an app connection to a new package version?
  phrasing_ops: 5
  slug: corva-ai-appconnection-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: Manage App Datasets
  name: Corva AI App Datasets API
  phrasing_intents:
  - id: getV2AppsByAppIdAppDatasets
    intent: List an app's app datasets
    question: Which datasets does my app have?
  - id: postV2AppsByAppIdAppDatasets
    intent: Create an app dataset
    question: How do I create a dataset for my app?
  - id: deleteV2AppsByAppIdAppDatasetsByAppDatasetId
    intent: Delete an app dataset
    question: How do I delete a dataset from my app?
  - id: patchV2AppsByAppIdAppDatasetsMarkFollowable
    intent: Mark an app dataset as followable
    question: How do I make an app dataset followable?
  phrasing_ops: 4
  slug: corva-ai-appdatasets-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The AppErrorAlert API from Corva AI — 3 operation(s) for apperroralert.
  name: Corva AI App Error Alert API
  phrasing_intents:
  - id: postV2AppsByAppIdAppErrorAlerts
    intent: Create an app error alert
    question: How do I send an error alert from my app?
  - id: getV2AppsByAppIdAppErrorAlerts
    intent: List an app's error alerts
    question: Which error alerts has my app been sending?
  - id: patchV2AppsByAppIdAppErrorAlerts
    intent: Update an app error alert
    question: Can I edit an error alert my app already sent?
  - id: deleteV2AppsByAppIdAppErrorAlerts
    intent: Delete an app error alert
    question: How do I clear an error alert my app sent?
  - id: postV2AppsByAppIdAppErrorAlertsSubscribe
    intent: Subscribe a user to app error alerts
    question: How do I subscribe a user to my app's error alerts?
  - id: postV2AppsByAppIdAppErrorAlertsUnsubscribe
    intent: Unsubscribe a user from app error alerts
    question: How do I stop a user from getting my app's error alerts?
  phrasing_ops: 6
  slug: corva-ai-apperroralert-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The AppLogs API from Corva AI — 3 operation(s) for applogs.
  name: Corva AI App Logs API
  phrasing_intents:
  - id: getV2AppsByAppIdAppLogs
    intent: List an app's log streams
    question: Which log streams does an app publish?
  - id: getV2AppsByAppIdAppLogsEventsByLogStream
    intent: List events in one log stream
    question: How do I read the events from a single log stream?
  - id: getV2AppsByAppIdAppLogsSearch
    intent: Search an app's log events
    question: How do I search an app's logs for a keyword?
  phrasing_ops: 3
  slug: corva-ai-applogs-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The AppPurchases API from Corva AI — 5 operation(s) for apppurchases.
  name: Corva AI App Purchases API
  phrasing_intents:
  - id: getV2AppPurchases
    intent: List app purchase requests
    question: Which app purchase requests are still pending approval?
  - id: postV2AppPurchases
    intent: Request an app purchase
    question: How do I request an app purchase through the API?
  - id: getV2AppPurchasesById
    intent: Show an app purchase request
    question: What are the details of a specific app purchase request?
  - id: postV2AppPurchasesByIdApprove
    intent: Approve an app purchase request
    question: How do I approve an app purchase request?
  - id: postV2AppPurchasesByIdDeny
    intent: Deny an app purchase request
    question: How do I deny an app purchase request?
  - id: postV2AppPurchasesByIdResume
    intent: Resume a suspended app purchase subscription
    question: How do I resume a subscription that was suspended?
  phrasing_ops: 6
  slug: corva-ai-apppurchases-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: Manage AppsReviews
  name: Corva AI App Reviews API
  phrasing_intents:
  - id: getV2AppReviews
    intent: List app reviews
    question: Which app reviews are waiting for my approval?
  - id: postV2AppReviewsByIdApprove
    intent: Approve an app review
    question: How do I approve an app review?
  - id: postV2AppReviewsByIdDecline
    intent: Decline an app review
    question: How do I decline an app review?
  phrasing_ops: 3
  slug: corva-ai-appreviews-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The AppRuns API from Corva AI — 4 operation(s) for appruns.
  name: Corva AI App Runs API
  phrasing_intents:
  - id: getV2AppsByAppIdAppRuns
    intent: List an app's runs
    question: Which runs of an app have failed?
  - id: postV2AppsByAppIdAppRuns
    intent: Run an app
    question: How do I kick off a new run of an app?
  - id: deleteV2AppsByAppIdAppRunsById
    intent: Stop an app run by ID
    question: How do I stop an app run by its ID?
  - id: patchV2AppsByAppIdAppRunsById
    intent: Set an app run's status
    question: Can I mark an app run as completed through the API?
  - id: getV2AppsByAppIdAppRunsById
    intent: Get an app run
    question: What status is a particular app run in?
  - id: patchV2AppsByAppIdAppRunsByIdStop
    intent: Stop an app run by stopping it
    question: Is there a stop action that doesn't delete the app run?
  - id: getV2AppsByAppIdAppRunsDuplicateCheck
    intent: Check if an app run would be a duplicate
    question: Would a new run of this app version on a stream be a duplicate?
  phrasing_ops: 7
  slug: corva-ai-appruns-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: Manage Apps
  name: Corva AI Apps API
  phrasing_intents:
  - id: getV2Apps
    intent: List accessible apps
    question: Which apps can I see and install?
  - id: postV2Apps
    intent: Create an app
    question: How do I create a new app through the API?
  - id: getV2AppsById
    intent: Get an app
    question: What are the details of a specific app?
  - id: patchV2AppsById
    intent: Update an app
    question: How do I rename or edit an existing app?
  - id: deleteV2AppsById
    intent: Delete an app
    question: How do I delete an app I no longer need?
  - id: postV2AppsByIdInstall
    intent: Install an app for my company
    question: How do I install an app so my company can use it?
  - id: getV2AppsByAppIdPackages
    intent: List an app's packages
    question: What packages exist for a given app?
  - id: getV2AppsByAppKeyPackages
    intent: List packages for an app by its key
    question: Which package builds has the app with a given app key published?
  phrasing_ops: 34
  slug: corva-ai-apps-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The AppSchedule API from Corva AI — 3 operation(s) for appschedule.
  name: Corva AI App Schedule API
  phrasing_intents:
  - id: postV1AppSchedules
    intent: Schedule an app to run
    question: How do I schedule an app to run on a schedule?
  - id: postV1AppSchedulesBulkUpdateStatus
    intent: Update status of several app schedules
    question: Can I change the status of many app schedules at once?
  - id: getV1AppSchedulesById
    intent: Get an app schedule
    question: What is the status of a scheduled app?
  - id: patchV1AppSchedulesById
    intent: Update an app schedule
    question: Can I change the schedule of an app after it is created?
  - id: deleteV1AppSchedulesById
    intent: Delete an app schedule
    question: How do I stop an app from running on its schedule?
  phrasing_ops: 5
  slug: corva-ai-appschedule-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The AppSettingsTemplates API from Corva AI — 6 operation(s) for appsettingstemplates.
  name: Corva AI App Settings Templates API
  phrasing_intents:
  - id: getV2AppsByAppKeyAppSettingsTemplates
    intent: List an app's settings templates
    question: Which saved settings templates exist for my app?
  - id: postV2AppsByAppKeyAppSettingsTemplates
    intent: Create a settings template for an app
    question: How do I save a reusable settings template for my app?
  - id: getV2AppsByAppKeyAppSettingsTemplatesById
    intent: Get one settings template
    question: What does a specific settings template contain?
  - id: patchV2AppsByAppKeyAppSettingsTemplatesById
    intent: Update a settings template
    question: How do I change the settings in an existing template?
  - id: deleteV2AppsByAppKeyAppSettingsTemplatesById
    intent: Delete a settings template
    question: How do I delete a settings template I no longer need?
  - id: postV2AppsByAppKeyAppSettingsTemplatesByIdShare
    intent: Share a settings template
    question: How do I share a settings template with a colleague?
  - id: postV2AppsByAppKeyAppSettingsTemplatesByIdUnshare
    intent: Unshare a settings template
    question: How do I stop sharing a settings template?
  - id: postV2AppsByAppKeyAppSettingsTemplatesByIdCopy
    intent: Copy a settings template
    question: How do I make a copy of a settings template?
  phrasing_ops: 9
  slug: corva-ai-appsettingstemplates-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The AppStoreArticles API from Corva AI — 3 operation(s) for appstorearticles.
  name: Corva AI App Store Articles API
  phrasing_intents:
  - id: getV2AppStoreArticles
    intent: List app store articles
    question: Which app store articles are published?
  - id: postV2AppStoreArticles
    intent: Create an app store article
    question: How do I publish a new article in the app store?
  - id: getV2AppStoreArticlesById
    intent: Get an app store article
    question: What is in a specific app store article?
  - id: patchV2AppStoreArticlesById
    intent: Update an app store article
    question: How do I edit an existing app store article?
  - id: deleteV2AppStoreArticlesById
    intent: Delete an app store article
    question: How do I remove an app store article?
  - id: patchV2AppStoreArticlesByIdRemoveSection
    intent: Remove a section from an app store article
    question: How do I remove a section from an app store article?
  phrasing_ops: 6
  slug: corva-ai-appstorearticles-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The AppStoreTemplates API from Corva AI — 2 operation(s) for appstoretemplates.
  name: Corva AI App Store Templates API
  phrasing_intents:
  - id: getV2AppStoreTemplates
    intent: List app store templates
    question: Which app store templates are available to install?
  - id: postV2AppStoreTemplates
    intent: Create an app store template
    question: How do I add a template to the Corva app store?
  - id: getV2AppStoreTemplatesById
    intent: Get an app store template
    question: What type and attributes does a given app store template have?
  - id: patchV2AppStoreTemplatesById
    intent: Update an app store template
    question: Can I change the type or attributes of an existing app store template?
  - id: deleteV2AppStoreTemplatesById
    intent: Delete an app store template
    question: How do I remove an app store template?
  phrasing_ops: 5
  slug: corva-ai-appstoretemplates-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The AppStoreTemplateSections API from Corva AI — 2 operation(s) for appstoretemplatesections.
  name: Corva AI App Store Template Sections API
  phrasing_intents:
  - id: getV2AppStoreTemplateSections
    intent: List app store template sections
    question: What sections are available for app store templates?
  - id: postV2AppStoreTemplateSections
    intent: Create an app store template section
    question: How do I add a new section to an app store template?
  - id: getV2AppStoreTemplateSectionById
    intent: Get an app store template section
    question: How do I read one app store template section by ID?
  - id: patchV2AppStoreTemplateSectionById
    intent: Update an app store template section
    question: How do I rename or edit an existing app store template section?
  - id: deleteV2AppStoreTemplateSectionById
    intent: Delete an app store template section
    question: How do I remove an app store template section?
  phrasing_ops: 5
  slug: corva-ai-appstoretemplatesections-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The AppStream API from Corva AI — 12 operation(s) for appstream.
  name: Corva AI App Stream API
  phrasing_intents:
  - id: getV1AppStreams
    intent: List AppStreams (v1)
    question: Which v1 AppStreams are running for a given asset?
  - id: postV1AppStreams
    intent: Create an AppStream
    question: How do I create a new AppStream for my data pipeline?
  - id: getV2AppStreams
    intent: List AppStreams (v2)
    question: What AppStreams exist for a given app on the v2 API?
  - id: getV2AppStreamsIdleWorkerStats
    intent: Get idle worker stats for AppStreams
    question: How many idle workers does each AppStream have?
  - id: getV2AppStreamsById
    intent: Show an AppStream (v2)
    question: What are the details of one AppStream on the v2 API?
  - id: getV1AppStreamsById
    intent: Show an AppStream
    question: How do I fetch one AppStream by its ID?
  - id: patchV1AppStreamsById
    intent: Update an AppStream (v1)
    question: How do I update an AppStream through the v1 API?
  - id: deleteV1AppStreamsById
    intent: Delete an AppStream (v1)
    question: How do I delete an AppStream through the v1 API?
  phrasing_ops: 15
  slug: corva-ai-appstream-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The AppStreamTemplate API from Corva AI — 2 operation(s) for appstreamtemplate.
  name: Corva AI App Stream Template API
  phrasing_intents:
  - id: getV2AppStreamTemplates
    intent: List app stream templates
    question: Which app stream templates are available for a log type?
  - id: postV2AppStreamTemplates
    intent: Create an app stream template
    question: Can I create a template for stream processing in my app?
  - id: getV2AppStreamTemplatesById
    intent: Show an app stream template
    question: What are the settings of a specific app stream template?
  - id: patchV2AppStreamTemplatesById
    intent: Update an app stream template
    question: Can I edit an existing app stream template?
  - id: deleteV2AppStreamTemplatesById
    intent: Delete an app stream template
    question: How do I delete an app stream template?
  phrasing_ops: 5
  slug: corva-ai-appstreamtemplate-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The AppStreamTemplateApp API from Corva AI — 3 operation(s) for appstreamtemplateapp.
  name: Corva AI App Stream Template App API
  phrasing_intents:
  - id: postV2AppStreamTemplatesByIdAddApp
    intent: Add an app to an AppStream template
    question: How do I add an AppStream app to an AppStream template?
  - id: postV2AppStreamTemplatesByAppStreamTemplateIdUpdateAppById
    intent: Update an app in an AppStream template
    question: How do I change an app already in an AppStream template?
  - id: deleteV2AppStreamTemplatesByAppStreamTemplateIdRemoveAppById
    intent: Remove an app from an AppStream template
    question: How do I remove an app from an AppStream template?
  phrasing_ops: 3
  slug: corva-ai-appstreamtemplateapp-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The AppTypes API from Corva AI — 2 operation(s) for apptypes.
  name: Corva AI App Types API
  phrasing_intents:
  - id: getV2AppTypes
    intent: List app types
    question: What app types are available to build apps on?
  - id: getV2AppTypesById
    intent: Get an app type
    question: How do I look up one app type by ID?
  - id: patchV2AppTypesById
    intent: Update an app type
    question: Can I change the description of an existing app type?
  phrasing_ops: 3
  slug: corva-ai-apptypes-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The AppUsage API from Corva AI — 6 operation(s) for appusage.
  name: Corva AI App Usage API
  phrasing_intents:
  - id: getV2UsageAnalyticsAppUsage
    intent: Get total app usage statistics
    question: How many times has each app been used across my company?
  - id: getV2UsageAnalyticsAppUsageUsageList
    intent: Get app usage per user
    question: Which users opened a particular app most often?
  - id: getV2UsageAnalyticsAppUsageViewDateList
    intent: Get app usage day by day
    question: How has app usage changed day by day?
  - id: getV2UsageAnalyticsAppUsageTopApps
    intent: Get the most used apps
    question: What are the top apps by usage in a program?
  - id: getV2UsageAnalyticsAppUsageTopUsers
    intent: Get the most active app users
    question: Who are the most active users of an app?
  - id: getV2UsageAnalyticsAppUsageTotalUsageTrend
    intent: Get app usage trend over time
    question: How has app usage trended company-wide over time?
  phrasing_ops: 6
  slug: corva-ai-appusage-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: 'Manage company assets: Programs, Pads, Rigs, Wells, Frac Fleets, and Wirelines'
  name: Corva AI Assets API
  phrasing_intents:
  - id: getV2Favorites
    intent: List my saved favorites
    question: Which assets have I saved as favorites?
  - id: getV2Assets
    intent: List assets
    question: How do I find wells that are currently active?
  - id: getV2AssetsById
    intent: Get an asset
    question: What are the details of one asset?
  - id: getV2AssetsByIdSettings
    intent: Get an asset's settings
    question: Where do I find the settings for a specific asset?
  - id: getV2AssetsByIdTypeWells
    intent: List an asset's type wells
    question: What type wells are attached to an asset?
  - id: postV2AssetsByIdTypeWell
    intent: Create a type_well on an asset
    question: How do I add a type_well record to an asset?
  - id: deleteV2AssetsByIdTypeWellsByTypeWellId
    intent: Delete a type well from an asset
    question: Can I remove a type well from an asset?
  - id: getV2AssetsByIdReruns
    intent: List reruns for an asset
    question: Which reruns have been run on an asset?
  phrasing_ops: 96
  slug: corva-ai-assets-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The Audit API from Corva AI — 1 operation(s) for audit.
  name: Corva AI Audit API
  phrasing_intents:
  - id: postV2EventsPublish
    intent: Publish an audit event
    question: How do I log an audit event for a resource?
  phrasing_ops: 1
  slug: corva-ai-audit-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The Audits API from Corva AI — 8 operation(s) for audits.
  name: Corva AI Audits API
  phrasing_intents:
  - id: getV2DatasetAudits
    intent: List dataset access audits
    question: Who accessed or changed a dataset in my company?
  - id: getV2PermissionAudits
    intent: List permission change audits
    question: Who granted or revoked a permission in my company?
  - id: getV2GroupMembershipAudits
    intent: List group membership change audits
    question: Who was added to or removed from a group?
  - id: getV2ProvisioningSubscriptionAudits
    intent: List provisioning subscription audits
    question: Who provisioned or deprovisioned a subscription?
  - id: getV2PlatformSubscriptionAudits
    intent: List platform subscription audits
    question: Who changed a platform subscription?
  - id: getV2PurchaseSubscriptionAudits
    intent: List purchase subscription audits
    question: Who purchased or canceled a subscription?
  - id: getV2PackageAudits
    intent: List package install/uninstall audits
    question: Who installed or uninstalled a package?
  - id: getV2ApiKeyAudits
    intent: List API key audits
    question: Who created or revoked an API key?
  phrasing_ops: 8
  slug: corva-ai-audits-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: Read authentication platforms (broker tenants) used for SSO. Read-only; managed in ActiveAdmin.
  name: Corva AI Authentication Platforms API
  phrasing_intents:
  - id: getV2AuthenticationPlatforms
    intent: List authentication platforms
    question: Which authentication platforms are configured for my Corva instance?
  - id: getV2AuthenticationPlatformsById
    intent: Show an authentication platform
    question: What are the details of one authentication platform?
  phrasing_ops: 2
  slug: corva-ai-authenticationplatforms-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The BlacklistedDatasets API from Corva AI — 3 operation(s) for blacklisteddatasets.
  name: Corva AI Blacklisted Datasets API
  phrasing_intents:
  - id: getV2GroupsByGroupIdBlacklistedDatasets
    intent: List datasets blacklisted for a group
    question: Which datasets are blacklisted for a given group?
  - id: postV2GroupsByGroupIdBlacklistedDatasets
    intent: Add a dataset to a group's blacklist
    question: How do I block a dataset from being used in a group?
  - id: postV2GroupsByGroupIdBlacklistedDatasetsBulkCreate
    intent: Bulk add blacklisted datasets to a group
    question: Can I block many datasets for a group in one request?
  - id: deleteV2GroupsByGroupIdBlacklistedDatasetsById
    intent: Remove a blacklisted dataset
    question: How do I unblock a single dataset from a group?
  phrasing_ops: 4
  slug: corva-ai-blacklisteddatasets-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The ColumnMapperTemplateChannels API from Corva AI — 2 operation(s) for columnmappertemplatechannels.
  name: Corva AI Column Mapper Template Channels API
  phrasing_intents:
  - id: postV2ColumnMapperTemplatesByColumnMapperTemplateIdColumnMapperTemplateChannels
    intent: Create a column mapping channel
    question: How do I add a new column mapping channel to a column mapper template?
  - id: patchV2ColumnMapperTemplatesByColumnMapperTemplateIdColumnMapperTemplateChannelsById
    intent: Update a column mapping channel
    question: How do I change the settings of an existing column mapping channel?
  - id: deleteV2ColumnMapperTemplatesByColumnMapperTemplateIdColumnMapperTemplateChannelsById
    intent: Delete a column mapping channel
    question: How do I remove a column mapping channel from a template?
  phrasing_ops: 3
  slug: corva-ai-columnmappertemplatechannels-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The ColumnMapperTemplateRules API from Corva AI — 2 operation(s) for columnmappertemplaterules.
  name: Corva AI Column Mapper Template Rules API
  phrasing_intents:
  - id: postV2ColumnMapperTemplateChannelsByColumnMapperChannelIdColumnMapperTemplateRules
    intent: Create a column mapping template rule
    question: How do I add a rule to a column mapping template channel?
  - id: patchV2ColumnMapperTemplateChannelsByColumnMapperChannelIdColumnMapperTemplateRulesById
    intent: Update a column mapping template rule
    question: How do I edit an existing column mapping template rule?
  - id: deleteV2ColumnMapperTemplateChannelsByColumnMapperChannelIdColumnMapperTemplateRulesById
    intent: Delete a column mapping template rule
    question: How do I remove a rule from a column mapping template channel?
  phrasing_ops: 3
  slug: corva-ai-columnmappertemplaterules-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The ColumnMapperTemplates API from Corva AI — 4 operation(s) for columnmappertemplates.
  name: Corva AI Column Mapper Templates API
  phrasing_intents:
  - id: getV2ColumnMapperTemplates
    intent: List column mapper templates
    question: Which column mapper templates are available for a rig?
  - id: postV2ColumnMapperTemplates
    intent: Create a column mapper template
    question: How do I create a column mapper template?
  - id: getV2ColumnMapperTemplatesById
    intent: Get a column mapper template
    question: What columns does a column mapper template define?
  - id: patchV2ColumnMapperTemplatesById
    intent: Update a column mapper template
    question: Can I change the column mapping of an existing template?
  - id: deleteV2ColumnMapperTemplatesById
    intent: Delete a column mapper template
    question: How do I delete a column mapper template?
  - id: patchV2ColumnMapperTemplatesByIdChangeRig
    intent: Move a column mapper template to a rig
    question: How do I associate a column mapper template with a rig?
  - id: patchV2ColumnMapperTemplatesByIdChangeInterventionUnit
    intent: Move a column mapper template to an intervention unit
    question: How do I attach a column mapper template to an intervention unit?
  phrasing_ops: 7
  slug: corva-ai-columnmappertemplates-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The Company API from Corva AI — 4 operation(s) for company.
  name: Corva AI Company API
  phrasing_intents:
  - id: getV2AppCompanies
    intent: List companies with app access
    question: Which companies have access to my apps?
  - id: getV1Companies
    intent: List companies
    question: What companies exist in my account?
  - id: getV1CompanyById
    intent: Get a company by ID
    question: How do I look up one company by its ID?
  - id: getV1Company
    intent: Get the current user's company
    question: Which company is my user account attached to?
  - id: patchV1Company
    intent: Update my company's settings
    question: How do I rename my company?
  phrasing_ops: 5
  slug: corva-ai-company-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The CompetitorAnalysis API from Corva AI — 1 operation(s) for competitoranalysis.
  name: Corva AI Competitor Analysis API
  phrasing_intents:
  - id: getV1CompetitorAnalysisStatistics
    intent: Get competitor activity statistics
    question: What competitor activity is happening within a radius of a rig?
  phrasing_ops: 1
  slug: corva-ai-competitoranalysis-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The Countries API from Corva AI — 1 operation(s) for countries.
  name: Corva AI Countries API
  phrasing_intents:
  - id: getV2CountryList
    intent: List countries available for the API
    question: Which countries can I use the Corva API with?
  phrasing_ops: 1
  slug: corva-ai-countries-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: Manage annotations to applications on user dashboards
  name: Corva AI Dashboard App Annotations API
  phrasing_intents:
  - id: getV2DashboardAppAnnotationsByAppAnnotationIdComments
    intent: List comments on an annotation
    question: What comments have been left on an annotation?
  - id: postV2DashboardAppAnnotationsByAppAnnotationIdComments
    intent: Comment on an annotation
    question: How do I leave a comment on an annotation?
  - id: getV2DashboardAppAnnotationsByAppAnnotationIdCommentsById
    intent: Get one comment on an annotation
    question: Who wrote a particular comment on an annotation?
  - id: patchV2DashboardAppAnnotationsByAppAnnotationIdCommentsById
    intent: Edit an annotation comment
    question: Can I edit a comment I already left on an annotation?
  - id: deleteV2DashboardAppAnnotationsByAppAnnotationIdCommentsById
    intent: Delete an annotation comment
    question: How do I delete a comment from an annotation?
  - id: getV2DashboardAppAnnotationsByAppAnnotationIdCommentsByCommentIdLikes
    intent: List likes on an annotation comment
    question: Who liked a comment on an annotation?
  - id: postV2DashboardAppAnnotationsByAppAnnotationIdCommentsByCommentIdLikesToggle
    intent: Like or unlike an annotation comment
    question: How do I like a comment on an annotation?
  - id: getV2DashboardAppAnnotationsByAppAnnotationIdLikes
    intent: List likes on an annotation
    question: Who has liked an annotation?
  phrasing_ops: 16
  slug: corva-ai-dashboardappannotations-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: Manage your dashboards, which contain one or more visualization apps
  name: Corva AI Dashboards API
  phrasing_intents:
  - id: postV2UsersByUserIdDashboardsByDashboardIdDashboardApps
    intent: Create a dashboard app for an asset
    question: How do I add a new dashboard app to a dashboard for a specific asset?
  - id: postV1UsersByUserIdDashboardsByDashboardIdDashboardAppsBulkCreate
    intent: Bulk create dashboard apps for assets
    question: Can I create many dashboard apps for different assets in one request?
  - id: putV2UsersByUserIdDashboardsByDashboardIdDashboardAppsBatchUpdate
    intent: Replace all dashboard apps on a dashboard
    question: How do I overwrite every dashboard app on a dashboard at once?
  - id: getV2UsersByUserIdDashboardsByDashboardIdDashboardAppsById
    intent: Get a dashboard app
    question: What category and settings does one dashboard app have?
  - id: patchV2UsersByUserIdDashboardsByDashboardIdDashboardAppsById
    intent: Update a dashboard app
    question: Can I change the settings of one dashboard app?
  - id: deleteV2UsersByUserIdDashboardsByDashboardIdDashboardAppsById
    intent: Delete a dashboard app
    question: How do I remove a dashboard app from a dashboard?
  - id: getV2UsersByUserIdDashboardFolders
    intent: List a user's dashboard folders
    question: Which dashboard folders does a user have?
  - id: postV2UsersByUserIdDashboardFolders
    intent: Create a dashboard folder
    question: How do I create a folder to organize dashboards?
  phrasing_ops: 37
  slug: corva-ai-dashboards-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The Data Export App API from Corva AI — 7 operation(s) for data export app.
  name: Corva AI Data Export App API
  phrasing_intents:
  - id: getV2DataExportApp
    intent: List enriched well export data
    question: How do I export a company's well data with its metrics and drillstrings?
  - id: postV2DataExportAppList
    intent: Get enriched well export data with filters
    question: What well attributes like county or rig type can I filter the enriched export on?
  - id: getV2DataExportAppColumnFields
    intent: List column fields for an export column
    question: Which column fields are available for a column in the export index?
  - id: postV2DataExportAppColumnFieldsList
    intent: List column fields for export columns
    question: What column fields can I pull for the drillstring data export?
  - id: postV2DataExportAppFlat
    intent: Get flat sorted well export data
    question: Can I get a flat array of wells, BHAs and sections sorted globally?
  - id: getV2DataExportAppActivityCodeMappings
    intent: Get activity code mappings for a company
    question: What activity code mappings exist for a company?
  - id: getV2DataExportAppMetricsDefinitions
    intent: Get dynamic metric definitions for a company
    question: What dynamic metrics does a company define?
  phrasing_ops: 7
  slug: corva-ai-data-export-app-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: Interactions with Datasets and Indexes
  name: Corva AI Datasets API
  phrasing_intents:
  - id: index_api_v1_dataset__get
    intent: List datasets
    question: Which datasets are available in my company?
  - id: by_company_api_v1_dataset_company__get
    intent: List a company's datasets
    question: What datasets does my company own?
  - id: fetch_api_v1_dataset__provider___name___get
    intent: Get a dataset
    question: What is the schema of a dataset?
  - id: create_api_v1_dataset__provider___name___post
    intent: Create a dataset
    question: How do I create a new dataset with a schema?
  - id: update_api_v1_dataset__provider___name___patch
    intent: Update a dataset
    question: Can I change a dataset's schema or plottable flag?
  - id: delete_api_v1_dataset__provider___name___delete
    intent: Delete a dataset
    question: How do I delete a dataset?
  - id: fetch_index_api_v1_dataset__provider___dataset__index__index___get
    intent: Get an index on a dataset
    question: What fields does a dataset index cover?
  - id: delete_index_api_v1_dataset__provider___dataset__index__index___delete
    intent: Delete an index from a dataset
    question: How do I drop an index from a dataset?
  phrasing_ops: 12
  slug: corva-ai-datasets-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The DatasetTypes API from Corva AI — 2 operation(s) for datasettypes.
  name: Corva AI Dataset Types API
  phrasing_intents:
  - id: getV2DatasetTypes
    intent: List dataset types
    question: Which dataset types are available for my data apps?
  - id: getV2DatsetTypesById
    intent: Get a dataset type
    question: How do I look up one dataset type by ID?
  - id: patchV2DatsetTypesById
    intent: Update a dataset type
    question: Can I change the introduction text of a dataset type?
  phrasing_ops: 3
  slug: corva-ai-datasettypes-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The Documents API from Corva AI — 4 operation(s) for documents.
  name: Corva AI Documents API
  phrasing_intents:
  - id: getV2Documents
    intent: List documents
    question: Which documents are stored in Corva?
  - id: postV2Documents
    intent: Create a document
    question: How do I create a new document?
  - id: getV2DocumentsById
    intent: Get a document
    question: What is in a specific document?
  - id: patchV2DocumentsById
    intent: Update a document
    question: Can I edit an existing document?
  - id: deleteV2DocumentsById
    intent: Delete a document
    question: How do I delete a document?
  - id: getV2DocumentsByDocumentIdDocumentSections
    intent: List sections of a document
    question: What sections make up a document?
  - id: postV2DocumentsByDocumentIdDocumentSections
    intent: Add a section to a document
    question: How do I add a section to a document?
  - id: getV2DocumentsByDocumentIdDocumentSectionsById
    intent: Get a document section
    question: What is in one section of a document?
  phrasing_ops: 10
  slug: corva-ai-documents-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The EdrProviders API from Corva AI — 3 operation(s) for edrproviders.
  name: Corva AI Edr Providers API
  phrasing_intents:
  - id: getV2EdrProviders
    intent: List EDR data providers
    question: Which EDR data providers are configured in Corva?
  - id: postV2EdrProviders
    intent: Create an EDR data provider
    question: How do I add a new EDR data provider?
  - id: getV2EdrProvidersById
    intent: Get an EDR data provider
    question: What are the details of one EDR provider?
  - id: patchV2EdrProvidersById
    intent: Update an EDR data provider
    question: Can I change the settings of an existing EDR provider?
  - id: deleteV2EdrProvidersById
    intent: Delete an EDR data provider
    question: How do I remove an EDR data provider?
  - id: postV2EdrProvidersByIdTestConnection
    intent: Test an EDR provider's connection
    question: How do I check that an EDR provider can still connect?
  phrasing_ops: 6
  slug: corva-ai-edrproviders-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The Event API from Corva AI — 1 operation(s) for event.
  name: Corva AI Event API
  phrasing_intents:
  - id: postV2EventsPublish
    intent: Publish an event to the event bus
    question: How do I publish an event into Corva's event bus?
  phrasing_ops: 1
  slug: corva-ai-event-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: Manage Feed
  name: Corva AI Feed API
  phrasing_intents:
  - id: getV2Activities
    intent: List activities
    question: Which activities were recorded on a rig between two dates?
  - id: postV2Activities
    intent: Create an activity
    question: How do I log a new activity on the platform?
  - id: getV2ActivitiesById
    intent: Show an activity
    question: What details are stored for one activity?
  - id: patchV2ActivitiesById
    intent: Update an activity
    question: Can I edit an existing activity?
  - id: deleteV2ActivitiesById
    intent: Delete an activity
    question: How do I remove an activity I logged by mistake?
  phrasing_ops: 5
  slug: corva-ai-feed-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: Manage file uploads and downloads
  name: Corva AI Files API
  phrasing_intents:
  - id: postV1File
    intent: Upload a file as form data
    question: Can I upload a file as form data instead of by S3 key?
  - id: putV1File
    intent: Upload a file by S3 key
    question: How do I upload a file to Corva using its S3 key?
  - id: getV1FileSign
    intent: Get a signed URL for a file
    question: How do I get a signed URL to upload a file?
  - id: getV1FilePreview
    intent: Preview a file
    question: Can I preview a file in my browser before downloading it?
  - id: getV1FileDownload
    intent: Download a file
    question: How do I download a file by name?
  - id: getV1FileDownloadLink
    intent: Get a download URL for a file
    question: What URL can I share to let someone download a file?
  - id: deleteV1FileDelete
    intent: Delete a file
    question: How do I delete a file by name?
  - id: deleteV2Files
    intent: Delete a file by ID or name
    question: Can I delete a file by its ID instead of its name?
  phrasing_ops: 9
  slug: corva-ai-files-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The FracFleetContracts API from Corva AI — 2 operation(s) for fracfleetcontracts.
  name: Corva AI Frac Fleet Contracts API
  phrasing_intents:
  - id: getV2FracFleetsByFracFleetIdFracFleetContracts
    intent: List contracts for a frac fleet
    question: What contracts are on a frac fleet?
  - id: postV2FracFleetsByFracFleetIdFracFleetContracts
    intent: Create a contract for a frac fleet
    question: How do I add a contract to a frac fleet?
  - id: getV2FracFleetsByFracFleetIdFracFleetContractsById
    intent: Get one contract on a frac fleet
    question: What are the details of one contract on a fleet?
  - id: patchV2FracFleetsByFracFleetIdFracFleetContractsById
    intent: Update a contract on a frac fleet
    question: How do I edit an existing contract on a fleet?
  - id: deleteV2FracFleetsByFracFleetIdFracFleetContractsById
    intent: Delete a contract from a frac fleet
    question: How do I remove a contract from a frac fleet?
  phrasing_ops: 5
  slug: corva-ai-fracfleetcontracts-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The Goals API from Corva AI — 2 operation(s) for goals.
  name: Corva AI Goals API
  phrasing_intents:
  - id: getV2Goals
    intent: List company goals
    question: What production goals does my company have?
  - id: postV2Goals
    intent: Create a goal
    question: How do I create a new goal?
  - id: patchV2GoalsById
    intent: Update a goal
    question: Can I edit an existing goal?
  - id: deleteV2GoalsById
    intent: Delete a goal
    question: How do I delete a goal I no longer need?
  phrasing_ops: 4
  slug: corva-ai-goals-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The InterventionUnitEvents API from Corva AI — 3 operation(s) for interventionunitevents.
  name: Corva AI Intervention Unit Events API
  phrasing_intents:
  - id: getV2InterventionUnitEvents
    intent: List intervention unit events on a well
    question: What intervention unit events happened on a well?
  - id: postV2WellsByWellIdInterventionUnitEvents
    intent: Record an intervention unit event
    question: How do I record that an intervention unit was set on a well?
  - id: patchV2InterventionUnitEventsById
    intent: Update an intervention unit event
    question: Can I change the start or release time of an intervention unit event?
  - id: deleteV2InterventionUnitEventsById
    intent: Delete an intervention unit event
    question: Can I delete an intervention unit event?
  phrasing_ops: 4
  slug: corva-ai-interventionunitevents-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The InterventionUnitReruns API from Corva AI — 2 operation(s) for interventionunitreruns.
  name: Corva AI Intervention Unit Reruns API
  phrasing_intents:
  - id: getV2InterventionUnitReruns
    intent: List intervention unit reruns
    question: Which intervention unit reruns have been run for a given event?
  - id: postV2InterventionUnitReruns
    intent: Rerun an intervention unit
    question: How do I rerun an intervention unit on a different app stream?
  - id: getV2InterventionUnitRerunsById
    intent: Get an intervention unit rerun
    question: What status and details does one intervention unit rerun have?
  phrasing_ops: 3
  slug: corva-ai-interventionunitreruns-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The InterventionUnits API from Corva AI — 2 operation(s) for interventionunits.
  name: Corva AI Intervention Units API
  phrasing_intents:
  - id: getV2InterventionUnits
    intent: List intervention units
    question: Which intervention units exist in a program?
  - id: postV2InterventionUnits
    intent: Create an intervention unit
    question: How do I add a new intervention unit to a program?
  - id: patchV2InterventionUnitsById
    intent: Update an intervention unit
    question: Can I rename an existing intervention unit?
  - id: deleteV2InterventionUnitsById
    intent: Delete an intervention unit
    question: How do I remove an intervention unit?
  phrasing_ops: 4
  slug: corva-ai-interventionunits-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The legacy-data API from Corva AI — 4 operation(s) for legacy-data.
  name: Corva AI Legacy Data API
  phrasing_intents:
  - id: index_without_provider_api_legacy_v1_data_get
    intent: List legacy data across all providers
    question: Can I list all legacy data records regardless of provider?
  - id: index_without_dataset_api_legacy_v1_data__provider__get
    intent: List legacy data for one provider
    question: Which legacy data records exist for a single provider?
  - id: index_api_legacy_v1_data__provider___dataset__get
    intent: List legacy data for a dataset
    question: Can I list legacy data for one dataset?
  - id: show_api_legacy_v1_data__provider___dataset___id__get
    intent: Get one legacy data record
    question: Can I fetch a single legacy data record by id?
  - id: patch_api_legacy_v1_data__provider___dataset___id__patch
    intent: Update a legacy data record
    question: Can I partially update a legacy data record?
  - id: put_api_legacy_v1_data__provider___dataset___id__put
    intent: Replace a legacy data record
    question: Can I overwrite a legacy data record completely?
  phrasing_ops: 6
  slug: corva-ai-legacy-data-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: Message Producer for apps
  name: Corva AI Message Producer API
  phrasing_intents:
  - id: postMessageProducer
    intent: Produce messages for sent data
    question: How do I send a batch of messages to a data app?
  phrasing_ops: 1
  slug: corva-ai-messageproducer-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The Metrics API from Corva AI — 1 operation(s) for metrics.
  name: Corva AI Metrics API
  phrasing_intents:
  - id: metrics_metrics_get
    intent: Get Prometheus metrics
    question: Where can I scrape Prometheus metrics from?
  phrasing_ops: 1
  slug: corva-ai-metrics-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: Manage Notifications
  name: Corva AI Notifications API
  phrasing_intents:
  - id: getV1Notifications
    intent: List my notifications
    question: What notifications have I received?
  - id: postV1NotificationsAcknowledge
    intent: Acknowledge several notifications
    question: How do I acknowledge a batch of notifications at once?
  - id: postV1NotificationsAcknowledgeAll
    intent: Acknowledge all my notifications
    question: Can I clear every notification at once?
  - id: postV1NotificationsByIdAcknowledge
    intent: Acknowledge one notification
    question: How do I acknowledge a single notification?
  - id: getV1NotificationsById
    intent: Show a notification
    question: What does a specific notification say?
  - id: patchV1NotificationsById
    intent: Update a notification
    question: Can I edit a notification I already received?
  - id: getV1NotificationsCountUnread
    intent: Count my unread notifications
    question: How many notifications have I not read yet?
  phrasing_ops: 7
  slug: corva-ai-notifications-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The PackageReviews API from Corva AI — 2 operation(s) for packagereviews.
  name: Corva AI Package Reviews API
  phrasing_intents:
  - id: getV2PackageReviews
    intent: List package reviews
    question: Which packages have been reviewed in my Corva account?
  - id: postV2PackageReviews
    intent: Submit a package review
    question: How do I submit a review for a package?
  - id: getV2PackageReviewsById
    intent: Show a package review
    question: What are the details of one package review?
  - id: patchV2PackageReviewsById
    intent: Update a package review
    question: Can I edit a package review after submitting it?
  - id: deleteV2PackageReviewsById
    intent: Cancel a package review
    question: How do I cancel a package review I submitted?
  phrasing_ops: 5
  slug: corva-ai-packagereviews-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The PadFracFleets API from Corva AI — 2 operation(s) for padfracfleets.
  name: Corva AI Pad Frac Fleets API
  phrasing_intents:
  - id: getV2PadFracFleets
    intent: List pad and frac fleet relations
    question: Which pads are assigned to each frac fleet?
  - id: postV2PadFracFleets
    intent: Assign a pad to a frac fleet
    question: How do I assign a pad to a frac fleet?
  - id: patchV2PadFracFleetsById
    intent: Update a pad-frac fleet relation
    question: Can I change which pad is assigned to a frac fleet?
  - id: deleteV2PadFracFleetsById
    intent: Remove a pad-frac fleet relation
    question: Can I unassign a pad from a frac fleet?
  phrasing_ops: 4
  slug: corva-ai-padfracfleets-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The PartialWellRerunAppProgresses API from Corva AI — 2 operation(s) for partialwellrerunappprogresses.
  name: Corva AI Partial Well Rerun App Progresses API
  phrasing_intents:
  - id: getV2PartialRerunsByPartialRerunIdAppProgressesById
    intent: Get one app progress step of a partial rerun
    question: What is the status of a specific app progress step in a partial rerun?
  - id: patchV2PartialRerunsByPartialRerunIdAppProgressesById
    intent: Update a partial rerun app progress step
    question: How do I update the status of an app progress step in a partial rerun?
  - id: patchV2PartialRerunsByPartialRerunIdAppProgressesByIdRestart
    intent: Restart a partial rerun app progress step
    question: How do I restart a failed app progress step in a partial rerun?
  phrasing_ops: 3
  slug: corva-ai-partialwellrerunappprogresses-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The PartialWellReruns API from Corva AI — 11 operation(s) for partialwellreruns.
  name: Corva AI Partial Well Reruns API
  phrasing_intents:
  - id: getV2PartialReruns
    intent: List partial well reruns
    question: Which partial reruns have failed or are still running?
  - id: postV2PartialRerunsList
    intent: List partial reruns with a body
    question: Can I fetch partial reruns using a POST body instead of query parameters?
  - id: getV2PartialRerunsById
    intent: Get a partial well rerun
    question: What source and target wells does a partial rerun use?
  - id: patchV2PartialRerunsById
    intent: Update a partial well rerun
    question: Can I change the rerun settings of an existing partial rerun?
  - id: patchV2PartialRerunsByIdStartMerging
    intent: Start merging a partial rerun
    question: How do I kick off merging for a partial rerun that's ready?
  - id: patchV2PartialRerunsByIdResume
    intent: Resume a partial rerun
    question: Can I resume a partial rerun that stopped?
  - id: patchV2PartialRerunsByIdStop
    intent: Stop a partial rerun
    question: How do I stop a partial rerun that's running?
  - id: patchV2PartialRerunsByIdFail
    intent: Mark a partial rerun as failed
    question: Can I mark a partial rerun as failed?
  phrasing_ops: 13
  slug: corva-ai-partialwellreruns-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: Manage picklists, which are lists of options (usually key/value pairs)
  name: Corva AI Picklists API
  phrasing_intents:
  - id: getV2Picklists
    intent: List picklists
    question: Which picklists are available for my company?
  - id: postV2Picklists
    intent: Create a picklist
    question: How do I create a new picklist for my company?
  - id: getV2PicklistsByName
    intent: Show a picklist
    question: What options are in a specific picklist?
  - id: patchV2PicklistsByName
    intent: Update a picklist
    question: How do I change the options in an existing picklist?
  - id: postV2PicklistsByNameItems
    intent: Add an item to a picklist
    question: How do I add a new item to a picklist?
  - id: deleteV2PicklistsByNameItemsById
    intent: Delete a picklist item
    question: How do I remove an option from a picklist?
  phrasing_ops: 6
  slug: corva-ai-picklists-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The PlatformSubscriptions API from Corva AI — 6 operation(s) for platformsubscriptions.
  name: Corva AI Platform Subscriptions API
  phrasing_intents:
  - id: getV2PlatformSubscriptions
    intent: List platform subscriptions
    question: Which platform subscriptions are active for a company?
  - id: postV2PlatformSubscriptions
    intent: Create a platform subscription
    question: How do I create a platform subscription for a company?
  - id: getV2PlatformSubscriptionsByUuid
    intent: Show a platform subscription
    question: What are the details of one platform subscription?
  - id: patchV2PlatformSubscriptionsByUuid
    intent: Update a platform subscription
    question: Can I change the status of an existing platform subscription?
  - id: deleteV2PlatformSubscriptionsByUuid
    intent: Delete a platform subscription
    question: How do I delete a platform subscription?
  - id: postV2PlatformSubscriptionsByUuidCancel
    intent: Cancel a platform subscription
    question: How do I cancel a platform subscription?
  - id: postV2PlatformSubscriptionsByIdApprove
    intent: Approve a platform subscription
    question: How do I approve a pending platform subscription?
  - id: postV2PlatformSubscriptionsByIdDeny
    intent: Deny a platform subscription
    question: How do I deny a pending platform subscription?
  phrasing_ops: 9
  slug: corva-ai-platformsubscriptions-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The ProjectFiles API from Corva AI — 2 operation(s) for projectfiles.
  name: Corva AI Project Files API
  phrasing_intents:
  - id: getV2ProjectFoldersByProjectFolderIdProjectFiles
    intent: List files in a project folder
    question: Which files are stored in a project folder?
  - id: postV2ProjectFoldersByProjectFolderIdProjectFiles
    intent: Create a file in a project folder
    question: How do I upload a file into a project folder?
  - id: getV2ProjectFoldersByProjectFolderIdProjectFilesById
    intent: Get a file in a project folder
    question: How do I fetch one file from a project folder?
  - id: patchV2ProjectFoldersByProjectFolderIdProjectFilesById
    intent: Update a file in a project folder
    question: How do I rename or edit a file inside a folder?
  - id: deleteV2ProjectFoldersByProjectFolderIdProjectFilesById
    intent: Delete a file from a project folder
    question: How do I delete a file from a project folder?
  phrasing_ops: 5
  slug: corva-ai-projectfiles-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The ProjectFolders API from Corva AI — 2 operation(s) for projectfolders.
  name: Corva AI Project Folders API
  phrasing_intents:
  - id: getV2ProjectsByProjectIdProjectFolders
    intent: List folders in a project
    question: What folders exist in a project?
  - id: postV2ProjectsByProjectIdProjectFolders
    intent: Create a folder in a project
    question: How do I create a folder inside a project?
  - id: getV2ProjectsByProjectIdProjectFoldersById
    intent: Get a project folder
    question: What are the details of one folder in a project?
  - id: patchV2ProjectsByProjectIdProjectFoldersById
    intent: Update a project folder
    question: Can I rename or edit an existing folder in a project?
  - id: deleteV2ProjectsByProjectIdProjectFoldersById
    intent: Delete a project folder
    question: How do I delete a folder from a project?
  phrasing_ops: 5
  slug: corva-ai-projectfolders-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The Projects API from Corva AI — 2 operation(s) for projects.
  name: Corva AI Projects API
  phrasing_intents:
  - id: getV2Projects
    intent: List projects
    question: Which projects exist in my Corva account?
  - id: postV2Projects
    intent: Create a project
    question: How do I create a new project?
  - id: getV2ProjectsById
    intent: Show a project
    question: What are the details of one project?
  - id: patchV2ProjectsById
    intent: Update a project
    question: How do I rename or edit an existing project?
  - id: deleteV2ProjectsById
    intent: Delete a project
    question: How do I delete a project?
  - id: postV2ProjectsById
    intent: Clone a project
    question: How do I duplicate an existing project?
  phrasing_ops: 6
  slug: corva-ai-projects-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The ProvisioningSubscriptions API from Corva AI — 7 operation(s) for provisioningsubscriptions.
  name: Corva AI Provisioning Subscriptions API
  phrasing_intents:
  - id: getV2ProvisioningSubscriptions
    intent: List provisioning subscriptions
    question: Which provisioning subscriptions are waiting for approval?
  - id: postV2ProvisioningSubscriptions
    intent: Create a provisioning subscription
    question: How do I create a provisioning subscription for an asset?
  - id: getV2ProvisioningSubscriptionsByUuid
    intent: Show a provisioning subscription
    question: What is the status of a provisioning subscription?
  - id: patchV2ProvisioningSubscriptionsByUuid
    intent: Update a provisioning subscription
    question: Can I change the status of a provisioning subscription?
  - id: deleteV2ProvisioningSubscriptionsByUuid
    intent: Delete a provisioning subscription
    question: How do I delete a provisioning subscription?
  - id: postV2ProvisioningSubscriptionsByUuidCancel
    intent: Cancel a provisioning subscription
    question: How do I cancel a provisioning subscription?
  - id: postV2ProvisioningSubscriptionsByIdApprove
    intent: Approve a provisioning subscription
    question: How do I approve a provisioning subscription?
  - id: postV2ProvisioningSubscriptionsByIdDeny
    intent: Deny a provisioning subscription
    question: How do I deny a provisioning subscription?
  phrasing_ops: 10
  slug: corva-ai-provisioningsubscriptions-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The PurchaseSubscriptions API from Corva AI — 3 operation(s) for purchasesubscriptions.
  name: Corva AI Purchase Subscriptions API
  phrasing_intents:
  - id: getV2PurchaseSubscriptions
    intent: List purchase subscriptions
    question: Which purchase subscriptions does a company have?
  - id: postV2PurchaseSubscriptionsByUuidCancel
    intent: Cancel a purchase subscription
    question: How do I cancel a purchase subscription?
  - id: getV2PurchaseSubscriptionsByUuid
    intent: Show a purchase subscription
    question: What is the status of a purchase subscription?
  - id: patchV2PurchaseSubscriptionsByUuid
    intent: Update a purchase subscription
    question: How do I change a purchase subscription's status?
  phrasing_ops: 4
  slug: corva-ai-purchasesubscriptions-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The RevoltChat API from Corva AI — 1 operation(s) for revoltchat.
  name: Corva AI Revolt Chat API
  phrasing_intents:
  - id: postV2IntegrationRevoltChatSessions
    intent: Create or fetch a Revolt Chat session
    question: How do I start a chat session with Revolt for a pad?
  phrasing_ops: 1
  slug: corva-ai-revoltchat-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: Manage security policies, permissions, and groups
  name: Corva AI Security API
  phrasing_intents:
  - id: getV2CompaniesByCompanyIdAuthenticationSchemas
    intent: List a company's authentication schemas
    question: Which authentication schemas are available to my company?
  - id: getV2CompaniesByCompanyIdAuthenticationSchemasById
    intent: Show one authentication schema
    question: What does a specific authentication schema look like?
  - id: deleteV2CompaniesByCompanyIdAuthenticationSchemasById
    intent: Delete an authentication schema
    question: How do I remove a login schema from a company?
  - id: getV2CompaniesByCompanyIdCompanyDomains
    intent: List a company's domains
    question: Which company domains are configured for my company?
  - id: postV2CompaniesByCompanyIdCompanyDomains
    intent: Add a company domain
    question: How do I add a new domain to a company?
  - id: getV2CompaniesByCompanyIdCompanyDomainsById
    intent: Show one company domain
    question: What are the details of a single company domain?
  - id: patchV2CompaniesByCompanyIdCompanyDomainsById
    intent: Update a company domain
    question: Can I change the details of a company domain?
  - id: deleteV2CompaniesByCompanyIdCompanyDomainsById
    intent: Delete a company domain
    question: How do I remove a domain from a company?
  phrasing_ops: 43
  slug: corva-ai-security-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The SignedUrl API from Corva AI — 1 operation(s) for signedurl.
  name: Corva AI Signed URL API
  phrasing_intents:
  - id: getV2SignedUrl
    intent: Get a signed URL for an S3 file
    question: How do I download a file from Corva S3 storage with a signed URL?
  phrasing_ops: 1
  slug: corva-ai-signedurl-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The SubscriptionFeatures API from Corva AI — 2 operation(s) for subscriptionfeatures.
  name: Corva AI Subscription Features API
  phrasing_intents:
  - id: getV2SubscriptionFeatures
    intent: List subscription features
    question: Which subscription features are available in Corva?
  - id: getV2SubscriptionFeaturesById
    intent: Get one subscription feature
    question: What does a specific subscription feature include?
  phrasing_ops: 2
  slug: corva-ai-subscriptionfeatures-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: Trigger and check status for background tasks
  name: Corva AI Tasks API
  phrasing_intents:
  - id: postV2Tasks
    intent: Create a task for an asset
    question: How do I queue a new task for an asset?
  - id: getV2Tasks
    intent: List tasks for an asset and app
    question: Which tasks has a background app run on an asset?
  - id: getV2TasksById
    intent: Get a task
    question: What is the status of a specific task?
  - id: patchV2TasksById
    intent: Update a task's payload
    question: How do I change the payload of an existing task?
  - id: putV2TasksByIdByStatus
    intent: Set a task's status
    question: How do I mark a task as completed or failed?
  phrasing_ops: 5
  slug: corva-ai-tasks-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The Tiers API from Corva AI — 2 operation(s) for tiers.
  name: Corva AI Tiers API
  phrasing_intents:
  - id: getV2Tiers
    intent: List tiers
    question: What tiers are defined in Corva?
  - id: postV2Tiers
    intent: Create a tier
    question: How do I create a new tier?
  - id: getV2TiersById
    intent: Get a tier
    question: What are the details of a specific tier?
  - id: patchV2TiersById
    intent: Update a tier
    question: How do I change the details of an existing tier?
  - id: deleteV2TiersById
    intent: Delete a tier
    question: How do I delete a tier?
  phrasing_ops: 5
  slug: corva-ai-tiers-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: Customer tool order create/edit/submit and the specification definition registry
  name: Corva AI Tool Ordering API
  phrasing_intents:
  - id: getV2ToolOrderingOrders
    intent: List tool orders
    question: Which tool orders have been placed?
  - id: postV2ToolOrderingOrders
    intent: Create a tool order
    question: How do I order a new tool through the ordering API?
  - id: getV2ToolOrderingOrdersById
    intent: Get a tool order
    question: What are the details of a specific tool order?
  - id: patchV2ToolOrderingOrdersById
    intent: Update a draft tool order
    question: Can I edit a tool order draft before submitting it?
  - id: deleteV2ToolOrderingOrdersById
    intent: Delete a draft tool order
    question: How do I delete a tool order draft?
  - id: postV2ToolOrderingOrdersByIdSubmit
    intent: Submit a tool order
    question: How do I submit a tool order for processing?
  - id: postV2ToolOrderingOrdersByIdAcknowledge
    intent: Acknowledge a tool order (vendor)
    question: How does the vendor acknowledge a tool order?
  - id: postV2ToolOrderingOrdersByIdCancel
    intent: Cancel a tool order
    question: How do I cancel a tool order?
  phrasing_ops: 34
  slug: corva-ai-tool-ordering-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The TypeWells API from Corva AI — 2 operation(s) for typewells.
  name: Corva AI Type Wells API
  phrasing_intents:
  - id: getV2WellsByWellIdTypeWells
    intent: List a well's type wells
    question: Which type wells are attached to a primary well?
  - id: postV2WellsByWellIdTypeWells
    intent: Add a type well to a primary well
    question: How do I attach a type well to a primary well?
  - id: deleteV2WellsByWellIdTypeWellsById
    intent: Remove a type well from a primary well
    question: How do I detach a type well from a primary well?
  phrasing_ops: 3
  slug: corva-ai-typewells-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The Usage API from Corva AI — 2 operation(s) for usage.
  name: Corva AI Usage API
  phrasing_intents:
  - id: getV2Usage
    intent: List usage records
    question: How much compute time did my company use last month?
  - id: getV2UsageSummaries
    intent: Summarize usage
    question: What are the total usage totals for each segment?
  phrasing_ops: 2
  slug: corva-ai-usage-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: User, API key, and session management
  name: Corva AI Users API
  phrasing_intents:
  - id: getJwks
    intent: Get public keys for verifying JWT tokens
    question: Where can I get the public keys to verify RS256-signed JWT tokens?
  - id: postV1UserToken#1
    intent: Log in with email and password
    question: How do I authenticate a user with an email and password?
  - id: postV1UserToken#2
    intent: Log in with an Auth0 SSO token
    question: How do I authenticate a user who signed in through Auth0?
  - id: postV1UserToken#3
    intent: Log in with email, password and MFA
    question: How do I authenticate a user with multi-factor verification?
  - id: postV1UserToken#4
    intent: Refresh a JWT token with a refresh token
    question: How do I exchange a refresh token for a new JWT?
  - id: postV1SessionsVerificationRequest
    intent: Request a verification code
    question: How do I request a verification code for a user?
  - id: getV1SessionsSchemas
    intent: List authentication schemas
    question: Which login methods and connections are available for users?
  - id: getV2Users
    intent: List users
    question: Who are the users in the system?
  phrasing_ops: 31
  slug: corva-ai-users-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: Manage well plan checklists
  name: Corva AI Well Plan Checklists API
  phrasing_intents:
  - id: getV2WellPlanChecklists
    intent: List well plan checklists
    question: What checklists are set up for a well plan?
  - id: getV2WellPlanChecklistsById
    intent: Get a well plan checklist
    question: How do I view one well plan checklist?
  phrasing_ops: 2
  slug: corva-ai-well-plan-checklists-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The Well Planning Dashboards API from Corva AI — 5 operation(s) for well planning dashboards.
  name: Corva AI Well Planning Dashboards API
  phrasing_intents:
  - id: getV2WellPlanningDashboards
    intent: List well planning dashboards
    question: Which custom and default well planning dashboards exist for a well?
  - id: postV2WellPlanningDashboards
    intent: Create a custom planning dashboard for a well
    question: How do I create a custom dashboard for a well's planning view?
  - id: getV2WellPlanningDashboardsByIdOrSlug
    intent: Get a well planning dashboard
    question: How do I fetch a well planning dashboard by slug?
  - id: patchV2WellPlanningDashboardsByIdOrSlug
    intent: Update a well planning dashboard
    question: How do I rename a well planning dashboard?
  - id: deleteV2WellPlanningDashboardsByIdOrSlug
    intent: Delete a well planning dashboard
    question: How do I delete a well planning dashboard?
  - id: postV2WellPlanningDashboardsByWellPlanningDashboardIdOrSlugDashboardApps
    intent: Create one dashboard app on a planning dashboard
    question: How do I add a single app to a planning dashboard?
  - id: putV2WellPlanningDashboardsByWellPlanningDashboardIdOrSlugDashboardApps
    intent: Batch update dashboard apps on a planning dashboard
    question: Can I update several dashboard apps on a planning dashboard at once?
  - id: postV2WellPlanningDashboardsByWellPlanningDashboardIdOrSlugDashboardAppsBulkCreate
    intent: Bulk create dashboard apps on a planning dashboard
    question: Can I add many dashboard apps to a planning dashboard in one request?
  phrasing_ops: 11
  slug: corva-ai-well-planning-dashboards-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: Manage well plans
  name: Corva AI Well Plans API
  phrasing_intents:
  - id: getV2WellPlans
    intent: List well plans
    question: Which well plans exist for a well?
  - id: postV2WellPlans
    intent: Create a well plan
    question: How do I create a new well plan for a well?
  - id: postV2WellPlansCopy
    intent: Copy data between well plans
    question: Can I copy dashboards from one well plan into another?
  - id: getV2WellPlansById
    intent: Show a well plan
    question: What is in a particular well plan?
  - id: patchV2WellPlansById
    intent: Update a well plan
    question: Can I edit an existing well plan?
  - id: deleteV2WellPlansById
    intent: Delete a well plan
    question: How do I delete a well plan?
  phrasing_ops: 6
  slug: corva-ai-well-plans-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The WellCache API from Corva AI — 1 operation(s) for wellcache.
  name: Corva AI Well Cache API
  phrasing_intents:
  - id: getV1DataCorvaWellCache
    intent: List WellCache records
    question: Which wells have WellCache records for a company?
  phrasing_ops: 1
  slug: corva-ai-wellcache-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The WellDrilloutUnitRuns API from Corva AI — 2 operation(s) for welldrilloutunitruns.
  name: Corva AI Well Drillout Unit Runs API
  phrasing_intents:
  - id: getV2WellDrilloutUnitRuns
    intent: List drillout unit runs
    question: Which drillout unit runs have been recorded for a well?
  - id: getV2WellDrilloutUnitRunsById
    intent: Get a drillout unit run
    question: What are the details of one drillout unit run?
  phrasing_ops: 2
  slug: corva-ai-welldrilloutunitruns-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: WellView 3rd-Party integration
  name: Corva AI Well View API
  phrasing_intents:
  - id: postV2IntegrationWellviewResolve
    intent: Resolve WellView asset lookups
    question: How do I resolve WellView asset IDs from a list of lookups?
  - id: postV2IntegrationWellviewIngest
    intent: Send WellView data for processing
    question: How do I send WellView data into Corva for processing?
  - id: getV2IntegrationWellviewBha
    intent: Get WellView BHA and drillstring data
    question: Where can I get the drillstring and BHA data from WellView?
  - id: getV2IntegrationWellviewFrac
    intent: Get WellView fracking data
    question: Can I pull WellView fracking data for an asset?
  - id: getV2IntegrationWellviewFracStageDesign
    intent: Get WellView frac stage design data
    question: Where do I get the WellView frac stage design data?
  - id: getV2IntegrationWellviewFracStageSummary
    intent: Get WellView frac stage summary data
    question: Can I get WellView frac stage summary data for an asset?
  - id: getV2IntegrationWellviewFracStageSummaryCalculated
    intent: Get WellView calculated frac stage summary data
    question: Where do I get the WellView calculated frac stage summary data?
  - id: getV2IntegrationWellviewJobSettings
    intent: Get WellView job settings data
    question: Where can I get the WellView job settings data?
  phrasing_ops: 9
  slug: corva-ai-wellview-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The WorkflowRoles API from Corva AI — 1 operation(s) for workflowroles.
  name: Corva AI Workflow Roles API
  phrasing_intents:
  - id: getV2WorkflowRoles
    intent: List workflow roles
    question: Which roles are defined for workflows in Corva?
  phrasing_ops: 1
  slug: corva-ai-workflowroles-api
- baseURL: https://api.corva.ai
  baseurl_source: declared
  description: The Workflows API from Corva AI — 11 operation(s) for workflows.
  name: Corva AI Workflows API
  phrasing_intents:
  - id: getV2Workflows
    intent: List workflows
    question: Which workflows are available to me?
  - id: postV2Workflows
    intent: Create a workflow
    question: How do I create a new workflow?
  - id: getV2WorkflowsById
    intent: Get a workflow
    question: What are the details of one workflow?
  - id: patchV2WorkflowsById
    intent: Update a workflow
    question: Can I rename or edit an existing workflow?
  - id: deleteV2WorkflowsById
    intent: Delete a workflow
    question: How do I delete a workflow?
  - id: getV2ByWorkflowIdWorkflowContentBlocks
    intent: List a workflow's content blocks
    question: What content blocks make up a workflow?
  - id: postV2ByWorkflowIdWorkflowContentBlocks
    intent: Add a content block to a workflow
    question: How do I add a step to an existing workflow?
  - id: getV2ByWorkflowIdWorkflowContentBlocksById
    intent: Get a workflow content block
    question: What does one step of a workflow contain?
  phrasing_ops: 20
  slug: corva-ai-workflows-api
- baseURL: https://data.corva.ai
  baseurl_source: declared
  description: Alert definition management (V2)
  name: Corva AI Alert Definitions API
  phrasing_intents:
  - id: getV2AlertsDefinitions
    intent: List alert definitions
    question: Which alert definitions exist in my company?
  - id: postV2AlertsDefinitions
    intent: Create an alert definition
    question: How do I create a new alert definition?
  - id: getV2AlertsDefinitionsTemplatesByTemplateType
    intent: List alert definition templates
    question: What alert definition templates are available?
  - id: getV2AlertsDefinitionsById
    intent: Get an alert definition
    question: What filters and levels does a specific alert definition have?
  - id: patchV2AlertsDefinitionsById
    intent: Update an alert definition
    question: Can I change the filters on an existing alert definition?
  - id: deleteV2AlertsDefinitionsById
    intent: Delete an alert definition
    question: How do I delete an alert definition?
  - id: postV2AlertsDefinitionsByIdCopy
    intent: Copy an alert definition
    question: How do I make a copy of an alert definition?
  - id: postV2AlertsDefinitionsByIdApply
    intent: Apply a library template to an alert group
    question: How do I apply a library template to an alert group?
  phrasing_ops: 18
  slug: corva-ai-alert-definitions-api
- baseURL: https://data.corva.ai
  baseurl_source: declared
  description: Alert group management - team-scoped alert configurations
  name: Corva AI Alert Groups API
  phrasing_intents:
  - id: getV2AlertGroups
    intent: List alert groups
    question: Which alert groups are set up for alert routing?
  - id: postV2AlertGroups
    intent: Create an alert group
    question: How do I create a new alert group?
  - id: getV2AlertGroupsById
    intent: Get an alert group
    question: What are the settings of one alert group?
  - id: patchV2AlertGroupsById
    intent: Update an alert group
    question: Can I rename an existing alert group?
  - id: deleteV2AlertGroupsById
    intent: Delete an alert group
    question: How do I delete an alert group?
  - id: postV2AlertGroupsByIdMerge
    intent: Merge an alert group into another
    question: Can I merge a source alert group into a target group?
  - id: getV2AlertGroupsByAlertGroupIdAlertGroupUsers
    intent: List members of an alert group
    question: Who are the members of an alert group?
  - id: postV2AlertGroupsByAlertGroupIdAlertGroupUsers
    intent: Add a member to an alert group
    question: How do I add a user to an alert group?
  phrasing_ops: 23
  slug: corva-ai-alert-groups-api
- baseURL: https://data.corva.ai
  baseurl_source: declared
  description: Alert status workflow definitions (global and company-specific)
  name: Corva AI Alert Workflows API
  phrasing_intents:
  - id: getV1AlertWorkflows
    intent: List alert workflows (v1)
    question: Which alert workflows are set up in my company?
  - id: getV1AlertWorkflowsById
    intent: Get an alert workflow (v1)
    question: How do I view one alert workflow's details with the v1 API?
  - id: getV2AlertWorkflows
    intent: List alert workflows (v2)
    question: Can I page through alert workflows with the v2 API?
  - id: getV2AlertWorkflowsById
    intent: Get an alert workflow (v2)
    question: How do I fetch one alert workflow with the v2 API?
  phrasing_ops: 4
  slug: corva-ai-alert-workflows-api
- baseURL: https://data.corva.ai
  baseurl_source: declared
  description: The API Key API from Corva AI — 5 operation(s) for api key.
  name: Corva AI API Key API
  phrasing_intents:
  - id: postV2SubscriptionsToken
    intent: Create a 15-minute subscriptions token
    question: How do I get a short-lived token to subscribe to dataset streams?
  - id: getV2ApiKeysManagement
    intent: List API keys
    question: Which API keys do I have access to?
  - id: postV2ApiKeysManagement
    intent: Create an API key
    question: How do I create a new API key for my app?
  - id: getV2ApiKeysManagementById
    intent: Show an API key
    question: What permissions does a specific API key have?
  - id: patchV2ApiKeysManagementById
    intent: Update an API key
    question: Can I rename an existing API key?
  - id: deleteV2ApiKeysManagementById
    intent: Delete an API key
    question: How do I permanently revoke an API key?
  - id: postV2ApiKeysManagementByIdActivate
    intent: Approve and activate an API key
    question: How do I approve a pending API key?
  - id: postV2ApiKeysManagementByIdDeactivate
    intent: Deactivate an API key
    question: How do I temporarily disable an API key?
  phrasing_ops: 8
  slug: corva-ai-api-key-api
- baseURL: https://data.corva.ai
  baseurl_source: declared
  description: The Notification Policies API from Corva AI — 2 operation(s) for notification policies.
  name: Corva AI Notification Policies API
  phrasing_intents:
  - id: getV2NotificationPolicies
    intent: List notification policies
    question: Which notification policies are configured for my account?
  - id: postV2NotificationPolicies
    intent: Create a notification policy
    question: How do I create a new notification policy?
  - id: getV2NotificationPoliciesById
    intent: Get a notification policy
    question: What conditions and recipients does one notification policy have?
  - id: patchV2NotificationPoliciesById
    intent: Update a notification policy
    question: Can I change the conditions of an existing notification policy?
  - id: deleteV2NotificationPoliciesById
    intent: Delete a notification policy
    question: How do I remove a notification policy?
  phrasing_ops: 5
  slug: corva-ai-notification-policies-api
- baseURL: https://data.corva.ai
  baseurl_source: declared
  description: The Product Subscriptions API from Corva AI — 5 operation(s) for product subscriptions.
  name: Corva AI Product Subscriptions API
  phrasing_intents:
  - id: getV2ProductSubscriptions
    intent: List product subscriptions
    question: Which product subscriptions are still pending approval?
  - id: postV2ProductSubscriptions
    intent: Create a product subscription
    question: How do I create a product subscription for a customer?
  - id: getV2ProductSubscriptionsByUuid
    intent: Show a product subscription
    question: What are the details of a product subscription?
  - id: patchV2ProductSubscriptionsByUuid
    intent: Update a product subscription
    question: Can I change the details of an existing product subscription?
  - id: deleteV2ProductSubscriptionsByUuid
    intent: Delete a product subscription
    question: How do I delete a product subscription?
  - id: postV2ProductSubscriptionsByUuidCancel
    intent: Cancel a product subscription
    question: How do I cancel a product subscription?
  - id: postV2ProductSubscriptionsByIdApprove
    intent: Approve a product subscription
    question: How do I approve a pending product subscription?
  - id: postV2ProductSubscriptionsByIdDeny
    intent: Deny a product subscription
    question: How do I deny a product subscription?
  phrasing_ops: 8
  slug: corva-ai-product-subscriptions-api
- baseURL: https://data.corva.ai
  baseurl_source: declared
  description: The Registered Models API from Corva AI — 1 operation(s) for registered models.
  name: Corva AI Registered Models API
  phrasing_intents:
  - id: getV2IntegrationRegisteredModels
    intent: List registered ML models
    question: Which machine learning models are registered in Corva for my company?
  phrasing_ops: 1
  slug: corva-ai-registered-models-api
- baseURL: https://data.corva.ai
  baseurl_source: declared
  description: The Search Suggestions API from Corva AI — 1 operation(s) for search suggestions.
  name: Corva AI Search Suggestions API
  phrasing_intents:
  - id: getV2SearchSuggestions
    intent: Suggest apps, workflows and articles
    question: What apps, workflows and articles match a keyword?
  phrasing_ops: 1
  slug: corva-ai-search-suggestions-api
- baseURL: https://data.corva.ai
  baseurl_source: declared
  description: Create and manage cron-based task schedules
  name: Corva AI Task Schedules API
  phrasing_intents:
  - id: getV2TaskSchedules
    intent: List scheduled tasks
    question: Which scheduled tasks are running in my company?
  - id: postV2TaskSchedules
    intent: Schedule a task app to run automatically
    question: How do I make a scheduled task run at specific times automatically?
  - id: getV2TaskSchedulesById
    intent: Get a scheduled task
    question: What are the details of one scheduled task?
  - id: patchV2TaskSchedulesById
    intent: Partially update a scheduled task
    question: Can I pause a scheduled task without deleting it?
  - id: putV2TaskSchedulesById
    intent: Replace a scheduled task
    question: Can I overwrite a scheduled task's settings entirely?
  - id: deleteV2TaskSchedulesById
    intent: Delete a scheduled task
    question: How do I remove a scheduled task?
  phrasing_ops: 6
  slug: corva-ai-task-schedules-api
artifact_total: 104
asyncapis:
- description: ''
  name: Corva Ai Event Surface
  slug: corva-ai-event-surface
common:
- group: commercial
  href: https://artifacts.apis.io/corva-ai/finops/corva-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/corva-ai-finops.yml
- group: other
  href: https://artifacts.apis.io/corva-ai/capabilities/corva-ai-capability-edges.yml
  title: Corva AI Business Capability Map
  type: CapabilityMap
  url: capabilities/corva-ai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/corva-ai/overlays/corva-ai-platform-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/corva-ai-platform-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/corva-ai/authentication/corva-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/corva-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/corva-ai/security/corva-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corva-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.corva.ai/
- group: other
  title: ''
  type: Platform
  url: https://www.corva.ai/platform
- group: other
  title: ''
  type: DevCenter
  url: https://www.corva.ai/platform/dev-center
- group: docs
  title: ''
  type: DevCenterDocs
  url: https://dc-docs.corva.ai/docs/intro
- group: operate
  title: ''
  type: Community
  url: https://community.corva.ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/corva-ai
- group: other
  title: ''
  type: Drilling
  url: https://www.corva.ai/energy/drilling
- group: other
  title: ''
  type: Completions
  url: https://www.corva.ai/energy/completions
- group: other
  title: ''
  type: Geoscience
  url: https://www.corva.ai/energy/geoscience
- group: other
  title: ''
  type: Sustainability
  url: https://www.corva.ai/energy/sustainability
- group: company
  title: ''
  type: Careers
  url: https://www.corva.ai/careers
- group: operate
  title: ''
  type: Contact
  url: https://www.corva.ai/contact
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/corvaai
- group: company
  title: ''
  type: Blog
  url: https://www.corva.ai/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/corva/
- group: company
  title: ''
  type: Newsroom
  url: https://www.corva.ai/company/insights
- group: docs
  title: ''
  type: Documentation
  url: https://dc-docs.corva.ai/docs/intro
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dc-docs.corva.ai/docs/intro
- group: docs
  title: ''
  type: APIReference
  url: https://dc-docs.corva.ai/docs/API/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://dc-docs.corva.ai/docs/API/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.corva.ai/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://community.corva.ai/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.corva.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.corva.ai/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.corva.ai/privacy-policy
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://www.corva.ai/acceptable-use-policy
- group: company
  title: ''
  type: About
  url: https://www.corva.ai/company/about-corva-real-time-energy-data-solutions
- group: build
  href: https://artifacts.apis.io/corva-ai/packages/corva-ai-packages.yml
  title: ''
  type: Packages
  url: packages/corva-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/corva-ai/packages/corva-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/corva-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/corva-ai/cli/corva-ai-cli.yml
  title: ''
  type: CLI
  url: cli/corva-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/corva-ai/components/corva-ai-components.yml
  title: ''
  type: Components
  url: components/corva-ai-components.yml
- group: design
  href: https://artifacts.apis.io/corva-ai/conventions/corva-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/corva-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/corva-ai/conformance/corva-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/corva-ai-conformance.yml
- group: auth
  href: https://artifacts.apis.io/corva-ai/conformance/corva-ai-conformance.yml
  title: ''
  type: Compliance
  url: conformance/corva-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/corva-ai/errors/corva-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/corva-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/corva-ai/lifecycle/corva-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/corva-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/corva-ai/data-model/corva-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/corva-ai-data-model.yml
- group: commercial
  href: https://artifacts.apis.io/corva-ai/plans/corva-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/corva-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/corva-ai/rate-limits/corva-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/corva-ai-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/corva-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/corva-ai/llms/corva-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corva-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/corva-ai/mcp/corva-ai-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/corva-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/corva-ai/asyncapi/corva-ai-event-surface.yml
  title: ''
  type: X-EventSurface
  url: asyncapi/corva-ai-event-surface.yml
- group: agent
  href: https://artifacts.apis.io/corva-ai/well-known/corva-ai-well-known.yml
  title: ''
  type: X-WellKnownProbe
  url: well-known/corva-ai-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/corva-ai/terms/corva-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/corva-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/corva-ai/privacy/corva-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/corva-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/corva-ai/eligibility/corva-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/corva-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/corva-ai/data-license/corva-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/corva-ai-data-license.yml
created: '2024-07-02'
description: 'Corva is a Houston-based AI software company providing a real-time drilling, completions, geoscience and sustainability analytics platform for upstream oil and gas. Corva ingests rig sensor and operational data and exposes it through TWO REST APIs on two hosts: the Platform API at api.corva.ai (wells, rigs, pads, programs, frac fleets, users, dashboards, alerts and apps; 513 paths and 771 operations described by a published Swagger 2.0 contract) and the Data API at data.corva.ai (time, depth, reference and timeseries dataset records, aggregations and permitted customer writes; described by a published OpenAPI 3.1 contract). Corva Dev Center is an SDK and app-hosting environment where customers build frontend, backend, scheduled, stream and task applications on Corva data, with a Python SDK, npm component libraries and a public app marketplace. Access is enterprise-only: there is no public pricing, no free tier and no self-serve signup, and API key creation is not enabled by
  default for most customer users.'
finops:
- has_sources: true
  method: derived
  name: Corva AI Finops
  primary_unit: ''
  service_category: ''
  slug: corva-ai-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/corva-ai.png
layout: provider
modified: '2026-09-05'
name: Corva AI
nav: Providers
network: true
overview: 'Corva AI publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 94 APIs, including Corva Data API, Ability Check API, Alert RBAC API, and 91 more. Tagged areas include Artificial Intelligence, Analytics, Completions, Custom Apps, and Data API.


  The Corva AI catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Corva AI''s developer surface includes authentication, engineering blog, documentation, API reference, getting-started guide, support, CLI, and 46 more developer resources.'
plans:
- name: Corva AI Plans Pricing
  plan_count: 0
  slug: corva-ai-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 3
  name: Corva AI Rate Limits
  slug: corva-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Corva AI API Rules
  rule_count: 60
  severity_counts:
    error: 28
    hint: 0
    info: 4
    warn: 28
  slug: corva-ai-rules
score:
  band: strong
  composite: 58.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 13.2
      score: 19.4
      weight: 0.15
    - against: peer mean
      contribution: 5.4
      facet: upsert
      mean: 7.06
      score: 61.1
      weight: 0.1
    base: 51.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.02
  coverage:
    artifact_dirs: 38
    catalog_earned: 48.5
    catalog_earned_first_party: 12.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 18.2
    contract_quality: 59.2
    developer_ergonomics: 73.8
    discoverability: 58.9
    operational_transparency: 52.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 58.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 93
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 19.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 61.1
screenshot: https://apis.io/screenshots/corva-ai/corva-ai-2026-06-20T175049.png
security:
- kind: authentication
  name: Corva AI Authentication
  slug: corva-ai-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Corva AI Domain Security
  slug: corva-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: corva-export-time-series
  slug: corva-ai-export-time-series
  url: https://artifacts.apis.io/corva-ai/skills/corva-ai-export-time-series.md
- name: corva-find-well-and-read-data
  slug: corva-ai-find-well-and-read-data
  url: https://artifacts.apis.io/corva-ai/skills/corva-ai-find-well-and-read-data.md
- name: corva-write-and-delete-safely
  slug: corva-ai-write-and-delete-safely
  url: https://artifacts.apis.io/corva-ai/skills/corva-ai-write-and-delete-safely.md
slug: corva-ai
tags:
- Artificial Intelligence
- Analytics
- Completions
- Custom Apps
- Data API
- Dev Center
- Drilling
- Energy
- Geoscience
- Oil and Gas
- Predictive Drilling
- Python SDK
- Real-Time
- Sensor Data
- Sustainability
website: https://www.corva.ai/
---
