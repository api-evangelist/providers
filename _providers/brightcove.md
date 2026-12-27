---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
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
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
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
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 155
  human_in_the_loop: 6
  name: Brightcove Agentic Access
  operation_count: 288
  slug: brightcove-agentic-access
  summary_line: 288 operations · 155 acting · 6 human-in-the-loop
api_count: 12
apis:
- description: Handles ingestion of videos and media assets into Video Cloud, supporting remote URL ingestion and upload from local files.
  name: Brightcove Dynamic Ingest API
  slug: brightcove-dynamic-ingest-api
- description: Retrieves analytics data programmatically for Video Cloud accounts, including dimensions like device type, geography, player, and video performance metrics.
  name: Brightcove Analytics API
  slug: brightcove-analytics-api
- description: Fetches video and playlist data for players and mobile apps, providing optimized delivery of media metadata and playback URLs.
  name: Brightcove Playback API
  slug: brightcove-playback-api
- description: Creates, edits, and manages Brightcove players as publishable resources with full configuration control.
  name: Brightcove Player Management API
  slug: brightcove-player-management-api
- description: Creates and manages live streams with comprehensive streaming controls including RTMP, RTP, RTP-FEC, and SRT input protocols and HLS output delivery.
  name: Brightcove Live API
  slug: brightcove-live-api
- description: Implements OAuth 2.0 client credentials flow for managing credentials and obtaining access tokens for all Brightcove REST APIs.
  name: Brightcove OAuth API
  slug: brightcove-oauth-api
- baseURL: https://ssai.api.brightcove.com/v1
  baseurl_source: declared
  description: Enables server-side ad stitching directly into video streams, supporting VOD and live stream monetization with seamless ad insertion.
  name: Brightcove SSAI API
  phrasing_intents:
  - id: CreateAdConfiguration
    intent: Create a server-side ad application
    question: How do I create an ad application for server-side ad insertion?
  - id: GetuserAdConfigurations
    intent: List my server-side ad applications
    question: Which ad applications for server-side ad insertion have I created?
  - id: GetAccountAdConfigurations
    intent: List an account's server-side ad applications
    question: What server-side ad applications exist for another account?
  - id: GetAdConfiguration
    intent: Get a server-side ad application
    question: How do I look up one SSAI ad application by its ID?
  - id: UpdateAdConfiguration
    intent: Update a server-side ad application
    question: How do I change the configuration of an existing SSAI ad application?
  - id: DeleteAdConfiguration
    intent: Delete a server-side ad application
    question: How do I delete a server-side ad application?
  - id: CreateBeaconSet
    intent: Create a beacon set
    question: How do I create a beacon set for ad tracking beacons?
  - id: GetBeaconSetsForUser
    intent: List my beacon sets
    question: Which beacon sets have I created for ad tracking?
  phrasing_ops: 15
  slug: brightcove-ssai-api
- description: Manages profiles that define video processing during ingestion, controlling encoding settings and rendition creation.
  name: Brightcove Ingest Profiles API
  slug: brightcove-ingest-profiles-api
- baseURL: https://delivery-rules.api.brightcove.com
  baseurl_source: declared
  description: Customizes media delivery to meet specific business objectives, enabling conditional logic for rendition selection and CDN routing.
  name: Brightcove Delivery Rules API
  phrasing_intents:
  - id: getDeliveryRules
    intent: Get an account's delivery rules
    question: What Conditions and Actions make up my account's Delivery Rules?
  phrasing_ops: 1
  slug: brightcove-delivery-rules-api
- description: Manages cloud-based linear channel playout with EPG (Electronic Programming Guide) and Channels APIs for scheduled programming.
  name: Brightcove Cloud Playout APIs
  slug: brightcove-cloud-playout-apis
- description: Retrieves viewing event and lead data for marketing automation workflows, enabling integration with MAP and CRM platforms.
  name: Brightcove Audience API
  slug: brightcove-audience-api
- description: Retrieves social sharing status and history for videos distributed to social media platforms.
  name: Brightcove Social API
  slug: brightcove-social-api
