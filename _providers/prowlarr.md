---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 19.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 59
  human_in_the_loop: 1
  name: Prowlarr Agentic Access
  operation_count: 129
  slug: prowlarr-agentic-access
  summary_line: 129 operations · 59 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The ApiInfo API from Prowlarr — 1 operation(s) for apiinfo.
  name: Prowlarr API Info API
  phrasing_intents:
  - id: getApi
    intent: Get the Prowlarr API root
    question: What does the Prowlarr API root return?
  phrasing_ops: 1
  slug: prowlarr-apiinfo-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The Application API from Prowlarr — 7 operation(s) for application.
  name: Prowlarr Application API
  phrasing_intents:
  - id: getApiV1ApplicationsById
    intent: Get an API application by id
    question: How do I look up one API application by its id?
  - id: putApiV1ApplicationsById
    intent: Replace an API application
    question: How do I update one API application's implementation or config contract?
  - id: deleteApiV1ApplicationsById
    intent: Delete an API application
    question: How do I delete one API application?
  - id: getApiV1Applications
    intent: List API applications
    question: Which API applications are configured in Prowlarr?
  - id: postApiV1Applications
    intent: Create an API application
    question: How do I add a new API application?
  - id: putApiV1ApplicationsBulk
    intent: Replace several API applications at once
    question: How do I update a batch of API applications in one request?
  - id: deleteApiV1ApplicationsBulk
    intent: Delete several API applications at once
    question: How do I remove a batch of API applications in one request?
  - id: getApiV1ApplicationsSchema
    intent: Get the API application schema
    question: What fields does an API application definition need?
  phrasing_ops: 11
  slug: prowlarr-application-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The AppProfile API from Prowlarr — 3 operation(s) for appprofile.
  name: Prowlarr App Profile API
  phrasing_intents:
  - id: postApiV1Appprofile
    intent: Create an app search profile
    question: How do I add a new app search profile?
  - id: getApiV1Appprofile
    intent: List app search profiles
    question: Which app search profiles are configured in Prowlarr?
  - id: deleteApiV1AppprofileById
    intent: Delete an app search profile
    question: How do I remove an app search profile?
  - id: putApiV1AppprofileById
    intent: Replace an app search profile
    question: How do I overwrite an existing app search profile?
  - id: getApiV1AppprofileById
    intent: Get an app search profile
    question: What settings does a particular app profile have?
  - id: getApiV1AppprofileSchema
    intent: Get the app profile schema
    question: What fields does an app search profile schema have?
  phrasing_ops: 6
  slug: prowlarr-appprofile-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The Authentication API from Prowlarr — 2 operation(s) for authentication.
  name: Prowlarr Authentication API
  phrasing_intents:
  - id: postLogin
    intent: Log in to Prowlarr
    question: How do I sign in to Prowlarr with a username and password?
  - id: getLogout
    intent: Log out of Prowlarr
    question: How do I log out of Prowlarr?
  phrasing_ops: 2
  slug: prowlarr-authentication-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The Backup API from Prowlarr — 4 operation(s) for backup.
  name: Prowlarr Backup API
  phrasing_intents:
  - id: getApiV1SystemBackup
    intent: Get the system backup
    question: Can I download the current Prowlarr system backup?
  - id: deleteApiV1SystemBackupById
    intent: Delete a system backup
    question: How do I remove an old system backup?
  - id: postApiV1SystemBackupRestoreById
    intent: Restore from a system backup
    question: Can I restore Prowlarr from a backup I already have?
  - id: postApiV1SystemBackupRestoreUpload
    intent: Restore from a backup file upload
    question: Can I restore Prowlarr by uploading a backup file?
  phrasing_ops: 4
  slug: prowlarr-backup-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The Command API from Prowlarr — 2 operation(s) for command.
  name: Prowlarr Command API
  phrasing_intents:
  - id: getApiV1CommandById
    intent: Get a queued command
    question: How do I check the status of a command I queued?
  - id: deleteApiV1CommandById
    intent: Cancel a queued command
    question: Can I cancel a command that is still queued?
  - id: postApiV1Command
    intent: Queue a command
    question: How do I queue a command to run later?
  - id: getApiV1Command
    intent: List queued commands
    question: Which commands are currently queued?
  phrasing_ops: 4
  slug: prowlarr-command-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The CustomFilter API from Prowlarr — 2 operation(s) for customfilter.
  name: Prowlarr Custom Filter API
  phrasing_intents:
  - id: getApiV1CustomfilterById
    intent: Get a custom filter
    question: How do I see the filters in one custom filter?
  - id: putApiV1CustomfilterById
    intent: Replace a custom filter
    question: How do I update the filters in a custom filter?
  - id: deleteApiV1CustomfilterById
    intent: Delete a custom filter
    question: How do I delete a custom filter?
  - id: getApiV1Customfilter
    intent: List custom filters
    question: Which custom filters are defined?
  - id: postApiV1Customfilter
    intent: Create a custom filter
    question: How do I create a custom filter?
  phrasing_ops: 5
  slug: prowlarr-customfilter-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The DevelopmentConfig API from Prowlarr — 2 operation(s) for developmentconfig.
  name: Prowlarr Development Config API
  phrasing_intents:
  - id: putApiV1ConfigDevelopmentById
    intent: Update a development config setting
    question: How do I change the console log level in development config?
  - id: getApiV1ConfigDevelopmentById
    intent: Get a development config setting
    question: How do I read one development configuration setting by its id?
  - id: getApiV1ConfigDevelopment
    intent: Get all development config settings
    question: What development config settings are currently applied?
  phrasing_ops: 3
  slug: prowlarr-developmentconfig-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The DownloadClient API from Prowlarr — 7 operation(s) for downloadclient.
  name: Prowlarr Download Client API
  phrasing_intents:
  - id: getApiV1DownloadclientById
    intent: Get one download client
    question: How do I see the settings of one download client?
  - id: putApiV1DownloadclientById
    intent: Replace one download client
    question: How do I change the settings of a single download client?
  - id: deleteApiV1DownloadclientById
    intent: Delete one download client
    question: How do I remove a single download client?
  - id: getApiV1Downloadclient
    intent: List download clients
    question: Which download clients are configured?
  - id: postApiV1Downloadclient
    intent: Create a download client
    question: How do I add a new download client?
  - id: putApiV1DownloadclientBulk
    intent: Replace several download clients at once
    question: Can I change the priority of many download clients in one call?
  - id: deleteApiV1DownloadclientBulk
    intent: Delete several download clients at once
    question: Can I remove several download clients in one request?
  - id: getApiV1DownloadclientSchema
    intent: Get the download client config schema
    question: What fields does a download client config need?
  phrasing_ops: 11
  slug: prowlarr-downloadclient-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The DownloadClientConfig API from Prowlarr — 2 operation(s) for downloadclientconfig.
  name: Prowlarr Download Client Config API
  phrasing_intents:
  - id: getApiV1ConfigDownloadclientById
    intent: Get a download client config
    question: How do I view one download client configuration by id?
  - id: putApiV1ConfigDownloadclientById
    intent: Replace a download client config
    question: How do I overwrite a download client configuration?
  - id: getApiV1ConfigDownloadclient
    intent: List download client configs
    question: Which download client configurations are set up?
  phrasing_ops: 3
  slug: prowlarr-downloadclientconfig-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The FileSystem API from Prowlarr — 2 operation(s) for filesystem.
  name: Prowlarr File System API
  phrasing_intents:
  - id: getApiV1Filesystem
    intent: Read a file or folder on the filesystem
    question: Can I read a file or folder from the filesystem?
  - id: getApiV1FilesystemType
    intent: Check the filesystem type
    question: What type of filesystem is Prowlarr using?
  phrasing_ops: 2
  slug: prowlarr-filesystem-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The Health API from Prowlarr — 1 operation(s) for health.
  name: Prowlarr Health API
  phrasing_intents:
  - id: getApiV1Health
    intent: Check the Prowlarr API health
    question: Is the Prowlarr API up and responding?
  phrasing_ops: 1
  slug: prowlarr-health-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The History API from Prowlarr — 3 operation(s) for history.
  name: Prowlarr History API
  phrasing_intents:
  - id: getApiV1History
    intent: List indexer search history
    question: Which indexers searched for a release and whether it succeeded?
  - id: getApiV1HistorySince
    intent: Get history events since a date
    question: How do I see everything Prowlarr has indexed since a certain date?
  - id: getApiV1HistoryIndexer
    intent: List search history for an indexer
    question: What did one indexer search for?
  phrasing_ops: 3
  slug: prowlarr-history-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The HostConfig API from Prowlarr — 2 operation(s) for hostconfig.
  name: Prowlarr Host Config API
  phrasing_intents:
  - id: getApiV1ConfigHostById
    intent: Get a host config by id
    question: What host config settings are stored for a given host config id?
  - id: putApiV1ConfigHostById
    intent: Replace a host config
    question: How do I change the host config settings like port or SSL?
  - id: getApiV1ConfigHost
    intent: Get the host config
    question: What host config settings are currently applied?
  phrasing_ops: 3
  slug: prowlarr-hostconfig-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The Indexer API from Prowlarr — 7 operation(s) for indexer.
  name: Prowlarr Indexer API
  phrasing_intents:
  - id: getApiV1IndexerById
    intent: Get an indexer
    question: How do I look up one indexer by its id?
  - id: putApiV1IndexerById
    intent: Replace an indexer
    question: How do I change an indexer's protocol or priority?
  - id: deleteApiV1IndexerById
    intent: Delete an indexer
    question: How do I remove one indexer from Prowlarr?
  - id: getApiV1Indexer
    intent: List all indexers
    question: Which indexers are configured in Prowlarr?
  - id: postApiV1Indexer
    intent: Create an indexer
    question: How do I add a new indexer to Prowlarr?
  - id: putApiV1IndexerBulk
    intent: Update many indexers at once
    question: How do I change the priority of several indexers in one request?
  - id: deleteApiV1IndexerBulk
    intent: Delete many indexers at once
    question: How do I remove several indexers in one request?
  - id: getApiV1IndexerSchema
    intent: Get the indexer configuration schema
    question: What fields does an indexer configuration need?
  phrasing_ops: 11
  slug: prowlarr-indexer-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The IndexerDefaultCategories API from Prowlarr — 1 operation(s) for indexerdefaultcategories.
  name: Prowlarr Indexer Default Categories API
  phrasing_intents:
  - id: getApiV1IndexerCategories
    intent: List default indexer categories
    question: Which categories do indexers use by default?
  phrasing_ops: 1
  slug: prowlarr-indexerdefaultcategories-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The IndexerProxy API from Prowlarr — 6 operation(s) for indexerproxy.
  name: Prowlarr Indexer Proxy API
  phrasing_intents:
  - id: getApiV1IndexerproxyById
    intent: Get an indexer proxy
    question: How do I look up one indexer proxy by id?
  - id: putApiV1IndexerproxyById
    intent: Replace an indexer proxy
    question: How do I update an existing indexer proxy's settings?
  - id: deleteApiV1IndexerproxyById
    intent: Delete an indexer proxy
    question: How do I remove an indexer proxy?
  - id: getApiV1Indexerproxy
    intent: List indexer proxies
    question: Which indexer proxies are configured?
  - id: postApiV1Indexerproxy
    intent: Create an indexer proxy
    question: How do I add a new indexer proxy?
  - id: getApiV1IndexerproxySchema
    intent: Get the indexer proxy config schema
    question: What fields does an indexer proxy config need?
  - id: postApiV1IndexerproxyTest
    intent: Test an indexer proxy config
    question: How do I test a proxy config before saving it?
  - id: postApiV1IndexerproxyTestall
    intent: Test all indexer proxies
    question: How do I test every indexer proxy at once?
  phrasing_ops: 9
  slug: prowlarr-indexerproxy-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The IndexerStats API from Prowlarr — 1 operation(s) for indexerstats.
  name: Prowlarr Indexer Stats API
  phrasing_intents:
  - id: getApiV1Indexerstats
    intent: Get indexer statistics
    question: How many results have my indexers returned over a date range?
  phrasing_ops: 1
  slug: prowlarr-indexerstats-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The IndexerStatus API from Prowlarr — 1 operation(s) for indexerstatus.
  name: Prowlarr Indexer Status API
  phrasing_intents:
  - id: getApiV1Indexerstatus
    intent: Get indexer status
    question: Which of my indexers are up and responding?
  phrasing_ops: 1
  slug: prowlarr-indexerstatus-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The Localization API from Prowlarr — 2 operation(s) for localization.
  name: Prowlarr Localization API
  phrasing_intents:
  - id: getApiV1Localization
    intent: Get the API's localization settings
    question: Which languages and time zones does the Prowlarr API support?
  - id: getApiV1LocalizationOptions
    intent: Get localization options for the API
    question: What localization options can I choose for the API?
  phrasing_ops: 2
  slug: prowlarr-localization-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The Log API from Prowlarr — 1 operation(s) for log.
  name: Prowlarr Log API
  phrasing_intents:
  - id: getApiV1Log
    intent: Get the Prowlarr log
    question: How do I read the Prowlarr log?
  phrasing_ops: 1
  slug: prowlarr-log-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The LogFile API from Prowlarr — 2 operation(s) for logfile.
  name: Prowlarr Log File API
  phrasing_intents:
  - id: getApiV1LogFile
    intent: Download the Prowlarr API log file
    question: How do I download the Prowlarr API log file?
  - id: getApiV1LogFileByFilename
    intent: Download a specific Prowlarr log file
    question: How do I download one specific Prowlarr log file by name?
  phrasing_ops: 2
  slug: prowlarr-logfile-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The Newznab API from Prowlarr — 4 operation(s) for newznab.
  name: Prowlarr Newznab API
  phrasing_intents:
  - id: getApiV1IndexerByIdNewznab
    intent: Search a Newznab indexer
    question: How do I search a Newznab indexer for a movie by IMDb ID?
  - id: getByIdApi
    intent: Search an indexer's API endpoint
    question: How do I search an indexer's own API for a TV show by TVDB ID?
  - id: getApiV1IndexerByIdDownload
    intent: Download a file from a Newznab indexer
    question: How do I download a file from a Newznab indexer by its download link?
  - id: getByIdDownload
    intent: Download an item by ID
    question: Can I download a search result from Prowlarr by its ID?
  phrasing_ops: 4
  slug: prowlarr-newznab-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The Notification API from Prowlarr — 6 operation(s) for notification.
  name: Prowlarr Notification API
  phrasing_intents:
  - id: getApiV1NotificationById
    intent: Get a notification setting
    question: How do I read one notification setting by its id?
  - id: putApiV1NotificationById
    intent: Replace a notification setting
    question: How do I overwrite an existing notification setting?
  - id: deleteApiV1NotificationById
    intent: Delete a notification setting
    question: How do I remove a notification setting?
  - id: getApiV1Notification
    intent: List notification settings
    question: Which notification settings are configured?
  - id: postApiV1Notification
    intent: Create a notification setting
    question: How do I add a new notification setting?
  - id: getApiV1NotificationSchema
    intent: Get the notification setting schema
    question: What fields does a notification setting need?
  - id: postApiV1NotificationTest
    intent: Test a notification setting
    question: How do I test a notification setting before saving it?
  - id: postApiV1NotificationTestall
    intent: Test all notification settings
    question: Can I test every notification setting at once?
  phrasing_ops: 9
  slug: prowlarr-notification-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The Ping API from Prowlarr — 1 operation(s) for ping.
  name: Prowlarr Ping API
  phrasing_intents:
  - id: getPing
    intent: Ping Prowlarr
    question: Is Prowlarr up and responding?
  - id: headPing
    intent: Check Prowlarr is reachable
    question: Can I check Prowlarr is up with a HEAD request?
  phrasing_ops: 2
  slug: prowlarr-ping-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The Search API from Prowlarr — 2 operation(s) for search.
  name: Prowlarr Search API
  phrasing_intents:
  - id: postApiV1Search
    intent: Create a search for a single release
    question: Can I create a search for one release by its hash or title?
  - id: getApiV1Search
    intent: Search for releases across indexers
    question: How do I search for a movie or TV show across all my indexers?
  - id: postApiV1SearchBulk
    intent: Search for many releases at once
    question: Can I bulk search for a list of releases in one request?
  phrasing_ops: 3
  slug: prowlarr-search-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The StaticResource API from Prowlarr — 4 operation(s) for staticresource.
  name: Prowlarr Static Resource API
  phrasing_intents:
  - id: getLogin
    intent: Get the login page
    question: Where is the login page for Prowlarr?
  - id: getContentByPath
    intent: Get static content by path
    question: How do I read a file from the static content directory?
  - id: getRoot
    intent: Get a static file resource
    question: How do I fetch a file that Prowlarr hosts statically?
  - id: getByPath
    intent: Get a static file by path
    question: How do I serve a static file from the static site?
  phrasing_ops: 4
  slug: prowlarr-staticresource-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The System API from Prowlarr — 5 operation(s) for system.
  name: Prowlarr System API
  phrasing_intents:
  - id: getApiV1SystemStatus
    intent: Get the Prowlarr system status
    question: Is Prowlarr currently running?
  - id: getApiV1SystemRoutes
    intent: List all Prowlarr system routes
    question: Which API routes does Prowlarr expose?
  - id: getApiV1SystemRoutesDuplicate
    intent: List duplicate Prowlarr system routes
    question: Are there duplicate routes in the Prowlarr system API?
  - id: postApiV1SystemShutdown
    intent: Shut down Prowlarr
    question: How do I shut down Prowlarr completely?
  - id: postApiV1SystemRestart
    intent: Restart Prowlarr
    question: Can I restart Prowlarr without restarting the host?
  phrasing_ops: 5
  slug: prowlarr-system-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The Tag API from Prowlarr — 2 operation(s) for tag.
  name: Prowlarr Tag API
  phrasing_intents:
  - id: getApiV1TagById
    intent: Get a tag by id
    question: How do I look up a single tag by its id?
  - id: putApiV1TagById
    intent: Replace a tag
    question: How do I rename an existing tag?
  - id: deleteApiV1TagById
    intent: Delete a tag
    question: How do I delete a tag?
  - id: getApiV1Tag
    intent: List tags
    question: Which tags are defined in Prowlarr?
  - id: postApiV1Tag
    intent: Create a tag
    question: How do I create a new tag?
  phrasing_ops: 5
  slug: prowlarr-tag-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The TagDetails API from Prowlarr — 2 operation(s) for tagdetails.
  name: Prowlarr Tag Details API
  phrasing_intents:
  - id: getApiV1TagDetailById
    intent: Get a tag detail by id
    question: How do I look up one tag's details by its id?
  - id: getApiV1TagDetail
    intent: List all tag details
    question: Which tags have been defined in Prowlarr?
  phrasing_ops: 2
  slug: prowlarr-tagdetails-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The Task API from Prowlarr — 2 operation(s) for task.
  name: Prowlarr Task API
  phrasing_intents:
  - id: getApiV1SystemTask
    intent: List system tasks
    question: What system tasks are running on Prowlarr?
  - id: getApiV1SystemTaskById
    intent: Get a system task
    question: How do I look up one system task by id?
  phrasing_ops: 2
  slug: prowlarr-task-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The UiConfig API from Prowlarr — 2 operation(s) for uiconfig.
  name: Prowlarr UI Config API
  phrasing_intents:
  - id: putApiV1ConfigUiById
    intent: Update a UI config setting
    question: How do I change the theme or language shown in the UI?
  - id: getApiV1ConfigUiById
    intent: Get one UI config by id
    question: Can I fetch a single UI config setting by its id?
  - id: getApiV1ConfigUi
    intent: Get the UI config
    question: What theme and language are currently set in the UI config?
  phrasing_ops: 3
  slug: prowlarr-uiconfig-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The Update API from Prowlarr — 1 operation(s) for update.
  name: Prowlarr Update API
  phrasing_intents:
  - id: getApiV1Update
    intent: Check for Prowlarr updates
    question: Is there a new Prowlarr update available?
  phrasing_ops: 1
  slug: prowlarr-update-api
