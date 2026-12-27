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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 114
  human_in_the_loop: 3
  name: Sonarr Agentic Access
  operation_count: 242
  slug: sonarr-agentic-access
  summary_line: 242 operations · 114 acting · 3 human-in-the-loop
api_count: 2
apis:
- description: Sonarr API (v5) – programmatic interface for Sonarr v5.
  name: Sonarr API
  slug: sonarr-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The ApiInfo API from Sonarr, for apiinfo.
  name: Sonarr API Info API
  phrasing_intents:
  - id: getApi
    intent: Get the API root
    question: What does the Sonarr API root return?
  phrasing_ops: 1
  slug: sonarr-apiinfo-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Authentication API from Sonarr, for authentication.
  name: Sonarr Authentication API
  phrasing_intents:
  - id: getLoginSso
    intent: Get the single sign-on login link
    question: Where do I send a user to log in with single sign-on?
  - id: postLogin
    intent: Log in with a username and password
    question: How do I log in to Sonarr with a username and password?
  - id: postResetPasswordRequest
    intent: Request a password reset
    question: How do I reset my Sonarr password after forgetting it?
  - id: postResetPassword
    intent: Set a new password with a reset token
    question: How do I complete a password reset with the token I received?
  - id: getLogout
    intent: Log out the current user
    question: How do I log the current user out of Sonarr?
  phrasing_ops: 5
  slug: sonarr-authentication-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The AutoTagging API from Sonarr, for autotagging.
  name: Sonarr Auto Tagging API
  phrasing_intents:
  - id: getApiV5Autotagging
    intent: List auto-tagging rules
    question: Which auto-tagging rules are configured for my series?
  - id: postApiV5Autotagging
    intent: Create an auto-tagging rule
    question: How do I auto-tag episodes that match a series' specifications?
  - id: putApiV5AutotaggingById
    intent: Replace an auto-tagging rule
    question: How do I overwrite an existing auto-tagging rule?
  - id: deleteApiV5AutotaggingById
    intent: Delete an auto-tagging rule
    question: How do I remove an auto-tagging rule?
  - id: getApiV5AutotaggingById
    intent: Get an auto-tagging rule
    question: What specifications does one auto-tagging rule use?
  - id: getApiV5AutotaggingSchema
    intent: Get the auto-tagging rule schema
    question: What fields does an auto-tagging rule need?
  phrasing_ops: 6
  slug: sonarr-autotagging-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Backup API from Sonarr, for backup.
  name: Sonarr Backup API
  phrasing_intents:
  - id: getApiV5SystemBackup
    intent: Get the system backup
    question: How do I download the current system backup?
  - id: deleteApiV5SystemBackupById
    intent: Delete a system backup
    question: How do I remove an old system backup?
  - id: postApiV5SystemBackupRestoreById
    intent: Restore the system from a backup
    question: How do I restore Sonarr from a backup I already have?
  - id: postApiV5SystemBackupRestoreUpload
    intent: Restore the system from an uploaded backup
    question: How do I restore Sonarr from a backup file I upload?
  phrasing_ops: 4
  slug: sonarr-backup-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Blocklist API from Sonarr, for blocklist.
  name: Sonarr Blocklist API
  phrasing_intents:
  - id: getApiV5Blocklist
    intent: List blocked episodes
    question: Which episodes are blocked from being grabbed?
  - id: deleteApiV5BlocklistById
    intent: Unblock one episode
    question: How do I unblock a single episode from the blocklist?
  - id: deleteApiV5BlocklistBulk
    intent: Unblock several episodes at once
    question: Can I unblock many episodes in one request?
  phrasing_ops: 3
  slug: sonarr-blocklist-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Calendar API from Sonarr, for calendar.
  name: Sonarr Calendar API
  phrasing_intents:
  - id: getApiV5Calendar
    intent: Get the episode calendar
    question: What episodes are scheduled to air this week?
  - id: getApiV5CalendarById
    intent: Get one scheduled episode
    question: What are the details of a specific episode on the calendar?
  phrasing_ops: 2
  slug: sonarr-calendar-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The CalendarFeed API from Sonarr, for calendarfeed.
  name: Sonarr Calendar Feed API
  phrasing_intents:
  - id: getFeedV5CalendarSonarrIcs
    intent: Get a Sonarr calendar feed
    question: How do I get a calendar feed of upcoming Sonarr episodes?
  phrasing_ops: 1
  slug: sonarr-calendarfeed-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Command API from Sonarr, for command.
  name: Sonarr Command API
  phrasing_intents:
  - id: postApiV5Command
    intent: Queue a command
    question: How do I queue a command to run later?
  - id: getApiV5Command
    intent: List pending commands
    question: Which commands are waiting to run in Sonarr?
  - id: deleteApiV5CommandById
    intent: Cancel a queued command
    question: How do I cancel a command that hasn't run yet?
  - id: getApiV5CommandById
    intent: Get a command
    question: What is the status of a specific command?
  phrasing_ops: 4
  slug: sonarr-command-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Connection API from Sonarr, for connection.
  name: Sonarr Connection API
  phrasing_intents:
  - id: getApiV5Connection
    intent: Get the API connection configuration
    question: What connection settings does the API currently use?
  - id: postApiV5Connection
    intent: Create an API connection
    question: How do I add a new API connection with its own settings?
  - id: putApiV5ConnectionById
    intent: Replace an API connection
    question: How do I overwrite an existing API connection's settings?
  - id: deleteApiV5ConnectionById
    intent: Delete an API connection
    question: How do I remove an API connection?
  - id: getApiV5ConnectionById
    intent: Get an API connection
    question: What settings does a specific API connection have?
  - id: getApiV5ConnectionSchema
    intent: Get the API connection schema
    question: What fields does an API connection need?
  - id: postApiV5ConnectionTest
    intent: Test an API connection
    question: How do I test an API connection before saving it?
  - id: postApiV5ConnectionTestall
    intent: Test all API connections
    question: Can I test every API connection at once?
  phrasing_ops: 9
  slug: sonarr-connection-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The CustomFilter API from Sonarr, for customfilter.
  name: Sonarr Custom Filter API
  phrasing_intents:
  - id: getApiV5Customfilter
    intent: List custom filters
    question: What custom filters are defined in Sonarr?
  - id: postApiV5Customfilter
    intent: Create a custom filter
    question: How do I create a custom filter for my custom filter definitions?
  - id: putApiV5CustomfilterById
    intent: Replace a custom filter
    question: How do I overwrite a custom filter's filters?
  - id: deleteApiV5CustomfilterById
    intent: Delete a custom filter
    question: How do I remove a custom filter?
  - id: getApiV5CustomfilterById
    intent: Get a custom filter
    question: What filters does a specific custom filter contain?
  phrasing_ops: 5
  slug: sonarr-customfilter-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The CustomFormat API from Sonarr, for customformat.
  name: Sonarr Custom Format API
  phrasing_intents:
  - id: getApiV5Customformat
    intent: List custom formats
    question: What custom formats are defined for renaming and filtering?
  - id: postApiV5Customformat
    intent: Create a custom format
    question: How do I create a custom format for a naming pattern?
  - id: putApiV5CustomformatById
    intent: Replace a custom format
    question: How do I overwrite an existing custom format's specifications?
  - id: deleteApiV5CustomformatById
    intent: Delete a custom format
    question: How do I delete a custom format?
  - id: getApiV5CustomformatById
    intent: Get a custom format
    question: What specifications does one custom format have?
  - id: putApiV5CustomformatBulk
    intent: Replace several custom formats at once
    question: Can I update many custom formats in one request?
  - id: deleteApiV5CustomformatBulk
    intent: Delete several custom formats at once
    question: Can I delete multiple custom formats in one request?
  - id: getApiV5CustomformatSchema
    intent: Get the custom format schema
    question: What fields does a custom format definition need?
  phrasing_ops: 8
  slug: sonarr-customformat-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Cutoff API from Sonarr, for cutoff.
  name: Sonarr Cutoff API
  phrasing_intents:
  - id: getApiV5WantedCutoff
    intent: List wanted episodes with a cutoff
    question: Which episodes are wanted but still below my cutoff?
  - id: getApiV5WantedCutoffById
    intent: Get one wanted cutoff
    question: What is the cutoff setting for a single wanted episode?
  phrasing_ops: 2
  slug: sonarr-cutoff-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The DelayProfile API from Sonarr, for delayprofile.
  name: Sonarr Delay Profile API
  phrasing_intents:
  - id: postApiV5Delayprofile
    intent: Create a delay profile
    question: How do I make a delay profile that waits longer for torrents?
  - id: getApiV5Delayprofile
    intent: List delay profiles
    question: Which delay profiles are configured for new episodes?
  - id: deleteApiV5DelayprofileById
    intent: Delete a delay profile
    question: How do I remove a delay profile?
  - id: putApiV5DelayprofileById
    intent: Replace a delay profile
    question: How do I change the delays on an existing delay profile?
  - id: getApiV5DelayprofileById
    intent: Get a delay profile
    question: What delays does one delay profile use?
  - id: putApiV5DelayprofileReorderById
    intent: Reorder delay profiles
    question: How do I move a delay profile up or down in the list?
  phrasing_ops: 6
  slug: sonarr-delayprofile-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The DiskSpace API from Sonarr, for diskspace.
  name: Sonarr Disk Space API
  phrasing_intents:
  - id: getApiV5Diskspace
    intent: Get disk space usage
    question: How much disk space is Sonarr using?
  phrasing_ops: 1
  slug: sonarr-diskspace-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The DownloadClient API from Sonarr, for downloadclient.
  name: Sonarr Download Client API
  phrasing_intents:
  - id: getApiV5Downloadclient
    intent: List download clients
    question: Which download clients are configured in Sonarr?
  - id: postApiV5Downloadclient
    intent: Add a download client
    question: How do I add a new download client like a torrent client?
  - id: putApiV5DownloadclientById
    intent: Replace a download client
    question: How do I change the settings of one download client?
  - id: deleteApiV5DownloadclientById
    intent: Delete a download client
    question: How do I remove a download client?
  - id: getApiV5DownloadclientById
    intent: Get a download client
    question: What settings does one download client have?
  - id: putApiV5DownloadclientBulk
    intent: Update several download clients
    question: Can I change the priority of many download clients at once?
  - id: deleteApiV5DownloadclientBulk
    intent: Delete several download clients
    question: How do I remove a batch of download clients?
  - id: getApiV5DownloadclientSchema
    intent: Get the download client config schema
    question: What fields does a download client config contract need?
  phrasing_ops: 11
  slug: sonarr-downloadclient-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The DownloadClientConfig API from Sonarr, for downloadclientconfig.
  name: Sonarr Download Client Config API
  slug: sonarr-downloadclientconfig-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The DownloadClientSettings API from Sonarr, for downloadclientsettings.
  name: Sonarr Download Client Settings API
  phrasing_intents:
  - id: getApiV5SettingsDownloadclient
    intent: Get download client settings
    question: What download client settings are configured for my download clients?
  - id: putApiV5SettingsDownloadclientById
    intent: Update a download client setting
    question: How do I change the working folders for a download client?
  - id: getApiV5SettingsDownloadclientById
    intent: Get one download client setting
    question: What settings does a specific download client have?
  phrasing_ops: 3
  slug: sonarr-downloadclientsettings-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Episode API from Sonarr, for episode.
  name: Sonarr Episode API
  phrasing_intents:
  - id: getApiV5Episode
    intent: List episodes across series
    question: Which episodes across my series are missing or unmonitored?
  - id: putApiV5EpisodeById
    intent: Update an episode
    question: How do I change an episode's title or air date?
  - id: getApiV5EpisodeById
    intent: Get one episode by id
    question: What are the details of a single episode?
  - id: putApiV5EpisodeMonitor
    intent: Monitor or unmonitor episodes
    question: How do I stop Sonarr from monitoring certain episodes?
  phrasing_ops: 4
  slug: sonarr-episode-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The EpisodeFile API from Sonarr, for episodefile.
  name: Sonarr Episode File API
  phrasing_intents:
  - id: getApiV5Episodefile
    intent: List episode files
    question: Which episode files are stored for a series?
  - id: putApiV5EpisodefileById
    intent: Replace an episode file
    question: Can I update the path or quality of one episode file?
  - id: deleteApiV5EpisodefileById
    intent: Delete an episode file
    question: Can I delete a single episode file?
  - id: getApiV5EpisodefileById
    intent: Get an episode file
    question: What quality and path does a specific episode file have?
  - id: deleteApiV5EpisodefileBulk
    intent: Delete episode files in bulk
    question: Can I delete several episode files at once?
  - id: putApiV5EpisodefileBulk
    intent: Replace episode files in bulk
    question: Can I replace many episode files at once?
  phrasing_ops: 6
  slug: sonarr-episodefile-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Filesystem API from Sonarr, for filesystem.
  name: Sonarr Filesystem API
  phrasing_intents:
  - id: getApiV5Filesystem
    intent: List files and folders on the filesystem
    question: What files and folders are on the filesystem?
  - id: getApiV5FilesystemType
    intent: Check the filesystem type
    question: What type of filesystem is configured?
  - id: getApiV5FilesystemMediafiles
    intent: List media files on the filesystem
    question: Which media files are on the filesystem?
  phrasing_ops: 3
  slug: sonarr-filesystem-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The GeneralSettings API from Sonarr, for generalsettings.
  name: Sonarr General Settings API
  phrasing_intents:
  - id: putApiV5SettingsGeneralById
    intent: Update general settings
    question: How do I change the general settings like port or SSL?
  - id: getApiV5SettingsGeneralById
    intent: Get one general settings record
    question: How do I read a single general settings record by its id?
  - id: getApiV5SettingsGeneral
    intent: Get general settings
    question: What are the current general settings for my instance?
  phrasing_ops: 3
  slug: sonarr-generalsettings-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Health API from Sonarr, for health.
  name: Sonarr Health API
  phrasing_intents:
  - id: getApiV5Health
    intent: Check the API health
    question: Is the Sonarr API up and responding?
  phrasing_ops: 1
  slug: sonarr-health-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The History API from Sonarr, for history.
  name: Sonarr History API
  phrasing_intents:
  - id: getApiV5History
    intent: List download history
    question: What downloads has Sonarr attempted on my TV shows recently?
  - id: getApiV5HistorySince
    intent: List history since a date
    question: What happened in download history since a certain date?
  - id: getApiV5HistorySeries
    intent: Get a series' download history
    question: What has Sonarr downloaded for one show?
  - id: getApiV5HistorySeason
    intent: List a season's history
    question: What happened with one season of a series?
  - id: getApiV5HistoryEpisode
    intent: Get one episode's history
    question: What happened with a specific episode?
  - id: postApiV5HistoryFailedById
    intent: Mark a download as failed
    question: How do I flag a download that failed?
  phrasing_ops: 6
  slug: sonarr-history-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The HostConfig API from Sonarr, for hostconfig.
  name: Sonarr Host Config API
  slug: sonarr-hostconfig-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The ImportList API from Sonarr, for importlist.
  name: Sonarr Import List API
  phrasing_intents:
  - id: getApiV5Importlist
    intent: List import lists
    question: Which import lists are configured for my Sonarr instance?
  - id: postApiV5Importlist
    intent: Create an import list
    question: How do I add a new import list that pulls series from a custom source?
  - id: putApiV5ImportlistById
    intent: Replace one import list
    question: How do I overwrite a single import list's settings?
  - id: deleteApiV5ImportlistById
    intent: Delete one import list
    question: How do I remove a single import list?
  - id: getApiV5ImportlistById
    intent: Get one import list
    question: What settings does a specific import list have?
  - id: putApiV5ImportlistBulk
    intent: Bulk update import lists
    question: Can I change the root folder for several import lists at once?
  - id: deleteApiV5ImportlistBulk
    intent: Bulk delete import lists
    question: How do I delete several import lists in one call?
  - id: getApiV5ImportlistSchema
    intent: Get the import list schema
    question: What fields does an import list definition need?
  phrasing_ops: 11
  slug: sonarr-importlist-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The ImportListConfig API from Sonarr, for importlistconfig.
  name: Sonarr Import List Config API
  slug: sonarr-importlistconfig-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The ImportListExclusion API from Sonarr, for importlistexclusion.
  name: Sonarr Import List Exclusion API
  phrasing_intents:
  - id: getApiV5Importlistexclusion
    intent: List import list exclusions
    question: Which TV shows are on my import list exclusions?
  - id: postApiV5Importlistexclusion
    intent: Add a show to import list exclusions
    question: How do I stop Sonarr from importing a TV show from an import list?
  - id: putApiV5ImportlistexclusionById
    intent: Replace an import list exclusion
    question: Can I update an existing import list exclusion?
  - id: deleteApiV5ImportlistexclusionById
    intent: Remove an import list exclusion
    question: How do I stop excluding a show from import lists?
  - id: getApiV5ImportlistexclusionById
    intent: Get an import list exclusion
    question: What show does a given import list exclusion cover?
  - id: deleteApiV5ImportlistexclusionBulk
    intent: Remove several import list exclusions
    question: Can I bulk delete import list exclusions?
  phrasing_ops: 6
  slug: sonarr-importlistexclusion-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The ImportListSettings API from Sonarr, for importlistsettings.
  name: Sonarr Import List Settings API
  phrasing_intents:
  - id: getApiV5SettingsImportlist
    intent: Get the import list settings
    question: What import list settings does Sonarr use for syncing?
  - id: putApiV5SettingsImportlistById
    intent: Update an import list setting
    question: How do I change the sync level of an import list setting?
  - id: getApiV5SettingsImportlistById
    intent: Get one import list setting
    question: How do I read a single import list setting by id?
  phrasing_ops: 3
  slug: sonarr-importlistsettings-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Indexer API from Sonarr, for indexer.
  name: Sonarr Indexer API
  phrasing_intents:
  - id: getApiV5Indexer
    intent: List indexers
    question: Which indexers are configured in Sonarr?
  - id: postApiV5Indexer
    intent: Create an indexer
    question: How do I add a new RSS indexer for my indexer list?
  - id: putApiV5IndexerById
    intent: Replace an indexer
    question: How do I overwrite a single indexer's settings?
  - id: deleteApiV5IndexerById
    intent: Delete an indexer
    question: How do I remove one indexer from my list?
  - id: getApiV5IndexerById
    intent: Get an indexer
    question: How do I look up one indexer by its ID?
  - id: putApiV5IndexerBulk
    intent: Replace several indexers at once
    question: How do I change the priority of many indexers in one request?
  - id: deleteApiV5IndexerBulk
    intent: Delete several indexers at once
    question: How do I remove multiple indexers by ID?
  - id: getApiV5IndexerSchema
    intent: Get the indexer configuration schema
    question: What fields does an indexer configuration need?
  phrasing_ops: 11
  slug: sonarr-indexer-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The IndexerConfig API from Sonarr, for indexerconfig.
  name: Sonarr Indexer Config API
  slug: sonarr-indexerconfig-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The IndexerFlag API from Sonarr, for indexerflag.
  name: Sonarr Indexer Flag API
  phrasing_intents:
  - id: getApiV5Indexerflag
    intent: List indexer flags
    question: What flags are set on my indexers?
  phrasing_ops: 1
  slug: sonarr-indexerflag-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The IndexerSettings API from Sonarr, for indexersettings.
  name: Sonarr Indexer Settings API
  phrasing_intents:
  - id: getApiV5SettingsIndexer
    intent: Get indexer settings
    question: What settings does Sonarr use for its indexers?
  - id: putApiV5SettingsIndexerById
    intent: Replace an indexer's settings
    question: How do I change the settings of one indexer?
  - id: getApiV5SettingsIndexerById
    intent: Get one indexer's settings
    question: What settings does a specific indexer use?
  phrasing_ops: 3
  slug: sonarr-indexersettings-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Language API from Sonarr, for language.
  name: Sonarr Language API
  phrasing_intents:
  - id: getApiV5Language
    intent: Get the API language setting
    question: What language does the Sonarr API return its messages in?
  - id: getApiV5LanguageById
    intent: Get an API language by id
    question: How do I look up one language setting by its id?
  phrasing_ops: 2
  slug: sonarr-language-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The LanguageProfile API from Sonarr, for languageprofile.
  name: Sonarr Language Profile API
  slug: sonarr-languageprofile-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The LanguageProfileSchema API from Sonarr, for languageprofileschema.
  name: Sonarr Language Profile Schema API
  slug: sonarr-languageprofileschema-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Localization API from Sonarr, for localization.
  name: Sonarr Localization API
  phrasing_intents:
  - id: getApiV5Localization
    intent: List all localization strings
    question: What localization strings does the API support?
  - id: getApiV5LocalizationLanguage
    intent: Get the API's language settings
    question: Which languages is the API available in?
  - id: getApiV5LocalizationById
    intent: Get one localization string
    question: How do I fetch a single localization string by id?
  phrasing_ops: 3
  slug: sonarr-localization-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Log API from Sonarr, for log.
  name: Sonarr Log API
  phrasing_intents:
  - id: getApiV5Log
    intent: Get the API log
    question: How do I see the API log entries?
  phrasing_ops: 1
  slug: sonarr-log-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The LogFile API from Sonarr, for logfile.
  name: Sonarr Log File API
  phrasing_intents:
  - id: getApiV5LogFile
    intent: Get the API log file
    question: Where is the API log file Sonarr writes?
  - id: getApiV5LogFileByFilename
    intent: Get an API log file by name
    question: Can I fetch one specific API log file by its name?
  phrasing_ops: 2
  slug: sonarr-logfile-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The ManualImport API from Sonarr, for manualimport.
  name: Sonarr Manual Import API
  phrasing_intents:
  - id: getApiV5Manualimport
    intent: List manual import items
    question: What files are waiting to be manually imported into Sonarr?
  - id: postApiV5Manualimport
    intent: Manually import a file into Sonarr
    question: How do I manually import a file or path into Sonarr?
  phrasing_ops: 2
  slug: sonarr-manualimport-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The MediaCover API from Sonarr, for mediacover.
  name: Sonarr Media Cover API
  phrasing_intents:
  - id: getApiV5MediacoverBySeriesIdByFilename
    intent: Get a media cover image
    question: How do I fetch a cover image file for a series?
  phrasing_ops: 1
  slug: sonarr-mediacover-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The MediaManagementConfig API from Sonarr, for mediamanagementconfig.
  name: Sonarr Media Management Config API
  slug: sonarr-mediamanagementconfig-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The MediaManagementSettings API from Sonarr, for mediamanagementsettings.
  name: Sonarr Media Management Settings API
  phrasing_intents:
  - id: getApiV5SettingsMediamanagement
    intent: Get media management settings
    question: What media management settings does Sonarr use for file handling?
  - id: putApiV5SettingsMediamanagementById
    intent: Update a media management setting
    question: How do I change the media management setting for one series?
  - id: getApiV5SettingsMediamanagementById
    intent: Get one media management setting
    question: How do I read a single media management setting by id?
  phrasing_ops: 3
  slug: sonarr-mediamanagementsettings-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Metadata API from Sonarr, for metadata.
  name: Sonarr Metadata API
  phrasing_intents:
  - id: getApiV5Metadata
    intent: List metadata plugins
    question: Which metadata plugins are installed and enabled?
  - id: postApiV5Metadata
    intent: Create a metadata plugin
    question: How do I add a new metadata source plugin?
  - id: putApiV5MetadataById
    intent: Replace a metadata plugin
    question: How do I replace an existing metadata source plugin?
  - id: deleteApiV5MetadataById
    intent: Delete a metadata plugin
    question: How do I remove a metadata source plugin?
  - id: getApiV5MetadataById
    intent: Get a metadata plugin
    question: How do I look up one metadata plugin by id?
  - id: getApiV5MetadataSchema
    intent: Get the metadata plugin schema
    question: What fields does a metadata plugin config contract require?
  - id: postApiV5MetadataTest
    intent: Test a metadata plugin
    question: How do I test a metadata source plugin?
  - id: postApiV5MetadataTestall
    intent: Test all metadata plugins
    question: How do I test every metadata source plugin at once?
  phrasing_ops: 9
  slug: sonarr-metadata-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The MetadataSourceSettings API from Sonarr, for metadatasourcesettings.
  name: Sonarr Metadata Source Settings API
  phrasing_intents:
  - id: getApiV5SettingsMetadata
    intent: Get metadata source settings
    question: What metadata source settings does Sonarr use?
  - id: putApiV5SettingsMetadataById
    intent: Update a metadata source setting
    question: How do I change the preferred metadata language for a metadata source setting?
  - id: getApiV5SettingsMetadataById
    intent: Get one metadata source setting
    question: How do I read a single metadata source setting by id?
  phrasing_ops: 3
  slug: sonarr-metadatasourcesettings-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Missing API from Sonarr, for missing.
  name: Sonarr Missing API
  phrasing_intents:
  - id: getApiV5WantedMissing
    intent: List missing episodes across all series
    question: Which episodes are still missing from my collection?
  - id: getApiV5WantedMissingById
    intent: Get one missing episode
    question: What is the status of a specific missing episode?
  phrasing_ops: 2
  slug: sonarr-missing-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The NamingConfig API from Sonarr, for namingconfig.
  name: Sonarr Naming Config API
  slug: sonarr-namingconfig-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The NamingSettings API from Sonarr, for namingsettings.
  name: Sonarr Naming Settings API
  phrasing_intents:
  - id: getApiV5SettingsNaming
    intent: Get the naming settings
    question: What naming format does Sonarr use for episodes?
  - id: putApiV5SettingsNamingById
    intent: Update a naming setting
    question: How do I change the naming format for episodes?
  - id: getApiV5SettingsNamingById
    intent: Get one naming setting by id
    question: Can I fetch a single naming setting by its id?
  - id: getApiV5SettingsNamingExamples
    intent: Preview naming formats
    question: What would an episode name look like with a given naming format?
  phrasing_ops: 4
  slug: sonarr-namingsettings-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Notification API from Sonarr, for notification.
  name: Sonarr Notification API
  slug: sonarr-notification-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Parse API from Sonarr, for parse.
  name: Sonarr Parse API
  phrasing_intents:
  - id: getApiV5Parse
    intent: Parse a series title or path
    question: How do I parse a series title to get its season and episode?
  phrasing_ops: 1
  slug: sonarr-parse-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Ping API from Sonarr, for ping.
  name: Sonarr Ping API
  phrasing_intents:
  - id: getPing
    intent: Ping the Sonarr server
    question: Is my Sonarr server up and responding?
  - id: headPing
    intent: Check Sonarr is reachable
    question: Can I send a HEAD request to confirm Sonarr is up?
  phrasing_ops: 2
  slug: sonarr-ping-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The QualityDefinition API from Sonarr, for qualitydefinition.
  name: Sonarr Quality Definition API
  phrasing_intents:
  - id: putApiV5QualitydefinitionById
    intent: Replace a quality definition
    question: How do I change an existing quality definition?
  - id: getApiV5QualitydefinitionById
    intent: Get a quality definition
    question: What does a specific quality definition contain?
  - id: getApiV5Qualitydefinition
    intent: List quality definitions
    question: Which quality definitions are configured?
  - id: putApiV5Qualitydefinition
    intent: Replace all quality definitions
    question: How do I reset every quality definition at once?
  phrasing_ops: 4
  slug: sonarr-qualitydefinition-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The QualityProfile API from Sonarr, for qualityprofile.
  name: Sonarr Quality Profile API
  phrasing_intents:
  - id: postApiV5Qualityprofile
    intent: Create a quality profile
    question: How do I create a new quality profile for my Sonarr quality settings?
  - id: getApiV5Qualityprofile
    intent: List quality profiles
    question: Which quality profiles are configured for my Sonarr quality settings?
  - id: deleteApiV5QualityprofileById
    intent: Delete a quality profile
    question: How do I delete a quality profile I no longer use?
  - id: putApiV5QualityprofileById
    intent: Replace a quality profile
    question: How do I replace an existing quality profile with a new set of items?
  - id: getApiV5QualityprofileById
    intent: Get a quality profile
    question: What items and cutoff does a specific quality profile contain?
  phrasing_ops: 5
  slug: sonarr-qualityprofile-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The QualityProfileSchema API from Sonarr, for qualityprofileschema.
  name: Sonarr Quality Profile Schema API
  phrasing_intents:
  - id: getApiV5QualityprofileSchema
    intent: Get the quality profile schema
    question: What does a quality profile need to contain?
  phrasing_ops: 1
  slug: sonarr-qualityprofileschema-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Queue API from Sonarr, for queue.
  name: Sonarr Queue API
  phrasing_intents:
  - id: deleteApiV5QueueById
    intent: Remove an item from the download queue
    question: How do I remove a single download from the queue?
  - id: deleteApiV5QueueBulk
    intent: Remove several items from the queue
    question: Can I clear multiple downloads from the queue at once?
  - id: getApiV5Queue
    intent: List items in the download queue
    question: What is downloading right now in Sonarr?
  phrasing_ops: 3
  slug: sonarr-queue-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The QueueAction API from Sonarr, for queueaction.
  name: Sonarr Queue Action API
  phrasing_intents:
  - id: postApiV5QueueGrabById
    intent: Grab an episode from the queue
    question: How do I force Sonarr to grab a specific episode from the queue?
  - id: postApiV5QueueGrabBulk
    intent: Grab several queued episodes at once
    question: Can I grab multiple queued episodes in one request?
  phrasing_ops: 2
  slug: sonarr-queueaction-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The QueueDetails API from Sonarr, for queuedetails.
  name: Sonarr Queue Details API
  phrasing_intents:
  - id: getApiV5QueueDetails
    intent: Get details of items in the queue
    question: What is in the queue for a series?
  phrasing_ops: 1
  slug: sonarr-queuedetails-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The QueueStatus API from Sonarr, for queuestatus.
  name: Sonarr Queue Status API
  phrasing_intents:
  - id: getApiV5QueueStatus
    intent: Check the queue status
    question: Is the queue currently processing?
  phrasing_ops: 1
  slug: sonarr-queuestatus-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Release API from Sonarr, for release.
  name: Sonarr Release API
  phrasing_intents:
  - id: postApiV5Release
    intent: Add a release
    question: How do I add a release to a series?
  - id: getApiV5Release
    intent: Get a release
    question: Can I look up a release by series?
  phrasing_ops: 2
  slug: sonarr-release-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The ReleaseProfile API from Sonarr, for releaseprofile.
  name: Sonarr Release Profile API
  phrasing_intents:
  - id: postApiV5Releaseprofile
    intent: Create a release profile
    question: How do I create a new release profile?
  - id: getApiV5Releaseprofile
    intent: List release profiles
    question: Which release profiles are configured in Sonarr?
  - id: deleteApiV5ReleaseprofileById
    intent: Delete a release profile
    question: How do I delete a release profile?
  - id: putApiV5ReleaseprofileById
    intent: Replace a release profile
    question: How do I overwrite an existing release profile?
  - id: getApiV5ReleaseprofileById
    intent: Get a release profile
    question: What are the settings of one release profile?
  phrasing_ops: 5
  slug: sonarr-releaseprofile-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The ReleasePush API from Sonarr, for releasepush.
  name: Sonarr Release Push API
  phrasing_intents:
  - id: postApiV5ReleasePush
    intent: Push a release to Sonarr
    question: How do I push a new release to Sonarr from a script?
  - id: getApiV5ReleasePushById
    intent: Get a release push
    question: How do I look up one release push by ID?
  phrasing_ops: 2
  slug: sonarr-releasepush-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The RemotePathMapping API from Sonarr, for remotepathmapping.
  name: Sonarr Remote Path Mapping API
  phrasing_intents:
  - id: postApiV5Remotepathmapping
    intent: Add a remote path mapping
    question: How do I map a remote path on a host to a local path?
  - id: getApiV5Remotepathmapping
    intent: List remote path mappings
    question: Which remote path mappings are configured for my hosts?
  - id: deleteApiV5RemotepathmappingById
    intent: Delete a remote path mapping
    question: How do I remove a remote path mapping?
  - id: putApiV5RemotepathmappingById
    intent: Replace a remote path mapping
    question: How do I change the remote path mapping for a host?
  - id: getApiV5RemotepathmappingById
    intent: Get a remote path mapping
    question: What remote path mapping is configured for a given host?
  phrasing_ops: 5
  slug: sonarr-remotepathmapping-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The RenameEpisode API from Sonarr, for renameepisode.
  name: Sonarr Rename Episode API
  phrasing_intents:
  - id: getApiV5Rename
    intent: Preview how episodes would be renamed
    question: How would Sonarr rename an episode before it actually renames it?
  - id: getApiV5RenameBulk
    intent: Preview bulk episode renames
    question: Can I preview how many episodes across several series would be renamed at once?
  phrasing_ops: 2
  slug: sonarr-renameepisode-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The RootFolder API from Sonarr, for rootfolder.
  name: Sonarr Root Folder API
  phrasing_intents:
  - id: postApiV5Rootfolder
    intent: Add a root folder
    question: How do I add a new folder as a root folder for downloads?
  - id: getApiV5Rootfolder
    intent: List root folders
    question: Which folders are configured as root folders for downloads?
  - id: deleteApiV5RootfolderById
    intent: Remove a root folder
    question: How do I remove a root folder I no longer use?
  - id: getApiV5RootfolderById
    intent: Get a root folder
    question: What path and free space does a specific root folder have?
  phrasing_ops: 4
  slug: sonarr-rootfolder-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The SeasonPass API from Sonarr, for seasonpass.
  name: Sonarr Season Pass API
  phrasing_intents:
  - id: postApiV5Seasonpass
    intent: Create a season pass
    question: How do I create a season pass for a series?
  phrasing_ops: 1
  slug: sonarr-seasonpass-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Series API from Sonarr, for series.
  name: Sonarr Series API
  phrasing_intents:
  - id: getApiV5Series
    intent: List TV series in the library
    question: Which TV series are in my Sonarr library?
  - id: postApiV5Series
    intent: Add a TV series to the library
    question: How do I add a new TV show to Sonarr?
  - id: getApiV5SeriesById
    intent: Get a TV series by ID
    question: What are the details of one series in my library?
  - id: putApiV5SeriesById
    intent: Replace a TV series record
    question: How do I fully replace a series record with new details?
  - id: deleteApiV5SeriesById
    intent: Remove a TV series from the library
    question: How do I remove a series from my library?
  - id: putApiV5SeriesByIdSeason
    intent: Set a season's monitored status
    question: How do I turn monitoring on or off for a single season?
  phrasing_ops: 6
  slug: sonarr-series-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The SeriesEditor API from Sonarr, for serieseditor.
  name: Sonarr Series Editor API
  phrasing_intents:
  - id: putApiV5SeriesEditor
    intent: Edit series settings in bulk
    question: How do I change the quality profile or monitored status of several series at once?
  - id: deleteApiV5SeriesEditor
    intent: Remove series from the series editor
    question: How do I remove series from the series editor?
  phrasing_ops: 2
  slug: sonarr-serieseditor-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The SeriesFolder API from Sonarr, for seriesfolder.
  name: Sonarr Series Folder API
  phrasing_intents:
  - id: getApiV5SeriesByIdFolder
    intent: Get a series' folder path
    question: Where is a particular series stored on disk?
  phrasing_ops: 1
  slug: sonarr-seriesfolder-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The SeriesImport API from Sonarr, for seriesimport.
  name: Sonarr Series Import API
  phrasing_intents:
  - id: postApiV5SeriesImport
    intent: Import a series into Sonarr
    question: How do I add a TV series to Sonarr by importing it?
  phrasing_ops: 1
  slug: sonarr-seriesimport-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The SeriesLookup API from Sonarr, for serieslookup.
  name: Sonarr Series Lookup API
  phrasing_intents:
  - id: getApiV5SeriesLookup
    intent: Look up a series by name
    question: How do I find a TV series in Sonarr by its name?
  phrasing_ops: 1
  slug: sonarr-serieslookup-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The StaticResource API from Sonarr, for staticresource.
  name: Sonarr Static Resource API
  phrasing_intents:
  - id: getLogin
    intent: Check whether I am logged in
    question: Am I currently logged in to Sonarr?
  - id: getLoggedout
    intent: Check whether I am logged out
    question: Is my session still active, or am I logged out?
  - id: getContentByPath
    intent: Get a file or directory by path
    question: How do I read a file or directory from the static resource server?
  - id: getRoot
    intent: Get a static resource
    question: How do I serve a file from a static resource path?
  - id: getByPath
    intent: Get a resource by path
    question: How do I fetch a specific resource by its path?
  phrasing_ops: 5
  slug: sonarr-staticresource-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Statistics API from Sonarr, for statistics.
  name: Sonarr Statistics API
  phrasing_intents:
  - id: getApiV5Statistics
    intent: Get Sonarr statistics
    question: How many series and episodes does Sonarr have?
  phrasing_ops: 1
  slug: sonarr-statistics-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The System API from Sonarr, for system.
  name: Sonarr System API
  phrasing_intents:
  - id: getApiV5SystemStatus
    intent: Check Sonarr system status
    question: Is Sonarr currently running and healthy?
  - id: getApiV5SystemRoutes
    intent: List system routes
    question: Which routes does the Sonarr system expose?
  - id: getApiV5SystemRoutesDuplicate
    intent: List duplicate routes
    question: Which routes are duplicated in the system?
  - id: postApiV5SystemShutdown
    intent: Shut down Sonarr
    question: How do I shut down Sonarr completely?
  - id: postApiV5SystemRestart
    intent: Restart Sonarr
    question: Can I restart Sonarr through the API?
  phrasing_ops: 5
  slug: sonarr-system-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Tag API from Sonarr, for tag.
  name: Sonarr Tag API
  phrasing_intents:
  - id: getApiV5Tag
    intent: List all tags
    question: What tags are configured in Sonarr?
  - id: postApiV5Tag
    intent: Create a tag
    question: How do I create a new tag?
  - id: putApiV5TagById
    intent: Replace a tag
    question: How do I rename an existing tag?
  - id: deleteApiV5TagById
    intent: Delete a tag
    question: How do I remove a tag?
  - id: getApiV5TagById
    intent: Get a tag by id
    question: What label does a specific tag have?
  phrasing_ops: 5
  slug: sonarr-tag-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The TagDetails API from Sonarr, for tagdetails.
  name: Sonarr Tag Details API
  phrasing_intents:
  - id: getApiV5TagDetail
    intent: List tag details
    question: What details are stored for each tag in Sonarr?
  - id: getApiV5TagDetailById
    intent: Get a tag's details
    question: How do I look up the details of one tag by its id?
  phrasing_ops: 2
  slug: sonarr-tagdetails-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Task API from Sonarr, for task.
  name: Sonarr Task API
  phrasing_intents:
  - id: getApiV5SystemTask
    intent: List system tasks
    question: What system tasks are running on my Sonarr instance?
  - id: getApiV5SystemTaskById
    intent: Get a system task
    question: How do I check the status of one background task?
  phrasing_ops: 2
  slug: sonarr-task-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The UiConfig API from Sonarr, for uiconfig.
  name: Sonarr UI Config API
  slug: sonarr-uiconfig-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The UiSettings API from Sonarr, for uisettings.
  name: Sonarr UI Settings API
  phrasing_intents:
  - id: getApiV5SettingsUi
    intent: Get the UI settings
    question: What theme and language are set in the Sonarr UI?
  - id: putApiV5SettingsUiById
    intent: Update a UI setting
    question: How do I change the theme or language shown in the UI?
  - id: getApiV5SettingsUiById
    intent: Get one UI setting by id
    question: What value is stored for a specific UI setting id?
  phrasing_ops: 3
  slug: sonarr-uisettings-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The Update API from Sonarr, for update.
  name: Sonarr Update API
  phrasing_intents:
  - id: getApiV5Update
    intent: Check for a Sonarr API update
    question: Is there a newer version of the Sonarr API available?
  phrasing_ops: 1
  slug: sonarr-update-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The UpdateLogFile API from Sonarr, for updatelogfile.
  name: Sonarr Update Log File API
  phrasing_intents:
  - id: getApiV5LogFileUpdate
    intent: Read the API log file
    question: Where is the API log file Sonarr writes to?
  - id: getApiV5LogFileUpdateByFilename
    intent: Read one update log file
    question: How do I read a specific update log file?
  phrasing_ops: 2
  slug: sonarr-updatelogfile-api