- description: Provides scalable playback management including DRM, concurrency controls, and geographic and domain restrictions.
  name: Brightcove Playback Restrictions API
  slug: brightcove-playback-restrictions-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Get access tokens to authenticate API requests.
  name: Brightcove Access Tokens API
  phrasing_intents:
  - id: CreateAccessToken
    intent: Get a temporary access token for API requests
    question: How do I get a short-lived token to call the Brightcove APIs?
  phrasing_ops: 1
  slug: brightcove-access-tokens-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Operations for managing default profiles for the account.
  name: Brightcove Account Configuration API
  phrasing_intents:
  - id: GetDefaultProfile
    intent: Get the account's default ingest profile
    question: What is the default ingest profile for my Brightcove account?
  - id: UpdateDefaultProfile
    intent: Update an account's existing default profile configuration
    question: How do I change the default ingest profile on an existing account configuration?
  - id: SetDefaultProfile
    intent: Set an ingest profile as the account default
    question: Which call sets an ingest profile as the account default without needing the configuration id?
  phrasing_ops: 3
  slug: brightcove-account-configuration-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Operations for tracking ad calls - used primarily for debugging.
  name: Brightcove Ad Call Tracking API
  phrasing_intents:
  - id: createAdTrace
    intent: Trace ads for server-side ad insertion
    question: How do I get a VMAP for a server-side ad insert session without an ad config id?
  - id: getAdCalls
    intent: List ad calls for an SSAI session
    question: Which ad requests were made during a server-side ad insert session?
  phrasing_ops: 2
  slug: brightcove-ad-call-tracking-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Operations for managing ad configurations.
  name: Brightcove Ad Configurations API
  phrasing_intents:
  - id: getAdConfigurations
    intent: List server-side ad configurations
    question: What server-side ad insertion configurations are set up on my account?
  - id: createAdConfigurations
    intent: Create a server-side ad configuration
    question: How do I create a new server-side ad insertion profile?
  - id: getAdConfiguration
    intent: Get a server-side ad configuration
    question: What VMAP and beacon settings does a specific SSAI configuration have?
  - id: updateAdConfigurations
    intent: Update a server-side ad configuration
    question: How do I change the name or beacon templates of an existing SSAI profile?
  phrasing_ops: 4
  slug: brightcove-ad-configurations-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Full analytics reports with many options for filtering, date ranges, formats, and more.
  name: Brightcove Analytics Report API
  phrasing_intents:
  - id: GetAnalyticsReport
    intent: Get an analytics report
    question: How do I pull a report of views and plays for my videos?
  - id: GetAvailableDateRange
    intent: Check the date range for reconciled data
    question: When does reconciled analytics data become available for my account?
  phrasing_ops: 2
  slug: brightcove-analytics-report-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Clear_sources endpoints expose unencrypted sources to the preview players in the studio for customers who are using [Playback Rights](/playback-restrictions/references/index.html) to protect DRM and H
  name: Brightcove Clear-Sources API
  phrasing_intents:
  - id: GetClearVideo
    intent: Get a video with its clear sources
    question: How do I get the full video object with its unencrypted clear sources?
  - id: GetClearVideoSources
    intent: Get only a video's clear sources
    question: Can I fetch just the unencrypted source URLs for a video without the metadata?
  phrasing_ops: 2
  slug: brightcove-clear-sources-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Create client credentials needed to get access tokens.
  name: Brightcove Client Credentials API
  phrasing_intents:
  - id: GetClientCredentials
    intent: List client credentials for accounts
    question: Which client credentials have been issued for my accounts?
  - id: CreateClientCredential
    intent: Create client credentials for an API
    question: How do I get a client ID and secret to call the Brightcove APIs?
  - id: UpdateClientCredential
    intent: Update client credentials
    question: Can I change the scope of an existing client credential?
  - id: DeleteClientCredential
    intent: Delete client credentials
    question: How do I revoke a client credential I no longer use?
  phrasing_ops: 4
  slug: brightcove-client-credentials-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Operations for creating and managing credentials for secure destinations.
  name: Brightcove Credentials API
  phrasing_intents:
  - id: GetCredentials
    intent: List an account's S3 credentials
    question: Which S3 credentials are set up for my account?
  - id: CreateCredentials
    intent: Create an S3 credential for a channel
    question: How do I create an S3 credential for a channel to write to a bucket?
  - id: GetCredential
    intent: Get one S3 credential
    question: What bucket and region does a specific S3 credential use?
  - id: DeleteCredential
    intent: Delete an S3 credential
    question: How do I remove an S3 credential from an account?
  - id: UpdateCredential
    intent: Update an S3 credential
    question: Can I rotate the access and secret keys on an existing S3 credential?
  - id: ListCredentials
    intent: List user credentials for an API key
    question: Which user credentials exist for the API key I'm using?
  - id: CreateCredential
    intent: Create a user credential
    question: How do I create a new user credential with a label and key?
  - id: putCredentialsByCredentialId
    intent: Update a user credential
    question: Can I change the label or keys on an existing user credential?
  phrasing_ops: 9
  slug: brightcove-credentials-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Operations for creating and managing custom fields.
  name: Brightcove Custom Fields API
  phrasing_intents:
  - id: GetVideoFields
    intent: List video fields for an account
    question: What video fields are available for my Brightcove account?
  - id: GetCustomFields
    intent: List an account's custom fields
    question: Which custom fields have been defined on my video library?
  - id: CreateCustomField
    intent: Create a custom video field
    question: How do I add a new custom field for my videos?
  - id: GetCustomField
    intent: Get one custom field's details
    question: What type and values does one particular custom field have?
  - id: UpdateCustomField
    intent: Update a custom field
    question: Can I rename an existing custom field or change its values?
  - id: DeleteCustomField
    intent: Delete a custom field
    question: How do I remove a custom field I no longer use?
  phrasing_ops: 6
  slug: brightcove-custom-fields-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Operations for creating, reading, updating and deleting Delivery Rule Actions
  name: Brightcove Delivery Rule Actions API
  phrasing_intents:
  - id: getActions
    intent: List delivery rule actions for an account
    question: What delivery actions are configured for my Brightcove account?
  - id: createAction
    intent: Create a delivery rule action
    question: How do I define a new action for delivery rules?
  - id: getAction
    intent: Fetch a single delivery action by ID
    question: What properties does one specific delivery action have?
  - id: updateAction
    intent: Update an existing delivery action
    question: Can I change the properties of an action I already created?
  - id: deleteAction
    intent: Delete a delivery action
    question: How do I remove a delivery action I no longer need?
  phrasing_ops: 5
  slug: brightcove-delivery-rule-actions-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Operations for reading and updating Delivery Rule Conditions
  name: Brightcove Delivery Rule Conditions API
  phrasing_intents:
  - id: getConditions
    intent: List the account's delivery conditions
    question: What delivery rule conditions are defined for my Brightcove account?
  - id: updateConditions
    intent: Update the account's delivery conditions
    question: How do I update the delivery rule conditions for my account?
  phrasing_ops: 2
  slug: brightcove-delivery-rule-conditions-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Operations for reading Delivery Rules
  name: Brightcove Delivery Rules API
  phrasing_intents:
  - id: getDeliveryRules
    intent: Get an account's delivery rules
    question: What Conditions and Actions make up my account's Delivery Rules?
  phrasing_ops: 1
  slug: brightcove-delivery-rules-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Operations for managing player embed (child player) configurations.
  name: Brightcove Embed Configurations API
  phrasing_intents:
  - id: GetEmbedConfiguration
    intent: Get an embed's configuration for a branch
    question: What configuration is an embed currently using on its master branch?
  - id: UpdateEmbedConfiguration
    intent: Update an embed's configuration
    question: How do I change the configuration of an embed?
  - id: GetConfigurationCombinations
    intent: See merged embed config for player and embed branches
    question: What would an embed's resulting configuration be when a player branch and an embed branch are combined?
  phrasing_ops: 3
  slug: brightcove-embed-configurations-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Detailed engagement reports by account, video or player. Detailed engagement is available only for the most recent 32 days.
  name: Brightcove Engagement Report API
  phrasing_intents:
  - id: GetAccountEngagement
    intent: Get engagement for an account
    question: How engaged are my viewers across the whole Video Cloud account?
  - id: GetPlayerEngagement
    intent: Get engagement for a player
    question: What are the engagement numbers for one specific player?
  - id: GetVideoEngagement
    intent: Get engagement for a video
    question: How engaged are viewers with a single video?
  phrasing_ops: 3
  slug: brightcove-engagement-report-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Operations for managing folders to organize your videos.
  name: Brightcove Folders API
  phrasing_intents:
  - id: GetFolders
    intent: List folders in an account
    question: What folders exist in my Video Cloud account?
  - id: CreateFolder
    intent: Create a new folder
    question: How do I create a new folder to organize my videos?
  - id: GetFolderInformation
    intent: Get a folder's details
    question: What are the details of a specific folder?
  - id: UpdateFolderName
    intent: Rename a folder
    question: Can I change the name of a folder after creating it?
  - id: DeleteFolder
    intent: Delete a folder
    question: How do I delete a folder I no longer need?
  - id: GetVideosInFolder
    intent: List the videos in a folder
    question: Which videos are inside a given folder?
  - id: AddVideoToFolder
    intent: Add a video to a folder
    question: How do I put a video into a folder?
  - id: RemoveVideoFromFolder
    intent: Remove a video from a folder
    question: What's the way to take a video out of a folder?
  phrasing_ops: 8
  slug: brightcove-folders-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Operations for getting the history of all or a specific video.
  name: Brightcove History API
  phrasing_intents:
  - id: getAccountVideosHistory
    intent: List social history for all account videos
    question: Which of my account's videos has Social ever tried to publish to a social platform?
  - id: getAccountVideoHistory
    intent: List social history for a single video
    question: How has one particular video been distributed to social destinations over time?
  phrasing_ops: 2
  slug: brightcove-history-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: The Ingest API from Brightcove — 2 operation(s) for ingest.
  name: Brightcove Ingest API
  phrasing_intents:
  - id: AccountsVideosIngestRequestsByAccountIdAndVideoIdPost
    intent: Ingest a video and its assets
    question: How do I add a source video, images and text tracks to my media library once the video has been created?
  - id: AccountsVideosUploadUrlsSourceNameByAccountIdAndVideoIdGet
    intent: Get S3 URLs to upload a source video
    question: Where do I upload a video file before ingesting it?
  phrasing_ops: 2
  slug: brightcove-ingest-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Operations for managing folders to organize your videos. See [Working with Labels](/cms/managing-videos/working-with-labels.html) for more information.
  name: Brightcove Labels API
  phrasing_intents:
  - id: CreateLabel
    intent: Create a label
    question: How do I add a new label to my video library?
  - id: GetLabels
    intent: List labels in an account
    question: What labels exist in my Brightcove account?
  - id: UpdateLabel
    intent: Rename an existing label
    question: Can I change the name of an existing label?
  - id: deleteLabel
    intent: Delete a label
    question: Can I remove a label I no longer use?
  phrasing_ops: 4
  slug: brightcove-labels-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Get leads for a Video Cloud account.
  name: Brightcove Leads API
  phrasing_intents:
  - id: GetLeads
    intent: List leads captured for an account
    question: How many leads did my Video Cloud account capture this month?
  phrasing_ops: 1
  slug: brightcove-leads-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Analytics for Live streams
  name: Brightcove Live Analytics API
  phrasing_intents:
  - id: GetLiveTimeSeries
    intent: Get live analytics time series
    question: How many live video views and impressions did a video get over time?
  - id: GetLiveEvents
    intent: Summarize live stream analytics
    question: What are the total live views and impressions for a stream?
  phrasing_ops: 2
  slug: brightcove-live-analytics-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Operations for creating and managing VOD clips, including scheduling clips for SEP jobs
  name: Brightcove Live Job Clip API
  phrasing_intents:
  - id: CreateVodClip
    intent: Create a VOD clip from a live stream
    question: How do I create a video-on-demand clip from a live stream?
  - id: GetVodClipJob
    intent: Get a VOD clip job
    question: What state is a VOD clip job in?
  - id: CancelVodClipJob
    intent: Cancel a VOD clip job
    question: How do I stop a VOD clip from being created?
  - id: ListVodClips
    intent: List VOD clips for a live stream
    question: Which VOD clips have been created for a live stream?
  - id: CreateVodClipAlternate
    intent: Create a VOD clip from a live job
    question: Can I make a VOD clip from a live stream job?
  phrasing_ops: 5
  slug: brightcove-live-job-clip-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Operations for creating live jobs, listing live jobs, getting job details, and canceling live jobs. There are also operations for activating and deactivating SEP jobs, scheduling activation and deacti
  name: Brightcove Live Jobs API
  phrasing_intents:
  - id: CreateALiveJob
    intent: Create a live streaming job
    question: How do I start a live stream with server-side ad insertion?
  - id: ListLiveJobs
    intent: List live streaming jobs
    question: Which live jobs are currently running on my account?
  - id: GetLiveJobDetails
    intent: Get a live job's details
    question: What are the current settings of a live job?
  - id: CreatePlaybackToken
    intent: Create a playback token for a live job
    question: How do I generate a playback token for a live stream?
  - id: ActivateSepStream
    intent: Activate a static entry point stream
    question: How do I turn on a static entry point for a live stream?
  - id: DeactivateSepStream
    intent: Deactivate a static entry point stream
    question: How do I stop a static entry point stream?
  - id: ManualAdCuePointInsertion
    intent: Insert a manual ad cue point
    question: How do I insert a manual ad break into a live stream?
  - id: AddAdMetadata
    intent: Push ad metadata to a live stream
    question: How do I send ad metadata to a live stream out of band?
  phrasing_ops: 12
  slug: brightcove-live-jobs-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Operations for managing renditions, manifests, and other media assets. These operations are used mainly for remote assets.
  name: Brightcove Media Assets API
  phrasing_intents:
  - id: GetAssets
    intent: List all assets of a video
    question: How do I list all the assets attached to a video?
  - id: GetDynamicRenditions
    intent: List renditions for a Dynamic Delivery video
    question: What dynamic renditions does a Dynamic Delivery video have?
  - id: AddRendition
    intent: Add a remote rendition to a video
    question: How do I add a remote rendition to a video?
  - id: GetRendition
    intent: Get one rendition of a video
    question: Can I fetch a single rendition of a video by its asset ID?
  - id: UpdateRendition
    intent: Point a remote rendition at a new location
    question: Can I change the URL of a remote rendition?
  - id: DeleteRendition
    intent: Delete a remote rendition from a video
    question: How do I remove a remote rendition from a remote asset video?
  - id: GetHlsManifestList
    intent: List the HLS manifest of a video
    question: Where is the HLS manifest for a remote asset video?
  - id: AddHlsManifest
    intent: Add an HLS manifest for a remote asset
    question: How do I point a remote asset at an HLS manifest?
  phrasing_ops: 31
  slug: brightcove-media-assets-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Operations for creating and managing hierarchical labels that can be associated with videos.
  name: Brightcove Media Sharing API
  phrasing_intents:
  - id: ListChannels
    intent: List sharing channels on a master account
    question: Which sharing channels does my master account have?
  - id: GetChannelDetails
    intent: Get sharing channel settings
    question: What are the sharing settings for the default channel?
  - id: UpdateChannel
    intent: Update a sharing channel
    question: How do I turn on geo filtering for my sharing channel?
  - id: ListChannelAffiliates
    intent: List affiliates on a sharing channel
    question: Who are the affiliates that have access to a sharing channel?
  - id: AddAffiliate
    intent: Add an affiliate to a sharing channel
    question: How do I grant a partner account access to my sharing channel?
  - id: RemoveAffiliate
    intent: Remove an affiliate from a sharing channel
    question: How do I revoke a partner account's access to a sharing channel?
  - id: ListContracts
    intent: List media sharing contracts
    question: What media sharing contracts have been offered to my affiliate account?
  - id: GetContract
    intent: Get one media sharing contract
    question: What are the terms of a specific sharing contract?
  phrasing_ops: 13
  slug: brightcove-media-sharing-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Operations for setting up and managing notifications of changes to your video library.
  name: Brightcove Notifications API
  phrasing_intents:
  - id: GetSubscriptionsList
    intent: List video change notification subscriptions
    question: Which endpoints is my account subscribed to for video change notifications?
  - id: CreateSubscription
    intent: Subscribe endpoints to video change notifications
    question: How do I get a webhook called whenever a video's metadata changes?
  - id: GetSubscription
    intent: Get a notification subscription
    question: What events and endpoint does one notification subscription use?
  - id: DeleteSubscription
    intent: Unsubscribe a notification endpoint
    question: How do I stop an endpoint from receiving video change notifications?
  phrasing_ops: 4
  slug: brightcove-notifications-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Operations for managing player configurations.
  name: Brightcove Player Configurations API
  phrasing_intents:
  - id: GetPlayerConfiguration
    intent: Get a player's configuration
    question: What does a player's configuration look like right now?
  - id: UpdatePlayerConfiguration
    intent: Update a player's configuration
    question: How do I change a player's autoplay or loop setting?
  phrasing_ops: 2
  slug: brightcove-player-configurations-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Operations for managing player embeds (child players).
  name: Brightcove Player Embeds API
  phrasing_intents:
  - id: GetEmbeds
    intent: List the embeds for a player
    question: Which child players (embeds) does a player have?
  - id: CreateEmbed
    intent: Create an embed child player
    question: How do I create a child player (embed) from an existing player?
  - id: GetSingleEmbeds
    intent: Get one embed of a player
    question: How do I look up a single child player of a player by its ID?
  - id: DeleteEmbed
    intent: Delete an embed child player
    question: Can I remove a child player from a player?
  phrasing_ops: 4
  slug: brightcove-player-embeds-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Operations for managing players.
  name: Brightcove Players API
  phrasing_intents:
  - id: GetPlayers
    intent: List players in an account
    question: Which players exist in my Video Cloud account?
  - id: CreatePlayer
    intent: Create a player
    question: How do I create a new player in my account?
  - id: GetPlayer
    intent: Get a single player by ID
    question: What configuration does one particular player have?
  - id: UpdatePlayer
    intent: Rename or redescribe a player
    question: Can I rename a player after it is created?
  - id: DeletePlayer
    intent: Delete a player and its embeds
    question: Can I remove a player I no longer use?
  - id: PublishPlayer
    intent: Publish a player for production
    question: How do I publish a player for optimization and production use?
  phrasing_ops: 6
  slug: brightcove-players-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Operations for managing video playlists.
  name: Brightcove Playlists API
  phrasing_intents:
  - id: GetPlaylists
    intent: List playlists in a Video Cloud account
    question: Which playlists exist in my Brightcove account?
  - id: CreatePlaylist
    intent: Create a new playlist
    question: How do I create a new playlist in Brightcove?
  - id: GetPlaylistCount
    intent: Count playlists in an account
    question: How many playlists does my account have in total?
  - id: GetPlaylistById
    intent: Get playlist details by ID
    question: What are the details of one specific playlist?
  - id: UpdatePlaylist
    intent: Update an existing playlist
    question: Can I change the name or description of a playlist I already created?
  - id: DeletePlaylists
    intent: Delete a playlist
    question: How do I delete a playlist I no longer need?
  - id: GetVideosInPlaylist
    intent: List the videos in a playlist
    question: Which videos are in a given playlist?
  - id: GetVideoCountInPlaylist
    intent: Count the videos in a playlist
    question: How many videos does a particular playlist contain?
  phrasing_ops: 8
  slug: brightcove-playlists-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Operations for working with the player plugin registry.
  name: Brightcove Plugin Registry API
  phrasing_intents:
  - id: GetAllPlugin
    intent: List plugins in the registry
    question: Which plugins are available to embed in my players?
  - id: GetPlugin
    intent: Get a single plugin
    question: What are the details of one specific plugin?
  phrasing_ops: 2
  slug: brightcove-plugin-registry-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Operations creating and managing ingest profiles.
  name: Brightcove Profiles API
  phrasing_intents:
  - id: ListProfiles
    intent: List live ingest profiles
    question: Which live ingest profiles can a channel use?
  - id: GetAllIngestProfiles
    intent: List an account's ingest profiles
    question: Which ingest profiles are valid for my account?
  - id: CreateIngestProfile
    intent: Create an ingest profile
    question: How do I add a custom ingest profile for a new ingest workflow?
  - id: GetIngestProfile
    intent: Get one ingest profile
    question: How do I fetch a single ingest profile by its ID?
  - id: UpdateIngestProfile
    intent: Update an ingest profile
    question: How do I change the renditions on an existing ingest profile?
  - id: DeleteIngestProfile
    intent: Delete an ingest profile
    question: How do I remove a custom ingest profile I no longer use?
  phrasing_ops: 6
  slug: brightcove-profiles-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Operations for creating redundant groups of live jobs for failover in case one stream fails
  name: Brightcove Redundant Groups API
  phrasing_intents:
  - id: CreateRedundantGroup
    intent: Create a redundant group
    question: How do I create a redundant group of live jobs for failover?
  - id: GetRedundantGroups
    intent: List redundant groups
    question: What redundant groups exist for my account?
  - id: AddJobsRedundantGroup
    intent: Add jobs to a redundant group
    question: How do I add more live jobs to an existing redundant group?
  - id: RemoveJobRedundantGroup
    intent: Remove a job from a redundant group
    question: How do I remove a job from a redundant group?
  - id: GetStatusRedundantGroup
    intent: Get a redundant group's status
    question: What is the current status of a redundant group?
  - id: DeleteRedundantGroup
    intent: Delete a redundant group
    question: How do I delete a redundant group and end its failover stream?
  - id: ForceRedundantStreamFailover
    intent: Force a redundant stream failover
    question: How do I manually switch the on-air stream to a secondary job?
  - id: ActivateRedundantGroup
    intent: Activate all jobs in a redundant group
    question: How do I activate all jobs in a redundant group?
  phrasing_ops: 11
  slug: brightcove-redundant-groups-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Operations for creating and managing RTMP outputs. Note that RTMP output hours will be billed against event hours.
  name: Brightcove RTMP Outputs API
  phrasing_intents:
  - id: GetRTMPOutputs
    intent: List RTMP outputs for a live job
    question: Which RTMP outputs are attached to my live job?
  - id: CreateRTMPOutput
    intent: Stream a live job's stream to an RTMP URL
    question: How do I send my live stream to a third-party RTMP server?
  - id: StopRTMPOutput
    intent: Stop an RTMP output
    question: How do I stop a live job's RTMP output?
  phrasing_ops: 3
  slug: brightcove-rtmp-outputs-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Operations for scheduling the creation of a VOD clip for SEP jobs only.
  name: Brightcove Schedule Clip API
  phrasing_intents:
  - id: CreateAScheduledClip
    intent: Schedule a clip for a Live job
    question: How do I schedule a clip to be recorded during a live event?
  - id: ListClip
    intent: List scheduled clip workflows
    question: Which scheduled clips are set up for my Live jobs?
  - id: GetScheduledClip
    intent: Get a scheduled clip's details
    question: What time and status does a scheduled clip have?
  - id: UpdateScheduledClip
    intent: Change a scheduled clip's time
    question: Can I reschedule a clip that is still pending?
  - id: CancelScheduledClip
    intent: Cancel a scheduled clip
    question: How do I cancel a clip I scheduled for a live event?
  phrasing_ops: 5
  slug: brightcove-schedule-clip-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Operations for scheduling the activation and deactivation of an SEP job.
  name: Brightcove Schedule SEP Job Start Stop API
  phrasing_intents:
  - id: CreateAJobStartStop
    intent: Schedule activation and deactivation of an SEP job
    question: How do I turn a live stream on and off at scheduled times?
  - id: GetJobStartStop
    intent: Get a scheduled start-stop workflow
    question: When is a scheduled start-stop workflow set to activate and deactivate?
  - id: UpdateJobStartStop
    intent: Change a scheduled start-stop workflow
    question: Can I reschedule a start-stop workflow that hasn't started yet?
  - id: CancelJobStartStop
    intent: Cancel a scheduled start-stop workflow
    question: How do I cancel a scheduled start-stop workflow?
  phrasing_ops: 4
  slug: brightcove-schedule-sep-job-start-stop-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Operations for managing server-side ad insertion with live streams.
  name: Brightcove SSAI API
  phrasing_intents:
  - id: CreateAdConfiguration
    intent: Create a server-side ad application
    question: How do I create an ad application for server-side ad insertion?
  - id: GetuserAdConfigurations
    intent: List my server-side ad applications
    question: Which ad applications for server-side ad insertion have I created?
  - id: GetAccountAdConfigurations
    intent: List an account's server-side ad applications
    question: What server-side ad applications exist for another account?
  - id: GetAdConfiguration
    intent: Get a server-side ad application
    question: How do I look up one SSAI ad application by its ID?
  - id: UpdateAdConfiguration
    intent: Update a server-side ad application
    question: How do I change the configuration of an existing SSAI ad application?
  - id: DeleteAdConfiguration
    intent: Delete a server-side ad application
    question: How do I delete a server-side ad application?
  - id: CreateBeaconSet
    intent: Create a beacon set
    question: How do I create a beacon set for ad tracking beacons?
  - id: GetBeaconSetsForUser
    intent: List my beacon sets
    question: Which beacon sets have I created for ad tracking?
  phrasing_ops: 15
  slug: brightcove-ssai-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Operations for getting the status of all or a specific video.
  name: Brightcove Status API
  phrasing_intents:
  - id: getAccountVideosStatus
    intent: List every video's social status
    question: Has every video on my account finished being distributed to social?
  - id: getAccountVideoStatus
    intent: Get one video's social status
    question: What is the current social distribution status of a single video?
  phrasing_ops: 2
  slug: brightcove-status-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Low latency endpoints for quickly retrieving a single piece of data.
  name: Brightcove Video Data API
  phrasing_intents:
  - id: GetAlltimeVideoViews
    intent: Get a video's all-time view count
    question: How many total views has a video ever had in Brightcove?
  phrasing_ops: 1
  slug: brightcove-video-data-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Operations for managing videos, video metadata, audio tracks, and more.
  name: Brightcove Videos API
  phrasing_intents:
  - id: GetVideos
    intent: List videos in my account
    question: How do I page through all the videos in my Brightcove account?
  - id: CreateVideo
    intent: Create a video object
    question: How do I create a new video object without ingesting a file?
  - id: GetVideoCount
    intent: Count videos in my account
    question: How many videos are in my account?
  - id: GetVideoByIdOrReferenceId
    intent: Get a video by ID or reference ID
    question: How do I fetch a single video using its reference ID?
  - id: DeleteVideo
    intent: Delete one or more videos
    question: How do I remove several videos at once?
  - id: UpdateVideo
    intent: Update a video's metadata
    question: How do I change the title or description of an existing video?
  - id: GetVideoSources
    intent: List a video's renditions (sources)
    question: Which renditions does a video have?
  - id: GetVideoImages
    intent: List a video's images
    question: What images are saved for my video?
  phrasing_ops: 24
  slug: brightcove-videos-api