- baseURL: http://localhost:9696
  baseurl_source: declared
  description: The UpdateLogFile API from Prowlarr — 2 operation(s) for updatelogfile.
  name: Prowlarr Update Log File API
  phrasing_intents:
  - id: getApiV1LogFileUpdate
    intent: Get the API log file update
    question: Where can I see the API log file update?
  - id: getApiV1LogFileUpdateByFilename
    intent: Get the log file update for a filename
    question: How do I fetch the log file update for a specific log filename?
  phrasing_ops: 2
  slug: prowlarr-updatelogfile-api
artifact_total: 72
common:
- group: other
  href: https://artifacts.apis.io/prowlarr/capabilities/prowlarr-capability-edges.yml
  title: Prowlarr Business Capability Map
  type: CapabilityMap
  url: capabilities/prowlarr-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/prowlarr/agentic-access/prowlarr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/prowlarr-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/prowlarr/rules/prowlarr-rules.yml
  title: ''
  type: Spectral
  url: rules/prowlarr-rules.yml
- group: design
  href: https://artifacts.apis.io/prowlarr/json-ld/prowlarr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/prowlarr-context.jsonld
- group: design
  href: https://artifacts.apis.io/prowlarr/vocabulary/prowlarr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/prowlarr-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/prowlarr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/prowlarr/data-model/prowlarr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/prowlarr-data-model.yml
