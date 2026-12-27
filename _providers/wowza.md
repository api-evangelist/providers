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
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    openapi_examples: verified
    operation_distinctiveness: distinct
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
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 251
  human_in_the_loop: 10
  name: Wowza Agentic Access
  operation_count: 491
  slug: wowza-agentic-access
  summary_line: 491 operations · 251 acting · 10 human-in-the-loop
api_count: 2
apis:
- description: Native Java API for extending and customizing the Wowza Streaming Engine media server via server listeners, application modules, HTTP providers, and Media Reader/Writer plugins. The Java API is the fo
  name: Wowza Streaming Engine Java API
  slug: wowza-streaming-engine-java-api
- description: Commercial-grade HTML5 video player with iOS, tvOS, and Android SDKs, DRM (Widevine, FairPlay, PlayReady), ad insertion, real-time streaming at scale plugin support, and 30+ modular plugins. Ships sta
  name: Wowza Flowplayer
  slug: wowza-flowplayer
- description: Wowza GoCoder broadcasting SDK for iOS and Android — capture, encode, and stream live video and audio from mobile devices directly to Wowza Streaming Engine or Wowza Video. Official sample repositorie
  name: Wowza GoCoder SDK
  slug: wowza-gocoder-sdk
- description: WebRTC-based SDK for delivering sub-second-latency live streams at scale through the Wowza Real-Time Streaming service. Public documentation repo and WebRTC sample applications are hosted in the Wowza
  name: Wowza Real-Time Streaming SDK
  slug: wowza-real-time-streaming-sdk
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: Operations related to using advanced token authentication, known in Wowza Video as a default playback token behavior option, with videos. Use token authentication when distributing valuable or sensiti
  name: Wowza Advanced Token Authentication API
  phrasing_intents:
  - id: createKey
    intent: Create a playback token key
    question: How do I generate a key to sign playback tokens for a video?
  - id: listPlaybackTokenKeys
    intent: List playback token keys
    question: Which playback token keys have I created for advanced token authentication?
  - id: deletePublicTokenKey
    intent: Delete a playback token key
    question: Can I revoke a playback token key I no longer use?
  - id: CreatePlaybackToken
    intent: Create a playback token for a video
    question: How do I generate a signed playback token for a video?
  phrasing_ops: 4
  slug: wowza-advanced-token-authentication-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: Operations related to engagement analytics for a VOD stream.
  name: Wowza Analytics Engagement API
  phrasing_intents:
  - id: analyticsVodStreamEngagement
    intent: Get engagement for a VOD stream
    question: How many plays did a VOD stream get and for how long?
  phrasing_ops: 1
  slug: wowza-analytics-engagement-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: Operations related to ingest analytics for a live stream.
  name: Wowza Analytics Ingest API
  phrasing_intents:
  - id: analyticLivestreamIngest
    intent: Get ingest analytics for a live stream
    question: How much ingest bandwidth did a live stream use?
  phrasing_ops: 1
  slug: wowza-analytics-ingest-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: Operations related to popularity analytics.
  name: Wowza Analytics Popularity API
  phrasing_intents:
  - id: analyticsLivestreamPopularity
    intent: Get popularity for a live stream
    question: How many times has my live stream been displayed versus played?
  - id: analyticsVodStreamPopularity
    intent: Get popularity for a VOD stream
    question: How popular is my on-demand video stream?
  phrasing_ops: 2
  slug: wowza-analytics-popularity-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: Operations related to viewer analytics.
  name: Wowza Analytics Viewers API
  phrasing_intents:
  - id: analyticsAccountViewers
    intent: Get account-wide viewer analytics
    question: How many viewers does my account have right now?
  - id: analyticLivestreamViewers
    intent: Get viewer analytics for a live stream
    question: How many viewers are watching a particular live stream right now?
  - id: analyticsVodStreamViewers
    intent: Get viewer analytics for a VOD stream
    question: How many viewers watched a specific VOD stream?
  - id: analyticsStreamTargetViewers
    intent: Get viewer analytics for a stream target
    question: How many viewers are watching a specific stream target?
  - id: analyticsLiveStreamsViewers
    intent: Get viewer analytics for top live streams
    question: Which live streams in my account had the most viewers?
  - id: analyticsVodStreamsViewers
    intent: Get top VOD streams by viewers
    question: Which VOD streams have the most viewers?
  - id: analyticsAccountTotalViewers
    intent: Get total viewers for an account
    question: What is my account's total viewer count?
  - id: analyticsLivestreamTotalViewers
    intent: Get total viewers for a live stream
    question: What is the total number of viewers a live stream had?
  phrasing_ops: 10
  slug: wowza-analytics-viewers-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Applications API from Wowza — 69 operation(s) for applications.
  name: Wowza Applications API
  phrasing_intents:
  - id: getApplicationsConfig
    intent: List applications on a vhost
    question: Which streaming applications are configured on my Wowza vhost?
  - id: postApplicationsConfig
    intent: Add an application to a vhost
    question: How do I add a new streaming application to a virtual host?
  - id: getApplicationConfig
    intent: Get an application's configuration
    question: What are the settings of one streaming application?
  - id: postApplicationConfig
    intent: Create an application configuration
    question: How do I create a new application config on a vhost?
  - id: putApplicationConfig
    intent: Update an application's configuration
    question: How do I change the settings of an existing application?
  - id: deleteApplicationConfig
    intent: Delete an application
    question: How do I remove a streaming application from a vhost?
  - id: putApplicationAction
    intent: Start, copy, restart or shut down an application
    question: How do I restart a running application?
  - id: getApplicationConfigAdv
    intent: Get an application's advanced config
    question: What advanced settings does an application have?
  phrasing_ops: 126
  slug: wowza-applications-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: <blockquote>The <strong>assets</strong> operations are deprecated in 2.0. Use the <strong>/videos</strong> endpoints instead.</blockquote> Operations related to assets, which are created through the `
  name: Wowza Assets API
  phrasing_intents:
  - id: createAsset
    intent: Create a deprecated asset
    question: How do I create an asset with the deprecated assets endpoint?
  - id: listAssets
    intent: List deprecated assets
    question: Which deprecated assets do I have in Wowza Streaming Cloud?
  - id: showAsset
    intent: Fetch a deprecated asset
    question: What are the details of one deprecated asset?
  - id: updateAsset
    intent: Update a deprecated asset
    question: Can I update an asset after it has been uploaded and processed?
  - id: deleteAsset
    intent: Delete a deprecated asset
    question: How do I delete an asset through the deprecated assets endpoint?
  - id: restreamAsset
    intent: Restream a deprecated asset
    question: How do I re-stream an uploaded asset over a live stream?
  - id: asset_tags
    intent: List deprecated asset tags
    question: What tags have been used on my deprecated assets?
  - id: reportUploadedAsset
    intent: Report an asset upload as complete
    question: How do I tell the deprecated assets endpoint an upload finished?
  phrasing_ops: 9
  slug: wowza-assets-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: Operations related to categorizing videos.
  name: Wowza Categories API
  phrasing_intents:
  - id: listCategories
    intent: List video categories
    question: What categories of video content exist in Wowza Video?
  - id: getCategory
    intent: Get a video category
    question: How do I see the details of one category?
  - id: updateCategory
    intent: Update a video category
    question: How do I rename a category?
  - id: deleteCategory
    intent: Delete a video category
    question: How do I remove a category?
  phrasing_ops: 4
  slug: wowza-categories-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: Operations related to clipping and stitching videos and live streams.
  name: Wowza Clipping API
  phrasing_intents:
  - id: createClipStitch
    intent: Clip a video or live stream
    question: How do I extract a clip from a live stream?
  phrasing_ops: 1
  slug: wowza-clipping-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: Operations related to live streams. A live stream is a single, linear video broadcast. You broadcast a live stream by receiving encoded source video into the Wowza Video service and letting Wowza Vide
  name: Wowza Live Streams API
  phrasing_intents:
  - id: createLiveStream
    intent: Create a live stream
    question: How do I create a new live stream for a broadcast?
  - id: listLiveStreams
    intent: List live streams
    question: Which live streams are running on my Wowza Streaming Cloud account?
  - id: showLiveStream
    intent: Get a live stream's details
    question: What are the details of a specific live stream?
  - id: updateLiveStream
    intent: Update a live stream
    question: Can I change the settings of an existing live stream?
  - id: deleteLiveStream
    intent: Delete a live stream
    question: How do I delete a live stream I no longer need?
  - id: startLiveStream
    intent: Start a live stream
    question: How do I start broadcasting a live stream?
  - id: stopLiveStream
    intent: Stop a live stream
    question: How do I stop a live stream that's currently broadcasting?
  - id: resetLiveStream
    intent: Reset a live stream
    question: How do I reset a live stream back to its initial state?
  phrasing_ops: 11
  slug: wowza-live-streams-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Machine Stats API from Wowza — 2 operation(s) for machine stats.
  name: Wowza Machine Stats API
  phrasing_intents:
  - id: getCurrentMachineStatistics
    intent: Get current machine statistics
    question: What are the current CPU, memory and network usage numbers for the streaming machine?
  - id: getHistoricMachineStatistics
    intent: Get historic machine statistics
    question: Can I pull historic usage statistics for the machine?
  phrasing_ops: 2
  slug: wowza-machine-stats-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: <blockquote>The <strong>player</strong> operations are deprecated in 2.0. Create and update player configurations in the user interface. Any values you send using the <strong>player</strong> operation
  name: Wowza Players API
  phrasing_intents:
  - id: listPlayers
    intent: List all players
    question: What player configurations exist in my account?
  - id: showPlayer
    intent: Get a player's details
    question: What are the details of one player?
  - id: updatePlayer
    intent: Update a player's configuration
    question: Can I change a player's configuration through the API?
  - id: requestPlayerRebuild
    intent: Rebuild a player's code
    question: How do I rebuild a player with its current configuration?
  - id: showPlayerState
    intent: Check a player's state
    question: Is my player ready to serve?
  - id: createPlayerUrl
    intent: Add a URL to a player
    question: How do I add a new URL to a player?
  - id: listPlayerUrls
    intent: List a player's URLs
    question: Which URLs are configured for a player?
  - id: showPlayerUrl
    intent: Get a player URL's details
    question: What type and security settings does one of my player URLs have?
  phrasing_ops: 10
  slug: wowza-players-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: Operations related to quality of experience metrics.
  name: Wowza Quality Of Experience API
  phrasing_intents:
  - id: analyticsQoeErrorDensityAccount
    intent: Get error density for all streams
    question: What is the error density across every stream in my account?
  - id: analyticsQoeErrorDensityMedia
    intent: Get error density for a stream
    question: How many playback errors happened per minute on a specific live stream?
  - id: analyticsQoeErrorFreeSessions
    intent: Get % of error-free sessions
    question: What percentage of viewing sessions were error free across my account?
  - id: analyticsQoeErrorFreeSessionsMedia
    intent: Get error-free session rate for specific streams
    question: What share of sessions for a specific stream were error-free?
  - id: analyticsQoeErrorsDetailMedia
    intent: List media assets hit by an error code
    question: Which media assets were affected by a given playback error?
  - id: analyticsQoeErrorsDetailMessage
    intent: List top error messages for an error code
    question: What are the most common error messages for a playback error?
  - id: analyticsQoeErrorsDetailResource
    intent: List resource URLs hit by an error code
    question: Which resource URLs were hit by a specific playback error?
  - id: analyticsQoeErrorRateDrilldown
    intent: Drill down error counts by device
    question: How many playback errors did each device type report?
  phrasing_ops: 21
  slug: wowza-quality-of-experience-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: <blockquote>The <strong>recordings</strong> operations are deprecated in 2.0. Use the <strong>/videos</strong> endpoints instead.</blockquote> Operations related to recordings, which are created throu
  name: Wowza Recordings API
  phrasing_intents:
  - id: listRecordings
    intent: List recordings
    question: Which recordings do I have stored?
  - id: showRecording
    intent: Get a recording
    question: What are the details of one recording?
  - id: deleteRecording
    intent: Delete a recording
    question: How do I delete a recording?
  - id: showRecordingState
    intent: Check a recording's state
    question: Is my recording finished recording?
  phrasing_ops: 4
  slug: wowza-recordings-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The REST information API from Wowza — 1 operation(s) for rest information.
  name: Wowza REST information API
  phrasing_intents:
  - id: getRESTInfoConfig
    intent: Get the REST API configuration
    question: What REST configuration information is available for the streaming engine?
  phrasing_ops: 1
  slug: wowza-rest-information-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: Operations related to schedules. Schedules allow you to automatically start or stop a live stream or transcoder at a predetermined date and time. You can configure a schedule to start and/or stop a li
  name: Wowza Schedules API
  phrasing_intents:
  - id: createSchedule
    intent: Create a schedule
    question: How do I create a new schedule for a live event?
  - id: listSchedules
    intent: List schedules
    question: Which schedules are configured in my Wowza Streaming Cloud account?
  - id: showSchedule
    intent: Fetch a schedule
    question: What are the details of one schedule?
  - id: updateSchedule
    intent: Update a schedule
    question: Can I change the start time of an existing schedule?
  - id: deleteSchedule
    intent: Delete a schedule
    question: How do I delete a schedule I no longer need?
  - id: enableSchedule
    intent: Enable a schedule
    question: How do I turn on a schedule so it starts running?
  - id: disableSchedule
    intent: Disable a schedule
    question: How do I pause a schedule without deleting it?
  - id: showScheduleState
    intent: Check a schedule's state
    question: Is a schedule currently enabled or disabled?
  phrasing_ops: 8
  slug: wowza-schedules-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Server Licenses API from Wowza — 1 operation(s) for server licenses.
  name: Wowza Server Licenses API
  phrasing_intents:
  - id: getServerLicensesConfig
    intent: List server licenses
    question: Which licenses are installed on a server?
  - id: putServerLicensesConfig
    intent: Update a server's license list
    question: How do I install new licenses on a server?
  phrasing_ops: 2
  slug: wowza-server-licenses-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Server Listeners API from Wowza — 1 operation(s) for server listeners.
  name: Wowza Server Listeners API
  phrasing_intents:
  - id: getServerListenersConfig
    intent: List a server's listeners
    question: Which listeners are configured on a Wowza server?
  - id: putServerListenersConfig
    intent: Update a server's listeners
    question: How do I change the listeners on a server?
  phrasing_ops: 2
  slug: wowza-server-listeners-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Server log4j system API from Wowza — 3 operation(s) for server log4j system.
  name: Wowza Server log4j system API
  phrasing_intents:
  - id: getLog4js
    intent: Get a server's log4j configuration
    question: How do I see the log4j configuration of a Wowza server?
  - id: putLog4jsAction
    intent: Tell the log4j system to perform an action
    question: How do I trigger a log4j action on a server?
  - id: putLog4jAction
    intent: Tell a logger to perform an action
    question: How do I tell one specific logger to perform an action?
  phrasing_ops: 3
  slug: wowza-server-log4j-system-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Server MediaCache API from Wowza — 8 operation(s) for server mediacache.
  name: Wowza Server MediaCache API
  phrasing_intents:
  - id: getMediaCacheConfig
    intent: Get the server MediaCache config
    question: What MediaCache settings does my Wowza server use for caching?
  - id: putMediaCacheConfig
    intent: Update the server MediaCache config
    question: How do I change the server MediaCache settings?
  - id: getMediaCacheConfigAdv
    intent: Get advanced MediaCache settings
    question: What advanced MediaCache settings are configured on my server?
  - id: putMediaCacheConfigAdv
    intent: Update advanced MediaCache settings
    question: How do I change advanced MediaCache settings?
  - id: postMediaCacheConfigAdv
    intent: Create an advanced MediaCache config
    question: How do I add a new advanced MediaCache configuration?
  - id: getMediaCacheSourcesConfig
    intent: List MediaCache sources
    question: Which MediaCache sources are configured on my server?
  - id: postMediaCacheSourcesConfig
    intent: Add a MediaCache source
    question: How do I add a new source for MediaCache?
  - id: getMediaCacheSourceConfig
    intent: Get a MediaCache source
    question: What are the settings of one MediaCache source?
  phrasing_ops: 23
  slug: wowza-server-mediacache-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Server MediaCache Version 3 API from Wowza — 6 operation(s) for server mediacache version 3.
  name: Wowza Server MediaCache Version 3 API
  phrasing_intents:
  - id: getMediaCacheConfig3
    intent: Get the server MediaCache config
    question: What is the current MediaCache configuration on my server?
  - id: putMediaCacheConfig3
    intent: Update the server MediaCache config
    question: How do I change the server-wide MediaCache settings?
  - id: getMediaCacheSourcesConfig3
    intent: List MediaCache sources
    question: Which sources are configured for MediaCache on my server?
  - id: postMediaCacheSourcesConfig3
    intent: Add a MediaCache source
    question: How do I add a new source to MediaCache?
  - id: getMediaCacheSourceConfig3
    intent: Get a MediaCache source
    question: What are the settings of one MediaCache source?
  - id: postMediaCacheSourceConfig3
    intent: Create a MediaCache source
    question: How do I create a MediaCache source for a cloud bucket?
  - id: putMediaCacheSourceConfig3
    intent: Update a MediaCache source
    question: How do I change an existing MediaCache source?
  - id: deleteMediaCacheSourceConfig3
    intent: Delete a MediaCache source
    question: How do I remove a MediaCache source?
  phrasing_ops: 17
  slug: wowza-server-mediacache-version-3-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Server MediaCasters API from Wowza — 2 operation(s) for server mediacasters.
  name: Wowza Server MediaCasters API
  phrasing_intents:
  - id: getMediaCastersConfig
    intent: List media casters on a server
    question: Which media casters are configured on a server?
  - id: getMediaCasterConfig
    intent: Get a media caster's configuration
    question: What are the settings of one media caster?
  phrasing_ops: 2
  slug: wowza-server-mediacasters-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Server Monitoring API from Wowza — 2 operation(s) for server monitoring.
  name: Wowza Server Monitoring API
  phrasing_intents:
  - id: getMonitoringConfig
    intent: Get the server monitoring configuration
    question: Is server monitoring enabled on my Wowza server?
  - id: putMonitoringConfig
    intent: Update the server monitoring configuration
    question: How do I turn on server monitoring for a server?
  - id: getHistoricServerStatistics
    intent: Get historical server statistics
    question: What were my server's historical statistics over the last day?
  phrasing_ops: 3
  slug: wowza-server-monitoring-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Server Publishers API from Wowza — 2 operation(s) for server publishers.
  name: Wowza Server Publishers API
  phrasing_intents:
  - id: getPublishersConfig
    intent: List publishers on a server
    question: Which publishers are configured on my Wowza server?
  - id: postPublishersConfig
    intent: Add a publisher to a server
    question: How do I add a new publisher account to a server?
  - id: getPublisherConfig
    intent: Get a publisher's configuration
    question: What password and description does a publisher have?
  - id: postPublisherConfig
    intent: Create a server publisher
    question: How do I add a new publisher on a Wowza server?
  - id: deletePublisherConfig
    intent: Delete a publisher configuration
    question: How do I remove a publisher from a server?
  phrasing_ops: 5
  slug: wowza-server-publishers-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Server Publishers Version 3 API from Wowza — 2 operation(s) for server publishers version 3.
  name: Wowza Server Publishers Version 3 API
  phrasing_intents:
  - id: getPublishersConfig3
    intent: List publishers on a server
    question: Which publishers are configured on a server?
  - id: postPublishersConfig3
    intent: Add a publisher to a server
    question: How do I add a new publisher to a server?
  - id: putPublisherConfig3
    intent: Update a publisher's configuration
    question: How do I change an existing publisher's password?
  - id: getPublisherConfig3
    intent: Get a publisher's configuration
    question: What password and description does a publisher have?
  - id: postPublisherConfig3
    intent: Create a publisher configuration
    question: How do I create a new publisher config on a server?
  - id: deletePublisherConfig3
    intent: Delete a publisher
    question: How do I remove a publisher from a server?
  phrasing_ops: 6
  slug: wowza-server-publishers-version-3-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Server Status API from Wowza — 1 operation(s) for server status.
  name: Wowza Server Status API
  phrasing_intents:
  - id: getServerStatusConfig
    intent: Get the status of a server
    question: Is my Wowza server up and running?
  phrasing_ops: 1
  slug: wowza-server-status-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Server Transcoder API from Wowza — 1 operation(s) for server transcoder.
  name: Wowza Server Transcoder API
  phrasing_intents:
  - id: getTranscoderConfig
    intent: Get the server transcoder configuration
    question: What transcoder settings are configured on my server?
  phrasing_ops: 1
  slug: wowza-server-transcoder-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Server Tuning API from Wowza — 1 operation(s) for server tuning.
  name: Wowza Server Tuning API
  phrasing_intents:
  - id: getServerTuneConfig
    intent: Get a server's tuning configuration
    question: What tuning settings are currently applied to a server?
  - id: putServerTuneConfig
    intent: Tune a server's JVM settings
    question: How do I change the heap size and garbage collector settings on a Wowza Streaming Engine server?
  phrasing_ops: 2
  slug: wowza-server-tuning-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Server Users API from Wowza — 2 operation(s) for server users.
  name: Wowza Server Users API
  phrasing_intents:
  - id: getUsersConfig
    intent: List server users
    question: Who are the users configured on my Wowza server?
  - id: postUsersConfig
    intent: Create a server user
    question: How do I add a new login for people who manage my streaming server?
  - id: getUserConfig
    intent: Get a server user
    question: What groups and realm does a particular server user have?
  - id: putUserConfig
    intent: Update a server user
    question: How do I change an existing server user's password?
  - id: postUserConfig
    intent: Create a server user
    question: How do I create a new user account on a Wowza server?
  - id: deleteUserConfig
    intent: Delete a server user
    question: How do I remove a user from a Wowza server?
  phrasing_ops: 6
  slug: wowza-server-users-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Servers Configuration API from Wowza — 12 operation(s) for servers configuration.
  name: Wowza Servers Configuration API
  phrasing_intents:
  - id: getServersConfig
    intent: List streaming servers
    question: Which Wowza Streaming Engine servers are configured?
  - id: getServerConfig
    intent: Get a server's configuration
    question: How do I read the configuration of one Wowza server?
  - id: putServerConfig
    intent: Update a server's configuration
    question: How do I change a Wowza server's port or IP address?
  - id: putServerAction
    intent: Perform an action on a server
    question: How do I restart a Wowza server?
  - id: getServerConfigAdv
    intent: Get a server's advanced config
    question: How do I read the advanced settings of a Wowza server?
  - id: putServerConfigAdv
    intent: Update a server's advanced config
    question: How do I change the advanced settings of a Wowza server?
  - id: getServerLogFilesConfig
    intent: List a server's log files
    question: Which log files does a Wowza server produce?
  - id: getServerLogFileConfig
    intent: Read a server log file
    question: How do I read the last 100 lines of a Wowza server log?
  phrasing_ops: 15
  slug: wowza-servers-configuration-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: <blockquote>The <strong>storage</strong> operations are deprecated in 2.0. Operations related to peak and current storage for an account.
  name: Wowza Storage API
  phrasing_intents:
  - id: usageStoragePeakRecordingIndex
    intent: Get peak recording storage usage
    question: What was the highest amount of recording and VOD storage my account used in a billing period?
  - id: usageStorageCurrentRecordingIndex
    intent: Get current recording storage usage
    question: How much recording and VOD storage is my account using right now?
  phrasing_ops: 2
  slug: wowza-storage-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: 'Operations related to stream sources. You can create a Wowza stream source and associate it to a live stream or transcoder. ### Wowza Stream Sources When you set up a Wowza stream source with a live s'
  name: Wowza Stream Sources API
  phrasing_intents:
  - id: listStreamSources
    intent: List Wowza stream sources
    question: Which Wowza stream sources do I have set up for automatic transcoder control?
  - id: createWowzaStreamSource
    intent: Create a Wowza stream source
    question: How do I set up a Wowza stream source so the transcoder starts and stops automatically?
  - id: showWowzaStreamSource
    intent: Get a Wowza stream source
    question: What details are stored on one Wowza stream source?
  - id: updateWowzaStreamSource
    intent: Update a Wowza stream source
    question: Can I change the settings of an existing Wowza stream source?
  - id: deleteWowzaStreamSource
    intent: Delete a Wowza stream source
    question: How do I remove a Wowza stream source I no longer need?
  phrasing_ops: 5
  slug: wowza-stream-sources-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: 'Operations related to stream targets. A stream target is a destination for a stream. Stream targets can be Wowza Video edge resources; custom, external destinations, target destinations. ### Wowza CDN'
  name: Wowza Stream Targets API
  phrasing_intents:
  - id: listStreamTargets
    intent: List all stream targets
    question: Which Wowza CDN and custom stream targets do I have?
  - id: showStreamTarget
    intent: Get a stream target
    question: What are the details of a specific stream target?
  - id: createCustomStreamTarget
    intent: Create a custom stream target
    question: How do I send my stream to an external third-party destination?
  - id: listCustomStreamTargets
    intent: List custom stream targets
    question: What custom stream targets have I set up for third-party destinations?
  - id: showCustomStreamTarget
    intent: Get a custom stream target
    question: What are the settings of one custom stream target?
  - id: updateCustomStreamTarget
    intent: Update a custom stream target
    question: Can I change the settings of an existing custom stream target?
  - id: deleteCustomStreamTarget
    intent: Delete a custom stream target
    question: How do I remove a custom stream target I no longer use?
  - id: createFastlyStreamTarget
    intent: Create a Wowza CDN stream target
    question: How do I deliver my stream over the Wowza CDN?
  phrasing_ops: 17
  slug: wowza-stream-targets-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: 'Operations related to transcoders, output renditions, and output stream targets. ### Transcoders Wowza Video transcoders allow you to customize transcoding processes by creating transcoders that are o'
  name: Wowza Transcoders API
  phrasing_intents:
  - id: createTranscoder
    intent: Create a transcoding transcoder
    question: How do I create a transcoder for live streaming?
  - id: listTranscoders
    intent: List transcoding transcoders
    question: Which transcoding transcoders do I have?
  - id: showTranscoder
    intent: Get a transcoding transcoder
    question: What are the details of one transcoder?
  - id: updateTranscoder
    intent: Update a transcoding transcoder
    question: How do I change a transcoder's settings?
  - id: deleteTranscoder
    intent: Delete a transcoding transcoder
    question: How do I delete a transcoder?
  - id: enableAllStreamTargetsTranscoder
    intent: Enable all stream targets of a transcoder
    question: How do I turn on every stream target on a transcoder?
  - id: disableAllStreamTargetsTranscoder
    intent: Disable all stream targets on a transcoder
    question: How do I stop a transcoder from publishing its streams to all its stream targets at once?
  - id: startTranscoder
    intent: Start a transcoding transcoder
    question: How do I start a transcoder?
  phrasing_ops: 36
  slug: wowza-transcoders-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: Operations related to stream analytics for an account.
  name: Wowza Usage Account API
  phrasing_intents:
  - id: showUsageAccountIndex
    intent: Get CDN usage for my account
    question: How much CDN bandwidth has my account used?
  phrasing_ops: 1
  slug: wowza-usage-account-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: Operations related to stream target analytics, including CDN usage and viewer data.
  name: Wowza Usage API
  phrasing_intents:
  - id: usageStreamTargetsIndex
    intent: Get CDN usage for all stream targets
    question: How much CDN bandwidth did each of my stream targets use?
  - id: showUsageStreamTarget
    intent: Get CDN usage for one stream target
    question: How much bandwidth did a specific stream target use?
  - id: summmaryUsageStreamTarget
    intent: Summarize stream target usage
    question: What is the total CDN usage across all stream targets?
  phrasing_ops: 3
  slug: wowza-usage-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: Operations related to real-time streams analytics.
  name: Wowza Usage Real Time Streams API
  phrasing_intents:
  - id: usageRealTimeStreamsIndex
    intent: Get CDN usage for all real-time streams
    question: How much CDN bandwidth did all my live streams use today?
  - id: showUsageRealTimeStream
    intent: Get CDN usage for one real-time stream
    question: How much bandwidth did a specific live stream use?
  - id: summmaryUsageRealtimeStream
    intent: Summarize real-time stream usage
    question: What is the total CDN usage across all my live streams?
  phrasing_ops: 3
  slug: wowza-usage-real-time-streams-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: Operations related to transcoder analytics.
  name: Wowza Usage Transcoders API
  phrasing_intents:
  - id: usageTranscodersIndex
    intent: Show transcoder egress usage for all transcoders
    question: How much egress has each transcoder used across the account?
  - id: showUsageTranscoder
    intent: Show transcoder egress usage for one transcoder
    question: How much egress has a single transcoder used?
  - id: summaryUsageTranscoder
    intent: Summarize transcoder egress usage
    question: What is the total transcoder egress usage for the account?
  phrasing_ops: 3
  slug: wowza-usage-transcoders-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: <blockquote>The <strong>VOD stream</strong> operations are deprecated in 2.0. Operations related to video on demand (VOD) stream analytics.
  name: Wowza Usage Vod Streams API
  phrasing_intents:
  - id: usageVODStreamsIndex
    intent: List CDN usage for all VOD streams
    question: How much data did every VOD stream in my account use on the CDN?
  - id: showUsageVODStream
    intent: Get CDN usage for one VOD stream
    question: How many unique viewers did one VOD stream have?
  - id: summmaryUsageVODStream
    intent: Summarize VOD stream CDN usage
    question: What is the total CDN usage across all VOD streams?
  phrasing_ops: 3
  slug: wowza-usage-vod-streams-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: Operations related to uploading and categorizing videos.
  name: Wowza Videos API
  phrasing_intents:
  - id: createVideo
    intent: Upload a video
    question: How do I upload a video from my computer?
  - id: listVideos
    intent: List videos
    question: Which videos have I uploaded?
  - id: getSingleVideo
    intent: Get a video
    question: What are the details of one video?
  - id: patchVideo
    intent: Update a video's metadata
    question: Can I change a video's title or description?
  - id: reuploadVideo
    intent: Re-upload a video
    question: How do I re-upload a video file?
  - id: deleteVideo
    intent: Delete a video
    question: How do I delete a video and its files?
  phrasing_ops: 6
  slug: wowza-videos-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Virtual Hosts API from Wowza — 42 operation(s) for virtual hosts.
  name: Wowza Virtual Hosts API
  phrasing_intents:
  - id: getVHostsConfig
    intent: List virtual hosts on a server
    question: Which virtual hosts are configured on my Wowza server?
  - id: getVHostConfig
    intent: Get a virtual host's configuration
    question: What settings does a particular vhost have?
  - id: putVHostConfig
    intent: Update a virtual host's configuration
    question: How do I change the host ports or SRT listener on a vhost?
  - id: putVHostAction
    intent: Perform an action on a virtual host
    question: Can I restart or reload a vhost?
  - id: getVHostConfigAdv
    intent: Get a virtual host's advanced config
    question: How do I read the advanced configuration of a Wowza virtual host?
  - id: putVHostConfigAdv
    intent: Update a vhost's advanced configuration
    question: How do I change advanced settings on a vhost?
  - id: getHostPortsConfig
    intent: List host ports for a vhost
    question: Which host ports are configured on a vhost?
  - id: getHostPortConfig
    intent: Get a host port's configuration
    question: What settings does a specific vhost port have?
  phrasing_ops: 84
  slug: wowza-virtual-hosts-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: <blockquote>The <strong>VOD stream</strong> operations are deprecated in 2.0. Use the <strong>/videos</strong> endpoints instead.</blockquote> Operations related to video on demand (VOD) streams, whic
  name: Wowza Vod Streams API
  phrasing_intents:
  - id: listVODStreams
    intent: List VOD streams (deprecated)
    question: Which VOD streams do I have in Wowza Streaming Cloud?
  - id: showVODStream
    intent: Get a VOD stream (deprecated)
    question: What are the details of one VOD stream?
  - id: updateVODStream
    intent: Update a VOD stream (deprecated)
    question: Can I rename or relabel a VOD stream?
  - id: deleteVODStream
    intent: Delete a VOD stream (deprecated)
    question: How do I delete a VOD stream?
  phrasing_ops: 4
  slug: wowza-vod-streams-api
- baseURL: https://api.video.wowza.com/api/v2.0
  baseurl_source: declared
  description: The Webhooks API from Wowza — 6 operation(s) for webhooks.
  name: Wowza Webhooks API
  phrasing_intents:
  - id: getWebhooksConfig
    intent: Get the webhook configuration
    question: What webhooks are configured on my Wowza server?
  - id: putWebhooksConfig
    intent: Replace the webhook configuration
    question: How do I replace the entire webhook configuration on a server?
  - id: getFiltersList
    intent: List webhook filters
    question: Which filters are configured for webhooks on my server?
  - id: postFiltersList
    intent: Create a webhook filter list
    question: How do I create a new list of webhook filters?
  - id: getFilterItem
    intent: Get a webhook filter
    question: What criteria does one webhook filter use?
  - id: putFilterItem
    intent: Create or replace a webhook filter
    question: How do I create a webhook filter that retries a failed target?
  - id: deleteFilterItem
    intent: Delete a webhook filter
    question: How do I remove a webhook filter?
  - id: getSourceItem
    intent: Get the webhook source
    question: Where are webhooks coming from on my server?
  phrasing_ops: 14
  slug: wowza-webhooks-api
- baseURL: https://www.wowza.com/video/player
  baseurl_source: declared
  description: Operations related to Real-Time Streaming at Scale. If your audience is fewer than 300 viewers or you want to deliver a stream in near real time alongside other delivery protocols, use our WebRTC solu
  name: Wowza Realtime API
  phrasing_intents:
  - id: createRealTimeStream
    intent: Create a real-time stream
    question: How do I start a new live stream?
  - id: listRealTimeStreams
    intent: List real-time streams
    question: Which live streams are running on my Wowza Streaming Cloud account?
  - id: showRealTimeStream
    intent: Get a real-time stream's details
    question: What are the details of one live stream?
  - id: updateRealTimeStream
    intent: Update a real-time stream
    question: Can I change the settings of an existing live stream?
  - id: deleteRealTimeStream
    intent: Delete a real-time stream
    question: How do I delete a live stream I no longer need?
  - id: showRealTimeStreamState
    intent: Get a real-time stream's state
    question: Is my live stream currently running or stopped?
  - id: stopRealTimeStream
    intent: Stop a real-time stream
    question: How do I stop a live stream that is still running?
  phrasing_ops: 7
  slug: wowza-realtime-api
artifact_total: 145
collections:
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication API
  slug: open-wowza-advanced-token-authentication-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication analytics_engagement API
  slug: open-wowza-analytics-engagement-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication analytics_ingest API
  slug: open-wowza-analytics-ingest-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication analytics_popularity API
  slug: open-wowza-analytics-popularity-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication analytics_viewers API
  slug: open-wowza-analytics-viewers-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Applications API
  slug: open-wowza-applications-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication assets API
  slug: open-wowza-assets-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication categories API
  slug: open-wowza-categories-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication clipping API
  slug: open-wowza-clipping-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication live_streams API
  slug: open-wowza-live-streams-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Machine Stats API
  slug: open-wowza-machine-stats-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication players API
  slug: open-wowza-players-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication quality_of_experience API
  slug: open-wowza-quality-of-experience-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication real_time API
  slug: open-wowza-real-time-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication recordings API
  slug: open-wowza-recordings-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication REST information API
  slug: open-wowza-rest-information-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication schedules API
  slug: open-wowza-schedules-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Server Licenses API
  slug: open-wowza-server-licenses-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Server Listeners API
  slug: open-wowza-server-listeners-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Server log4j system API
  slug: open-wowza-server-log4j-system-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Server MediaCache API
  slug: open-wowza-server-mediacache-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Server MediaCache Version 3 API
  slug: open-wowza-server-mediacache-version-3-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Server MediaCasters API
  slug: open-wowza-server-mediacasters-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Server Monitoring API
  slug: open-wowza-server-monitoring-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Server Publishers API
  slug: open-wowza-server-publishers-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Server Publishers Version 3 API
  slug: open-wowza-server-publishers-version-3-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Server Status API
  slug: open-wowza-server-status-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Server Transcoder API
  slug: open-wowza-server-transcoder-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Server Tuning API
  slug: open-wowza-server-tuning-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Server Users API
  slug: open-wowza-server-users-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Servers Configuration API
  slug: open-wowza-servers-configuration-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication storage API
  slug: open-wowza-storage-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication stream_sources API
  slug: open-wowza-stream-sources-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication stream_targets API
  slug: open-wowza-stream-targets-api
- collection_type: open
  name: Wowza Streaming Engine REST API
  slug: open-wowza-streaming-engine
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication transcoders API
  slug: open-wowza-transcoders-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication usage_account API
  slug: open-wowza-usage-account-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication usage API
  slug: open-wowza-usage-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication usage_real_time_streams API
  slug: open-wowza-usage-real-time-streams-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication usage_transcoders API
  slug: open-wowza-usage-transcoders-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication usage_vod_streams API
  slug: open-wowza-usage-vod-streams-api
- collection_type: open
  name: Wowza Video REST API Reference Documentation
  slug: open-wowza-video
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication videos API
  slug: open-wowza-videos-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Virtual Hosts API
  slug: open-wowza-virtual-hosts-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication vod_streams API
  slug: open-wowza-vod-streams-api
- collection_type: open
  name: Wowza Streaming Engine REST advanced_token_authentication Webhooks API
  slug: open-wowza-webhooks-api
common:
- group: operate
  href: https://artifacts.apis.io/wowza/rate-limits/wowza-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wowza-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wowza.com/pricing
- group: commercial
  href: https://artifacts.apis.io/wowza/plans/wowza-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wowza-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.wowza.com/
- group: other
  href: https://artifacts.apis.io/wowza/capabilities/wowza-capability-edges.yml
  title: Wowza Business Capability Map
  type: CapabilityMap
  url: capabilities/wowza-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/wowza/agentic-access/wowza-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wowza-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wowza/security/wowza-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wowza-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wowza/authentication/wowza-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wowza-authentication.yml
- group: start
  title: Wowza Website
  type: Portal
  url: https://www.wowza.com
- group: docs
  title: Wowza Developer Portal
  type: Documentation
  url: https://developer.wowza.com/
- group: docs
  title: Wowza Documentation
  type: Documentation
  url: https://www.wowza.com/docs
- group: docs
  title: Wowza Developer APIs and SDKs Hub
  type: Documentation
  url: https://www.wowza.com/docs/wowza-developer-apis-and-sdks
- group: docs
  title: Wowza Video API Reference
  type: APIReference
  url: https://developer.wowza.com/docs/wowza-video/api/video/openapi
- group: start
  title: Free Trial
  type: Signup
  url: https://www.wowza.com/free-trial
- group: start
  title: Wowza Video Console
  type: Console
  url: https://cloud.wowza.com/
- group: commercial
  title: Pricing
  type: Pricing
  url: https://www.wowza.com/pricing
- group: commercial
  title: Wowza Video Pricing
  type: Pricing
  url: https://www.wowza.com/pricing/video
- group: commercial
  title: Wowza Store
  type: Pricing
  url: https://store.wowza.com/
- group: commercial
  title: Terms of Use
  type: TermsOfService
  url: https://www.wowza.com/legal/terms-of-use
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.wowza.com/legal/privacy
- group: operate
  title: System Status
  type: StatusPage
  url: https://status.wowza.com
- group: operate
  title: Wowza Support Center
  type: Support
  url: https://support.wowza.com/hc
- group: operate
  title: Wowza Community Forums
  type: Forums
  url: https://www.wowza.com/community/index.html
- group: company
  title: Wowza Blog
  type: Blog
  url: https://www.wowza.com/blog
- group: operate
  title: Wowza Video Release Notes
  type: ChangeLog
  url: https://www.wowza.com/docs/wowza-video-release-notes
- group: company
  title: About Wowza
  type: About
  url: https://www.wowza.com/about
- group: build
  title: WowzaMediaSystems GitHub Organization
  type: GitHubOrganization
  url: https://github.com/WowzaMediaSystems
- group: build
  title: Wowza Video API Postman Collections
  type: SDKs
  url: https://github.com/WowzaMediaSystems/wowza-video-api-demos-postman
- group: build
  title: WSE REST Library — PHP
  type: SDKs
  url: https://github.com/WowzaMediaSystems/wse-rest-library-php
- group: build
  title: Wowza Streaming Cloud SDK — Java (archived)
  type: SDKs
  url: https://github.com/WowzaMediaSystems/wsc-sdk-java
- group: build
  title: Wowza Streaming Cloud SDK — Ruby (archived)
  type: SDKs
  url: https://github.com/WowzaMediaSystems/wsc-sdk-ruby
- group: build
  title: Wowza Streaming Cloud REST API Examples — Ruby
  type: SDKs
  url: https://github.com/WowzaMediaSystems/wsc-api-examples-ruby
- group: build
  title: Wowza Streaming Engine MCP Server
  type: SDKs
  url: https://github.com/WowzaMediaSystems/wowza-streaming-engine-mcp
- group: build
  title: Wowza Video Intelligence Framework
  type: SDKs
  url: https://github.com/WowzaMediaSystems/wowza-video-intelligence-framework
- group: build
  title: Wowza Developer Guides
  type: SDKs
  url: https://github.com/WowzaMediaSystems/dev-guides
- group: company
  title: Wowza LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/wowza-media-systems
- group: company
  title: Wowza on X/Twitter
  type: Twitter
  url: https://twitter.com/wowzamedia
- group: learn
  title: Wowza YouTube
  type: YouTube
  url: https://www.youtube.com/user/WowzaMediaSystems
- group: commercial
  href: https://artifacts.apis.io/wowza/terms/wowza-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wowza-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wowza/privacy/wowza-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wowza-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wowza/eligibility/wowza-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wowza-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/wowza/data-license/wowza-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/wowza-data-license.yml
created: '2026-05-25'
description: Wowza is a Denver, Colorado-based video streaming infrastructure provider that has been simplifying live and on-demand streaming since 2007. The platform spans three flagship products — Wowza Streaming Engine (a self-hosted, on-prem/cloud/edge media server supporting RTMP, RTSP, SRT, WebRTC, HLS, and MPEG-DASH), Wowza Video (a fully managed, cloud-based streaming platform with a v2.0 REST API for live streams, transcoders, stream sources, stream targets, schedules, real-time streams, videos, categories, viewer analytics, ingest data, engagement, popularity, and quality-of-experience monitoring), and Wowza Flowplayer (a commercial-grade HTML5 video player with iOS, tvOS, and Android SDKs, DRM, ad insertion, and 30+ modular plugins). Wowza powers over 200,000 streaming instances across 140 countries, serving security and surveillance, law enforcement, government and defense, sports and live events, smart cities, industrial monitoring, healthcare, and OTT customers. Developer surface
  includes a public OpenAPI 3.0 specification for Wowza Video, a Swagger-derived OpenAPI 3.0 specification for Wowza Streaming Engine's REST API (default base http://localhost:8087), a Java API for extending Streaming Engine via plugins, a Wowza IDE, Postman collections, and a large public WowzaMediaSystems GitHub organization of plugins, modules, sample apps, and language SDKs.
features:
- description: Wowza Streaming Engine runs on prem, in the cloud, hybrid, or at the edge with full operator control.
  name: Self-Hosted Media Server
- description: Wowza Video is a fully managed live and VOD streaming platform with REST API control.
  name: Managed Cloud Streaming
- description: RTMP, RTSP, SRT, WebRTC, HLS, MPEG-DASH ingest and delivery across both Engine and Video products.
  name: Broad Protocol Support
- description: WebRTC-based Wowza Real-Time Streaming delivers sub-second latency at scale.
  name: Sub-Second Real-Time Streaming
- description: GPU-accelerated transcoding for ABR ladders, format conversion, and packaging into HLS and MPEG-DASH.
  name: Live and On-Demand Transcoding
- description: Restream to YouTube, Facebook, Twitch, Akamai, AWS Elemental MediaStore, custom CDNs, and SRT endpoints.
  name: Stream Targets and Push Publishing
- description: Commercial-grade HTML5 player with iOS, tvOS, and Android SDKs, DRM, ads, and 30+ plugins.
  name: Wowza Flowplayer HTML5 Player
- description: Live DVR window plus automatic live-to-VOD archiving for replays and clipping workflows.
  name: nDVR and Live-to-VOD
- description: First-class webhook events from both Wowza Streaming Engine and Wowza Video for stream lifecycle, transcoder, and analytics signals.
  name: Webhooks
- description: Wowza Video exposes ingest, engagement, popularity, viewer, and quality-of-experience analytics via REST.
  name: Viewer and QoE Analytics
- description: Streaming Engine Java API plus a Wowza IDE for building custom server listeners, application modules, HTTP providers, and media reader/writer plugins.
  name: Java Plugin Framework
- description: Wowza ships official Postman collections, a public OpenAPI 3.0 spec for Wowza Video, and a Swagger-derived OpenAPI 3.0 spec for the Streaming Engine REST API.
  name: Postman and Swagger Tooling
- description: Open-source MCP server enabling AI agents to control Wowza Streaming Engine via the Model Context Protocol.
  name: Wowza Streaming Engine MCP
- description: Plugin framework for integrating AI/ML inference (ASR, captions, object detection, ONVIF) into the streaming pipeline.
  name: Video Intelligence Framework
finops:
- has_sources: true
  method: derived
  name: Wowza Finops
  primary_unit: instance
  service_category: ''
  slug: wowza-finops
  template: false
image: https://www.wowza.com/wp-content/themes/wowza/assets/img/wowza-favicon.svg
integrations:
- description: Push Publishing profiles, signed token validation, and HLS Akamai targets are first-class.
  name: Akamai
- description: Streaming Engine S3 upload plugin and AWS-region Wowza Video deployments.
  name: AWS S3
- description: Standard CDN target for Wowza Video and Streaming Engine output.
  name: Amazon CloudFront
- description: Native restreaming/push-publishing target.
  name: YouTube Live
- description: Native restreaming/push-publishing target.
  name: Facebook Live
- description: Native restreaming/push-publishing target.
  name: Twitch
- description: Official Postman collections for both Wowza Video and Streaming Engine REST APIs.
  name: Postman
- description: Official OpenAPI 3.0 specs published for Wowza Video and Wowza Streaming Engine.
  name: Swagger / OpenAPI
- description: First-class SRT ingest and egress support for low-latency contribution.
  name: SRT Alliance
- description: WSE plugin for ingesting ONVIF IP camera streams in surveillance deployments.
  name: ONVIF
- description: WSE caption handler plugins that generate captions via Azure Speech Services or OpenAI Whisper.
  name: Azure Speech and OpenAI Whisper
- description: Official Wowza Streaming Engine MCP server lets AI agents drive Engine via MCP.
  name: Model Context Protocol (MCP)
- description: WSE analytics plugin reports streaming statistics into Google Analytics.
  name: Google Analytics
layout: provider
modified: '2026-05-25'
name: Wowza
nav: Providers
network: true
overview: 'Wowza publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 48 APIs, including Advanced Token Authentication API, Analytics Engagement API, Analytics Ingest API, and 45 more. Tagged areas include Video, Streaming, Live Streaming, Video-on-Demand, and Transcoding.


  The Wowza catalog on APIs.io includes 1 Spectral governance ruleset.


  Wowza''s developer surface includes pricing, authentication, developer portal, documentation, API reference, signup flow, developer console, and 35 more developer resources.'
plans:
- name: Wowza Plans Pricing
  plan_count: 3
  slug: wowza-plans-pricing
- name: Wowza Price Estimates
  plan_count: 0
  slug: wowza-price-estimates
random_paper: 8
rate_limits:
- limit_count: 0
  name: Wowza Rate Limits
  slug: wowza-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Wowza API Rules
  rule_count: 59
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 13
  slug: wowza-rules
score:
  band: strong
  composite: 57.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 58.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.88
  coverage:
    artifact_dirs: 26
    catalog_earned: 51.5
    catalog_earned_first_party: 12.0
    catalog_gap: 63.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 13.6
    contract_quality: 56.7
    developer_ergonomics: 79.1
    discoverability: 64.3
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 57.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 56.8
      total: 44
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/wowza/wowza-2026-06-20T201630.png
security:
- kind: authentication
  name: Wowza Authentication
  slug: wowza-authentication
  summary_line: http · 3 schemes
- kind: domain-security
  name: Wowza Domain Security
  slug: wowza-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wowza
solutions:
- description: Self-hosted media server licensed monthly, annually, or as a one-time perpetual purchase for on-prem, cloud, hybrid, and edge deployment.
  name: Wowza Streaming Engine
- description: Fully managed cloud streaming platform with REST API, hosted Flowplayer, transcoders, stream targets, real-time streaming, and analytics.
  name: Wowza Video
- description: Combined Wowza Streaming Engine and Wowza Video deployment for flexible hybrid topologies.
  name: Wowza Hybrid Cloud
- description: Standalone HTML5 video player with SDKs, DRM, ads, and plugins — bundled with Wowza Video or sold separately.
  name: Wowza Flowplayer
- description: WebRTC-based sub-second latency live streaming service for interactive applications.
  name: Wowza Real-Time Streaming
- description: Custom deployment, integration, and Wowza Streaming Engine plugin development engagements.
  name: Professional Services
tags:
- Video
- Streaming
- Live Streaming
- Video-on-Demand
- Transcoding
- Media Server
- RTMP
- RTSP
- SRT
- WebRTC
- HLS
- MPEG-DASH
- Real-Time Streaming
- Low Latency
- Video Player
- HTML5 Player
- DRM
- CDN
- Video Analytics
- QoE
- Webhook
- Edge
- Surveillance
- OTT
use_cases:
- description: 24/7 live monitoring for security operations, law enforcement, and physical security with RTSP ingest.
  name: Security and Video Surveillance
- description: Mission-critical streaming for defense, intelligence, and government agencies — including tactical and ISR workflows.
  name: Government and Defense
- description: Low-latency live event production and distribution, including auction, betting, and interactive sports use cases.
  name: Sports and Live Events
- description: VOD and live OTT services with ABR delivery, DRM, and analytics.
  name: OTT Streaming
- description: Edge-deployed media servers for traffic, infrastructure, and industrial IoT camera feeds.
  name: Smart Cities and Industrial Monitoring
- description: Secure live and recorded video for telemedicine, surgical observation, and medical education.
  name: Healthcare and Telemedicine
- description: WebRTC-powered sub-second video for auctions, gaming, fitness, and two-way interactive experiences.
  name: Interactive and Real-Time Apps
- description: SRT contribution feeds, contribution-to-CDN workflows, and live-to-VOD archiving for broadcasters.
  name: Broadcasting and Media
- description: Live lectures, recorded course content, and interactive classroom video.
  name: Education and E-Learning
- description: Multi-platform restreaming and on-prem capture for religious organizations.
  name: Houses of Worship
website: https://www.wowza.com/
---