- baseURL: https://cms.api.brightcove.com/v1
  baseurl_source: declared
  description: Get view events for a Video Cloud account
  name: Brightcove View Events API
  phrasing_intents:
  - id: GetViewEvents
    intent: Get view events for an account
    question: How do I pull the view events report for one Brightcove account?
  phrasing_ops: 1
  slug: brightcove-view-events-api
- baseURL: https://ingest.api.brightcove.com/v1
  baseurl_source: declared
  description: The Assets API from Brightcove — 5 operation(s) for assets.
  name: Brightcove Assets API
  phrasing_intents:
  - id: GetUploadUrl
    intent: Get an upload URL for a Cloud Playout asset
    question: How do I get a presigned upload URL for a Cloud Playout asset?
  - id: UploadComplete
    intent: Mark a Cloud Playout upload as complete
    question: How do I finish an upload and create the asset at the same time?
  - id: UploadCompleteUpdate
    intent: Mark a Cloud Playout upload as complete
    question: How do I finalize a file upload for a Cloud Playout channel asset?
  - id: GetAssets
    intent: List Cloud Playout assets
    question: What Cloud Playout assets exist in my account?
  - id: CreateAsset
    intent: Create a Cloud Playout asset from a URL
    question: How do I add a Cloud Playout asset by pointing at a file URL?
  - id: GetAsset
    intent: Get a Cloud Playout asset
    question: What are the details of one Cloud Playout asset?
  - id: DeleteAsset
    intent: Delete a Cloud Playout asset
    question: How do I remove a Cloud Playout asset?
  - id: UpdateAsset
    intent: Update a Cloud Playout asset
    question: Can I change the file URL of a Cloud Playout asset?
  phrasing_ops: 8
  slug: brightcove-assets-api