- group: design
  href: https://artifacts.apis.io/prowlarr/errors/prowlarr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/prowlarr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/prowlarr/conformance/prowlarr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/prowlarr-conformance.yml
- group: other
  href: https://artifacts.apis.io/prowlarr/overlays/prowlarr-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/prowlarr-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/prowlarr/hosts/prowlarr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/prowlarr-hosts.yml
- group: other
  href: https://artifacts.apis.io/prowlarr/vendors/prowlarr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/prowlarr-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.prowlarr.com/
- group: auth
  href: https://artifacts.apis.io/prowlarr/authentication/prowlarr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/prowlarr-authentication.yml
- group: auth
  href: https://artifacts.apis.io/prowlarr/security/prowlarr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/prowlarr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://prowlarr.com/
- group: docs
  title: ''
  type: Documentation
  url: https://prowlarr.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://prowlarr.com/docs/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://prowlarr.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://prowlarr.com/support
- group: company
  title: ''
  type: Blog
  url: https://prowlarr.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Prowlarr
- group: operate
  title: ''
  type: Roadmap
  url: https://prowlarr.com/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://prowlarr.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://prowlarr.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://prowlarr.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://prowlarr.com/privacy
- group: build
  title: ''
  type: Postman
  url: https://prowlarr.com/postman
