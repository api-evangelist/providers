---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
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
    pagination_ratio: false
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
  score: 43.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 124
  human_in_the_loop: 3
  name: Logz.io Agentic Access
  operation_count: 205
  slug: logz-io-agentic-access
  summary_line: 205 operations · 124 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: Logz.io alerts use a Kibana search query to continuously scan your logs and alert you when a certain set of conditions is met. The simplest alerts can use a simple search query or a particular filter,
  name: Logz.io Alerts API
  phrasing_intents:
  - id: getAllAlerts
    intent: List all alerts in the account
    question: Which alerts are configured across my whole account?
  - id: createAlert
    intent: Create a new alert
    question: How do I set up a new alert that watches my logs?
  - id: getAlert
    intent: Get an alert by ID
    question: What are the settings of one specific alert?
  - id: updateAlert
    intent: Update an existing alert
    question: How do I change the search criteria of an alert I already have?
  - id: deleteAlert
    intent: Delete an alert
    question: How do I permanently remove an alert?
  - id: enableAlert
    intent: Enable an alert
    question: How do I turn an alert back on after disabling it?
  - id: disableAlert
    intent: Disable an alert
    question: How do I pause an alert without deleting it?
  - id: TriggeredAlerts
    intent: List triggered alerts
    question: Which alerts have actually fired recently?
  phrasing_ops: 8
  slug: logz-io-alerts-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: You can archive logs to an AWS S3 bucket or Azure Blob Storage. Archiving gives you the option to restore logs and query them after they have expired from your time-based account. You can use the foll
  name: Logz.io Archive logs API
  phrasing_intents:
  - id: getSettingsForAccount
    intent: Get the account's archive settings
    question: What archiving settings are configured for my account?
  - id: createSettings
    intent: Set up archiving to S3 or Azure Blob
    question: How do I archive my logs to S3?
  - id: testSettings
    intent: Test archive settings
    question: Can I test my archive settings before enabling archiving?
  - id: getSettings
    intent: Get one archive settings record
    question: What storage type and credentials are in a specific archive settings record?
  - id: updateSettings
    intent: Update archive settings
    question: How do I switch my archive from S3 to Azure Blob Storage?
  - id: deleteSettings
    intent: Delete archive settings
    question: How do I stop archiving by deleting the settings?
  phrasing_ops: 6
  slug: logz-io-archive-logs-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Associated accounts API from Logz.io — 1 operation(s) for associated accounts.
  name: Logz.io Associated accounts API
  phrasing_intents:
  - id: getRelatedAccounts
    intent: List accounts derived from my account
    question: Which accounts were derived from the one my API token belongs to?
  phrasing_ops: 1
  slug: logz-io-associated-accounts-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: Before you can use Authentication Groups API, Logz.io support will need to enable [SSO](https://docs.logz.io/user-guide/users/single-sign-on/) for your account.
  name: Logz.io Authentication groups API
  phrasing_intents:
  - id: getAuthGroups
    intent: List authentication groups
    question: Which authentication groups exist in my account?
  - id: setAuthGroups
    intent: Create or update authentication groups
    question: How do I create or update the groups users are assigned to?
  phrasing_ops: 2
  slug: logz-io-authentication-groups-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: Establish a connection to ship logs to the Logz.io observability platform via an S3 bucket. Supports CloudTrail logs.
  name: Logz.io Connect to CloudTrail API
  phrasing_intents:
  - id: getAccountCloudTrails
    intent: List connected CloudTrail resources
    question: Which AWS CloudTrail buckets am I shipping logs from?
  - id: createCloudTrail
    intent: Connect a CloudTrail bucket
    question: How do I ship my CloudTrail logs into Logz.io?
  - id: getCloudTrail
    intent: Get a CloudTrail connector
    question: What bucket and prefix does one CloudTrail connector use?
  - id: updateCloudTrail
    intent: Update a CloudTrail connector
    question: Can I change the S3 bucket a CloudTrail connector ships to?
  - id: deleteCloudTrail
    intent: Delete a CloudTrail connector
    question: How do I stop CloudTrail from shipping logs to Logz.io?
  phrasing_ops: 5
  slug: logz-io-connect-to-cloudtrail-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: Establish a connection for the Logz.io fetcher to fetch logs to the Logz.io observability platform via an S3 bucket. Supports ELB, S3 Access, CloudFront, VPC Flow logs. If you're looking to fetch Clou
  name: Logz.io Connect to S3 Buckets API
  phrasing_intents:
  - id: getS3Buckets
    intent: List S3 buckets connected to my account
    question: Which AWS S3 buckets are connected to my Logz.io account?
  - id: createBuckets
    intent: Connect an S3 bucket for log shipping
    question: How do I ship logs from an AWS S3 bucket into Logz.io?
  - id: getS3Bucket
    intent: Get an S3 bucket connector
    question: What are the connection settings of one S3 bucket connector?
  - id: updateBucket
    intent: Update an S3 bucket connector
    question: How do I change the prefix or logs type of an existing S3 connector?
  - id: deleteBucket
    intent: Delete an S3 bucket connector
    question: How do I stop logs from an AWS S3 bucket from shipping into Logz.io?
  - id: getAWSAssumeRoleDetails
    intent: Get IAM role details for S3 connectors
    question: What account information do I need to create an IAM role for S3 log shipping?
  phrasing_ops: 6
  slug: logz-io-connect-to-s3-buckets-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Dashboards create new API from Logz.io — 1 operation(s) for dashboards create new.
  name: Logz.io Dashboards create new API
  phrasing_intents:
  - id: postPersesPublicApiV1ProjectsByFolderIdDashboards
    intent: Create a dashboard in a folder
    question: How do I create a new dashboard inside a Perses folder?
  phrasing_ops: 1
  slug: logz-io-dashboards-create-new-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Dashboards create new folder API from Logz.io — 1 operation(s) for dashboards create new folder.
  name: Logz.io Dashboards create new folder API
  phrasing_intents:
  - id: postPersesPublicApiV1Projects
    intent: Create a dashboards folder
    question: How do I create a folder to organize my dashboards?
  phrasing_ops: 1
  slug: logz-io-dashboards-create-new-folder-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Dashboards delete API from Logz.io — 1 operation(s) for dashboards delete.
  name: Logz.io Dashboards delete API
  phrasing_intents:
  - id: deletePersesPublicApiV1ProjectsByFolderIdDashboardsByUid1
    intent: Delete a Perses dashboard
    question: How do I delete a Perses dashboard by its UID?
  phrasing_ops: 1
  slug: logz-io-dashboards-delete-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Dashboards delete folder API from Logz.io — 1 operation(s) for dashboards delete folder.
  name: Logz.io Dashboards delete folder API
  phrasing_intents:
  - id: deletePersesPublicApiV1ProjectsByFolderId
    intent: Delete a Perses dashboard folder
    question: How do I delete a Perses dashboard folder by its ID?
  phrasing_ops: 1
  slug: logz-io-dashboards-delete-folder-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Dashboards get all API from Logz.io — 1 operation(s) for dashboards get all.
  name: Logz.io Dashboards get all API
  phrasing_intents:
  - id: getPersesPublicApiV1Dashboards
    intent: List all dashboards
    question: Which dashboards are available in Perses?
  phrasing_ops: 1
  slug: logz-io-dashboards-get-all-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Dashboards get all folders API from Logz.io — 1 operation(s) for dashboards get all folders.
  name: Logz.io Dashboards get all folders API
  phrasing_intents:
  - id: getPersesPublicApiV1Projects
    intent: List dashboard folders
    question: Which dashboard folders exist in Perses?
  phrasing_ops: 1
  slug: logz-io-dashboards-get-all-folders-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Dashboards get all global data sources API from Logz.io — 1 operation(s) for dashboards get all global data sources.
  name: Logz.io Dashboards get all global data sources API
  phrasing_intents:
  - id: getPersesPublicApiV1Globaldatasources
    intent: List global data sources
    question: Which global data sources are available across my account?
  phrasing_ops: 1
  slug: logz-io-dashboards-get-all-global-data-sources-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Dashboards get by ID API from Logz.io — 1 operation(s) for dashboards get by id.
  name: Logz.io Dashboards get by ID API
  phrasing_intents:
  - id: getPersesPublicApiV1ProjectsByFolderIdDashboardsByUid
    intent: Get a dashboard by its ID
    question: How do I fetch a Perses dashboard when I know its ID?
  phrasing_ops: 1
  slug: logz-io-dashboards-get-by-id-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Dashboards get by user API from Logz.io — 1 operation(s) for dashboards get by user.
  name: Logz.io Dashboards get by user API
  phrasing_intents:
  - id: getPersesPublicApiV1DashboardsUsers
    intent: List dashboards created by a user
    question: Which dashboards has a particular user created?
  phrasing_ops: 1
  slug: logz-io-dashboards-get-by-user-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Dashboards get folder by name API from Logz.io — 1 operation(s) for dashboards get folder by name.
  name: Logz.io Dashboards get folder by name API
  phrasing_intents:
  - id: getPersesPublicApiV1ProjectsByName
    intent: Get a dashboard folder by name
    question: How do I find a Perses dashboard folder by its name?
  phrasing_ops: 1
  slug: logz-io-dashboards-get-folder-by-name-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Dashboards move API from Logz.io — 1 operation(s) for dashboards move.
  name: Logz.io Dashboards move API
  phrasing_intents:
  - id: postPersesPublicApiV1DashboardsMove
    intent: Move a dashboard to another folder
    question: How do I move a dashboard into a different folder?
  phrasing_ops: 1
  slug: logz-io-dashboards-move-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Dashboards rename folder API from Logz.io — 1 operation(s) for dashboards rename folder.
  name: Logz.io Dashboards rename folder API
  phrasing_intents:
  - id: putPersesPublicApiV1ProjectsByFolderIdRename
    intent: Rename a dashboard folder
    question: How do I rename a dashboard folder?
  phrasing_ops: 1
  slug: logz-io-dashboards-rename-folder-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Dashboards search folder API from Logz.io — 1 operation(s) for dashboards search folder.
  name: Logz.io Dashboards search folder API
  phrasing_intents:
  - id: getPersesPublicApiV1ProjectsSearch
    intent: Search dashboard folders
    question: How do I find a dashboard folder by name?
  phrasing_ops: 1
  slug: logz-io-dashboards-search-folder-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Dashboards update API from Logz.io — 1 operation(s) for dashboards update.
  name: Logz.io Dashboards update API
  phrasing_intents:
  - id: putPersesPublicApiV1ProjectsByFolderIdDashboardsByUid
    intent: Update a dashboard
    question: How do I rename a Perses dashboard?
  phrasing_ops: 1
  slug: logz-io-dashboards-update-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Dashboards update folder API from Logz.io — 1 operation(s) for dashboards update folder.
  name: Logz.io Dashboards update folder API
  phrasing_intents:
  - id: putPersesPublicApiV1Projects{name}1
    intent: Update a dashboard folder
    question: How do I rename an existing dashboard folder?
  phrasing_ops: 1
  slug: logz-io-dashboards-update-folder-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Delete object API API from Logz.io — 1 operation(s) for delete object api.
  name: Logz.io Delete object API
  phrasing_intents:
  - id: deleteV1OsdSavedObjectsByObjectTypeByObjectId
    intent: Remove a saved object
    question: How do I delete a saved search, visualization or dashboard?
  phrasing_ops: 1
  slug: logz-io-delete-object-api-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: Send deployment logs by API to automatically correlate exceptions with service deployments directly in your Logz.io Exceptions tab.
  name: Logz.io Deployments API
  phrasing_intents:
  - id: createMarkers
    intent: Add deployment markers to Exception graphs
    question: How do I mark a service deployment on Exception graphs?
  phrasing_ops: 1
  slug: logz-io-deployments-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: 'Drop filters provide a solution for filtering out logs before they are indexed in your account to help lower costs and reduce account volume. Drop filters evaluate logs for exact field:value matches. '
  name: Logz.io Drop filters API
  phrasing_intents:
  - id: getAllForAccount
    intent: List drop filters
    question: Which log drop filters are configured on my account?
  - id: activate
    intent: Activate a drop filter
    question: How do I turn on a drop filter I already created?
  - id: deactivate
    intent: Deactivate a drop filter
    question: How do I stop a drop filter from dropping logs?
  - id: delete
    intent: Delete a drop filter
    question: How do I permanently remove a drop filter?
  - id: create
    intent: Create and activate a drop filter
    question: How do I drop logs that match certain conditions?
  phrasing_ops: 5
  slug: logz-io-drop-filters-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Grafana alerting provisioning API from Logz.io — 2 operation(s) for grafana alerting provisioning.
  name: Logz.io Grafana alerting provisioning API
  phrasing_intents:
  - id: getAlertRules
    intent: List all alert rules
    question: Which alert rules are configured in my Grafana on Logz.io?
  - id: AlertRules
    intent: Create an alert rule
    question: How do I create a new alert rule for a dashboard?
  - id: getAlertRulesByUID
    intent: Get an alert rule by UID
    question: What condition and labels does a specific alert rule have?
  - id: putAlertRulesByUID
    intent: Update an alert rule by UID
    question: How do I change the condition of an existing alert rule?
  phrasing_ops: 4
  slug: logz-io-grafana-alerting-provisioning-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Grafana annotations API from Logz.io — 5 operation(s) for grafana annotations.
  name: Logz.io Grafana annotations API
  phrasing_intents:
  - id: deleteAlertRulesByUID
    intent: Delete a Grafana alert rule by UID
    question: How do I delete a Grafana alert rule provisioned by Logz.io?
  - id: getAnnotations
    intent: Search Grafana annotations
    question: How do I find Grafana annotations for a dashboard panel?
  - id: createAnnotations
    intent: Create a Grafana annotation
    question: How do I add a note to a Grafana dashboard?
  - id: createAnnotationsGraphite
    intent: Create a Graphite-format annotation
    question: How do I send a Graphite-compatible event annotation?
  - id: updateAnnotations
    intent: Replace a Grafana annotation
    question: How do I overwrite a Grafana annotation's text and time?
  - id: patchAnnotations
    intent: Patch a Grafana annotation
    question: How do I change just the text or tags of an annotation?
  - id: deleteAnnotations
    intent: Delete a Grafana annotation by id
    question: How do I delete a Grafana annotation?
  - id: getAnnotationsTags
    intent: List tags used in annotations
    question: Which tags have been used in Grafana annotations?
  phrasing_ops: 8
  slug: logz-io-grafana-annotations-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Grafana contact points API from Logz.io — 3 operation(s) for grafana contact points.
  name: Logz.io Grafana contact points API
  phrasing_intents:
  - id: RouteGetContactpoints
    intent: List Grafana contact points
    question: Which receivers and contact points are configured in my Grafana Cloud alerting?
  - id: RoutePostContactpoints
    intent: Create a Grafana contact point
    question: How do I add a new receiver, like email or Slack, to Grafana Cloud alerting?
  - id: RouteDeleteContactpoints
    intent: Delete a Grafana contact point
    question: How do I remove a contact point from Grafana provisioning?
  - id: RouteUpdateContactpoints
    intent: Update a Grafana contact point
    question: Can I change the settings of an existing contact point?
  - id: RouteResetPolicyTree
    intent: Clear the Grafana notification policy tree
    question: How do I clear all notification routes and receivers?
  - id: RouteGetPolicyTree
    intent: Get the Grafana notification policy tree
    question: What does my Grafana Cloud notification policy tree look like?
  - id: RouteSetPolicyTree
    intent: Set the Grafana notification policy tree
    question: How do I replace my Grafana Cloud notification policy tree?
  phrasing_ops: 7
  slug: logz-io-grafana-contact-points-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Grafana dashboard search API from Logz.io — 1 operation(s) for grafana dashboard search.
  name: Logz.io Grafana dashboard search API
  phrasing_intents:
  - id: searchDashboard
    intent: Search Grafana folders and dashboards
    question: How do I find a Grafana dashboard by name?
  phrasing_ops: 1
  slug: logz-io-grafana-dashboard-search-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Grafana dashboards API from Logz.io — 8 operation(s) for grafana dashboards.
  name: Logz.io Grafana dashboards API
  phrasing_intents:
  - id: createDashboard
    intent: Create or update a Grafana dashboard
    question: How do I import a Grafana dashboard into Logz.io?
  - id: getDashboarById
    intent: Get a Grafana dashboard by UID
    question: What does a specific Grafana dashboard contain?
  - id: deleteDashboarById
    intent: Delete a Grafana dashboard by UID
    question: How do I remove a Grafana dashboard?
  - id: getHomeDashboard
    intent: Get the home dashboard
    question: What is the home dashboard of my Grafana instance?
  - id: getDashboardTags
    intent: List tags of all dashboards
    question: What tags are used across my Grafana dashboards?
  - id: getAllDashboardVersions
    intent: List all versions of a dashboard
    question: What versions exist for a Grafana dashboard?
  - id: getDashboardVersion
    intent: Get one version of a dashboard
    question: How do I fetch a specific version of a dashboard?
  - id: restoreDashboard
    intent: Restore a dashboard to a version
    question: How do I roll back a Grafana dashboard to an earlier version?
  phrasing_ops: 9
  slug: logz-io-grafana-dashboards-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Grafana data source API from Logz.io — 2 operation(s) for grafana data source.
  name: Logz.io Grafana data source API
  phrasing_intents:
  - id: getAllDatasources
    intent: List Grafana data sources across accounts
    question: Which Grafana data sources are configured across all my accounts?
  - id: getDatasourceByAccount
    intent: Get a Grafana data source for one account
    question: What Grafana data source is configured for a specific metric account?
  phrasing_ops: 2
  slug: logz-io-grafana-data-source-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Grafana Folders API from Logz.io — 2 operation(s) for grafana folders.
  name: Logz.io Grafana Folders API
  phrasing_intents:
  - id: getAllFolders
    intent: List Grafana folders
    question: Which Grafana folders can I see in Logz.io?
  - id: createNewGrafanaFolder
    intent: Create a Grafana folder
    question: How do I create a new folder in Grafana through Logz.io?
  - id: getGrafanaFolderByUid
    intent: Get a Grafana folder by UID
    question: What is the title of a Grafana folder?
  - id: updateGrafanaFolderByUid
    intent: Rename a Grafana folder
    question: How do I rename a Grafana folder?
  - id: deleteGrafanaFolderByUid
    intent: Delete a Grafana folder
    question: How do I delete a Grafana folder?
  phrasing_ops: 5
  slug: logz-io-grafana-folders-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Grafana silence management API from Logz.io — 3 operation(s) for grafana silence management.
  name: Logz.io Grafana silence management API
  phrasing_intents:
  - id: getAllSilences
    intent: List silences suppressing alerts
    question: Which alerts are currently silenced in Grafana Alerting?
  - id: createNewSilence
    intent: Silence alerts for a period
    question: How do I silence alerts for a specific time window?
  - id: deleteSilence
    intent: Delete a silence
    question: How do I stop suppressing alerts for a silence?
  phrasing_ops: 3
  slug: logz-io-grafana-silence-management-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Grafana snapshots API from Logz.io — 4 operation(s) for grafana snapshots.
  name: Logz.io Grafana snapshots API
  phrasing_intents:
  - id: getGrafanaSnapshot
    intent: List Grafana dashboard snapshots
    question: Which Grafana dashboard snapshots have I saved?
  - id: postGrafanaSnapshot
    intent: Create a Grafana dashboard snapshot
    question: How do I share a Grafana dashboard as a snapshot?
  - id: getGrafanaSnapshotbyKey
    intent: Get a Grafana snapshot by key
    question: How do I open a Grafana snapshot I was given?
  - id: deleteGrafanaSnapshotbyKey
    intent: Delete a Grafana snapshot by key
    question: How do I delete a Grafana snapshot I no longer need?
  - id: deleteGrafanaSnapshotbyDeleteKey
    intent: Delete a Grafana snapshot by delete key
    question: How do I delete a snapshot using the delete key?
  phrasing_ops: 5
  slug: logz-io-grafana-snapshots-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Import or export Kibana objects API from Logz.io — 2 operation(s) for import or export kibana objects.
  name: Logz.io Import or export Kibana objects API
  phrasing_intents:
  - id: exportSavedObjects
    intent: Export Kibana objects
    question: How do I export my Kibana searches, visualizations or dashboards?
  - id: importSavedObjects
    intent: Import Kibana saved objects
    question: Can I import Kibana dashboards, searches and visualizations into Logz.io Kibana?
  phrasing_ops: 2
  slug: logz-io-import-or-export-kibana-objects-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: 'Logz.io monitors your logs for Insights to help you preempt issues and alert you of potential problems. There are two types of Insights: * LOGCEPTION - Application errors and exceptions identified in '
  name: Logz.io Insights API
  phrasing_intents:
  - id: getPublicInsights
    intent: List insights detected in logs
    question: Which insights has Logz.io detected in my logs over the last 6 months?
  phrasing_ops: 1
  slug: logz-io-insights-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Label Values API from Logz.io — 1 operation(s) for label values.
  name: Logz.io Label Values API
  phrasing_intents:
  - id: GetLabelValues
    intent: List values for a Prometheus label
    question: What values does a given label have across my Prometheus metrics?
  phrasing_ops: 1
  slug: logz-io-label-values-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Labels API from Logz.io — 1 operation(s) for labels.
  name: Logz.io Labels API
  phrasing_intents:
  - id: GetLabelNames
    intent: List label names via GET
    question: Which label names exist in my Prometheus metrics?
  - id: PostLabelNames
    intent: List label names via POST
    question: Can I POST label name selectors instead of using query parameters?
  phrasing_ops: 2
  slug: logz-io-labels-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Logz.io snapshots API from Logz.io — 2 operation(s) for logz.io snapshots.
  name: Logz.io Logz.io snapshots API
  phrasing_intents:
  - id: createSnapshot
    intent: Share a Kibana visualization as a snapshot
    question: How do I email a Kibana dashboard to a colleague as a snapshot?
  - id: getSnapshot
    intent: Get a snapshot's status and image URL
    question: Has my snapshot finished processing and where is its image?
  phrasing_ops: 2
  slug: logz-io-logz-io-snapshots-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Lookup lists API from Logz.io — 7 operation(s) for lookup lists.
  name: Logz.io Lookup lists API
  phrasing_intents:
  - id: createLookupList
    intent: Create a lookup list
    question: How do I create a list of values to match against in a lookup?
  - id: searchLookupLists
    intent: Search lookup lists
    question: Which lookup lists do I have in Logz.io?
  - id: getLookupList
    intent: Get a lookup list
    question: What are the details of one lookup list?
  - id: updateLookupList
    intent: Update a lookup list
    question: Can I rename an existing lookup list?
  - id: deleteLookupList
    intent: Delete a lookup list
    question: How do I delete a lookup list I no longer use?
  - id: createLookupListElement
    intent: Add one element to a lookup list
    question: How do I add a single IP address to a lookup list?
  - id: searchLookupListElements
    intent: Search elements in a lookup list
    question: Which values are in a particular lookup list?
  - id: getLookupListElement
    intent: Get one element from a lookup list
    question: What value and comment does a specific lookup element have?
  phrasing_ops: 11
  slug: logz-io-lookup-lists-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: You can manage API tokens for sub accounts.
  name: Logz.io Manage API tokens API
  phrasing_intents:
  - id: CreateApiTokenRequest
    intent: Create an API token for a sub account
    question: How do I generate a new API token for a sub account?
  phrasing_ops: 1
  slug: logz-io-manage-api-tokens-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: Use these API endpoints to create, update, retrieve, or delete log shipping tokens.
  name: Logz.io Manage log shipping tokens API
  phrasing_intents:
  - id: createNewLogShippingToken
    intent: Create a log shipping token
    question: How do I create a token for sending logs from my servers?
  - id: getLogShippingTokenById
    intent: Get a log shipping token
    question: What are the details of one log shipping token?
  - id: updateLogShippingToken
    intent: Enable, disable or rename a log shipping token
    question: How do I disable a log shipping token I no longer use?
  - id: deleteLogShippingToken
    intent: Delete a log shipping token
    question: How do I delete a log shipping token?
  - id: getLogShippingTokensLimits
    intent: Check how many log shipping tokens I can create
    question: How many log shipping tokens can my account still create?
  - id: searchLogShippingTokens
    intent: Search log shipping tokens
    question: Which log shipping tokens match a name or status?
  phrasing_ops: 6
  slug: logz-io-manage-log-shipping-tokens-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Manage metrics account API from Logz.io — 2 operation(s) for manage metrics account.
  name: Logz.io Manage metrics account API
  phrasing_intents:
  - id: postV1AccountManagementMetricsAccounts
    intent: Create a metrics account
    question: How do I create a new metrics account for a customer?
  - id: getV1AccountManagementMetricsAccounts
    intent: List metrics accounts
    question: Which metrics accounts exist in my Logz.io account?
  - id: putV1AccountManagementMetricsAccountsByMetricsAccountId
    intent: Update a metrics account
    question: How do I change the usage plan of an existing metrics account?
  - id: deleteV1AccountManagementMetricsAccountsByMetricsAccountId
    intent: Delete a metrics account
    question: How do I delete a metrics account?
  - id: getV1AccountManagementMetricsAccountsByMetricsAccountId
    intent: Get a metrics account
    question: What are the details of one metrics account?
  phrasing_ops: 5
  slug: logz-io-manage-metrics-account-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: Logz.io can send notifications to your preferred workspaces, such as Opsgenie, BigPanda, PagerDuty, and Slack. Notifications are typically sent when alerts are triggered, when a user shares a Kibana o
  name: Logz.io Manage notification endpoints API
  phrasing_intents:
  - id: createSlack
    intent: Create a Slack notification endpoint
    question: How do I send alerts to a Slack channel from Logz.io?
  - id: updateSlack
    intent: Update a Slack notification endpoint
    question: How do I change the webhook URL on an existing Slack endpoint?
  - id: createCustom
    intent: Create a custom notification endpoint
    question: How do I send alerts to my own webhook URL?
  - id: updateCustom
    intent: Update a custom notification endpoint
    question: How do I rotate the URL on a custom notification endpoint?
  - id: createPagerDuty
    intent: Create a PagerDuty notification endpoint
    question: How do I send PagerDuty alerts from Logz.io?
  - id: updatePagerDuty
    intent: Update a PagerDuty notification endpoint
    question: How do I rotate the service key on a PagerDuty endpoint?
  - id: createBigPanda
    intent: Create a BigPanda notification endpoint
    question: How do I send alerts to BigPanda from Logz.io?
  - id: updateBigPanda
    intent: Update a BigPanda notification endpoint
    question: How do I rotate the API token on a BigPanda endpoint?
  phrasing_ops: 21
  slug: logz-io-manage-notification-endpoints-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: You can share Kibana visualization and dashboard snapshots using shared tokens. Snapshots are stored for 30 days and automatically deleted afterwards. Token filters are available to help you control w
  name: Logz.io Manage shared tokens API
  phrasing_intents:
  - id: getAllFilters
    intent: List shared token filters
    question: Which filters are set up for shared tokens?
  - id: createFilter
    intent: Create a shared token filter
    question: How do I create a filter for a shared token?
  - id: getFilter
    intent: Get a shared token filter
    question: What field and value does a shared token filter use?
  - id: deleteFilter
    intent: Delete a shared token filter
    question: How do I remove a shared token filter?
  - id: getToken
    intent: Get a shared token
    question: How do I look up a shared token by ID?
  - id: updateToken
    intent: Change a shared token's filters
    question: How do I change which filters a shared token uses?
  - id: deleteToken
    intent: Delete a shared token
    question: How do I delete a shared token?
  - id: getAllTokens
    intent: List shared tokens
    question: Which shared tokens exist in my account?
  phrasing_ops: 9
  slug: logz-io-manage-shared-tokens-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: 'Use these API requests to manage time-based log accounts: * Create, update, or delete a sub account. * Allocate daily capacity to the main account and/or sub accounts. * Retrieve account activity stat'
  name: Logz.io Manage time-based log accounts API
  phrasing_intents:
  - id: getAll
    intent: List all time-based accounts
    question: Which time-based log accounts exist under my main account?
  - id: createTimeBasedAccount
    intent: Create a time-based log sub account
    question: How do I create a sub account that stores logs for a set number of days?
  - id: get
    intent: Get a time-based account's settings
    question: What retention and searchable settings does one sub account have?
  - id: updateTimeBasedAccount
    intent: Update a time-based account
    question: Can I change the retention of a sub account?
  - id: deleteTimeBasedAccount
    intent: Delete a time-based log sub account
    question: How do I delete a sub account I no longer need?
  - id: getAllDetailedTimeBasedAccount
    intent: List detailed info for all time-based accounts
    question: Which time-based accounts have usage and Kibana sharing info?
  - id: getDetailedTimeBasedAccount
    intent: Get detailed info for one time-based account
    question: How much data is a single sub account using, and who can share its Kibana objects?
  phrasing_ops: 7
  slug: logz-io-manage-time-based-log-accounts-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Manage users API from Logz.io — 8 operation(s) for manage users.
  name: Logz.io Manage users API
  phrasing_intents:
  - id: listAllAccountUsers
    intent: List users across all accounts
    question: Which users exist in my main account and every sub-account?
  - id: listUsers
    intent: List users in one account
    question: How do I list the users in a single sub-account?
  - id: createUser
    intent: Create a user with a role
    question: How do I add a new user with read-only access to a sub-account?
  - id: getUser
    intent: Get a user's details
    question: What role and permissions does a particular user have?
  - id: updateUser
    intent: Change a user's role or details
    question: How do I change an existing user's role to admin?
  - id: deleteUser
    intent: Delete a user from one account
    question: How do I revoke a user's access to a single sub-account?
  - id: deleteUserRecursively
    intent: Delete a user from all accounts
    question: How do I remove a user from every account at once?
  - id: suspendUser
    intent: Suspend a user's access
    question: How do I lock a user out of my accounts temporarily?
  phrasing_ops: 11
  slug: logz-io-manage-users-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Parsing API from Logz.io — 3 operation(s) for parsing.
  name: Logz.io Parsing API
  phrasing_intents:
  - id: getSawmillTestType
    intent: Test parsing a log type with sample logs
    question: Can I test how a log type parses sample log lines?
  - id: getLogType
    intent: Get a log type's parsing pipeline
    question: What parsing rules are applied to a given log type?
  - id: postSawmillMappingFile
    intent: Upload an external mapping file
    question: Can I upload a properties file for external mapping?
  - id: getLogTypes
    intent: List all log types in the account
    question: Which log types are available in my account?
  phrasing_ops: 4
  slug: logz-io-parsing-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Query API from Logz.io — 1 operation(s) for query.
  name: Logz.io Query API
  phrasing_intents:
  - id: GetInstantQuery
    intent: Evaluate a Prometheus query at a point in time (GET)
    question: How do I run a Prometheus expression at a single moment in time with a GET request?
  - id: PostInstantQuery
    intent: Evaluate a Prometheus query at a point in time (POST)
    question: Can I POST a Prometheus expression to evaluate it at one instant?
  phrasing_ops: 2
  slug: logz-io-query-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Range Query API from Logz.io — 1 operation(s) for range query.
  name: Logz.io Range Query API
  phrasing_intents:
  - id: GetRangeQuery
    intent: Query Prometheus metrics over a time range (GET)
    question: How do I pull Prometheus metrics for a time range using a GET request?
  - id: PostRangeQuery
    intent: Query Prometheus metrics over a time range (POST)
    question: Can I POST a Prometheus range query with the expression in the body?
  phrasing_ops: 2
  slug: logz-io-range-query-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: 'You can restore data from your active archiving account, whether an AWS S3 bucket or Azure Blob Storage. Restoring data gives you the option to query logs after they have expired from your time-based '
  name: Logz.io Restore logs API
  phrasing_intents:
  - id: getRestoreRequestsForAccountApi
    intent: List archive restore operations
    question: Which archive restore jobs have run on my account?
  - id: createRestore
    intent: Restore archived logs
    question: How do I pull archived logs back into my account?
  - id: getRestoreRequestByIdApi
    intent: Check a restore operation's status
    question: Has my log restore finished?
  - id: abortRestoreRequestApi
    intent: Abort a log restore
    question: Can I stop a log restore that is still running?
  phrasing_ops: 4
  slug: logz-io-restore-logs-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Retrieve audit trail API from Logz.io — 2 operation(s) for retrieve audit trail.
  name: Logz.io Retrieve audit trail API
  phrasing_intents:
  - id: listAccountAuditTrails
    intent: List event types in the audit trail
    question: Which event types appear in my account's audit trail?
  - id: listAccountAuditTrailsFiltered
    intent: Search audit trail events
    question: Who changed settings in my account and when?
  phrasing_ops: 2
  slug: logz-io-retrieve-audit-trail-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: Use the Elasticsearch Search API DSL query language to search your Logz.io data. To ensure system performance and data availability, we've introduced some limitations to the original Elasticsearch spe
  name: Logz.io Search logs API
  phrasing_intents:
  - id: search
    intent: Search logs with a DSL query
    question: How do I search my logs with an Elasticsearch DSL query?
  - id: scroll
    intent: Scroll through paginated log search results
    question: How do I fetch the next pages of a large paginated log search?
  phrasing_ops: 2
  slug: logz-io-search-logs-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: A security account with SIEM allows you to use the SIEM platform. You can create a SIEM account using an API call.
  name: Logz.io Security account API
  phrasing_intents:
  - id: postSIEM
    intent: Create a SIEM account
    question: How do I set up a new SIEM account for security log analysis?
  phrasing_ops: 1
  slug: logz-io-security-account-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: A security event is logged whenever a security rule triggers in your [Logz.io Cloud SIEM account](https://app.logz.io/#/dashboard/security/rules/rule-definitions?from=0&sortBy=updatedAt&sortOrder=DESC
  name: Logz.io Security events API
  phrasing_intents:
  - id: searchSecurityRulesEvents
    intent: Search security events
    question: How do I find security events that match a rule name or severity?
  - id: editSecurityRulesEvents
    intent: Edit a security rule
    question: How do I change the filter or summary of an existing security rule?
  - id: searchSecurityRuleEventLogs
    intent: Get logs that triggered a security event
    question: What logs caused a particular security event?
  phrasing_ops: 3
  slug: logz-io-security-events-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: Security rules help you connect the dots between your data sources and events that could indicate a security threat or breach. Your Cloud SIEM account comes pre-configured with security rules for diff
  name: Logz.io Security rules API
  phrasing_intents:
  - id: createSecurityRule
    intent: Create a security rule
    question: How do I create a new security rule that watches for suspicious log activity?
  - id: getSecurityRule
    intent: Get a security rule
    question: What search criteria and schedule does a particular security rule use?
  - id: updateSecurityRule
    intent: Update a security rule
    question: How do I change the search criteria of an existing security rule?
  - id: deleteSecurityRule
    intent: Delete a security rule
    question: How do I remove a security rule I no longer need?
  - id: searchAccountSecurityRules
    intent: List security rules
    question: Which security rules exist in my account?
  - id: enableSecurityRule
    intent: Enable a security rule
    question: How do I turn a disabled security rule back on?
  - id: disableSecurityRule
    intent: Disable a security rule
    question: How do I temporarily turn off a security rule without deleting it?
  - id: bulkUpdateSecurityRule
    intent: Update many security rules at once
    question: Can I change the schedule of several security rules in one request?
  phrasing_ops: 9
  slug: logz-io-security-rules-api
- baseURL: https://api.logz.io/v1/search
  baseurl_source: declared
  description: The Time Series API from Logz.io — 1 operation(s) for time series.
  name: Logz.io Time Series API
  phrasing_intents:
  - id: GetSeriesByLabels
    intent: List time series matching label selectors
    question: Which Prometheus time series match a given label set over a time range?
  - id: PostSeriesByLabels
    intent: List time series matching label selectors (POST)
    question: Can I submit label selectors in a POST body to list matching time series?
  phrasing_ops: 2
  slug: logz-io-time-series-api
- baseURL: https://api.logz.io/
  baseurl_source: declared
  description: The Whoami API from Logz.io, for whoami.
  name: Logz.io Whoami API
  phrasing_intents:
  - id: whoAmI
    intent: Check which Logz.io account my token belongs to
    question: Which account does my current API token belong to?
  phrasing_ops: 1
  slug: logz-io-whoami-api
arazzos:
- description: Confirm which account a token belongs to, then list its associated accounts.
  name: Logz.io Verify Token And Discover Accounts
  slug: logz-io-account-verify-workflow
- description: Create an alert, refine its threshold, then list all alerts to confirm it.
  name: Logz.io Alert Create, Update, And List
  slug: logz-io-alert-create-update-list-workflow
- description: Create an alert, disable it for a maintenance window, re-enable it, and verify.
  name: Logz.io Alert Enable/Disable Lifecycle
  slug: logz-io-alert-lifecycle-workflow
- description: Create a custom webhook notification endpoint and an alert that routes to it.
  name: Logz.io Custom Webhook Endpoint Then Alert
  slug: logz-io-custom-endpoint-then-alert-workflow
- description: Create a Grafana folder, save a dashboard into it, and read it back by uid.
  name: Logz.io Grafana Dashboard In New Folder
  slug: logz-io-dashboard-in-folder-workflow
- description: List notification endpoints, confirm one by id, and delete it.
  name: Logz.io Notification Endpoint Cleanup
  slug: logz-io-endpoint-cleanup-workflow
- description: Create a Slack notification endpoint, then wire a new alert to notify it.
  name: Logz.io Notification Endpoint Then Alert
  slug: logz-io-endpoint-then-alert-workflow
- description: Create a Grafana contact point, confirm it by name, and list alert rules.
  name: Logz.io Grafana Contact Point Setup
  slug: logz-io-grafana-contact-point-workflow
- description: Discover label names, list matching series, then run an instant PromQL query.
  name: Logz.io Metrics Explore And Query
  slug: logz-io-metrics-explore-workflow
- description: Run a log search, then open a scroll to page through the full result set.
  name: Logz.io Search Then Scroll Logs
  slug: logz-io-search-then-scroll-workflow
- description: List sub accounts, fetch one by id to confirm, and delete it.
  name: Logz.io Sub Account Cleanup
  slug: logz-io-subaccount-cleanup-workflow
- description: Create a time-based log sub account, read it back, and adjust its retention.
  name: Logz.io Provision a Sub Account
  slug: logz-io-subaccount-provision-workflow
- description: Find an alert by title and update it if it exists, otherwise create it.
  name: Logz.io Upsert an Alert
  slug: logz-io-upsert-alert-workflow
artifact_total: 89
common:
- group: agent
  href: https://artifacts.apis.io/logz-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/logz-io/agentic-access/logz-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/logz-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/logz-io/rules/logz-io-rules.yml
  title: ''
  type: Spectral
  url: rules/logz-io-rules.yml
- group: design
  href: https://artifacts.apis.io/logz-io/rules/logz-io-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/logz-io-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/logz-io/vocabulary/logz-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/logz-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/logz-io/data-model/logz-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/logz-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/logz-io/changelog/logz-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/logz-io-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://logz.io/blog/security/
- group: auth
  href: https://artifacts.apis.io/logz-io/authentication/logz-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/logz-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/logz-io/errors/logz-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/logz-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/logz-io/conformance/logz-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/logz-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/logz-io/overlays/logz-io-alerts-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/logz-io-alerts-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/logz-io/well-known/logz-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/logz-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/logz-io/hosts/logz-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/logz-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/logz-io/integrations/logz-io-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/logz-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/logz-io/vendors/logz-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/logz-io-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://logz.io/newsroom/
- group: other
  href: https://artifacts.apis.io/logz-io/capabilities/logz-io-capability-edges.yml
  title: Logz.io Business Capability Map
  type: CapabilityMap
  url: capabilities/logz-io-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.logz.io/
- group: auth
  href: https://artifacts.apis.io/logz-io/security/logz-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/logz-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/logz-io/security/logz-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/logz-io-domain-security.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/logzio/overview
- group: design
  href: https://artifacts.apis.io/logz-io/arazzo/logz-io-account-verify-workflow.yml
  title: Logz.io Verify Token And Discover Accounts
  type: Arazzo
  url: arazzo/logz-io-account-verify-workflow.yml
- group: design
  href: https://artifacts.apis.io/logz-io/arazzo/logz-io-alert-create-update-list-workflow.yml
  title: Logz.io Alert Create, Update, And List
  type: Arazzo
  url: arazzo/logz-io-alert-create-update-list-workflow.yml
- group: design
  href: https://artifacts.apis.io/logz-io/arazzo/logz-io-alert-lifecycle-workflow.yml
  title: Logz.io Alert Enable/Disable Lifecycle
  type: Arazzo
  url: arazzo/logz-io-alert-lifecycle-workflow.yml
- group: design
  href: https://artifacts.apis.io/logz-io/arazzo/logz-io-custom-endpoint-then-alert-workflow.yml
  title: Logz.io Custom Webhook Endpoint Then Alert
  type: Arazzo
  url: arazzo/logz-io-custom-endpoint-then-alert-workflow.yml
- group: design
  href: https://artifacts.apis.io/logz-io/arazzo/logz-io-dashboard-in-folder-workflow.yml
  title: Logz.io Grafana Dashboard In New Folder
  type: Arazzo
  url: arazzo/logz-io-dashboard-in-folder-workflow.yml
- group: design
  href: https://artifacts.apis.io/logz-io/arazzo/logz-io-endpoint-cleanup-workflow.yml
  title: Logz.io Notification Endpoint Cleanup
  type: Arazzo
  url: arazzo/logz-io-endpoint-cleanup-workflow.yml
- group: design
  href: https://artifacts.apis.io/logz-io/arazzo/logz-io-endpoint-then-alert-workflow.yml
  title: Logz.io Notification Endpoint Then Alert
  type: Arazzo
  url: arazzo/logz-io-endpoint-then-alert-workflow.yml
- group: design
  href: https://artifacts.apis.io/logz-io/arazzo/logz-io-grafana-contact-point-workflow.yml
  title: Logz.io Grafana Contact Point Setup
  type: Arazzo
  url: arazzo/logz-io-grafana-contact-point-workflow.yml
- group: design
  href: https://artifacts.apis.io/logz-io/arazzo/logz-io-metrics-explore-workflow.yml
  title: Logz.io Metrics Explore And Query
  type: Arazzo
  url: arazzo/logz-io-metrics-explore-workflow.yml
- group: design
  href: https://artifacts.apis.io/logz-io/arazzo/logz-io-search-then-scroll-workflow.yml
  title: Logz.io Search Then Scroll Logs
  type: Arazzo
  url: arazzo/logz-io-search-then-scroll-workflow.yml
- group: design
  href: https://artifacts.apis.io/logz-io/arazzo/logz-io-subaccount-cleanup-workflow.yml
  title: Logz.io Sub Account Cleanup
  type: Arazzo
  url: arazzo/logz-io-subaccount-cleanup-workflow.yml
- group: design
  href: https://artifacts.apis.io/logz-io/arazzo/logz-io-subaccount-provision-workflow.yml
  title: Logz.io Provision a Sub Account
  type: Arazzo
  url: arazzo/logz-io-subaccount-provision-workflow.yml
- group: design
  href: https://artifacts.apis.io/logz-io/arazzo/logz-io-upsert-alert-workflow.yml
  title: Logz.io Upsert an Alert
  type: Arazzo
  url: arazzo/logz-io-upsert-alert-workflow.yml
- group: start
  title: Logz.io
  type: Portal
  url: https://logz.io/
- group: start
  title: Logz.io App
  type: Login
  url: https://app.logz.io/
- group: docs
  title: Logz.io Documentation
  type: Documentation
  url: https://docs.logz.io/
- group: docs
  title: Logz.io API Documentation
  type: Documentation
  url: https://docs.logz.io/api/
- group: docs
  title: Logz.io API Reference
  type: Documentation
  url: https://api-docs.logz.io/docs/logz/logz-io-api
- group: auth
  title: API Token Management
  type: Authentication
  url: https://app.logz.io/#/dashboard/settings/manage-tokens/api
- group: other
  title: Account Region
  type: Regions
  url: https://docs.logz.io/user-guide/accounts/account-region.html
- group: start
  title: Getting Started
  type: GettingStarted
  url: https://docs.logz.io/user-guide/giveittome/
- group: commercial
  title: Terms of Use
  type: TermsOfService
  url: https://logz.io/about-us/terms-of-use/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://logz.io/about-us/privacy-policy/
- group: auth
  title: Security and Compliance
  type: Security
  url: https://logz.io/learn/security-and-compliance/
- group: auth
  title: Trust Center
  type: TrustCenter
  url: https://logz.io/trust-center/
- group: operate
  title: Logz.io Status
  type: StatusPage
  url: https://status.logz.io/
- group: company
  title: Logz.io Blog
  type: Blog
  url: https://logz.io/blog/
- group: operate
  title: Logz.io Release Notes
  type: ChangeLog
  url: https://logz.io/blog/category/news/
- group: operate
  title: Logz.io Support
  type: Support
  url: https://logz.io/support/
- group: operate
  title: Help Center
  type: Support
  url: https://docs.logz.io/contact-support.html
- group: operate
  title: Contact Us
  type: ContactUs
  url: https://logz.io/about/contact-us/
- group: build
  title: Logz.io GitHub Organization
  type: GitHubOrganization
  url: https://github.com/logzio
- group: company
  title: Logz.io LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/logz.io/
- group: company
  title: Logz.io Twitter
  type: Twitter
  url: https://twitter.com/logzio
- group: learn
  title: Logz.io YouTube
  type: YouTube
  url: https://www.youtube.com/channel/UCRtxh4MS8gWQ8mTCnTcLZ-Q
- group: company
  title: Logz.io Careers
  type: Careers
  url: https://logz.io/about-us/careers/
- group: company
  title: About Logz.io
  type: AboutUs
  url: https://logz.io/about-us/
- group: commercial
  title: Forked Statement
  type: License
  url: https://logz.io/about-us/forked-statement/
- group: other
  title: Logz.io Customers
  type: CaseStudies
  url: https://logz.io/customers/
- group: company
  title: Logz.io Partners
  type: Partners
  url: https://logz.io/partners/
- group: other
  title: Logz.io Events
  type: Events
  url: https://logz.io/events/
- group: build
  title: Logz.io Integrations
  type: Integrations
  url: https://docs.logz.io/integrations/
- group: other
  title: Logz.io Docker Hub
  type: Containers
  url: https://hub.docker.com/u/logzio
- group: docs
  title: Terraform Provider Documentation
  type: Documentation
  url: https://docs.logz.io/integrations/terraform/
- group: build
  title: Terraform Provider for Logz.io
  type: Tools
  url: https://github.com/logzio/terraform-provider-logzio
- group: build
  title: Logz.io Go Terraform Client
  type: SDKs
  url: https://github.com/logzio/logzio_terraform_client
- group: build
  title: Logz.io Go SDK
  type: SDKs
  url: https://github.com/logzio/logzio-go
- group: build
  title: Logz.io Node.js Logger
  type: SDKs
  url: https://github.com/logzio/logzio-nodejs
- group: build
  title: Logz.io Browser SDK
  type: SDKs
  url: https://github.com/logzio/logzio-browser
- group: build
  title: Logz.io Java Sender
  type: SDKs
  url: https://github.com/logzio/logzio-java-sender
- group: build
  title: Logz.io .NET Logger
  type: SDKs
  url: https://github.com/logzio/logzio-dotnet
- group: build
  title: Logz.io Python Handler
  type: SDKs
  url: https://github.com/logzio/logzio-python-handler
- group: build
  title: Logz.io Ruby Client
  type: SDKs
  url: https://github.com/logzio/logzio-ruby
- group: build
  title: Logz.io Bunyan Stream
  type: SDKs
  url: https://github.com/logzio/logzio-bunyan
- group: build
  title: Logz.io Log4j2 Appender
  type: SDKs
  url: https://github.com/logzio/logzio-log4j2-appender
- group: build
  title: Logz.io Logback Appender
  type: SDKs
  url: https://github.com/logzio/logzio-logback-appender
- group: build
  title: Jaeger Storage Integration
  type: Integrations
  url: https://github.com/logzio/jaeger-logzio
- group: build
  title: Zipkin Storage Integration
  type: Integrations
  url: https://github.com/logzio/zipkin-logzio
- group: build
  title: Logz.io Helm Charts
  type: Tools
  url: https://github.com/logzio/logzio-helm
- group: build
  title: Logz.io Kubernetes Integration
  type: Tools
  url: https://github.com/logzio/logzio-k8s
- group: build
  title: Logz.io AWS Serverless Lambda Shipper
  type: Tools
  url: https://github.com/logzio/logzio_aws_serverless
- group: build
  title: Logz.io Azure Serverless Shipper
  type: Tools
  url: https://github.com/logzio/logzio-azure-serverless
- group: build
  title: Grafana Logz.io Data Source
  type: Tools
  url: https://github.com/logzio/grafana-logzio-datasource
- group: build
  title: Docker Logs Collector
  type: Tools
  url: https://github.com/logzio/docker-collector-logs
- group: build
  title: Docker Metrics Collector
  type: Tools
  url: https://github.com/logzio/docker-collector-metrics
- group: build
  title: Docker Logging Driver Plugin
  type: Tools
  url: https://github.com/logzio/docker-logging-plugin
- group: build
  title: Fluent Bit Logz.io Output
  type: Tools
  url: https://github.com/logzio/fluent-bit-logzio-output
- group: build
  title: Sawmill JSON Transformation Engine
  type: Tools
  url: https://github.com/logzio/sawmill
- group: docs
  title: Logz.io Documentation Repository
  type: Documentation
  url: https://github.com/logzio/logz-docs
- group: operate
  title: Logz.io Community Integrations
  type: Community
  url: https://github.com/logzio/community
- group: learn
  title: Complete Guide to the ELK Stack
  type: Learning
  url: https://logz.io/learn/complete-guide-elk-stack/
- group: learn
  title: Logz.io Learn
  type: Learning
  url: https://logz.io/learn/
- group: commercial
  title: Plans
  type: Plans
  url: https://logz.io/pricing/
- group: commercial
  title: Pricing
  type: Pricing
  url: https://logz.io/pricing/
- group: docs
  href: https://artifacts.apis.io/logz-io/openapi/_original/logz-io-api-openapi.yml
  title: Logz.io OpenAPI
  type: OpenAPI
  url: openapi/_original/logz-io-api-openapi.yml
- group: commercial
  href: https://artifacts.apis.io/logz-io/plans/logz-io-plans-pricing.yml
  title: Logz.io Plans (API Commons Plans 0.1)
  type: Plans
  url: plans/logz-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/logz-io/rate-limits/logz-io-rate-limits.yml
  title: Logz.io Rate Limits (API Commons Rate Limits 0.1)
  type: RateLimits
  url: rate-limits/logz-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/logz-io/finops/logz-io-finops.yml
  title: Logz.io FinOps (FOCUS aligned)
  type: FinOps
  url: finops/logz-io-finops.yml
- group: design
  href: https://artifacts.apis.io/logz-io/json-ld/logz-io-context.jsonld
  title: Logz.io JSON-LD Context
  type: JSONLD
  url: json-ld/logz-io-context.jsonld
- group: commercial
  href: https://artifacts.apis.io/logz-io/terms/logz-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/logz-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/logz-io/privacy/logz-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/logz-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/logz-io/eligibility/logz-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/logz-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/logz-io/ai-preferences/logz-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/logz-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/logz-io/data-license/logz-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/logz-io-data-license.yml
coverage:
  checked: '2026-12-09'
  detail: All attempted OpenAPI URLs on api.logz.io returned 404, and the provider's documentation does not expose a machine‑readable spec.
  evidence:
  - status: 404
    url: https://api.logz.io/openapi.json
  - status: 404
    url: https://api.logz.io/openapi.yaml
  - status: 404
    url: https://api.logz.io/swagger.json
  - status: 404
    url: https://api.logz.io/v1/openapi.json
  - status: 404
    url: https://api.logz.io/api-docs
  - status: 404
    url: https://api.logz.io/docs
  - status: 404
    url: https://api.logz.io/redoc
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-05-25'
description: Logz.io is a managed cloud observability platform built on the ELK Stack (Elasticsearch / Logstash / Kibana, plus OpenSearch and Grafana) that unifies log management, infrastructure monitoring, distributed tracing, and Cloud SIEM behind a consumption-based pricing model. The platform pairs an AI Agent layer for root-cause analysis with native OpenTelemetry, Prometheus, Grafana, and Perses compatibility, and exposes its entire control plane through a single OpenAPI 2.0-described public API covering search, alerting, sub-account management, security rules, parsing pipelines, archive / restore, and visualization-as-code via the Logz.io fork of Grafana and Perses.
finops:
- has_sources: true
  method: derived
  name: Logz.io Finops
  primary_unit: additional day
  service_category: ''
  slug: logz-io-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/logz-io.png
json_schemas:
- name: Logz.io Alert Rule
  property_count: 10
  slug: logz-io-alert-rule
- name: Logz.io Log Document
  property_count: 16
  slug: logz-io-log-document
- name: Logz.io Metric Sample
  property_count: 3
  slug: logz-io-metric-sample
- name: Logz.io Search Request
  property_count: 8
  slug: logz-io-search-request
- name: WhoAmIV2Response
  property_count: 2
  slug: logz-io-who-am-iv2-response
jsonld:
- class_count: 0
  name: Logz Io Context
  property_count: 40
  slug: logz-io-context
layout: provider
modified: '2026-09-16'
name: Logz.io
nav: Providers
network: true
overview: 'Logz.io publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 57 APIs, including Alerts API, Archive logs API, Associated accounts API, and 54 more. Tagged areas include Observability, Logging, Metrics, Tracing, and SIEM.


  The Logz.io catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Logz.io''s developer surface includes changelog, authentication, developer portal, documentation, getting-started guide, engineering blog, support, and 99 more developer resources.'
plans:
- name: Logz.io Plans Pricing
  plan_count: 9
  slug: logz-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 1
  name: Logz.io Rate Limits
  slug: logz-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Logz.io — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: logz-io-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Logz.io API Rules
  rule_count: 63
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 17
  slug: logz-io-rules
score:
  band: exemplar
  composite: 67.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 65.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.91
  coverage:
    artifact_dirs: 43
    catalog_earned: 76.8
    catalog_earned_first_party: 12.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 95.7
    contract_governance: 22.0
    contract_quality: 64.6
    developer_ergonomics: 71.0
    discoverability: 67.9
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - israel
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 67.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 57
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/logz-io/logz-io-2026-06-20T184702.png
security:
- kind: authentication
  name: Logz.io Authentication
  slug: logz-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Logz.io Domain Security
  slug: logz-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Logz.io Trust Center
  slug: logz-io-trust-center
  summary_line: SOC 2, HIPAA, FedRAMP
skill_count: 4
skills:
- name: logz-io-create-and-enable-alert
  slug: logz-io-create-and-enable-alert
  url: https://artifacts.apis.io/logz-io/skills/logz-io-create-and-enable-alert.md
- name: logz-io-instant-query
  slug: logz-io-instant-query
  url: https://artifacts.apis.io/logz-io/skills/logz-io-instant-query.md
- name: logz-io-range-query
  slug: logz-io-range-query
  url: https://artifacts.apis.io/logz-io/skills/logz-io-range-query.md
- name: logz-io-retrieve-audit-trail
  slug: logz-io-retrieve-audit-trail
  url: https://artifacts.apis.io/logz-io/skills/logz-io-retrieve-audit-trail.md
slug: logz-io
tags:
- Observability
- Logging
- Metrics
- Tracing
- SIEM
- ELK
- Elasticsearch
- OpenSearch
- Prometheus
- Grafana
- OpenTelemetry
- AIOps
- Cloud Observability
- Managed ELK
- Cost Management
website: https://www.logz.io/
---