- baseURL: https://ingest.api.brightcove.com/v1
  baseurl_source: declared
  description: The BC Live channels API from Brightcove — 1 operation(s) for bc live channels.
  name: Brightcove BC Live channels API
  phrasing_intents:
  - id: ListBCLiveChannels
    intent: List BC Live channels for Cloud Playout
    question: Which BC Live channels can a Cloud Playout channel use in my account?
  phrasing_ops: 1
  slug: brightcove-bc-live-channels-api
- baseURL: https://ingest.api.brightcove.com/v1
  baseurl_source: declared
  description: The Channel Dynamic Overlays API from Brightcove — 3 operation(s) for channel dynamic overlays.
  name: Brightcove Channel Dynamic Overlays API
  phrasing_intents:
  - id: GetChannelDynamicOverlays
    intent: List dynamic overlays on a playout channel
    question: Which dynamic overlays are scheduled on my playout channel?
  - id: AssociateDynamicOverlay
    intent: Add a dynamic overlay to a playout channel
    question: How do I overlay a logo or graphic on my playout channel?
  - id: GetChannelDynamicOverlay
    intent: Get one dynamic overlay on a playout channel
    question: What asset and timing does one overlay on my playout channel have?
  - id: DeleteChannelDynamicOverlay
    intent: Remove a dynamic overlay from a playout channel
    question: How do I remove an overlay I scheduled on a playout channel?
  - id: UpdateAssociatedDynamicOverlay
    intent: Change a dynamic overlay on a playout channel
    question: Can I change the asset or duration of an overlay already on a playout channel?
  - id: DeactivateDynamicOverlay
    intent: Pause a dynamic overlay on a playout channel
    question: How do I temporarily stop an overlay on a playout channel without deleting it?
  phrasing_ops: 6
  slug: brightcove-channel-dynamic-overlays-api