- baseURL_template: '{protocol}://{hostpath}'
  baseurl_source: spec_template
  description: The UpdateSettings API from Sonarr, for updatesettings.
  name: Sonarr Update Settings API
  phrasing_intents:
  - id: getApiV5SettingsUpdate
    intent: Get update settings
    question: What update settings does Sonarr use?
  - id: putApiV5SettingsUpdateById
    intent: Update an update setting
    question: How do I change the update branch or mechanism?
  - id: getApiV5SettingsUpdateById
    intent: Get an update setting by id
    question: How do I read one update setting by id?
  phrasing_ops: 3
  slug: sonarr-updatesettings-api
artifact_total: 93
common:
- group: other
  href: https://artifacts.apis.io/sonarr/capabilities/sonarr-capability-edges.yml
  title: Sonarr Business Capability Map
  type: CapabilityMap
  url: capabilities/sonarr-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/sonarr/rules/sonarr-rules.yml
  title: ''
  type: Spectral
  url: rules/sonarr-rules.yml
- group: design
  href: https://artifacts.apis.io/sonarr/json-ld/sonarr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sonarr-context.jsonld
- group: design
  href: https://artifacts.apis.io/sonarr/vocabulary/sonarr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sonarr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sonarr/conformance/sonarr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sonarr-conformance.yml
