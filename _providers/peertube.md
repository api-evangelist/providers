---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 191
  human_in_the_loop: 4
  name: PeerTube Agentic Access
  operation_count: 324
  slug: peertube-agentic-access
  summary_line: 324 operations · 191 acting · 4 human-in-the-loop
api_count: 2
apis:
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Abuses deal with reports of local or remote videos/comments/accounts alike.
  name: PeerTube Abuses API
  phrasing_intents:
  - id: getMyAbuses
    intent: List the reports I filed
    question: Which content reports have I filed myself?
  - id: getAbuses
    intent: List all reported abuses
    question: Which videos, comments or accounts have been reported for abuse?
  - id: postApiV1Abuses
    intent: Report a video, comment or account for abuse
    question: How do I report a video for copyright infringement?
  - id: putApiV1AbusesByAbuseId
    intent: Update an abuse report
    question: Can I change the state of an abuse report?
  - id: deleteApiV1AbusesByAbuseId
    intent: Delete an abuse report
    question: Can I delete an abuse report I filed by mistake?
  - id: getApiV1AbusesByAbuseIdMessages
    intent: List messages on an abuse report
    question: What messages have been exchanged on an abuse report?
  - id: postApiV1AbusesByAbuseIdMessages
    intent: Add a message to an abuse report
    question: How do I send a message to the moderation team about a report?
  - id: deleteApiV1AbusesByAbuseIdMessagesByAbuseMessageId
    intent: Delete a message on an abuse report
    question: Can I delete a message I posted on an abuse report?
  phrasing_ops: 8
  slug: peertube-abuses-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Account Blocklist API from PeerTube — 5 operation(s) for account blocklist.
  name: PeerTube Account Blocklist API
  phrasing_intents:
  - id: getApiV1BlocklistStatus
    intent: Check whether accounts or hosts are blocked
    question: Is a particular account or server on my blocklist?
  - id: getMyBlockedAccounts
    intent: List accounts I have blocked
    question: Which accounts have I blocked?
  - id: blockAccount
    intent: Block an account
    question: How do I block a user account?
  - id: unblockAccount
    intent: Unblock an account
    question: How do I unblock a user account?
  - id: getMyBlockedServers
    intent: List servers I have blocked
    question: Which servers have I blocked?
  - id: blockServer
    intent: Block a server
    question: How do I block a server?
  - id: unblockServer
    intent: Unblock a server
    question: How do I unblock a server?
  phrasing_ops: 7
  slug: peertube-account-blocklist-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: 'Accounts encompass remote accounts discovered across the federation, and correspond to the main Actor, along with video channels a user can create, which are also Actors. When a comment is posted, it '
  name: PeerTube Accounts API
  phrasing_intents:
  - id: getAccount
    intent: Get a PeerTube account
    question: How do I look up a PeerTube user by handle?
  - id: getAccountVideos
    intent: List videos from an account
    question: How do I see all the videos a PeerTube user has uploaded?
  - id: getAccountFollowers
    intent: List followers of an account
    question: Who follows a particular PeerTube user?
  - id: getAccounts
    intent: List PeerTube accounts
    question: How do I find PeerTube accounts by username?
  - id: getApiV1AccountsByNameVideoPlaylists
    intent: List an account's playlists
    question: What playlists has a PeerTube user created?
  - id: getApiV1AccountsByNameVideoChannels
    intent: List an account's video channels
    question: Which video channels does a PeerTube user have?
  - id: getApiV1AccountsByNameVideoChannelSyncs
    intent: List an account's video channel syncs
    question: How do I see the video channel syncs of a PeerTube user?
  - id: getApiV1AccountsByNameRatings
    intent: List ratings of an account
    question: What ratings has a PeerTube user received?
  phrasing_ops: 8
  slug: peertube-accounts-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Automatic tags set on objects (like comments or videos) by specific rules (external link, watched words, etc.)
  name: PeerTube Automatic Tags API
  phrasing_intents:
  - id: getApiV1AutomaticTagsPoliciesAccountsByAccountNameComments
    intent: Get an account's auto tag policies on comments
    question: Which auto tags does a community account apply to comments?
  - id: putApiV1AutomaticTagsPoliciesAccountsByAccountNameComments
    intent: Update an account's auto tag policy on comments
    question: How do I change which tags auto-review an account's comments?
  - id: getApiV1AutomaticTagsAccountsByAccountNameAvailable
    intent: List an account's available auto tags
    question: Which auto tags can I use on an account's videos?
  - id: getApiV1AutomaticTagsServerAvailable
    intent: List the server's available auto tags
    question: Which auto tags does the server offer for videos?
  phrasing_ops: 4
  slug: peertube-automatic-tags-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Operations dealing with synchronizing PeerTube user's channel with channels of other platforms
  name: PeerTube Channels Sync API
  phrasing_intents:
  - id: postApiV1VideoChannelsByChannelHandleImportVideos
    intent: Import videos from a remote channel
    question: How do I pull a remote YouTube channel into my PeerTube channel?
  - id: addVideoChannelSync
    intent: Create a channel synchronization
    question: How do I set up a channel sync for a remote channel?
  - id: delVideoChannelSync
    intent: Delete a channel synchronization
    question: How do I stop a channel sync I no longer need?
  - id: triggerVideoChannelSync
    intent: Run a channel synchronization job
    question: How do I kick off a channel sync right now?
  - id: getApiV1AccountsByNameVideoChannelSyncs
    intent: List a user's channel synchronizations
    question: Which channel synchronizations does a user have?
  phrasing_ops: 5
  slug: peertube-channels-sync-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Configuration of the web client.
  name: PeerTube Client Config API
  phrasing_intents:
  - id: updateClientLanguage
    intent: Set the client language cookie
    question: How do I make PeerTube load the web interface in a different language?
  - id: updateClientInterfaceLanguage
    intent: Set the interface language cookie
    question: Can I change the web interface language for the next visit?
  phrasing_ops: 2
  slug: peertube-client-config-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Each server exposes public information regarding supported videos and options.
  name: PeerTube Config API
  phrasing_intents:
  - id: getConfig
    intent: Get the public instance configuration
    question: What public settings does my PeerTube instance use?
  - id: getAbout
    intent: Get the instance About page
    question: What does the instance About page say?
  - id: getCustomConfig
    intent: Get the runtime instance configuration
    question: What runtime settings are currently applied to my instance?
  - id: putCustomConfig
    intent: Set the runtime instance configuration
    question: How do I change the runtime settings of my instance?
  - id: delCustomConfig
    intent: Reset the runtime instance configuration
    question: How do I reset the instance's runtime configuration to defaults?
  - id: postApiV1ConfigInstanceBannerPick
    intent: Set the instance banner image
    question: How do I upload a banner image for my instance?
  - id: deleteApiV1ConfigInstanceBanner
    intent: Remove the instance banner
    question: How do I clear the instance banner?
  - id: postApiV1ConfigInstanceAvatarPick
    intent: Set the instance avatar
    question: How do I upload a new avatar for my instance?
  phrasing_ops: 11
  slug: peertube-config-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Send a message to the instance administrators.
  name: PeerTube Contact API
  phrasing_intents:
  - id: contactAdministrator
    intent: Contact the instance administrators
    question: How do I report a problem to the administrators of a PeerTube instance?
  phrasing_ops: 1
  slug: peertube-contact-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Administrative debug endpoints.
  name: PeerTube Debug API
  phrasing_intents:
  - id: getDebug
    intent: Get internal debug information
    question: What internal debug information does the server expose to admins?
  - id: runDebugCommand
    intent: Run an internal debug command
    question: Can I run an internal debug command on the server?
  phrasing_ops: 2
  slug: peertube-debug-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Get and update the custom homepage
  name: PeerTube Homepage API
  phrasing_intents:
  - id: getApiV1CustomPagesHomepageInstance
    intent: Get the instance homepage content
    question: What custom HTML is shown on my instance's homepage?
  - id: putApiV1CustomPagesHomepageInstance
    intent: Set the instance homepage content
    question: How do I change the text shown on my instance's homepage?
  phrasing_ops: 2
  slug: peertube-homepage-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Managing servers which the instance interacts with is crucial to the concept of federation in PeerTube and external video indexation. The PeerTube server then deals with inter-server ActivityPub opera
  name: PeerTube Instance Follows API
  phrasing_intents:
  - id: getApiV1ServerFollowers
    intent: List instances following this server
    question: Which PeerTube instances follow my server?
  - id: deleteApiV1ServerFollowersByHandle
    intent: Remove a follower from this server
    question: How do I remove a follower I already accepted?
  - id: postApiV1ServerFollowersByHandleReject
    intent: Reject a pending follower
    question: How do I reject a follower that hasn't been accepted yet?
  - id: postApiV1ServerFollowersByHandleAccept
    intent: Accept a pending follower
    question: How do I accept a follower that is still pending?
  - id: getApiV1ServerFollowing
    intent: List instances this server follows
    question: Which instances does my server follow?
  - id: postApiV1ServerFollowing
    intent: Follow instances, channels or accounts
    question: How do I follow a PeerTube instance or channel?
  - id: deleteApiV1ServerFollowingByHostOrHandle
    intent: Unfollow an instance, channel or account
    question: How do I unfollow a PeerTube instance I started following?
  phrasing_ops: 7
  slug: peertube-instance-follows-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Redundancy is part of the inter-server solidarity that PeerTube fosters. Manage the list of instances you wish to help by seeding their videos according to the policy of video selection of your choice
  name: PeerTube Instance Redundancy API
  phrasing_intents:
  - id: putApiV1ServerRedundancyByHost
    intent: Allow or block mirroring of a server
    question: Can I stop other servers from mirroring my videos?
  phrasing_ops: 1
  slug: peertube-instance-redundancy-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Jobs are long-running tasks enqueued and processed by the instance itself. No additional worker registration is currently available.
  name: PeerTube Job API
  phrasing_intents:
  - id: postApiV1JobsPause
    intent: Pause the job queue
    question: How do I stop all pending jobs on my PeerTube instance?
  - id: postApiV1JobsResume
    intent: Resume the job queue
    question: How do I restart the job queue after pausing it?
  - id: getJobs
    intent: List instance jobs by state
    question: Which jobs are still running on my instance?
  phrasing_ops: 3
  slug: peertube-job-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: The Live Videos API from PeerTube — 4 operation(s) for live videos.
  name: PeerTube Live Videos API
  phrasing_intents:
  - id: addLive
    intent: Start a live stream
    question: How do I start a live stream on PeerTube?
  - id: getLiveId
    intent: Get a live stream's details
    question: Is a particular live stream currently live?
  - id: updateLiveId
    intent: Update a live video stream
    question: How do I change the replay setting of a live video?
  - id: getApiV1VideosLiveByIdSessions
    intent: List sessions of a live
    question: Which sessions have been recorded for a live stream?
  - id: getApiV1VideosByIdLiveSession
    intent: Get the live session behind a replay
    question: Which live session produced a replay video?
  phrasing_ops: 5
  slug: peertube-live-videos-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Operations dealing with client, server and audit logs.
  name: PeerTube Logs API
  phrasing_intents:
  - id: sendClientLog
    intent: Send a client-side log
    question: How do I report a client-side error from the web interface?
  - id: getInstanceLogs
    intent: Get server logs
    question: Where can I see the server logs of my PeerTube instance?
  - id: getInstanceAuditLogs
    intent: Get audit logs
    question: Who changed settings on my instance and when?
  phrasing_ops: 3
  slug: peertube-logs-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Operations related to your watch history.
  name: PeerTube My History API
  phrasing_intents:
  - id: getApiV1UsersMeHistoryVideos
    intent: List my watched videos history
    question: What videos have I watched recently on PeerTube?
  - id: deleteApiV1UsersMeHistoryVideosByVideoIdOrUUID
    intent: Remove one video from my history
    question: How do I clear a single video from my watch history?
  - id: postApiV1UsersMeHistoryVideosRemove
    intent: Clear my video history
    question: How do I clear all of my watched videos history?
  phrasing_ops: 3
  slug: peertube-my-history-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Notifications following new videos, follows or reports. They allow you to keep track of the interactions and overall important information that concerns you. You MAY set per-notification type delivery
  name: PeerTube My Notifications API
  phrasing_intents:
  - id: getApiV1UsersMeNotifications
    intent: List my notifications
    question: What notifications have I received on PeerTube?
  - id: postApiV1UsersMeNotificationsRead
    intent: Mark notifications as read
    question: How do I mark specific notifications as read?
  - id: postApiV1UsersMeNotificationsReadAll
    intent: Mark all my notifications as read
    question: Can I mark every notification as read in one call?
  - id: putApiV1UsersMeNotificationSettings
    intent: Update my notification settings
    question: How do I get notifications when a new video comes from someone I follow?
  phrasing_ops: 4
  slug: peertube-my-notifications-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Operations related to your subscriptions to video channels, their new videos, and how to keep up to date with their latest publications!
  name: PeerTube My Subscriptions API
  phrasing_intents:
  - id: getApiV1UsersMeSubscriptions
    intent: List my subscriptions
    question: Which channels am I subscribed to?
  - id: postApiV1UsersMeSubscriptions
    intent: Subscribe to a channel
    question: How do I follow a new channel?
  - id: getApiV1UsersMeSubscriptionsExist
    intent: Check if I'm subscribed to channels
    question: Am I already subscribed to these channels?
  - id: getApiV1UsersMeSubscriptionsVideos
    intent: List videos from my subscribed channels
    question: Which videos are new from the channels I subscribe to?
  - id: getApiV1UsersMeSubscriptionsBySubscriptionHandle
    intent: Get one of my subscriptions
    question: How do I look up a single subscription by handle?
  - id: deleteApiV1UsersMeSubscriptionsBySubscriptionHandle
    intent: Unsubscribe from a channel
    question: How do I stop following a channel?
  phrasing_ops: 6
  slug: peertube-my-subscriptions-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Operations related to your own User, when logged-in.
  name: PeerTube My User API
  phrasing_intents:
  - id: getUserInfo
    intent: Get my account information
    question: What email and display name are on my PeerTube account?
  - id: putUserInfo
    intent: Update my account settings
    question: How do I change my account's display name?
  - id: deleteMe
    intent: Delete my account
    question: How do I permanently delete my account and all its data?
  - id: getApiV1UsersMeVideosImports
    intent: List my video imports
    question: Which videos have I imported to my account?
  - id: getApiV1UsersMeVideoQuotaUsed
    intent: Check my video quota usage
    question: How much video quota have I used?
  - id: getApiV1UsersMeVideosByVideoIdOrUUIDRating
    intent: Get my rating on a video
    question: What rating did I give a particular video?
  - id: getApiV1UsersMeVideos
    intent: List my videos
    question: Which videos have I uploaded to my account?
  - id: postApiV1UsersMeNewFeatureInfoRead
    intent: Mark a new feature info as read
    question: How do I mark a new feature info as read?
  phrasing_ops: 11
  slug: peertube-my-user-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: The Ownership Change API from PeerTube — 12 operation(s) for ownership change.
  name: PeerTube Ownership Change API
  phrasing_intents:
  - id: getApiV1VideosOwnership
    intent: List video ownership change requests
    question: Which videos have ownership change requests sent by my channels?
  - id: postApiV1VideosOwnershipByIdAccept
    intent: Accept a video ownership request
    question: How do I accept an ownership change request for a video?
  - id: postApiV1VideosOwnershipByIdRefuse
    intent: Refuse a video ownership request
    question: Can I turn down a video ownership request?
  - id: deleteApiV1VideosOwnershipById
    intent: Delete a video ownership request
    question: Can I delete a video ownership change request I sent?
  - id: getApiV1VideosByVideoIdOrUUIDOwnership
    intent: List ownership requests for a video
    question: What ownership requests exist for a specific video?
  - id: postApiV1VideosByVideoIdOrUUIDGiveOwnership
    intent: Request video ownership change
    question: How do I hand over a video to another user?
  - id: getApiV1VideoChannelsOwnership
    intent: List channel ownership change requests
    question: Which channel ownership requests have been sent by my channels?
  - id: postApiV1VideoChannelsOwnershipByIdAccept
    intent: Accept a channel ownership request
    question: How do I accept a channel ownership change request?
  phrasing_ops: 12
  slug: peertube-ownership-change-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Operations dealing with video player settings for videos and channels.
  name: PeerTube Player Settings API
  phrasing_intents:
  - id: getVideoPlayerSettings
    intent: Get a video's player settings
    question: What player theme and settings does a specific video use?
  - id: updateVideoPlayerSettings
    intent: Set a video's player theme
    question: How do I change the player theme for one video?
  - id: getChannelPlayerSettings
    intent: Get a channel's player settings
    question: What player theme and settings does a channel use?
  - id: updateChannelPlayerSettings
    intent: Set a channel's default player theme
    question: How do I make all videos on a channel use a particular theme?
  phrasing_ops: 4
  slug: peertube-player-settings-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Managing plugins installed from a local path or from NPM, or search for new ones.
  name: PeerTube Plugins API
  phrasing_intents:
  - id: getPlugins
    intent: List installed plugins
    question: Which plugins are installed on my PeerTube instance?
  - id: getAvailablePlugins
    intent: List plugins available to install
    question: Which plugins are available to install on my PeerTube instance?
  - id: addPlugin
    intent: Install a plugin
    question: How do I install a new plugin on PeerTube?
  - id: updatePlugin
    intent: Update installed plugins
    question: How do I update all my installed plugins to their latest versions?
  - id: uninstallPlugin
    intent: Uninstall a plugin
    question: How do I remove a plugin from my PeerTube instance?
  - id: getPlugin
    intent: Get an installed plugin's details
    question: What are the details of a specific installed plugin?
  - id: putApiV1PluginsByNpmNameSettings
    intent: Set a plugin's settings
    question: How do I change a plugin's settings on my instance?
  - id: getApiV1PluginsByNpmNamePublicSettings
    intent: Get a plugin's public settings
    question: What public settings does a plugin expose?
  phrasing_ops: 9
  slug: peertube-plugins-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: As a visitor, you can use this API to open an account (if registrations are open on that PeerTube instance). As an admin, you should use the dedicated [User creation API](#operation/addUser) instead.
  name: PeerTube Register API
  phrasing_intents:
  - id: resendEmailToVerifyUser
    intent: Resend the user's email verification link
    question: How do I send a new verification email to a user who lost theirs?
  - id: resendEmailToVerifyRegistration
    intent: Resend the registration verification link
    question: Can I resend the verification email for a registration request?
  - id: verifyUser
    intent: Verify a user's email address
    question: How do I confirm a user's email address after they register?
  - id: verifyRegistrationEmail
    intent: Verify a registration request email
    question: How do I confirm the email address a new user gave when requesting registration?
  - id: registerUser
    intent: Create a user account directly
    question: How do I sign up a user directly on the instance without approval?
  - id: requestRegistration
    intent: Request registration on an approval-required instance
    question: How do I request registration on an instance that requires approval?
  - id: acceptRegistration
    intent: Approve a registration request
    question: How do I accept a pending registration request?
  - id: rejectRegistration
    intent: Reject a registration request
    question: How do I turn down a registration request?
  phrasing_ops: 10
  slug: peertube-register-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Manage runner jobs and runner-side job execution.
  name: PeerTube Runner Jobs API
  phrasing_intents:
  - id: postApiV1RunnersJobsRequest
    intent: Request a job for a runner
    question: How does a PeerTube runner ask for a job to process?
  - id: postApiV1RunnersJobsByJobUUIDAccept
    intent: Accept a runner job
    question: How does a runner accept a job it was assigned?
  - id: postApiV1RunnersJobsByJobUUIDAbort
    intent: Abort a runner job
    question: How does a runner abort a job it is processing?
  - id: postApiV1RunnersJobsByJobUUIDUpdate
    intent: Report progress on a runner job
    question: How does a runner report progress on a job?
  - id: postApiV1RunnersJobsByJobUUIDError
    intent: Report a runner job failed
    question: How does a runner report a job failed?
  - id: postApiV1RunnersJobsByJobUUIDSuccess
    intent: Report a runner job succeeded
    question: How does a runner report a job succeeded?
  - id: postApiV1RunnersJobsByJobUUIDFilesVideosByVideoIdOrUUIDMaxQualityAudio
    intent: Download a video's max-quality audio
    question: How does a runner download the highest-quality audio of a video?
  - id: postApiV1RunnersJobsByJobUUIDFilesVideosByVideoIdOrUUIDMaxQuality
    intent: Download a video's max-quality file
    question: How does a runner download the highest-quality video file?
  phrasing_ops: 14
  slug: peertube-runner-jobs-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Manage runner registration tokens.
  name: PeerTube Runner Registration Token API
  phrasing_intents:
  - id: postApiV1RunnersRegistrationTokensGenerate
    intent: Generate a runner registration token
    question: How do I generate a token for a new runner to register?
  - id: deleteApiV1RunnersRegistrationTokensByRegistrationTokenId
    intent: Remove a runner registration token
    question: What happens to runners that used a registration token I remove?
  - id: getApiV1RunnersRegistrationTokens
    intent: List runner registration tokens
    question: Which registration tokens are still valid for runners?
  phrasing_ops: 3
  slug: peertube-runner-registration-token-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Register, list and remove remote runners.
  name: PeerTube Runners API
  phrasing_intents:
  - id: postApiV1RunnersRegister
    intent: Register a new PeerTube runner
    question: How does a new PeerTube runner register itself?
  - id: postApiV1RunnersUnregister
    intent: Unregister a PeerTube runner
    question: How does a runner unregister itself?
  - id: deleteApiV1RunnersByRunnerId
    intent: Delete a PeerTube runner
    question: How do I delete a runner from the server?
  - id: getApiV1Runners
    intent: List PeerTube runners
    question: Which runners are registered?
  phrasing_ops: 4
  slug: peertube-runners-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: The search helps to find _videos_ or _channels_ from within the instance and beyond. Videos from other instances federated by the instance (that is, instances followed by the instance) can be found vi
  name: PeerTube Search API
  phrasing_intents:
  - id: searchVideos
    intent: Search videos
    question: How do I find videos about a given topic on PeerTube?
  - id: searchChannels
    intent: Search channels
    question: How do I find a PeerTube channel by handle?
  - id: searchPlaylists
    intent: Search playlists
    question: How do I find a playlist by name?
  phrasing_ops: 3
  slug: peertube-search-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Server Blocklist API from PeerTube — 5 operation(s) for server blocklist.
  name: PeerTube Server Blocklist API
  phrasing_intents:
  - id: getApiV1BlocklistStatus
    intent: Check whether accounts or hosts are blocked
    question: Is a particular account blocked on my PeerTube server?
  - id: getApiV1ServerBlocklistAccounts
    intent: List accounts blocked by the server
    question: Which accounts has my server blocked?
  - id: postApiV1ServerBlocklistAccounts
    intent: Block an account on the server
    question: How do I block a spam account on my server?
  - id: deleteApiV1ServerBlocklistAccountsByAccountName
    intent: Unblock an account on the server
    question: How do I unblock an account I blocked by mistake?
  - id: getApiV1ServerBlocklistServers
    intent: List servers blocked by the server
    question: Which remote servers has my server blocked?
  - id: postApiV1ServerBlocklistServers
    intent: Add a server to the blocklist
    question: How do I block a federated server from my PeerTube instance?
  - id: deleteApiV1ServerBlocklistServersByHost
    intent: Remove a server from the blocklist
    question: How do I allow a server back on my PeerTube instance?
  phrasing_ops: 7
  slug: peertube-server-blocklist-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Sessions deal with access tokens over time. Only __one session token can currently be used at a time__.
  name: PeerTube Session API
  phrasing_intents:
  - id: getOAuthClient
    intent: Get the local OAuth client credentials
    question: Where do I get the client ID and secret needed to log in to PeerTube?
  - id: getOAuthToken
    intent: Log in and get access and refresh tokens
    question: How do I exchange my client credentials for an access token?
  - id: revokeOAuthToken
    intent: Log out and end the current session
    question: How do I log out and destroy my current session?
  - id: getApiV1UsersByIdTokenSessions
    intent: List a user's token sessions
    question: Which sessions are still active for a user?
  - id: getApiV1UsersByIdTokenSessionsByTokenSessionIdRevoke
    intent: Revoke one of a user's token sessions
    question: How do I revoke a single session of a user?
  phrasing_ops: 5
  slug: peertube-session-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: The Static Video Files API from PeerTube — 4 operation(s) for static video files.
  name: PeerTube Static Video Files API
  phrasing_intents:
  - id: getStaticWebVideosByFilename
    intent: Download a public web video file
    question: How do I download a public web video file by its filename?
  - id: getStaticWebVideosPrivateByFilename
    intent: Download a private web video file
    question: How do I download a private web video file?
  - id: getStaticStreamingPlaylistsHlsByFilename
    intent: Download a public HLS playlist
    question: How do I download a public HLS playlist by filename?
  - id: getStaticStreamingPlaylistsHlsPrivateByFilename
    intent: Download a private HLS playlist
    question: How do I download a private HLS playlist?
  phrasing_ops: 4
  slug: peertube-static-video-files-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  conformant_ops: 0
  description: Statistics
  name: PeerTube Stats API
  phrasing_intents:
  - id: getInstanceStats
    intent: Get public instance statistics
    question: What are my instance's public statistics?
  - id: postApiV1MetricsPlayback
    intent: Record video playback performance metrics
    question: How can I report how many times a video's buffer stalled during a playback session?
  phrasing_ops: 2
  slug: peertube-stats-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: To create an archive of user data.
  name: PeerTube User Exports API
  phrasing_intents:
  - id: requestUserExport
    intent: Request an export of my user data
    question: How do I get a copy of all my user data from PeerTube?
  - id: listUserExports
    intent: List my user data exports
    question: Which data exports have I requested?
  - id: deleteUserExport
    intent: Delete a user data export
    question: How do I remove an old data export I requested?
  phrasing_ops: 3
  slug: peertube-user-exports-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: To import an archive of user data.
  name: PeerTube User Imports API
  phrasing_intents:
  - id: userImportResumableInit
    intent: Initialize a resumable user import
    question: How do I start a resumable user import for a user?
  - id: userImportResumable
    intent: Upload a chunk of a resumable user import
    question: How do I resume a user import that was paused?
  - id: userImportResumableCancel
    intent: Cancel a resumable user import
    question: How do I cancel a resumable user import?
  - id: getLatestUserImport
    intent: Get the latest user import
    question: What was the result of the most recent user import?
  phrasing_ops: 4
  slug: peertube-user-imports-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Using some features of PeerTube require authentication, for which User provide different levels of permission as well as associated user information. Each user has a corresponding local Account for fe
  name: PeerTube Users API
  phrasing_intents:
  - id: addUser
    intent: Create a user
    question: How do I create a new user account with a username and password?
  - id: getUsers
    intent: List users
    question: Which users are blocked or banned on my PeerTube instance?
  - id: delUser
    intent: Delete a user
    question: How do I delete a user account?
  - id: getUser
    intent: Get a user
    question: What are the details of a specific user?
  - id: putUser
    intent: Update a user
    question: How do I change a user's email or password?
  - id: postApiV1UsersByIdBlock
    intent: Block a user
    question: How do I prevent a user from logging in and interacting with my instance?
  - id: postApiV1UsersByIdUnblock
    intent: Unblock a user
    question: How do I allow a previously blocked user to log in again?
  - id: resendEmailToVerifyUser
    intent: Resend a user verification email
    question: How do I resend the email a new user needs to verify their account?
  phrasing_ops: 14
  slug: peertube-users-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Operations dealing with listing, uploading, fetching or modifying videos.
  name: PeerTube Video API
  phrasing_intents:
  - id: getAccountVideos
    intent: List videos from an account
    question: How do I list all videos posted by a specific PeerTube user?
  - id: requestVideoToken
    intent: Request a short-lived token for a video
    question: How do I get a temporary token to download a private video?
  - id: postApiV1VideosByIdStudioEdit
    intent: Start a video editing task
    question: How do I cut or add an intro to a video with the studio editor?
  - id: getVideos
    intent: List videos across the instance
    question: How do I search the whole PeerTube instance for videos?
  - id: getCategories
    intent: List video categories
    question: What categories can videos be filed under?
  - id: getLicences
    intent: List video licences
    question: Which licences can videos be released under?
  - id: getLanguages
    intent: List video languages
    question: What languages can videos be tagged with?
  - id: getVideoPrivacyPolicies
    intent: List video privacy policies
    question: What privacy settings can videos have?
  phrasing_ops: 27
  slug: peertube-video-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Operations dealing with blocking videos (removing them from view and preventing interactions).
  name: PeerTube Video Blocks API
  phrasing_intents:
  - id: addVideoBlock
    intent: Block a video
    question: How do I block a video from a specific channel?
  - id: delVideoBlock
    intent: Unblock a video
    question: How do I unblock a video I blacklisted?
  - id: getVideoBlocks
    intent: List blocked videos
    question: Which videos are currently blocked on my instance?
  phrasing_ops: 3
  slug: peertube-video-blocks-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Operations dealing with listing, adding and removing closed captions of a video.
  name: PeerTube Video Captions API
  phrasing_intents:
  - id: getVideoCaptions
    intent: List a video's captions
    question: Which captions are available for a video?
  - id: generateVideoCaption
    intent: Generate captions for a video
    question: Can PeerTube auto-generate captions for a video?
  - id: addVideoCaption
    intent: Add or replace a video caption
    question: How do I upload a caption file for a video?
  - id: delVideoCaption
    intent: Delete a video caption
    question: How do I remove a caption from a video?
  phrasing_ops: 4
  slug: peertube-video-captions-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Operations dealing with the creation, modification and listing of videos within a channel.
  name: PeerTube Video Channels API
  phrasing_intents:
  - id: getVideoChannels
    intent: List video channels
    question: Which video channels exist on PeerTube?
  - id: addVideoChannel
    intent: Create a video channel
    question: How do I create a new video channel?
  - id: getVideoChannel
    intent: Get a video channel
    question: What are the details of one video channel?
  - id: putVideoChannel
    intent: Update a video channel
    question: How do I rename or edit a video channel?
  - id: delVideoChannel
    intent: Delete a video channel
    question: How do I delete a video channel?
  - id: getVideoChannelVideos
    intent: List a channel's videos
    question: What videos does a channel have?
  - id: listVideoChannelActivities
    intent: List a channel's activity feed
    question: What has happened on a channel recently?
  - id: getApiV1VideoChannelsByChannelHandleVideoPlaylists
    intent: List a channel's playlists
    question: Which playlists belong to a channel?
  phrasing_ops: 23
  slug: peertube-video-channels-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Operations dealing with managing chapters of a video.
  name: PeerTube Video Chapters API
  phrasing_intents:
  - id: getVideoChapters
    intent: List a video's chapters
    question: What chapters are set on a video?
  - id: replaceVideoChapters
    intent: Replace a video's chapters
    question: How do I overwrite all chapters on a video?
  phrasing_ops: 2
  slug: peertube-video-chapters-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: 'Operations dealing with comments to a video. Comments are organized in threads: adding a comment in response to the video starts a thread, adding a reply to a comment adds it to its root comment threa'
  name: PeerTube Video Comments API
  phrasing_intents:
  - id: getApiV1UsersMeVideosComments
    intent: List comments on my videos
    question: Which comments have I posted on my own videos?
  - id: getApiV1VideosByIdCommentThreads
    intent: List comment threads on a video
    question: How do I get the comment threads on a specific video?
  - id: postApiV1VideosByIdCommentThreads
    intent: Start a comment thread on a video
    question: How do I start a new discussion thread on a video?
  - id: getApiV1VideosByIdCommentThreadsByThreadId
    intent: Get one comment thread
    question: How do I read a single comment thread on a video?
  - id: getApiV1VideosComments
    intent: List comments across the instance
    question: What comments have been posted across the whole PeerTube instance?
  - id: postApiV1VideosByIdCommentsByCommentId
    intent: Reply to a comment thread
    question: How do I reply to a comment on a video?
  - id: deleteApiV1VideosByIdCommentsByCommentId
    intent: Delete a comment or reply
    question: How do I delete a comment or reply on a video?
  - id: postApiV1VideosByIdCommentsByCommentIdApprove
    intent: Approve a comment awaiting review
    question: How do I approve a comment that is held for review?
  phrasing_ops: 8
  slug: peertube-video-comments-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Download video files
  name: PeerTube Video Download API
  phrasing_intents:
  - id: getDownloadVideosGenerateByVideoIdOrUUID
    intent: Generate a downloadable video file
    question: How do I download a video file from PeerTube as a single MP4?
  phrasing_ops: 1
  slug: peertube-video-download-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: The Video Embed Privacy API from PeerTube — 2 operation(s) for video embed privacy.
  name: PeerTube Video Embed Privacy API
  phrasing_intents:
  - id: getVideoEmbedPrivacy
    intent: Get a video's embed privacy policy
    question: Can I check which domains are allowed to embed a video?
  - id: updateVideoEmbedPrivacy
    intent: Set a video's embed privacy policy
    question: How do I stop all domains from embedding a video?
  - id: isVideoEmbedOnDomainAllowed
    intent: Check if a video can be embedded on a domain
    question: Is embedding the video on my site allowed?
  phrasing_ops: 3
  slug: peertube-video-embed-privacy-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Server syndication feeds of videos
  name: PeerTube Video Feeds API
  phrasing_intents:
  - id: getSyndicatedComments
    intent: Subscribe to comments on videos
    question: Can I get RSS of comments on a single video?
  - id: getSyndicatedVideos
    intent: Subscribe to videos from accounts or channels
    question: Can I get an RSS feed of videos from a specific account?
  - id: getSyndicatedSubscriptionVideos
    intent: Subscribe to videos from my subscriptions
    question: Can I get a feed of videos from the channels I subscribe to?
  - id: getVideosPodcastFeed
    intent: Get a podcast feed of a video channel
    question: Can I get an XML podcast feed of a video channel's videos?
  phrasing_ops: 4
  slug: peertube-video-feeds-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Operations on video files
  name: PeerTube Video Files API
  phrasing_intents:
  - id: delVideoHLS
    intent: Delete a video's HLS files
    question: How do I remove the HLS files from a video?
  - id: delVideoWebVideos
    intent: Delete a video's web video files
    question: How do I delete the web video files of a video?
  phrasing_ops: 2
  slug: peertube-video-files-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Operations dealing with listing, adding and removing video imports.
  name: PeerTube Video Imports API
  phrasing_intents:
  - id: importVideo
    intent: Import a video from a torrent or magnet link
    question: How do I import a torrent or magnet link into PeerTube?
  - id: postApiV1VideosImportsByIdCancel
    intent: Cancel a pending video import
    question: How do I cancel a video import that is still pending?
  - id: postApiV1VideosImportsByIdRetry
    intent: Retry a failed video import
    question: How do I retry a video import that failed?
  - id: deleteApiV1VideosImportsById
    intent: Delete an ended video import
    question: How do I clean up an import that has already finished?
  phrasing_ops: 4
  slug: peertube-video-imports-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: PeerTube instances can mirror videos from one another, and help distribute some videos. For importing videos as your own, refer to [video imports](#operation/importVideo).
  name: PeerTube Video Mirroring API
  phrasing_intents:
  - id: getMirroredVideos
    intent: List videos being mirrored
    question: Which videos are currently being mirrored to other servers?
  - id: putMirroredVideo
    intent: Mirror a video to another server
    question: How do I mirror a video to another server?
  - id: delMirroredVideo
    intent: Delete a mirror of a video
    question: How do I stop mirroring a video?
  phrasing_ops: 3
  slug: peertube-video-mirroring-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Operations on video passwords.
  name: PeerTube Video Passwords API
  phrasing_intents:
  - id: listVideoPasswords
    intent: List passwords set on a video
    question: Which passwords are set on a private video?
  - id: updateVideoPasswordList
    intent: Replace all passwords on a video
    question: How do I overwrite every password on a video at once?
  - id: addVideoPassword
    intent: Add one password to a video
    question: How do I add a single password to a video?
  - id: removeVideoPassword
    intent: Remove a password from a video
    question: How do I remove one password from a video?
  phrasing_ops: 4
  slug: peertube-video-passwords-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Operations dealing with playlists of videos. Playlists are bound to users and/or channels.
  name: PeerTube Video Playlists API
  phrasing_intents:
  - id: getApiV1VideoChannelsByChannelHandleVideoPlaylists
    intent: List a channel's playlists
    question: What playlists does a particular video channel have?
  - id: reorderVideoPlaylistsOfChannel
    intent: Reorder a channel's playlists
    question: How do I change the order of playlists on a video channel?
  - id: getPlaylistPrivacyPolicies
    intent: List playlist privacy policies
    question: What privacy settings can a video playlist have?
  - id: getPlaylists
    intent: List video playlists
    question: Which video playlists exist across the instance?
  - id: addPlaylist
    intent: Create a video playlist
    question: How do I create a new playlist for my videos?
  - id: getApiV1VideoPlaylistsByPlaylistId
    intent: Get a video playlist
    question: What are the details of one playlist?
  - id: putApiV1VideoPlaylistsByPlaylistId
    intent: Update a video playlist
    question: How do I rename or change the privacy of an existing playlist?
  - id: deleteApiV1VideoPlaylistsByPlaylistId
    intent: Delete a video playlist
    question: How do I delete a playlist I no longer need?
  phrasing_ops: 16
  slug: peertube-video-playlists-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Like/dislike a video.
  name: PeerTube Video Rates API
  phrasing_intents:
  - id: getApiV1UsersMeVideosByVideoIdOrUUIDRating
    intent: Get my rating on a video
    question: What rating have I given to a video on my account?
  - id: putApiV1VideosByIdRate
    intent: Like or dislike a video
    question: How do I like or dislike a video on PeerTube?
  phrasing_ops: 2
  slug: peertube-video-rates-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Video statistics
  name: PeerTube Video Stats API
  phrasing_intents:
  - id: getApiV1VideosByIdStatsOverall
    intent: Get a video's overall stats
    question: How many views and plays has a video had overall?
  - id: getApiV1VideosByIdStatsUserAgent
    intent: Get a video's user-agent stats
    question: Which browsers and devices have played a video?
  - id: getApiV1VideosByIdStatsRetention
    intent: Get a video's retention curve
    question: How much of a video do viewers typically watch?
  - id: getApiV1VideosByIdStatsTimeseriesByMetric
    intent: Get a video's stats over time
    question: How has a video's view count changed day by day?
  phrasing_ops: 4
  slug: peertube-video-stats-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Video transcoding related operations
  name: PeerTube Video Transcoding API
  phrasing_intents:
  - id: postApiV1VideosByIdStudioEdit
    intent: Create a studio editing task
    question: How do I cut or add an intro to a video in PeerTube?
  - id: createVideoTranscoding
    intent: Transcode a video
    question: How do I transcode a video for playback on different devices?
  phrasing_ops: 2
  slug: peertube-video-transcoding-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: 'Operations dealing with adding video or audio. PeerTube supports two upload modes, and three import modes. ### Upload - [_legacy_](#operation/uploadLegacy), where the video file is sent in a single re'
  name: PeerTube Video Upload API
  phrasing_intents:
  - id: uploadLegacy
    intent: Upload a video in one request
    question: How do I upload a video to PeerTube in a single request?
  - id: uploadResumableInit
    intent: Initialize a resumable video upload
    question: How do I start a resumable upload of a large video?
  - id: uploadResumable
    intent: Send a chunk of a resumable video upload
    question: How do I resume a video upload that was interrupted?
  - id: uploadResumableCancel
    intent: Cancel a resumable video upload
    question: How do I cancel a resumable video upload before it finishes?
  - id: importVideo
    intent: Import a video by URL
    question: How do I import a video from a magnet link or HTTP URL?
  - id: replaceVideoSourceResumableInit
    intent: Replace a video with a resumable upload
    question: How do I resume replacing a video's source file after an interruption?
  - id: replaceVideoSourceResumable
    intent: Send a chunk of a resumable video replacement
    question: How do I replace a video's source file in chunks?
  - id: replaceVideoSourceResumableCancel
    intent: Cancel a resumable video replacement
    question: How do I cancel a resumable replacement of a video's source?
  phrasing_ops: 8
  slug: peertube-video-upload-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: The Videos API from PeerTube — 4 operation(s) for videos.
  name: PeerTube Videos API
  phrasing_intents:
  - id: getApiV1UsersMeVideosImports
    intent: List my video import jobs
    question: Which videos have I imported into PeerTube?
  - id: getApiV1UsersMeVideos
    intent: List my videos
    question: What videos have I uploaded to PeerTube?
  - id: getApiV1UsersMeSubscriptionsVideos
    intent: List videos from channels I subscribe to
    question: What videos have been posted on channels I follow?
  - id: getVideoPlaylistVideos
    intent: List the videos in a playlist
    question: What videos are in a particular playlist?
  - id: addVideoPlaylistVideo
    intent: Add a video to a playlist
    question: How do I add a video to a playlist?
  phrasing_ops: 5
  slug: peertube-videos-api
- baseURL: https://{instance}/api/v1
  baseurl_source: declared
  description: Manage list of watched words to detect patterns on objects (like comments of videos)
  name: PeerTube Watched Words API
  phrasing_intents:
  - id: getApiV1WatchedWordsAccountsByAccountNameLists
    intent: List an account's watched words
    question: Which words is a specific user account watching?
  - id: postApiV1WatchedWordsAccountsByAccountNameLists
    intent: Add watched words for an account
    question: How do I add a new watched-words list for a user account?
  - id: putApiV1WatchedWordsAccountsByAccountNameListsByListId
    intent: Update an account's watched-words list
    question: Can I change the words in an existing watched-words list for an account?
  - id: deleteApiV1WatchedWordsAccountsByAccountNameListsByListId
    intent: Delete an account's watched-words list
    question: How do I remove a watched-words list from a user account?
  - id: getApiV1WatchedWordsServerLists
    intent: List server-wide watched words
    question: What words is the whole server watching?
  - id: postApiV1WatchedWordsServerLists
    intent: Add a server-wide watched-words list
    question: How do I add a watched-words list that applies to the whole server?
  - id: putApiV1WatchedWordsServerListsByListId
    intent: Update a server-wide watched-words list
    question: Can I change the words in a global watched-words list?
  - id: deleteApiV1WatchedWordsServerListsByListId
    intent: Delete a server-wide watched-words list
    question: How do I remove a watched-words list from the whole server?
  phrasing_ops: 8
  slug: peertube-watched-words-api
artifact_total: 578
collections:
- collection_type: open
  name: PeerTube Abuses API
  slug: open-peertube-abuses-api
- collection_type: open
  name: PeerTube Abuses Account Blocklist API
  slug: open-peertube-account-blocklist-api
- collection_type: open
  name: PeerTube Abuses Accounts API
  slug: open-peertube-accounts-api
- collection_type: open
  name: PeerTube Abuses Automatic Tags API
  slug: open-peertube-automatic-tags-api
- collection_type: open
  name: PeerTube Abuses Channels Sync API
  slug: open-peertube-channels-sync-api
- collection_type: open
  name: PeerTube Abuses Client Config API
  slug: open-peertube-client-config-api
- collection_type: open
  name: PeerTube Abuses Config API
  slug: open-peertube-config-api
- collection_type: open
  name: PeerTube Abuses Contact API
  slug: open-peertube-contact-api
- collection_type: open
  name: PeerTube Abuses Debug API
  slug: open-peertube-debug-api
- collection_type: open
  name: PeerTube Abuses Homepage API
  slug: open-peertube-homepage-api
- collection_type: open
  name: PeerTube Abuses Instance Follows API
  slug: open-peertube-instance-follows-api
- collection_type: open
  name: PeerTube Abuses Instance Redundancy API
  slug: open-peertube-instance-redundancy-api
- collection_type: open
  name: PeerTube Abuses Job API
  slug: open-peertube-job-api
- collection_type: open
  name: PeerTube Abuses Live Videos API
  slug: open-peertube-live-videos-api
- collection_type: open
  name: PeerTube Abuses Logs API
  slug: open-peertube-logs-api
- collection_type: open
  name: PeerTube Abuses My History API
  slug: open-peertube-my-history-api
- collection_type: open
  name: PeerTube Abuses My Notifications API
  slug: open-peertube-my-notifications-api
- collection_type: open
  name: PeerTube Abuses My Subscriptions API
  slug: open-peertube-my-subscriptions-api
- collection_type: open
  name: PeerTube Abuses My User API
  slug: open-peertube-my-user-api
- collection_type: open
  name: PeerTube Abuses Ownership Change API
  slug: open-peertube-ownership-change-api
- collection_type: open
  name: PeerTube Abuses Player Settings API
  slug: open-peertube-player-settings-api
- collection_type: open
  name: PeerTube Abuses Plugins API
  slug: open-peertube-plugins-api
- collection_type: open
  name: PeerTube Abuses Register API
  slug: open-peertube-register-api
- collection_type: open
  name: PeerTube Abuses Runner Jobs API
  slug: open-peertube-runner-jobs-api
- collection_type: open
  name: PeerTube Abuses Runner Registration Token API
  slug: open-peertube-runner-registration-token-api
- collection_type: open
  name: PeerTube Abuses Runners API
  slug: open-peertube-runners-api
- collection_type: open
  name: PeerTube Abuses Search API
  slug: open-peertube-search-api
- collection_type: open
  name: PeerTube Abuses Server Blocklist API
  slug: open-peertube-server-blocklist-api
- collection_type: open
  name: PeerTube Abuses Session API
  slug: open-peertube-session-api
- collection_type: open
  name: PeerTube Abuses Static Video Files API
  slug: open-peertube-static-video-files-api
- collection_type: open
  name: PeerTube Abuses Stats API
  slug: open-peertube-stats-api
- collection_type: open
  name: PeerTube Abuses User Exports API
  slug: open-peertube-user-exports-api
- collection_type: open
  name: PeerTube Abuses User Imports API
  slug: open-peertube-user-imports-api
- collection_type: open
  name: PeerTube Abuses Users API
  slug: open-peertube-users-api
- collection_type: open
  name: PeerTube Abuses Video API
  slug: open-peertube-video-api
- collection_type: open
  name: PeerTube Abuses Video Blocks API
  slug: open-peertube-video-blocks-api
- collection_type: open
  name: PeerTube Abuses Video Captions API
  slug: open-peertube-video-captions-api
- collection_type: open
  name: PeerTube Abuses Video Channels API
  slug: open-peertube-video-channels-api
- collection_type: open
  name: PeerTube Abuses Video Chapters API
  slug: open-peertube-video-chapters-api
- collection_type: open
  name: PeerTube Abuses Video Comments API
  slug: open-peertube-video-comments-api
- collection_type: open
  name: PeerTube Abuses Video Download API
  slug: open-peertube-video-download-api
- collection_type: open
  name: PeerTube Abuses Video Embed Privacy API
  slug: open-peertube-video-embed-privacy-api
- collection_type: open
  name: PeerTube Abuses Video Feeds API
  slug: open-peertube-video-feeds-api
- collection_type: open
  name: PeerTube Abuses Video Files API
  slug: open-peertube-video-files-api
- collection_type: open
  name: PeerTube Abuses Video Imports API
  slug: open-peertube-video-imports-api
- collection_type: open
  name: PeerTube Abuses Video Mirroring API
  slug: open-peertube-video-mirroring-api
- collection_type: open
  name: PeerTube Abuses Video Passwords API
  slug: open-peertube-video-passwords-api
- collection_type: open
  name: PeerTube Abuses Video Playlists API
  slug: open-peertube-video-playlists-api
- collection_type: open
  name: PeerTube Abuses Video Rates API
  slug: open-peertube-video-rates-api
- collection_type: open
  name: PeerTube Abuses Video Stats API
  slug: open-peertube-video-stats-api
- collection_type: open
  name: PeerTube Abuses Video Transcoding API
  slug: open-peertube-video-transcoding-api
- collection_type: open
  name: PeerTube Abuses Video Upload API
  slug: open-peertube-video-upload-api
- collection_type: open
  name: PeerTube Abuses Videos API
  slug: open-peertube-videos-api
- collection_type: open
  name: PeerTube Abuses Watched Words API
  slug: open-peertube-watched-words-api
common:
- group: commercial
  href: https://artifacts.apis.io/peertube/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/peertube/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/peertube/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: other
  href: https://artifacts.apis.io/peertube/capabilities/peertube-capability-edges.yml
  title: PeerTube Business Capability Map
  type: CapabilityMap
  url: capabilities/peertube-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/peertube/agentic-access/peertube-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/peertube-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/peertube/security/peertube-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/peertube-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/peertube/authentication/peertube-authentication.yml
  title: ''
  type: Authentication
  url: authentication/peertube-authentication.yml
- group: auth
  href: https://artifacts.apis.io/peertube/scopes/peertube-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/peertube-scopes.yml
- group: company
  title: ''
  type: Website
  url: https://joinpeertube.org/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.joinpeertube.org/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/Chocobozzz/PeerTube
- group: company
  title: ''
  type: Blog
  url: https://framablog.org/
- group: operate
  title: ''
  type: Forums
  url: https://framacolibri.org/c/peertube
- group: other
  title: ''
  type: MobileApp
  url: https://joinpeertube.org/apps
- group: other
  title: ''
  type: ActivityPub
  url: https://docs.joinpeertube.org/api/activitypub
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://joinpeertube.org/privacy
- group: commercial
  title: ''
  type: License
  url: https://github.com/Chocobozzz/PeerTube/blob/develop/LICENSE
- group: other
  title: ''
  type: OpenSource
  url: https://github.com/Chocobozzz/PeerTube
- group: commercial
  href: https://artifacts.apis.io/peertube/data-license/peertube-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/peertube-data-license.yml
description: PeerTube is a free, decentralized, and federated video hosting platform developed by Framasoft as an open-source alternative to centralized video services like YouTube. It enables anyone to self-host a video platform that federates with other instances via ActivityPub, forming a global network of over 1,600 platforms hosting more than one million videos. The REST API supports video uploading and management, channel and playlist operations, live streaming, search and discovery across federated nodes, content moderation, plugin management, and distributed transcoding via remote runner jobs.
examples:
- key_count: 9
  name: Acceptregistration
  slug: acceptRegistration
- key_count: 9
  name: Acceptvideochannelcollaborator
  slug: acceptVideoChannelCollaborator
- key_count: 9
  name: Addlive
  slug: addLive
- key_count: 9
  name: Addplaylist
  slug: addPlaylist
- key_count: 9
  name: Addplugin
  slug: addPlugin
- key_count: 9
  name: Adduser
  slug: addUser
- key_count: 9
  name: Addvideoblock
  slug: addVideoBlock
- key_count: 9
  name: Addvideocaption
  slug: addVideoCaption
- key_count: 9
  name: Addvideochannel
  slug: addVideoChannel
- key_count: 9
  name: Addvideochannelsync
  slug: addVideoChannelSync
- key_count: 9
  name: Addvideopassword
  slug: addVideoPassword
- key_count: 9
  name: Addvideoplaylistvideo
  slug: addVideoPlaylistVideo
- key_count: 9
  name: Addview
  slug: addView
- key_count: 9
  name: Blockaccount
  slug: blockAccount
- key_count: 9
  name: Blockserver
  slug: blockServer
- key_count: 9
  name: Confirmtwofactorrequest
  slug: confirmTwoFactorRequest
- key_count: 9
  name: Contactadministrator
  slug: contactAdministrator
- key_count: 9
  name: Createvideotranscoding
  slug: createVideoTranscoding
- key_count: 9
  name: Delcustomconfig
  slug: delCustomConfig
- key_count: 9
  name: Delmirroredvideo
  slug: delMirroredVideo
- key_count: 9
  name: Deluser
  slug: delUser
- key_count: 9
  name: Delvideo
  slug: delVideo
- key_count: 9
  name: Delvideoblock
  slug: delVideoBlock
- key_count: 9
  name: Delvideocaption
  slug: delVideoCaption
- key_count: 9
  name: Delvideochannel
  slug: delVideoChannel
- key_count: 9
  name: Delvideochannelsync
  slug: delVideoChannelSync
- key_count: 9
  name: Delvideohls
  slug: delVideoHLS
- key_count: 9
  name: Delvideoplaylistvideo
  slug: delVideoPlaylistVideo
- key_count: 9
  name: Delvideowebvideos
  slug: delVideoWebVideos
- key_count: 9
  name: Deleteme
  slug: deleteMe
- key_count: 9
  name: Deleteregistration
  slug: deleteRegistration
- key_count: 9
  name: Deleteuserexport
  slug: deleteUserExport
- key_count: 9
  name: Deletevideosourcefile
  slug: deleteVideoSourceFile
- key_count: 9
  name: Delete_Api_V1_Abuses_Abuseid
  slug: delete_api_v1_abuses_abuseId
- key_count: 9
  name: Delete_Api_V1_Abuses_Abuseid_Messages_Abusemessageid
  slug: delete_api_v1_abuses_abuseId_messages_abuseMessageId
- key_count: 9
  name: Delete_Api_V1_Config_Instance Avatar
  slug: delete_api_v1_config_instance-avatar
- key_count: 9
  name: Delete_Api_V1_Config_Instance Banner
  slug: delete_api_v1_config_instance-banner
- key_count: 9
  name: Delete_Api_V1_Config_Instance Logo_Logotype
  slug: delete_api_v1_config_instance-logo_logoType
- key_count: 9
  name: Delete_Api_V1_Runners_Jobs_Jobuuid
  slug: delete_api_v1_runners_jobs_jobUUID
- key_count: 9
  name: Delete_Api_V1_Runners_Registration Tokens_Registrationtokenid
  slug: delete_api_v1_runners_registration-tokens_registrationTokenId
- key_count: 9
  name: Delete_Api_V1_Runners_Runnerid
  slug: delete_api_v1_runners_runnerId
- key_count: 9
  name: Delete_Api_V1_Server_Blocklist_Accounts_Accountname
  slug: delete_api_v1_server_blocklist_accounts_accountName
- key_count: 9
  name: Delete_Api_V1_Server_Blocklist_Servers_Host
  slug: delete_api_v1_server_blocklist_servers_host
- key_count: 9
  name: Delete_Api_V1_Server_Followers_Handle
  slug: delete_api_v1_server_followers_handle
- key_count: 9
  name: Delete_Api_V1_Server_Following_Hostorhandle
  slug: delete_api_v1_server_following_hostOrHandle
- key_count: 9
  name: Delete_Api_V1_Users_Me_Avatar
  slug: delete_api_v1_users_me_avatar
- key_count: 9
  name: Delete_Api_V1_Users_Me_History_Videos_Videoidoruuid
  slug: delete_api_v1_users_me_history_videos_videoIdOrUUID
- key_count: 9
  name: Delete_Api_V1_Users_Me_Subscriptions_Subscriptionhandle
  slug: delete_api_v1_users_me_subscriptions_subscriptionHandle
- key_count: 9
  name: Delete_Api_V1_Video Channels_Channelhandle_Avatar
  slug: delete_api_v1_video-channels_channelHandle_avatar
- key_count: 9
  name: Delete_Api_V1_Video Channels_Channelhandle_Banner
  slug: delete_api_v1_video-channels_channelHandle_banner
- key_count: 9
  name: Delete_Api_V1_Video Channels_Ownership_Id
  slug: delete_api_v1_video-channels_ownership_id
- key_count: 9
  name: Delete_Api_V1_Video Playlists_Playlistid
  slug: delete_api_v1_video-playlists_playlistId
- key_count: 9
  name: Delete_Api_V1_Videos_Id_Comments_Commentid
  slug: delete_api_v1_videos_id_comments_commentId
- key_count: 9
  name: Delete_Api_V1_Videos_Imports_Id
  slug: delete_api_v1_videos_imports_id
- key_count: 9
  name: Delete_Api_V1_Videos_Ownership_Id
  slug: delete_api_v1_videos_ownership_id
- key_count: 9
  name: Delete_Api_V1_Watched Words_Accounts_Accountname_Lists_Listid
  slug: delete_api_v1_watched-words_accounts_accountName_lists_listId
- key_count: 9
  name: Delete_Api_V1_Watched Words_Server_Lists_Listid
  slug: delete_api_v1_watched-words_server_lists_listId
- key_count: 9
  name: Disabletwofactor
  slug: disableTwoFactor
- key_count: 9
  name: Generatevideocaption
  slug: generateVideoCaption
- key_count: 9
  name: Getabout
  slug: getAbout
- key_count: 9
  name: Getabuses
  slug: getAbuses
- key_count: 9
  name: Getaccount
  slug: getAccount
- key_count: 9
  name: Getaccountfollowers
  slug: getAccountFollowers
- key_count: 9
  name: Getaccountvideos
  slug: getAccountVideos
- key_count: 9
  name: Getaccounts
  slug: getAccounts
- key_count: 9
  name: Getavailableplugins
  slug: getAvailablePlugins
- key_count: 9
  name: Getcategories
  slug: getCategories
- key_count: 9
  name: Getchannelplayersettings
  slug: getChannelPlayerSettings
- key_count: 9
  name: Getconfig
  slug: getConfig
- key_count: 9
  name: Getcustomconfig
  slug: getCustomConfig
- key_count: 9
  name: Getdebug
  slug: getDebug
- key_count: 9
  name: Getinstanceauditlogs
  slug: getInstanceAuditLogs
- key_count: 9
  name: Getinstancelogs
  slug: getInstanceLogs
- key_count: 9
  name: Getinstancestats
  slug: getInstanceStats
- key_count: 9
  name: Getjobs
  slug: getJobs
- key_count: 9
  name: Getlanguages
  slug: getLanguages
- key_count: 9
  name: Getlatestuserimport
  slug: getLatestUserImport
- key_count: 9
  name: Getlicences
  slug: getLicences
- key_count: 9
  name: Getliveid
  slug: getLiveId
- key_count: 9
  name: Getmirroredvideos
  slug: getMirroredVideos
- key_count: 9
  name: Getmyabuses
  slug: getMyAbuses
- key_count: 9
  name: Getmyblockedaccounts
  slug: getMyBlockedAccounts
- key_count: 9
  name: Getmyblockedservers
  slug: getMyBlockedServers
- key_count: 9
  name: Getoauthclient
  slug: getOAuthClient
- key_count: 9
  name: Getoauthtoken
  slug: getOAuthToken
- key_count: 9
  name: Getplaylistprivacypolicies
  slug: getPlaylistPrivacyPolicies
- key_count: 9
  name: Getplaylists
  slug: getPlaylists
- key_count: 9
  name: Getplugin
  slug: getPlugin
- key_count: 9
  name: Getplugins
  slug: getPlugins
- key_count: 9
  name: Getsyndicatedcomments
  slug: getSyndicatedComments
- key_count: 9
  name: Getsyndicatedsubscriptionvideos
  slug: getSyndicatedSubscriptionVideos
- key_count: 9
  name: Getsyndicatedvideos
  slug: getSyndicatedVideos
- key_count: 9
  name: Getuser
  slug: getUser
- key_count: 9
  name: Getuserinfo
  slug: getUserInfo
- key_count: 9
  name: Getusers
  slug: getUsers
- key_count: 9
  name: Getvideo
  slug: getVideo
- key_count: 9
  name: Getvideoblocks
  slug: getVideoBlocks
- key_count: 9
  name: Getvideocaptions
  slug: getVideoCaptions
- key_count: 9
  name: Getvideochannel
  slug: getVideoChannel
- key_count: 9
  name: Getvideochannelfollowers
  slug: getVideoChannelFollowers
- key_count: 9
  name: Getvideochannelvideos
  slug: getVideoChannelVideos
- key_count: 9
  name: Getvideochannels
  slug: getVideoChannels
- key_count: 9
  name: Getvideochapters
  slug: getVideoChapters
- key_count: 9
  name: Getvideoembedprivacy
  slug: getVideoEmbedPrivacy
- key_count: 9
  name: Getvideoplayersettings
  slug: getVideoPlayerSettings
- key_count: 9
  name: Getvideoplaylistvideos
  slug: getVideoPlaylistVideos
- key_count: 9
  name: Getvideoprivacypolicies
  slug: getVideoPrivacyPolicies
- key_count: 9
  name: Getvideosource
  slug: getVideoSource
- key_count: 9
  name: Getvideos
  slug: getVideos
- key_count: 9
  name: Getvideospodcastfeed
  slug: getVideosPodcastFeed
- key_count: 9
  name: Get_Api_V1_Abuses_Abuseid_Messages
  slug: get_api_v1_abuses_abuseId_messages
- key_count: 9
  name: Get_Api_V1_Accounts_Name_Ratings
  slug: get_api_v1_accounts_name_ratings
- key_count: 9
  name: Get_Api_V1_Accounts_Name_Video Channel Syncs
  slug: get_api_v1_accounts_name_video-channel-syncs
- key_count: 9
  name: Get_Api_V1_Accounts_Name_Video Channels
  slug: get_api_v1_accounts_name_video-channels
- key_count: 9
  name: Get_Api_V1_Accounts_Name_Video Playlists
  slug: get_api_v1_accounts_name_video-playlists
- key_count: 9
  name: Get_Api_V1_Automatic Tags_Accounts_Accountname_Available
  slug: get_api_v1_automatic-tags_accounts_accountName_available
- key_count: 9
  name: Get_Api_V1_Automatic Tags_Policies_Accounts_Accountname_Comments
  slug: get_api_v1_automatic-tags_policies_accounts_accountName_comments
- key_count: 9
  name: Get_Api_V1_Automatic Tags_Server_Available
  slug: get_api_v1_automatic-tags_server_available
- key_count: 9
  name: Get_Api_V1_Blocklist_Status
  slug: get_api_v1_blocklist_status
- key_count: 9
  name: Get_Api_V1_Custom Pages_Homepage_Instance
  slug: get_api_v1_custom-pages_homepage_instance
- key_count: 9
  name: Get_Api_V1_Plugins_Npmname_Public Settings
  slug: get_api_v1_plugins_npmName_public-settings
- key_count: 9
  name: Get_Api_V1_Plugins_Npmname_Registered Settings
  slug: get_api_v1_plugins_npmName_registered-settings
- key_count: 9
  name: Get_Api_V1_Runners
  slug: get_api_v1_runners
- key_count: 9
  name: Get_Api_V1_Runners_Jobs
  slug: get_api_v1_runners_jobs
- key_count: 9
  name: Get_Api_V1_Runners_Registration Tokens
  slug: get_api_v1_runners_registration-tokens
- key_count: 9
  name: Get_Api_V1_Server_Blocklist_Accounts
  slug: get_api_v1_server_blocklist_accounts
- key_count: 9
  name: Get_Api_V1_Server_Blocklist_Servers
  slug: get_api_v1_server_blocklist_servers
- key_count: 9
  name: Get_Api_V1_Server_Followers
  slug: get_api_v1_server_followers
- key_count: 9
  name: Get_Api_V1_Server_Following
  slug: get_api_v1_server_following
- key_count: 9
  name: Get_Api_V1_Users_Id_Token Sessions
  slug: get_api_v1_users_id_token-sessions
- key_count: 9
  name: Get_Api_V1_Users_Id_Token Sessions_Tokensessionid_Revoke
  slug: get_api_v1_users_id_token-sessions_tokenSessionId_revoke
- key_count: 9
  name: Get_Api_V1_Users_Me_History_Videos
  slug: get_api_v1_users_me_history_videos
- key_count: 9
  name: Get_Api_V1_Users_Me_Notifications
  slug: get_api_v1_users_me_notifications
- key_count: 9
  name: Get_Api_V1_Users_Me_Subscriptions
  slug: get_api_v1_users_me_subscriptions
- key_count: 9
  name: Get_Api_V1_Users_Me_Subscriptions_Exist
  slug: get_api_v1_users_me_subscriptions_exist
- key_count: 9
  name: Get_Api_V1_Users_Me_Subscriptions_Subscriptionhandle
  slug: get_api_v1_users_me_subscriptions_subscriptionHandle
- key_count: 9
  name: Get_Api_V1_Users_Me_Subscriptions_Videos
  slug: get_api_v1_users_me_subscriptions_videos
- key_count: 9
  name: Get_Api_V1_Users_Me_Video Playlists_Videos Exist
  slug: get_api_v1_users_me_video-playlists_videos-exist
- key_count: 9
  name: Get_Api_V1_Users_Me_Video Quota Used
  slug: get_api_v1_users_me_video-quota-used
- key_count: 9
  name: Get_Api_V1_Users_Me_Videos
  slug: get_api_v1_users_me_videos
- key_count: 9
  name: Get_Api_V1_Users_Me_Videos_Comments
  slug: get_api_v1_users_me_videos_comments
- key_count: 9
  name: Get_Api_V1_Users_Me_Videos_Imports
  slug: get_api_v1_users_me_videos_imports
- key_count: 9
  name: Get_Api_V1_Users_Me_Videos_Videoidoruuid_Rating
  slug: get_api_v1_users_me_videos_videoIdOrUUID_rating
- key_count: 9
  name: Get_Api_V1_Video Channels_Channelhandle_Ownership
  slug: get_api_v1_video-channels_channelHandle_ownership
- key_count: 9
  name: Get_Api_V1_Video Channels_Channelhandle_Video Playlists
  slug: get_api_v1_video-channels_channelHandle_video-playlists
- key_count: 9
  name: Get_Api_V1_Video Channels_Ownership
  slug: get_api_v1_video-channels_ownership
- key_count: 9
  name: Get_Api_V1_Video Playlists_Playlistid
  slug: get_api_v1_video-playlists_playlistId
- key_count: 9
  name: Get_Api_V1_Videos_Comments
  slug: get_api_v1_videos_comments
- key_count: 9
  name: Get_Api_V1_Videos_Id_Comment Threads
  slug: get_api_v1_videos_id_comment-threads
- key_count: 9
  name: Get_Api_V1_Videos_Id_Comment Threads_Threadid
  slug: get_api_v1_videos_id_comment-threads_threadId
- key_count: 9
  name: Get_Api_V1_Videos_Id_Live Session
  slug: get_api_v1_videos_id_live-session
- key_count: 9
  name: Get_Api_V1_Videos_Id_Stats_Overall
  slug: get_api_v1_videos_id_stats_overall
- key_count: 9
  name: Get_Api_V1_Videos_Id_Stats_Retention
  slug: get_api_v1_videos_id_stats_retention
- key_count: 9
  name: Get_Api_V1_Videos_Id_Stats_Timeseries_Metric
  slug: get_api_v1_videos_id_stats_timeseries_metric
- key_count: 9
  name: Get_Api_V1_Videos_Id_Stats_User Agent
  slug: get_api_v1_videos_id_stats_user-agent
- key_count: 9
  name: Get_Api_V1_Videos_Live_Id_Sessions
  slug: get_api_v1_videos_live_id_sessions
- key_count: 9
  name: Get_Api_V1_Videos_Ownership
  slug: get_api_v1_videos_ownership
- key_count: 9
  name: Get_Api_V1_Videos_Videoidoruuid_Ownership
  slug: get_api_v1_videos_videoIdOrUUID_ownership
- key_count: 9
  name: Get_Api_V1_Watched Words_Accounts_Accountname_Lists
  slug: get_api_v1_watched-words_accounts_accountName_lists
- key_count: 9
  name: Get_Api_V1_Watched Words_Server_Lists
  slug: get_api_v1_watched-words_server_lists
- key_count: 9
  name: Get_Download_Videos_Generate_Videoidoruuid
  slug: get_download_videos_generate_videoIdOrUUID
- key_count: 9
  name: Get_Static_Streaming Playlists_Hls_Filename
  slug: get_static_streaming-playlists_hls_filename
- key_count: 9
  name: Get_Static_Streaming Playlists_Hls_Private_Filename
  slug: get_static_streaming-playlists_hls_private_filename
- key_count: 9
  name: Get_Static_Web Videos_Filename
  slug: get_static_web-videos_filename
- key_count: 9
  name: Get_Static_Web Videos_Private_Filename
  slug: get_static_web-videos_private_filename
- key_count: 9
  name: Importvideo
  slug: importVideo
- key_count: 9
  name: Invitevideochannelcollaborator
  slug: inviteVideoChannelCollaborator
- key_count: 9
  name: Isvideoembedondomainallowed
  slug: isVideoEmbedOnDomainAllowed
- key_count: 9
  name: Listregistrations
  slug: listRegistrations
- key_count: 9
  name: Listuserexports
  slug: listUserExports
- key_count: 9
  name: Listvideochannelactivities
  slug: listVideoChannelActivities
- key_count: 9
  name: Listvideochannelcollaborators
  slug: listVideoChannelCollaborators
- key_count: 9
  name: Listvideopasswords
  slug: listVideoPasswords
- key_count: 9
  name: Listvideostoryboards
  slug: listVideoStoryboards
- key_count: 9
  name: Post_Api_V1_Abuses
  slug: post_api_v1_abuses
- key_count: 9
  name: Post_Api_V1_Abuses_Abuseid_Messages
  slug: post_api_v1_abuses_abuseId_messages
- key_count: 9
  name: Post_Api_V1_Config_Instance Avatar_Pick
  slug: post_api_v1_config_instance-avatar_pick
- key_count: 9
  name: Post_Api_V1_Config_Instance Banner_Pick
  slug: post_api_v1_config_instance-banner_pick
- key_count: 9
  name: Post_Api_V1_Config_Instance Logo_Logotype_Pick
  slug: post_api_v1_config_instance-logo_logoType_pick
- key_count: 9
  name: Post_Api_V1_Jobs_Pause
  slug: post_api_v1_jobs_pause
- key_count: 9
  name: Post_Api_V1_Jobs_Resume
  slug: post_api_v1_jobs_resume
- key_count: 9
  name: Post_Api_V1_Metrics_Playback
  slug: post_api_v1_metrics_playback
- key_count: 9
  name: Post_Api_V1_Runners_Jobs_Jobuuid_Abort
  slug: post_api_v1_runners_jobs_jobUUID_abort
- key_count: 9
  name: Post_Api_V1_Runners_Jobs_Jobuuid_Accept
  slug: post_api_v1_runners_jobs_jobUUID_accept
- key_count: 9
  name: Post_Api_V1_Runners_Jobs_Jobuuid_Cancel
  slug: post_api_v1_runners_jobs_jobUUID_cancel
- key_count: 9
  name: Post_Api_V1_Runners_Jobs_Jobuuid_Error
  slug: post_api_v1_runners_jobs_jobUUID_error
- key_count: 9
  name: Post_Api_V1_Runners_Jobs_Jobuuid_Files_Videos_Videoidoruuid_Max Quality
  slug: post_api_v1_runners_jobs_jobUUID_files_videos_videoIdOrUUID_max-quality
- key_count: 9
  name: Post_Api_V1_Runners_Jobs_Jobuuid_Files_Videos_Videoidoruuid_Max Quality_Audio
  slug: post_api_v1_runners_jobs_jobUUID_files_videos_videoIdOrUUID_max-quality_audio
- key_count: 9
  name: Post_Api_V1_Runners_Jobs_Jobuuid_Files_Videos_Videoidoruuid_Previews_Max Quality
  slug: post_api_v1_runners_jobs_jobUUID_files_videos_videoIdOrUUID_previews_max-quality
- key_count: 9
  name: Post_Api_V1_Runners_Jobs_Jobuuid_Files_Videos_Videoidoruuid_Studio_Task Files_Fi
  slug: post_api_v1_runners_jobs_jobUUID_files_videos_videoIdOrUUID_studio_task-files_fi
- key_count: 9
  name: Post_Api_V1_Runners_Jobs_Jobuuid_Files_Videos_Videoidoruuid_Thumbnails_Max Quali
  slug: post_api_v1_runners_jobs_jobUUID_files_videos_videoIdOrUUID_thumbnails_max-quali
- key_count: 9
  name: Post_Api_V1_Runners_Jobs_Jobuuid_Success
  slug: post_api_v1_runners_jobs_jobUUID_success
- key_count: 9
  name: Post_Api_V1_Runners_Jobs_Jobuuid_Update
  slug: post_api_v1_runners_jobs_jobUUID_update
- key_count: 9
  name: Post_Api_V1_Runners_Jobs_Request
  slug: post_api_v1_runners_jobs_request
- key_count: 9
  name: Post_Api_V1_Runners_Register
  slug: post_api_v1_runners_register
- key_count: 9
  name: Post_Api_V1_Runners_Registration Tokens_Generate
  slug: post_api_v1_runners_registration-tokens_generate
- key_count: 9
  name: Post_Api_V1_Runners_Unregister
  slug: post_api_v1_runners_unregister
- key_count: 9
  name: Post_Api_V1_Server_Blocklist_Accounts
  slug: post_api_v1_server_blocklist_accounts
- key_count: 9
  name: Post_Api_V1_Server_Blocklist_Servers
  slug: post_api_v1_server_blocklist_servers
- key_count: 9
  name: Post_Api_V1_Server_Followers_Handle_Accept
  slug: post_api_v1_server_followers_handle_accept
- key_count: 9
  name: Post_Api_V1_Server_Followers_Handle_Reject
  slug: post_api_v1_server_followers_handle_reject
- key_count: 9
  name: Post_Api_V1_Server_Following
  slug: post_api_v1_server_following
- key_count: 9
  name: Post_Api_V1_Users_Ask Reset Password
  slug: post_api_v1_users_ask-reset-password
- key_count: 9
  name: Post_Api_V1_Users_Id_Block
  slug: post_api_v1_users_id_block
- key_count: 9
  name: Post_Api_V1_Users_Id_Reset Password
  slug: post_api_v1_users_id_reset-password
- key_count: 9
  name: Post_Api_V1_Users_Id_Unblock
  slug: post_api_v1_users_id_unblock
- key_count: 9
  name: Post_Api_V1_Users_Me_Avatar_Pick
  slug: post_api_v1_users_me_avatar_pick
- key_count: 9
  name: Post_Api_V1_Users_Me_History_Videos_Remove
  slug: post_api_v1_users_me_history_videos_remove
- key_count: 9
  name: Post_Api_V1_Users_Me_New Feature Info_Read
  slug: post_api_v1_users_me_new-feature-info_read
- key_count: 9
  name: Post_Api_V1_Users_Me_Notifications_Read All
  slug: post_api_v1_users_me_notifications_read-all
- key_count: 9
  name: Post_Api_V1_Users_Me_Notifications_Read
  slug: post_api_v1_users_me_notifications_read
- key_count: 9
  name: Post_Api_V1_Users_Me_Subscriptions
  slug: post_api_v1_users_me_subscriptions
- key_count: 9
  name: Post_Api_V1_Video Channels_Channelhandle_Avatar_Pick
  slug: post_api_v1_video-channels_channelHandle_avatar_pick
- key_count: 9
  name: Post_Api_V1_Video Channels_Channelhandle_Banner_Pick
  slug: post_api_v1_video-channels_channelHandle_banner_pick
- key_count: 9
  name: Post_Api_V1_Video Channels_Channelhandle_Give Ownership
  slug: post_api_v1_video-channels_channelHandle_give-ownership
- key_count: 9
  name: Post_Api_V1_Video Channels_Channelhandle_Import Videos
  slug: post_api_v1_video-channels_channelHandle_import-videos
- key_count: 9
  name: Post_Api_V1_Video Channels_Ownership_Id_Accept
  slug: post_api_v1_video-channels_ownership_id_accept
- key_count: 9
  name: Post_Api_V1_Video Channels_Ownership_Id_Refuse
  slug: post_api_v1_video-channels_ownership_id_refuse
- key_count: 9
  name: Post_Api_V1_Videos_Id_Comment Threads
  slug: post_api_v1_videos_id_comment-threads
- key_count: 9
  name: Post_Api_V1_Videos_Id_Comments_Commentid
  slug: post_api_v1_videos_id_comments_commentId
- key_count: 9
  name: Post_Api_V1_Videos_Id_Comments_Commentid_Approve
  slug: post_api_v1_videos_id_comments_commentId_approve
- key_count: 9
  name: Post_Api_V1_Videos_Id_Studio_Edit
  slug: post_api_v1_videos_id_studio_edit
- key_count: 9
  name: Post_Api_V1_Videos_Imports_Id_Cancel
  slug: post_api_v1_videos_imports_id_cancel
- key_count: 9
  name: Post_Api_V1_Videos_Imports_Id_Retry
  slug: post_api_v1_videos_imports_id_retry
- key_count: 9
  name: Post_Api_V1_Videos_Ownership_Id_Accept
  slug: post_api_v1_videos_ownership_id_accept
- key_count: 9
  name: Post_Api_V1_Videos_Ownership_Id_Refuse
  slug: post_api_v1_videos_ownership_id_refuse
- key_count: 9
  name: Post_Api_V1_Videos_Videoidoruuid_Give Ownership
  slug: post_api_v1_videos_videoIdOrUUID_give-ownership
- key_count: 9
  name: Post_Api_V1_Watched Words_Accounts_Accountname_Lists
  slug: post_api_v1_watched-words_accounts_accountName_lists
- key_count: 9
  name: Post_Api_V1_Watched Words_Server_Lists
  slug: post_api_v1_watched-words_server_lists
- key_count: 9
  name: Putcustomconfig
  slug: putCustomConfig
- key_count: 9
  name: Putmirroredvideo
  slug: putMirroredVideo
- key_count: 9
  name: Putuser
  slug: putUser
- key_count: 9
  name: Putuserinfo
  slug: putUserInfo
- key_count: 9
  name: Putvideo
  slug: putVideo
- key_count: 9
  name: Putvideochannel
  slug: putVideoChannel
- key_count: 9
  name: Putvideoplaylistvideo
  slug: putVideoPlaylistVideo
- key_count: 9
  name: Put_Api_V1_Abuses_Abuseid
  slug: put_api_v1_abuses_abuseId
- key_count: 9
  name: Put_Api_V1_Automatic Tags_Policies_Accounts_Accountname_Comments
  slug: put_api_v1_automatic-tags_policies_accounts_accountName_comments
- key_count: 9
  name: Put_Api_V1_Custom Pages_Homepage_Instance
  slug: put_api_v1_custom-pages_homepage_instance
- key_count: 9
  name: Put_Api_V1_Plugins_Npmname_Settings
  slug: put_api_v1_plugins_npmName_settings
- key_count: 9
  name: Put_Api_V1_Server_Redundancy_Host
  slug: put_api_v1_server_redundancy_host
- key_count: 9
  name: Put_Api_V1_Users_Me_Notification Settings
  slug: put_api_v1_users_me_notification-settings
- key_count: 9
  name: Put_Api_V1_Video Playlists_Playlistid
  slug: put_api_v1_video-playlists_playlistId
- key_count: 9
  name: Put_Api_V1_Videos_Id_Rate
  slug: put_api_v1_videos_id_rate
- key_count: 9
  name: Put_Api_V1_Watched Words_Accounts_Accountname_Lists_Listid
  slug: put_api_v1_watched-words_accounts_accountName_lists_listId
- key_count: 9
  name: Put_Api_V1_Watched Words_Server_Lists_Listid
  slug: put_api_v1_watched-words_server_lists_listId
- key_count: 9
  name: Registeruser
  slug: registerUser
- key_count: 9
  name: Rejectregistration
  slug: rejectRegistration
- key_count: 9
  name: Rejectvideochannelcollaborator
  slug: rejectVideoChannelCollaborator
- key_count: 9
  name: Removevideochannelcollaborator
  slug: removeVideoChannelCollaborator
- key_count: 9
  name: Removevideopassword
  slug: removeVideoPassword
- key_count: 9
  name: Reordervideoplaylist
  slug: reorderVideoPlaylist
- key_count: 9
  name: Reordervideoplaylistsofchannel
  slug: reorderVideoPlaylistsOfChannel
- key_count: 9
  name: Replacevideochapters
  slug: replaceVideoChapters
- key_count: 9
  name: Replacevideosourceresumable
  slug: replaceVideoSourceResumable
- key_count: 9
  name: Replacevideosourceresumablecancel
  slug: replaceVideoSourceResumableCancel
- key_count: 9
  name: Replacevideosourceresumableinit
  slug: replaceVideoSourceResumableInit
- key_count: 9
  name: Requestregistration
  slug: requestRegistration
- key_count: 9
  name: Requesttwofactor
  slug: requestTwoFactor
- key_count: 9
  name: Requestuserexport
  slug: requestUserExport
- key_count: 9
  name: Requestvideotoken
  slug: requestVideoToken
- key_count: 9
  name: Resendemailtoverifyregistration
  slug: resendEmailToVerifyRegistration
- key_count: 9
  name: Resendemailtoverifyuser
  slug: resendEmailToVerifyUser
- key_count: 9
  name: Revokeoauthtoken
  slug: revokeOAuthToken
- key_count: 9
  name: Rundebugcommand
  slug: runDebugCommand
- key_count: 9
  name: Searchchannels
  slug: searchChannels
- key_count: 9
  name: Searchplaylists
  slug: searchPlaylists
- key_count: 9
  name: Searchvideos
  slug: searchVideos
- key_count: 9
  name: Sendclientlog
  slug: sendClientLog
- key_count: 9
  name: Triggervideochannelsync
  slug: triggerVideoChannelSync
- key_count: 9
  name: Unblockaccount
  slug: unblockAccount
- key_count: 9
  name: Unblockserver
  slug: unblockServer
- key_count: 9
  name: Uninstallplugin
  slug: uninstallPlugin
- key_count: 9
  name: Updatechannelplayersettings
  slug: updateChannelPlayerSettings
- key_count: 9
  name: Updateclientinterfacelanguage
  slug: updateClientInterfaceLanguage
- key_count: 9
  name: Updateclientlanguage
  slug: updateClientLanguage
- key_count: 9
  name: Updateliveid
  slug: updateLiveId
- key_count: 9
  name: Updateplugin
  slug: updatePlugin
- key_count: 9
  name: Updatevideoembedprivacy
  slug: updateVideoEmbedPrivacy
- key_count: 9
  name: Updatevideopasswordlist
  slug: updateVideoPasswordList
- key_count: 9
  name: Updatevideoplayersettings
  slug: updateVideoPlayerSettings
- key_count: 9
  name: Uploadlegacy
  slug: uploadLegacy
- key_count: 9
  name: Uploadresumable
  slug: uploadResumable
- key_count: 9
  name: Uploadresumablecancel
  slug: uploadResumableCancel
- key_count: 9
  name: Uploadresumableinit
  slug: uploadResumableInit
- key_count: 9
  name: Userimportresumable
  slug: userImportResumable
- key_count: 9
  name: Userimportresumablecancel
  slug: userImportResumableCancel
- key_count: 9
  name: Userimportresumableinit
  slug: userImportResumableInit
- key_count: 9
  name: Verifyregistrationemail
  slug: verifyRegistrationEmail
- key_count: 9
  name: Verifyuser
  slug: verifyUser
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/peertube.png
json_schemas:
- name: Abuse
  property_count: 8
  slug: Abuse
- name: AbuseMessage
  property_count: 5
  slug: AbuseMessage
- name: AbusePredefinedReasons
  property_count: 0
  slug: AbusePredefinedReasons
- name: AbuseStateConstant
  property_count: 2
  slug: AbuseStateConstant
- name: AbuseStateSet
  property_count: 0
  slug: AbuseStateSet
- name: Account
  property_count: 3
  slug: Account
- name: AccountBlock
  property_count: 3
  slug: AccountBlock
- name: AccountSummary
  property_count: 6
  slug: AccountSummary
- name: Actor
  property_count: 10
  slug: Actor
- name: ActorImage
  property_count: 6
  slug: ActorImage
- name: ActorInfo
  property_count: 5
  slug: ActorInfo
- name: AddUser
  property_count: 8
  slug: AddUser
- name: AddUserResponse
  property_count: 1
  slug: AddUserResponse
- name: AddVideoPasswords
  property_count: 0
  slug: AddVideoPasswords
- name: AutomaticTagAvailable
  property_count: 1
  slug: AutomaticTagAvailable
- name: BlockStatus
  property_count: 2
  slug: BlockStatus
- name: ChangeOwnership
  property_count: 7
  slug: ChangeOwnership
- name: ChangeOwnershipState
  property_count: 0
  slug: ChangeOwnershipState
- name: ChannelActivityListResponse
  property_count: 2
  slug: ChannelActivityListResponse
- name: CommentAutoTagPolicies
  property_count: 1
  slug: CommentAutoTagPolicies
- name: CommentThreadPostResponse
  property_count: 1
  slug: CommentThreadPostResponse
- name: CommentThreadResponse
  property_count: 3
  slug: CommentThreadResponse
- name: CustomHomepage
  property_count: 1
  slug: CustomHomepage
- name: FileRedundancyInformation
  property_count: 7
  slug: FileRedundancyInformation
- name: FileStorage
  property_count: 0
  slug: FileStorage
- name: Follow
  property_count: 7
  slug: Follow
- name: GetMeVideoRating
  property_count: 2
  slug: GetMeVideoRating
- name: ImportVideosInChannelCreate
  property_count: 2
  slug: ImportVideosInChannelCreate
- name: Job
  property_count: 8
  slug: Job
- name: LiveSchedule
  property_count: 1
  slug: LiveSchedule
- name: LiveVideoLatencyMode
  property_count: 0
  slug: LiveVideoLatencyMode
- name: LiveVideoReplaySettings
  property_count: 1
  slug: LiveVideoReplaySettings
- name: LiveVideoResponse
  property_count: 8
  slug: LiveVideoResponse
- name: LiveVideoSessionResponse
  property_count: 5
  slug: LiveVideoSessionResponse
- name: LiveVideoUpdate
  property_count: 5
  slug: LiveVideoUpdate
- name: MRSSGroupContent
  property_count: 7
  slug: MRSSGroupContent
- name: MRSSPeerLink
  property_count: 2
  slug: MRSSPeerLink
- name: NSFWFlag
  property_count: 0
  slug: NSFWFlag
- name: NSFWPolicy
  property_count: 0
  slug: NSFWPolicy
- name: NewFeatureInfoType
  property_count: 0
  slug: NewFeatureInfoType
- name: Notification
  property_count: 12
  slug: Notification
- name: NotificationListResponse
  property_count: 2
  slug: NotificationListResponse
- name: NotificationSettingValue
  property_count: 0
  slug: NotificationSettingValue
- name: NotificationType
  property_count: 0
  slug: NotificationType
- name: OAuthClient
  property_count: 2
  slug: OAuthClient
- name: OAuthToken-password
  property_count: 4
  slug: OAuthToken-password
- name: OAuthToken-refresh_token
  property_count: 2
  slug: OAuthToken-refresh_token
- name: PlaybackMetricCreate
  property_count: 12
  slug: PlaybackMetricCreate
- name: PlayerChannelSettings
  property_count: 1
  slug: PlayerChannelSettings
- name: PlayerChannelSettingsUpdate
  property_count: 1
  slug: PlayerChannelSettingsUpdate
- name: PlayerTheme
  property_count: 0
  slug: PlayerTheme
- name: PlayerThemeChannelSetting
  property_count: 0
  slug: PlayerThemeChannelSetting
- name: PlayerThemeVideoSetting
  property_count: 0
  slug: PlayerThemeVideoSetting
- name: PlayerVideoSettings
  property_count: 1
  slug: PlayerVideoSettings
- name: PlayerVideoSettingsUpdate
  property_count: 1
  slug: PlayerVideoSettingsUpdate
- name: PlaylistElement
  property_count: 4
  slug: PlaylistElement
- name: Plugin
  property_count: 12
  slug: Plugin
- name: PluginResponse
  property_count: 2
  slug: PluginResponse
- name: PredefinedAbuseReasons
  property_count: 0
  slug: PredefinedAbuseReasons
- name: RegisterUser
  property_count: 5
  slug: RegisterUser
- name: RequestTwoFactorResponse
  property_count: 1
  slug: RequestTwoFactorResponse
- name: Runner
  property_count: 7
  slug: Runner
- name: RunnerJob
  property_count: 14
  slug: RunnerJob
- name: RunnerJobAdmin
  property_count: 1
  slug: RunnerJobAdmin
- name: RunnerJobPayload
  property_count: 0
  slug: RunnerJobPayload
- name: RunnerJobState
  property_count: 0
  slug: RunnerJobState
- name: RunnerJobStateConstant
  property_count: 2
  slug: RunnerJobStateConstant
- name: RunnerJobType
  property_count: 0
  slug: RunnerJobType
- name: RunnerRegistrationToken
  property_count: 5
  slug: RunnerRegistrationToken
- name: SendClientLog
  property_count: 6
  slug: SendClientLog
- name: ServerBlock
  property_count: 3
  slug: ServerBlock
- name: ServerConfig
  property_count: 24
  slug: ServerConfig
- name: ServerConfigAbout
  property_count: 1
  slug: ServerConfigAbout
- name: ServerConfigCustom
  property_count: 14
  slug: ServerConfigCustom
- name: ServerError
  property_count: 4
  slug: ServerError
- name: ServerStats
  property_count: 32
  slug: ServerStats
- name: Storyboard
  property_count: 7
  slug: Storyboard
- name: Thumbnail
  property_count: 4
  slug: Thumbnail
- name: TokenSession
  property_count: 9
  slug: TokenSession
- name: UUIDv4
  property_count: 0
  slug: UUIDv4
- name: UpdateMe
  property_count: 20
  slug: UpdateMe
- name: UpdateUser
  property_count: 8
  slug: UpdateUser
- name: User
  property_count: 35
  slug: User
- name: UserAdminFlags
  property_count: 0
  slug: UserAdminFlags
- name: UserExportState
  property_count: 0
  slug: UserExportState
- name: UserImportResumable
  property_count: 1
  slug: UserImportResumable
- name: UserImportState
  property_count: 0
  slug: UserImportState
- name: UserNotificationSettings
  property_count: 18
  slug: UserNotificationSettings
- name: UserRegistration
  property_count: 13
  slug: UserRegistration
- name: UserRegistrationAcceptOrReject
  property_count: 2
  slug: UserRegistrationAcceptOrReject
- name: UserRegistrationRequest
  property_count: 1
  slug: UserRegistrationRequest
- name: UserRegistrationState
  property_count: 0
  slug: UserRegistrationState
- name: UserRole
  property_count: 0
  slug: UserRole
- name: UserViewingVideo
  property_count: 6
  slug: UserViewingVideo
- name: UserWithStats
  property_count: 5
  slug: UserWithStats
- name: Video
  property_count: 37
  slug: Video
- name: VideoBlacklist
  property_count: 12
  slug: VideoBlacklist
- name: VideoCaption
  property_count: 6
  slug: VideoCaption
- name: VideoCategorySet
  property_count: 0
  slug: VideoCategorySet
- name: VideoChannel
  property_count: 7
  slug: VideoChannel
- name: VideoChannelActivityAction
  property_count: 0
  slug: VideoChannelActivityAction
- name: VideoChannelActivityTarget
  property_count: 0
  slug: VideoChannelActivityTarget
- name: VideoChannelCollaborator
  property_count: 5
  slug: VideoChannelCollaborator
- name: VideoChannelCollaboratorState
  property_count: 0
  slug: VideoChannelCollaboratorState
- name: VideoChannelCreate
  property_count: 1
  slug: VideoChannelCreate
- name: VideoChannelEdit
  property_count: 3
  slug: VideoChannelEdit
- name: VideoChannelList
  property_count: 2
  slug: VideoChannelList
- name: VideoChannelSummary
  property_count: 6
  slug: VideoChannelSummary
- name: VideoChannelSync
  property_count: 6
  slug: VideoChannelSync
- name: VideoChannelSyncCreate
  property_count: 2
  slug: VideoChannelSyncCreate
- name: VideoChannelSyncList
  property_count: 2
  slug: VideoChannelSyncList
- name: VideoChannelUpdate
  property_count: 1
  slug: VideoChannelUpdate
- name: VideoChapters
  property_count: 1
  slug: VideoChapters
- name: VideoComment
  property_count: 14
  slug: VideoComment
- name: VideoCommentForOwnerOrAdmin
  property_count: 11
  slug: VideoCommentForOwnerOrAdmin
- name: VideoCommentThreadTree
  property_count: 2
  slug: VideoCommentThreadTree
- name: VideoCommentsForXML
  property_count: 0
  slug: VideoCommentsForXML
- name: VideoCommentsPolicyConstant
  property_count: 2
  slug: VideoCommentsPolicyConstant
- name: VideoCommentsPolicySet
  property_count: 0
  slug: VideoCommentsPolicySet
- name: VideoConstantNumber-Category
  property_count: 2
  slug: VideoConstantNumber-Category
- name: VideoConstantNumber-Licence
  property_count: 2
  slug: VideoConstantNumber-Licence
- name: VideoConstantString-Language
  property_count: 2
  slug: VideoConstantString-Language
- name: VideoCreateImport
  property_count: 0
  slug: VideoCreateImport
- name: VideoDetails
  property_count: 12
  slug: VideoDetails
- name: VideoEmbedPrivacy
  property_count: 0
  slug: VideoEmbedPrivacy
- name: VideoFile
  property_count: 16
  slug: VideoFile
- name: VideoImport
  property_count: 10
  slug: VideoImport
- name: VideoImportStateConstant
  property_count: 2
  slug: VideoImportStateConstant
- name: VideoImportsList
  property_count: 2
  slug: VideoImportsList
- name: VideoInfo
  property_count: 4
  slug: VideoInfo
- name: VideoLanguageSet
  property_count: 0
  slug: VideoLanguageSet
- name: VideoLicenceSet
  property_count: 0
  slug: VideoLicenceSet
- name: VideoListResponse
  property_count: 2
  slug: VideoListResponse
- name: VideoPassword
  property_count: 3
  slug: VideoPassword
- name: VideoPasswordList
  property_count: 2
  slug: VideoPasswordList
- name: VideoPlaylist
  property_count: 16
  slug: VideoPlaylist
- name: VideoPlaylistPrivacyConstant
  property_count: 2
  slug: VideoPlaylistPrivacyConstant
- name: VideoPlaylistPrivacySet
  property_count: 0
  slug: VideoPlaylistPrivacySet
- name: VideoPlaylistTypeConstant
  property_count: 2
  slug: VideoPlaylistTypeConstant
- name: VideoPlaylistTypeSet
  property_count: 0
  slug: VideoPlaylistTypeSet
- name: VideoPrivacyConstant
  property_count: 2
  slug: VideoPrivacyConstant
- name: VideoPrivacySet
  property_count: 0
  slug: VideoPrivacySet
- name: VideoRating
  property_count: 2
  slug: VideoRating
- name: VideoRedundancy
  property_count: 5
  slug: VideoRedundancy
- name: VideoReplaceSourceRequestResumable
  property_count: 1
  slug: VideoReplaceSourceRequestResumable
- name: VideoResolutionConstant
  property_count: 2
  slug: VideoResolutionConstant
- name: VideoResolutionSet
  property_count: 0
  slug: VideoResolutionSet
- name: VideoScheduledUpdate
  property_count: 2
  slug: VideoScheduledUpdate
- name: VideoSource
  property_count: 8
  slug: VideoSource
- name: VideoStateConstant
  property_count: 2
  slug: VideoStateConstant
- name: VideoStatsOverall
  property_count: 7
  slug: VideoStatsOverall
- name: VideoStatsRetention
  property_count: 1
  slug: VideoStatsRetention
- name: VideoStatsTimeserie
  property_count: 1
  slug: VideoStatsTimeserie
- name: VideoStatsUserAgent
  property_count: 3
  slug: VideoStatsUserAgent
- name: VideoStatsUserAgentDevice
  property_count: 0
  slug: VideoStatsUserAgentDevice
- name: VideoStreamingPlaylists-HLS
  property_count: 4
  slug: VideoStreamingPlaylists-HLS
- name: VideoStreamingPlaylists
  property_count: 2
  slug: VideoStreamingPlaylists
- name: VideoStudioCreateTask
  property_count: 0
  slug: VideoStudioCreateTask
- name: VideoSummary
  property_count: 9
  slug: VideoSummary
- name: VideoTokenResponse
  property_count: 1
  slug: VideoTokenResponse
- name: VideoUploadRequestCommon
  property_count: 21
  slug: VideoUploadRequestCommon
- name: VideoUploadRequestLegacy
  property_count: 1
  slug: VideoUploadRequestLegacy
- name: VideoUploadRequestResumable
  property_count: 3
  slug: VideoUploadRequestResumable
- name: VideoUploadResponse
  property_count: 1
  slug: VideoUploadResponse
- name: VideosForXML
  property_count: 0
  slug: VideosForXML
- name: WatchedWordsLists
  property_count: 5
  slug: WatchedWordsLists
- name: id
  property_count: 0
  slug: id
- name: password
  property_count: 0
  slug: password
- name: shortUUID
  property_count: 0
  slug: shortUUID
- name: username
  property_count: 0
  slug: username
- name: usernameChannel
  property_count: 0
  slug: usernameChannel
jsonld:
- class_count: 0
  name: Peertube Context
  property_count: 0
  slug: peertube
layout: provider
modified: '2026-06-13'
name: PeerTube
nav: Providers
network: true
overview: 'PeerTube publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 54 APIs, including Abuses API, Account Blocklist API, Accounts API, and 51 more. Tagged areas include Video, Decentralized, Federation, Open Source, and ActivityPub.


  The PeerTube catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PeerTube''s developer surface includes authentication, documentation, GitHub presence, engineering blog, and 15 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 20
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: PeerTube — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: peertube-jsonschema-spectral-rules
scopes:
- name: PeerTube Scopes
  scope_count: 3
  slug: peertube-scopes
  summary_line: 3 scopes · password
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.32
      facet: regulatory
      mean: 15.1
      score: 23.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.88
  coverage:
    artifact_dirs: 23
    catalog_earned: 47.3
    catalog_earned_first_party: 0.0
    catalog_gap: 67.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 9.8
    contract_quality: 58.4
    developer_ergonomics: 34.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 31.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 54
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/peertube/peertube-2026-06-20T191525.png
security:
- kind: authentication
  name: PeerTube Authentication
  slug: peertube-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: PeerTube Domain Security
  slug: peertube-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: peertube
tags:
- Video
- Decentralized
- Federation
- Open Source
- ActivityPub
- Self-Hosted
- Streaming
website: https://joinpeertube.org/
---