- baseURL: https://ingest.api.brightcove.com/v1
  baseurl_source: declared
  description: The Channel Metadata API from Brightcove — 7 operation(s) for channel metadata.
  name: Brightcove Channel Metadata API
  phrasing_intents:
  - id: GetAllChannelRegions
    intent: List regions for channel metadata
    question: Which regions are available for my channel metadata?
  - id: GetAChannelRegion
    intent: Get one channel metadata region
    question: What are the details of a single channel metadata region?
  - id: GetAllChannelLanguages
    intent: List languages for channel metadata
    question: Which languages can I set on my channel metadata?
  - id: GetAChannelLanguage
    intent: Get one channel metadata language
    question: What are the details of a single channel metadata language?
  - id: GetAllChannelRatings
    intent: List ratings for a channel region
    question: Which content ratings are available for a channel region?
  - id: GetAllChannelGenres
    intent: List genres for a channel
    question: What genres can I assign to my channel?
  - id: GetAllChannelSubGenres
    intent: List sub-genres for a channel genre
    question: What sub-genres belong to a particular channel genre?
  phrasing_ops: 7
  slug: brightcove-channel-metadata-api
- baseURL: https://ingest.api.brightcove.com/v1
  baseurl_source: declared
  description: The Channel Overlays API from Brightcove — 3 operation(s) for channel overlays.
  name: Brightcove Channel Overlays API
  phrasing_intents:
  - id: GetChannelOverlays
    intent: List overlay images on a playout channel
    question: Which images are currently overlaid on my playout channel?
  - id: AssociateOverlay
    intent: Add an overlay image to a playout channel
    question: How do I put a logo or watermark on my playout channel?
  - id: GetChannelOverlay
    intent: Get one overlay image on a playout channel
    question: What are the settings of a specific overlay on my channel?
  - id: DeleteChannelOverlay
    intent: Remove an overlay image from a playout channel
    question: How do I remove an overlay image from a playout channel?
  - id: UpdateAssociatedOverlay
    intent: Change an overlay image on a playout channel
    question: Can I move an existing overlay image on my playout channel?
  - id: DeactivateOverlay
    intent: Turn off an overlay image on a playout channel
    question: How do I temporarily hide an overlay image without deleting it?
  phrasing_ops: 6
  slug: brightcove-channel-overlays-api