- group: design
  href: https://artifacts.apis.io/sonarr/data-model/sonarr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sonarr-data-model.yml
- group: auth
  href: https://artifacts.apis.io/sonarr/authentication/sonarr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sonarr-authentication.yml
- group: design
  href: https://artifacts.apis.io/sonarr/lifecycle/sonarr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sonarr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sonarr/errors/sonarr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sonarr-problem-types.yml
- group: other
  href: https://artifacts.apis.io/sonarr/hosts/sonarr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sonarr-hosts.yml
- group: other
  href: https://artifacts.apis.io/sonarr/vendors/sonarr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sonarr-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.sonarr.tv/
- group: auth
  href: https://artifacts.apis.io/sonarr/security/sonarr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sonarr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sonarr.tv/
- group: docs
  title: ''
  type: APIReference
  url: https://sonarr.tv/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://sonarr.tv/docs/api/#v5/description/introduction
- group: operate
  title: ''
  type: Support
  url: https://forums.sonarr.tv
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Sonarr
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/Sonarr/Sonarr/milestones
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/postman-atlas/workspace/sonarr
created: '2026-10-28'
description: Sonarr is an open-source PVR (Personal Video Recorder) application that automates the download, organization, and management of TV series. It integrates with Usenet and torrent indexers, monitors RSS feeds for new episodes, and automatically retrieves them via configured download clients. Sonarr provides a web-based UI, extensive quality and naming profiles, and supports multiple platforms through Docker, Windows, macOS, and Linux installations. The project is community-driven, with frequent updates, a rich plugin ecosystem, and detailed API documentation for developers to build integrations and automation tools.
image: https://sonarr.tv/img/logo.png
json_schemas:
- name: ConnectionResource
  property_count: 39
  slug: sonarr-connection-resource