created: '2026-10-28'
description: Prowlarr is an open-source indexer manager that integrates with popular media automation tools such as Sonarr, Radarr, Lidarr, and Readarr. It provides a unified interface to configure and manage multiple torrent and usenet indexers, handling API keys, categories, and search parameters. The platform supports automated searching, downloading, and metadata retrieval, enabling seamless media collection workflows. Prowlarr is community-driven, regularly updated, and offers extensive documentation and API access for developers to build integrations or custom tools.
json_schemas:
- name: ApiInfoResource
  property_count: 2
  slug: prowlarr-api-info-resource
- name: AppProfileResource
  property_count: 6
  slug: prowlarr-app-profile-resource
- name: ApplicationBulkResource
  property_count: 4
  slug: prowlarr-application-bulk-resource
- name: ApplicationResource
  property_count: 12
  slug: prowlarr-application-resource
- name: BackupResource
  property_count: 6
  slug: prowlarr-backup-resource
- name: CommandResource
  property_count: 18
  slug: prowlarr-command-resource
- name: CustomFilterResource
  property_count: 4
  slug: prowlarr-custom-filter-resource
- name: DevelopmentConfigResource
  property_count: 6
  slug: prowlarr-development-config-resource
- name: DownloadClientBulkResource
  property_count: 5
  slug: prowlarr-download-client-bulk-resource