- baseURL: https://ingest.api.brightcove.com/v1
  baseurl_source: declared
  description: The ChannelLinkedPrograms API from Brightcove — 3 operation(s) for channellinkedprograms.
  name: Brightcove Channel Linked Programs API
  phrasing_intents:
  - id: GetLinkedPrograms
    intent: List a channel's linked programs
    question: Which programs are linked to my Cloud Playout channel?
  - id: SaveLinkedPrograms
    intent: Replace a channel's linked programs
    question: How do I set the entire program lineup for a playout channel?
  - id: SaveLinkedProgramsSlate
    intent: Link a slate to a channel's programs
    question: Can I attach a slate to a playout channel's linked programs?
  - id: GetLinkedProgramsSlate
    intent: Get a channel's linked programs slate
    question: Which slate is currently linked to a playout channel's programs?
  phrasing_ops: 4
  slug: brightcove-channellinkedprograms-api
- baseURL: https://ingest.api.brightcove.com/v1
  baseurl_source: declared
  description: The Channels API from Brightcove — 10 operation(s) for channels.
  name: Brightcove Channels API
  phrasing_intents:
  - id: GetAllChannels
    intent: List Cloud Playout channels
    question: Which Cloud Playout channels exist on my account?
  - id: CreateChannel
    intent: Create a Cloud Playout channel
    question: How do I create a playout channel for live streaming?
  - id: GetChannel
    intent: Get a Cloud Playout channel
    question: What are the settings of one playout channel?
  - id: DeleteChannel
    intent: Delete a Cloud Playout channel
    question: How do I delete a playout channel I no longer need?
  - id: UpdateChannel
    intent: Update a Cloud Playout channel
    question: Can I rename or change the description of a playout channel?
  - id: UpdateChannelSchedule
    intent: Change a playout channel's schedule
    question: How do I change when my playout channel starts, stops and hard starts?
  - id: StartChannel
    intent: Start a playout channel
    question: How do I start a Cloud Playout channel?
  - id: StopChannel
    intent: Stop a playout channel
    question: How do I stop a Cloud Playout channel?
  phrasing_ops: 13
  slug: brightcove-channels-api