- name: GeneralSettingsResource
  property_count: 45
  slug: sonarr-general-settings-resource
- name: QueueResource
  property_count: 29
  slug: sonarr-queue-resource
- name: SeriesResource
  property_count: 55
  slug: sonarr-series-resource
- name: StatisticsResource
  property_count: 23
  slug: sonarr-statistics-resource
- name: SystemResource
  property_count: 31
  slug: sonarr-system-resource
jsonld:
- class_count: 120
  name: Sonarr Context
  property_count: 371
  slug: sonarr-context
layout: provider
modified: '2026-10-28'
name: Sonarr
nav: Providers
network: true
overview: 'Sonarr publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 81 APIs, including API Info API, Authentication API, Auto Tagging API, and 78 more. Tagged areas include Company, PVR, TV, Usenet, and Torrent.


  The Sonarr catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sonarr''s developer surface includes authentication, API reference, getting-started guide, support, and 16 more developer resources.'
random_paper: 21
rate_limits:
- limit_count: 0
  name: Sonarr Rate Limits
  slug: sonarr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Sonarr API Rules
  rule_count: 10
  severity_counts:
    error: 7
    hint: 0
    info: 1
    warn: 2
  slug: sonarr-rules
score:
  band: thin
  composite: 31.5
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
    base: 32.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.53
  coverage:
    artifact_dirs: 27
    catalog_earned: 48.8
    catalog_earned_first_party: 0.0
    catalog_gap: 66.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 53.2
    developer_ergonomics: 37.2
    discoverability: 57.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 80
    mcp: derived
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
screenshot: https://apis.io/screenshots/sonarr/sonarr-2026-11-03T143518.png
security:
- kind: authentication
  name: Sonarr Authentication
  slug: sonarr-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Sonarr Domain Security
  slug: sonarr-domain-security
  summary_line: TLSv1.3
slug: sonarr
tags:
- Company
- PVR
- TV
- Usenet
- Torrent
- Automation
website: https://sonarr.tv/
---