- name: DownloadClientConfigResource
  property_count: 1
  slug: prowlarr-download-client-config-resource
- name: DownloadClientResource
  property_count: 15
  slug: prowlarr-download-client-resource
- name: HealthResource
  property_count: 5
  slug: prowlarr-health-resource
- name: HistoryResourcePagingResource
  property_count: 6
  slug: prowlarr-history-resource-paging-resource
- name: HistoryResource
  property_count: 7
  slug: prowlarr-history-resource
- name: HostConfigResource
  property_count: 39
  slug: prowlarr-host-config-resource
- name: IActionResult
  property_count: 0
  slug: prowlarr-iaction-result
- name: IndexerCategory
  property_count: 4
  slug: prowlarr-indexer-category
- name: IndexerProxyResource
  property_count: 15
  slug: prowlarr-indexer-proxy-resource
- name: IndexerResource
  property_count: 31
  slug: prowlarr-indexer-resource
- name: IndexerStatsResource
  property_count: 4
  slug: prowlarr-indexer-stats-resource
- name: IndexerStatusResource
  property_count: 5
  slug: prowlarr-indexer-status-resource
- name: LocalizationOption
  property_count: 2
  slug: prowlarr-localization-option
- name: LogFileResource
  property_count: 5
  slug: prowlarr-log-file-resource