- baseURL: https://ingest.api.brightcove.com/v1
  baseurl_source: declared
  description: The FastChannels API from Brightcove — 3 operation(s) for fastchannels.
  name: Brightcove Fast Channels API
  phrasing_intents:
  - id: LinkFrequencyChannelId
    intent: Link a frequency channel to a playout channel
    question: How do I map a frequency channel ID to a Cloud Playout channel?
  - id: DeleteFrequencyChannelId
    intent: Unlink a frequency channel from a playout channel
    question: How do I remove the frequency channel mapping from a playout channel?
  - id: PublishFastChannelSchedule
    intent: Publish a fast channel's schedule
    question: How do I publish the schedule of a fast channel?
  phrasing_ops: 3
  slug: brightcove-fastchannels-api
- baseURL: https://ingest.api.brightcove.com/v1
  baseurl_source: declared
  description: The FastDestinations API from Brightcove — 2 operation(s) for fastdestinations.
  name: Brightcove Fast Destinations API
  phrasing_intents:
  - id: GetAccountLevelFastDestinations
    intent: List fast destinations enabled for an account
    question: Which fast destinations are enabled for my account?
  - id: GetFastDestinations
    intent: List fast destinations a channel can attach to
    question: Which fast destinations can I attach to a channel?
  phrasing_ops: 2
  slug: brightcove-fastdestinations-api
- baseURL: https://ingest.api.brightcove.com/v1
  baseurl_source: declared
  description: The Get all importable assets from the playlist API from Brightcove — 1 operation(s) for get all importable assets from the playlist.
  name: Brightcove Get all importable assets from the playlist API
  phrasing_intents:
  - id: GetImportableAssets
    intent: List assets I can import into a playlist
    question: Which assets can I add to a playlist?
  phrasing_ops: 1
  slug: brightcove-get-all-importable-assets-from-the-playlist-api
- baseURL: https://ingest.api.brightcove.com/v1
  baseurl_source: declared
  description: The Play Now API from Brightcove — 1 operation(s) for play now.
  name: Brightcove Play Now API
  phrasing_intents:
  - id: SkipToVideoId
    intent: Skip to a video in a running playout channel
    question: How do I jump a live playout channel to a specific video in its playlist?
  phrasing_ops: 1
  slug: brightcove-play-now-api
- baseURL: https://ingest.api.brightcove.com/v1
  baseurl_source: declared
  description: The SamsungTvPlusApiCredentials API from Brightcove — 2 operation(s) for samsungtvplusapicredentials.
  name: Brightcove Samsung Tv Plus API Credentials API
  phrasing_intents:
  - id: GetSamsungTvPlusApiCredentials
    intent: List Samsung TV Plus API credentials
    question: Which Samsung TV Plus API credentials exist for my account?
  - id: CreateSamsungTvPlusApiCredential
    intent: Create a Samsung TV Plus API credential
    question: How do I register a new Samsung TV Plus developer key for Cloud Playout?
  - id: GetSamsungTvPlusApiCredential
    intent: Get one Samsung TV Plus API credential
    question: What dev key and provider name does a specific Samsung TV Plus credential have?
  - id: DeleteSamsungTvPlusApiCredential
    intent: Delete a Samsung TV Plus API credential
    question: How do I remove a Samsung TV Plus API credential?
  - id: UpdateSamsungTvPlusApiCredential
    intent: Update a Samsung TV Plus API credential
    question: Can I rotate the Samsung TV Plus developer key on an existing credential?
  phrasing_ops: 5
  slug: brightcove-samsungtvplusapicredentials-api
- baseURL: https://ingest.api.brightcove.com/v1
  baseurl_source: declared
  description: The Wurl API from Brightcove — 3 operation(s) for wurl.
  name: Brightcove Wurl API
  phrasing_intents:
  - id: GetAllWurlApiKeys
    intent: List Wurl API keys
    question: Which Wurl API keys exist for my account?
  - id: CreateWurlApiKey
    intent: Create a Wurl API key
    question: How do I add a new Wurl API key to an account?
  - id: GetWurlApiKey
    intent: Get a Wurl API key
    question: What are the details of one Wurl API key?
  - id: DeleteWurlApiKey
    intent: Delete a Wurl API key
    question: How do I remove a Wurl API key?
  - id: UpdateWurlApiKey
    intent: Update a Wurl API key
    question: Can I rename a Wurl API key?
  - id: WurlEPGPush
    intent: Push a channel's EPG to Wurl
    question: How do I send a channel's EPG data to Wurl?
  phrasing_ops: 6
  slug: brightcove-wurl-api
artifact_total: 115
collections:
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens API
  slug: open-brightcove-access-tokens-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Account Configuration API
  slug: open-brightcove-account-configuration-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Ad Call Tracking API
  slug: open-brightcove-ad-call-tracking-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Ad Configurations API
  slug: open-brightcove-ad-configurations-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Analytics Report API
  slug: open-brightcove-analytics-report-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Clear-Sources API
  slug: open-brightcove-clear-sources-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Client Credentials API
  slug: open-brightcove-client-credentials-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Credentials API
  slug: open-brightcove-credentials-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Custom Fields API
  slug: open-brightcove-custom-fields-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Delivery Rule Actions API
  slug: open-brightcove-delivery-rule-actions-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Delivery Rule Conditions API
  slug: open-brightcove-delivery-rule-conditions-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Delivery Rules API
  slug: open-brightcove-delivery-rules-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Embed Configurations API
  slug: open-brightcove-embed-configurations-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Engagement Report API
  slug: open-brightcove-engagement-report-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Folders API
  slug: open-brightcove-folders-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens History API
  slug: open-brightcove-history-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Ingest API
  slug: open-brightcove-ingest-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Labels API
  slug: open-brightcove-labels-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Leads API
  slug: open-brightcove-leads-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Live Analytics API
  slug: open-brightcove-live-analytics-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Live Job Clip API
  slug: open-brightcove-live-job-clip-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Live Jobs API
  slug: open-brightcove-live-jobs-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Media Assets API
  slug: open-brightcove-media-assets-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Media Sharing API
  slug: open-brightcove-media-sharing-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Notifications API
  slug: open-brightcove-notifications-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Player Configurations API
  slug: open-brightcove-player-configurations-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Player Embeds API
  slug: open-brightcove-player-embeds-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Players API
  slug: open-brightcove-players-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Playlists API
  slug: open-brightcove-playlists-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Plugin Registry API
  slug: open-brightcove-plugin-registry-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Profiles API
  slug: open-brightcove-profiles-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Redundant Groups API
  slug: open-brightcove-redundant-groups-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens RTMP Outputs API
  slug: open-brightcove-rtmp-outputs-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Schedule Clip API
  slug: open-brightcove-schedule-clip-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Schedule SEP Job Start Stop API
  slug: open-brightcove-schedule-sep-job-start-stop-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens SSAI API
  slug: open-brightcove-ssai-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Status API
  slug: open-brightcove-status-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Video Data API
  slug: open-brightcove-video-data-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens Videos API
  slug: open-brightcove-videos-api
- collection_type: open
  name: Brightcove Analytics API Reference Access Tokens View Events API
  slug: open-brightcove-view-events-api
common:
- group: company
  title: ''
  type: Blog
  url: https://www.brightcove.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.brightcove.com/blog/feed.xml
- group: other
  href: https://artifacts.apis.io/brightcove/capabilities/brightcove-capability-edges.yml
  title: Brightcove Business Capability Map
  type: CapabilityMap
  url: capabilities/brightcove-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/brightcove/agentic-access/brightcove-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/brightcove-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/brightcove/security/brightcove-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/brightcove-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/brightcove/security/brightcove-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brightcove-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/brightcove/authentication/brightcove-authentication.yml
  title: ''
  type: Authentication
  url: authentication/brightcove-authentication.yml
- group: auth
  href: https://artifacts.apis.io/brightcove/scopes/brightcove-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/brightcove-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://www.brightcove.com
- group: docs
  title: ''
  type: Documentation
  url: https://apis.support.brightcove.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/brightcove
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/brightcove
- group: company
  title: ''
  type: Blog
  url: https://www.brightcove.com/en/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.brightcove.com/en/contact/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.brightcove.com/
- group: other
  title: ''
  type: X
  url: https://x.com/brightcove
- group: commercial
  href: https://artifacts.apis.io/brightcove/plans/brightcove-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/brightcove-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/brightcove/rate-limits/brightcove-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/brightcove-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/brightcove/finops/brightcove-finops.yml
  title: ''
  type: FinOps
  url: finops/brightcove-finops.yml
created: '2026-06-13'
description: Brightcove is an online video platform providing REST APIs for uploading and managing videos, encoding, CDN delivery, player configuration, analytics, and live streaming management. Its Video Cloud platform serves media companies, broadcasters, marketers, and OTT providers globally.
finops:
- has_sources: false
  method: generated
  name: Brightcove Finops
  primary_unit: ''
  service_category: ''
  slug: brightcove-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/brightcove.png
layout: provider
modified: '2026-10-06'
name: Brightcove
nav: Providers
network: true
overview: 'Brightcove publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 66 APIs, including SSAI API, Delivery Rules API, Access Tokens API, and 63 more. Tagged areas include Video, Media, Streaming, Live Streaming, and Analytics.


  The Brightcove catalog on APIs.io includes 1 Spectral governance ruleset.


  Brightcove''s developer surface includes engineering blog, authentication, documentation, pricing, and 15 more developer resources.'
plans:
- name: Brightcove Plans Pricing
  plan_count: 2
  slug: brightcove-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Brightcove Rate Limits
  slug: brightcove-rate-limits
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: Brightcove API Rules
  rule_count: 64
  severity_counts:
    error: 39
    hint: 0
    info: 4
    warn: 21
  slug: brightcove-rules
scopes:
- name: Brightcove Scopes
  scope_count: 33
  slug: brightcove-scopes
  summary_line: 33 scopes · clientCredentials
score:
  band: thin
  composite: 35.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 32.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.1
  coverage:
    artifact_dirs: 20
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 13.6
    contract_quality: 58.3
    developer_ergonomics: 23.3
    discoverability: 71.4
    operational_transparency: 19.0
  previous_composite: 35.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 86.8
      derived: 0
      marker_coverage: 24.5
      total: 53
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/brightcove/brightcove-2026-06-20T173711.png
security:
- kind: authentication
  name: Brightcove Authentication
  slug: brightcove-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Brightcove Domain Security
  slug: brightcove-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Brightcove Trust Center
  slug: brightcove-trust-center
  summary_line: ISO 27001, GDPR, CSA STAR
slug: brightcove
tags:
- Video
- Media
- Streaming
- Live Streaming
- Analytics
- CDN
- OTT
- Player
- Ad Insertion
website: https://www.brightcove.com
---