- name: LogResourcePagingResource
  property_count: 6
  slug: prowlarr-log-resource-paging-resource
- name: NotificationResource
  property_count: 22
  slug: prowlarr-notification-resource
- name: PingResource
  property_count: 1
  slug: prowlarr-ping-resource
- name: ReleaseResource
  property_count: 32
  slug: prowlarr-release-resource
- name: SystemResource
  property_count: 31
  slug: prowlarr-system-resource
- name: TagDetailsResource
  property_count: 6
  slug: prowlarr-tag-details-resource
- name: TagResource
  property_count: 2
  slug: prowlarr-tag-resource
- name: TaskResource
  property_count: 8
  slug: prowlarr-task-resource
- name: UiConfigResource
  property_count: 10
  slug: prowlarr-ui-config-resource
- name: UpdateResource
  property_count: 12
  slug: prowlarr-update-resource
jsonld:
- class_count: 69
  name: Prowlarr Context
  property_count: 272
  slug: prowlarr-context
layout: provider
modified: '2026-10-28'
name: Prowlarr
nav: Providers
network: true
overview: 'Prowlarr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including API Info API, Application API, App Profile API, and 31 more. Tagged areas include Software, Indexing, Media Management, and Open Source.


  The Prowlarr catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Prowlarr''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 21 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Prowlarr API Rules
  rule_count: 10
  severity_counts:
    error: 8
    hint: 0
    info: 1
    warn: 1
  slug: prowlarr-rules
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.0
  coverage:
    artifact_dirs: 25
    catalog_earned: 50.8
    catalog_earned_first_party: 0.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 58.9
    developer_ergonomics: 24.9
    discoverability: 44.6
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 34
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/prowlarr/prowlarr-2026-11-03T141653.png
security:
- kind: authentication
  name: Prowlarr Authentication
  slug: prowlarr-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Prowlarr Domain Security
  slug: prowlarr-domain-security
  summary_line: TLSv1.3 · DNSSEC
slug: prowlarr
tags:
- Software
- Indexing
- Media Management
- Open Source
website: https://prowlarr.com/
---
