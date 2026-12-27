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
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 40.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 55
  human_in_the_loop: 0
  name: YouTube Agentic Access
  operation_count: 91
  slug: youtube-agentic-access
  summary_line: 91 operations · 55 acting
api_count: 38
apis:
- description: Manages sections that a channel has chosen to feature on its channel page, including inserting, updating, and deleting channel sections.
  name: Youtube Channel Sections API
  slug: youtube-channel-sections-api
- description: Enables uploading a new banner image to a YouTube channel, returning the URL that identifies the uploaded image for use with the channels.update method.
  name: Youtube Channel Banners API
  slug: youtube-channel-banners-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: Provides access to channel membership data, allowing channel owners to retrieve a list of paying members who support the channel in exchange for exclusive benefits.
  name: Youtube Members API
  phrasing_intents:
  - id: youtube.members.list
    intent: List a channel's members
    question: Who are the members of my YouTube channel?
  phrasing_ops: 1
  slug: youtube-members-api
- description: Provides information about membership pricing tiers that a channel has set up, allowing retrieval of the levels that members can subscribe to.
  name: Youtube Memberships Levels API
  slug: youtube-memberships-levels-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: Manages custom video thumbnail images, enabling upload of a custom thumbnail image for a video that the authenticated user owns.
  name: Youtube Thumbnails API
  phrasing_intents:
  - id: youtube.thumbnails.set
    intent: Set a video's thumbnail
    question: How do I upload a custom thumbnail for a video?
  phrasing_ops: 1
  slug: youtube-thumbnails-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: Manages images that display in the corner of a player during playback of a channel's videos, supporting upload and deletion of channel watermarks.
  name: Youtube Watermarks API
  phrasing_intents:
  - id: youtube.watermarks.unset
    intent: Remove a channel watermark
    question: How do I remove the watermark from a channel?
  - id: youtube.watermarks.set
    intent: Set a channel watermark
    question: How do I upload and set a watermark image on a channel?
  phrasing_ops: 2
  slug: youtube-watermarks-api
- description: Retrieves a list of reasons that can be used to report abusive videos, supporting programmatic submission of video abuse reports.
  name: Youtube Video Abuse Report Reasons API
  slug: youtube-video-abuse-report-reasons-api
- description: Enables embedding a YouTube video player on websites and controlling playback through JavaScript. The API supports queuing and playing videos, adjusting volume, retrieving video information, and subsc
  name: YouTube IFrame Player API
  slug: youtube-iframe-player-api
- description: Provides an embeddable subscribe button that website owners can configure and add to their pages, enabling one-click channel subscriptions for visitors without leaving the page.
  name: YouTube Subscribe Button
  slug: youtube-subscribe-button
- description: Manages thumbnail images associated with YouTube playlists, supporting retrieval, insertion, update, and deletion of custom playlist thumbnail images.
  name: Youtube Playlist Images API
  slug: youtube-playlist-images-api
- description: Enables YouTube content partners to interact with the rights management system, allowing creation and management of assets, content references, ownership data, claims, and policies for intellectual pr
  name: YouTube Content ID API
  slug: youtube-content-id-api
- description: Provides an oEmbed-compliant endpoint that returns embed code and metadata for YouTube videos in JSON or XML format, enabling easy embedding of YouTube content on external websites.
  name: YouTube oEmbed API
  slug: youtube-oembed-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: The Activities API from YouTube — 1 operation(s) for activities.
  name: YouTube Activities API
  phrasing_intents:
  - id: youtube.activities.list
    intent: List a channel's activities
    question: What videos has a channel posted recently?
  phrasing_ops: 1
  slug: youtube-activities-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: The Captions API from YouTube — 2 operation(s) for captions.
  name: YouTube Captions API
  phrasing_intents:
  - id: youtube.captions.update
    intent: Update a caption track
    question: Can I rename an existing caption track?
  - id: youtube.captions.delete
    intent: Delete a caption track
    question: Can I remove a caption track from a video?
  - id: youtube.captions.insert
    intent: Upload closed captions for a video
    question: How do I add captions to an uploaded video?
  - id: youtube.captions.list
    intent: List a video's captions
    question: Which caption tracks exist for a video?
  - id: youtube.captions.download
    intent: Download a caption track
    question: Can I download a caption track as SRT or VTT?
  phrasing_ops: 5
  slug: youtube-captions-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: The ChannelBanners API from YouTube — 1 operation(s) for channelbanners.
  name: YouTube Channel Banners API
  phrasing_intents:
  - id: youtube.channelBanners.insert
    intent: Insert a channel banner image
    question: How do I upload a banner image for a channel?
  phrasing_ops: 1
  slug: youtube-channelbanners-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: The Channels API from YouTube — 1 operation(s) for channels.
  name: YouTube Channels API
  phrasing_intents:
  - id: youtube.channels.list
    intent: List channels
    question: How do I find the channel ID for a YouTube handle?
  - id: youtube.channels.update
    intent: Update a channel's details
    question: How do I change a channel's description or branding?
  phrasing_ops: 2
  slug: youtube-channels-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: The ChannelSections API from YouTube — 1 operation(s) for channelsections.
  name: YouTube Channel Sections API
  phrasing_intents:
  - id: youtube.channelSections.insert
    intent: Create a channel section
    question: How do I add a new section to my channel's home page?
  - id: youtube.channelSections.list
    intent: List a channel's channel sections
    question: Which channel sections are on my YouTube channel?
  - id: youtube.channelSections.delete
    intent: Delete a channel section
    question: How do I remove a channel section from my channel?
  - id: youtube.channelSections.update
    intent: Update a channel section
    question: How do I change the title or playlists of an existing channel section?
  phrasing_ops: 4
  slug: youtube-channelsections-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: The Comments API from YouTube — 3 operation(s) for comments.
  name: YouTube Comments API
  phrasing_intents:
  - id: youtube.comments.markAsSpam
    intent: Flag comments as spam
    question: How do I mark a comment as spam?
  - id: youtube.comments.insert
    intent: Post a new comment on YouTube
    question: How do I post a new comment through the YouTube Data API?
  - id: youtube.comments.list
    intent: List a comment thread
    question: Can I see the replies to a video comment?
  - id: youtube.comments.delete
    intent: Delete a comment
    question: How do I delete a comment?
  - id: youtube.comments.update
    intent: Edit a comment
    question: Can I change the text of a comment I posted?
  - id: youtube.comments.setModerationStatus
    intent: Set a comment's moderation status
    question: How do I approve a comment that's waiting for moderation?
  phrasing_ops: 6
  slug: youtube-comments-api
- baseURL: https://youtubeanalytics.googleapis.com
  baseurl_source: declared
  description: The Groups API from YouTube — 1 operation(s) for groups.
  name: YouTube Groups API
  phrasing_intents:
  - id: youtubeAnalytics.groups.insert
    intent: Create an analytics group
    question: How do I create a new analytics group?
  - id: youtubeAnalytics.groups.update
    intent: Update an analytics group
    question: How do I rename an analytics group?
  - id: youtubeAnalytics.groups.list
    intent: List analytics groups
    question: Which analytics groups does the authenticated user own?
  - id: youtubeAnalytics.groups.delete
    intent: Delete an analytics group
    question: How do I delete an analytics group?
  phrasing_ops: 4
  slug: youtube-groups-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: The I18nLanguages API from YouTube — 1 operation(s) for i18nlanguages.
  name: YouTube I18n Languages API
  phrasing_intents:
  - id: youtube.i18nLanguages.list
    intent: List available i18n language codes
    question: Which language codes can I use for captions and metadata?
  phrasing_ops: 1
  slug: youtube-i18nlanguages-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: The I18nRegions API from YouTube — 1 operation(s) for i18nregions.
  name: YouTube I18n Regions API
  phrasing_intents:
  - id: youtube.i18nRegions.list
    intent: List supported country regions for localization
    question: Which countries can I localize my YouTube content for?
  phrasing_ops: 1
  slug: youtube-i18nregions-api
- baseURL: https://youtubereporting.googleapis.com
  baseurl_source: declared
  description: The Jobs API from YouTube — 4 operation(s) for jobs.
  name: YouTube Jobs API
  phrasing_intents:
  - id: youtubereporting.jobs.get
    intent: Get a reporting job
    question: How do I look up a single reporting job by its ID?
  - id: youtubereporting.jobs.delete
    intent: Delete a reporting job
    question: How do I delete a reporting job?
  - id: youtubereporting.jobs.create
    intent: Create a reporting job
    question: How do I create a reporting job that generates a specific report type?
  - id: youtubereporting.jobs.list
    intent: List reporting jobs
    question: Which reporting jobs have I created?
  - id: youtubereporting.jobs.reports.get
    intent: Get a report's metadata
    question: How do I get the metadata of one report from a reporting job?
  - id: youtubereporting.jobs.reports.list
    intent: List reports from a job
    question: What reports has a reporting job generated?
  phrasing_ops: 6
  slug: youtube-jobs-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: The LiveBroadcasts API from YouTube — 4 operation(s) for livebroadcasts.
  name: YouTube Live Broadcasts API
  phrasing_intents:
  - id: youtube.liveBroadcasts.insert
    intent: Create a new live broadcast
    question: How do I create a new live stream for a scheduled broadcast?
  - id: youtube.liveBroadcasts.delete
    intent: Delete a live broadcast
    question: How do I delete a live broadcast I no longer need?
  - id: youtube.liveBroadcasts.list
    intent: List live broadcasts
    question: Which live broadcasts are running on my channel right now?
  - id: youtube.liveBroadcasts.update
    intent: Update a live broadcast
    question: How do I change the settings of a live broadcast I already created?
  - id: youtube.liveBroadcasts.transition
    intent: Transition a live broadcast to a status
    question: How do I start or stop a live broadcast?
  - id: youtube.liveBroadcasts.bind
    intent: Bind a broadcast to a stream
    question: How do I attach a live broadcast to a stream?
  - id: youtube.liveBroadcasts.insertCuepoint
    intent: Insert an ad cuepoint into a broadcast
    question: How do I insert an ad cuepoint into a live broadcast?
  phrasing_ops: 7
  slug: youtube-livebroadcasts-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: The LiveChatBans API from YouTube — 1 operation(s) for livechatbans.
  name: YouTube Live Chat Bans API
  phrasing_intents:
  - id: youtube.liveChatBans.delete
    intent: Unban a chat user
    question: How do I lift a ban on a live chat user?
  - id: youtube.liveChatBans.insert
    intent: Ban a chat user from a live stream
    question: How do I ban a viewer from a live chat?
  phrasing_ops: 2
  slug: youtube-livechatbans-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: The LiveChatMessages API from YouTube — 2 operation(s) for livechatmessages.
  name: YouTube Live Chat Messages API
  phrasing_intents:
  - id: youtube.liveChatMessages.delete
    intent: Delete a live chat message
    question: How do I delete a spam message from a live chat?
  - id: youtube.liveChatMessages.insert
    intent: Send a message to a live chat
    question: How do I post a message to a live chat?
  - id: youtube.liveChatMessages.list
    intent: List live chat messages
    question: How do I read the chat messages from a live stream?
  - id: youtube.liveChatMessages.transition
    intent: Transition a durable chat event
    question: How do I move a durable chat event to a new status?
  phrasing_ops: 4
  slug: youtube-livechatmessages-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: The LiveChatModerators API from YouTube — 1 operation(s) for livechatmoderators.
  name: YouTube Live Chat Moderators API
  phrasing_intents:
  - id: youtube.liveChatModerators.delete
    intent: Remove a live chat moderator
    question: How do I remove a moderator from a live chat?
  - id: youtube.liveChatModerators.insert
    intent: Make a chat moderator
    question: How do I make someone a chat moderator for my stream?
  - id: youtube.liveChatModerators.list
    intent: List a live chat's moderators
    question: Who are the moderators of my live chat?
  phrasing_ops: 3
  slug: youtube-livechatmoderators-api
- baseURL: https://youtubereporting.googleapis.com
  baseurl_source: declared
  description: The Media API from YouTube — 1 operation(s) for media.
  name: YouTube Media API
  phrasing_intents:
  - id: youtubereporting.media.download
    intent: Download a media file
    question: How do I download a media file from a reporting report?
  phrasing_ops: 1
  slug: youtube-media-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: The MembershipsLevels API from YouTube — 1 operation(s) for membershipslevels.
  name: YouTube Memberships Levels API
  phrasing_intents:
  - id: youtube.membershipsLevels.list
    intent: List a channel's membership pricing levels
    question: What membership pricing levels does my YouTube channel offer to fans?
  phrasing_ops: 1
  slug: youtube-membershipslevels-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: The PlaylistImages API from YouTube — 1 operation(s) for playlistimages.
  name: YouTube Playlist Images API
  phrasing_intents:
  - id: youtube.playlistImages.insert
    intent: Assign an image to a playlist
    question: How do I set a custom image for a playlist?
  - id: youtube.playlistImages.delete
    intent: Remove an image from a playlist
    question: How do I remove the image from a playlist?
  - id: youtube.playlistImages.list
    intent: List images assigned to playlists
    question: Which images are assigned to a playlist?
  - id: youtube.playlistImages.update
    intent: Update an image assigned to a playlist
    question: How do I change the image assigned to a playlist?
  phrasing_ops: 4
  slug: youtube-playlistimages-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: The Playlists API from YouTube — 1 operation(s) for playlists.
  name: YouTube Playlists API
  phrasing_intents:
  - id: youtube.playlists.list
    intent: List a channel's playlists
    question: How do I list the playlists on a YouTube channel?
  - id: youtube.playlists.update
    intent: Update a playlist
    question: How do I rename a playlist or change its description?
  - id: youtube.playlists.insert
    intent: Create a playlist
    question: How do I create a new playlist on a channel?
  - id: youtube.playlists.delete
    intent: Delete a playlist
    question: How do I delete a playlist?
  phrasing_ops: 4
  slug: youtube-playlists-api
- baseURL: https://youtubeanalytics.googleapis.com
  baseurl_source: declared
  description: The Reports API from YouTube — 1 operation(s) for reports.
  name: YouTube Reports API
  phrasing_intents:
  - id: youtubeAnalytics.reports.query
    intent: Run a YouTube Analytics report
    question: How do I pull a channel's views and watch time for last month?
  phrasing_ops: 1
  slug: youtube-reports-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: The Search API from YouTube — 1 operation(s) for search.
  name: YouTube Search API
  phrasing_intents:
  - id: youtube.search.list
    intent: Search videos, channels and playlists
    question: How do I find videos matching a keyword?
  phrasing_ops: 1
  slug: youtube-search-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: The Subscriptions API from YouTube — 1 operation(s) for subscriptions.
  name: YouTube Subscriptions API
  phrasing_intents:
  - id: youtube.subscriptions.insert
    intent: Subscribe to a channel
    question: How do I subscribe to a YouTube channel?
  - id: youtube.subscriptions.delete
    intent: Unsubscribe from a channel
    question: How do I unsubscribe from a channel?
  - id: youtube.subscriptions.list
    intent: List a user's subscriptions
    question: Which channels am I subscribed to?
  phrasing_ops: 3
  slug: youtube-subscriptions-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: The SuperChatEvents API from YouTube — 1 operation(s) for superchatevents.
  name: YouTube Super Chat Events API
  phrasing_intents:
  - id: youtube.superChatEvents.list
    intent: List Super Chat events
    question: Which Super Chat events have happened on my channel?
  phrasing_ops: 1
  slug: youtube-superchatevents-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: The Tests API from YouTube — 1 operation(s) for tests.
  name: YouTube Tests API
  phrasing_intents:
  - id: youtube.tests.insert
    intent: Insert a test
    question: How do I insert a test into the YouTube Data API?
  phrasing_ops: 1
  slug: youtube-tests-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: The ThirdPartyLinks API from YouTube — 1 operation(s) for thirdpartylinks.
  name: YouTube Third Party Links API
  phrasing_intents:
  - id: youtube.thirdPartyLinks.list
    intent: List third-party links
    question: Which third-party accounts are linked to my channel?
  - id: youtube.thirdPartyLinks.update
    intent: Update a third-party link
    question: How do I change the status of a third-party link?
  - id: youtube.thirdPartyLinks.delete
    intent: Unlink a third-party account
    question: How do I unlink a third-party account from my channel?
  - id: youtube.thirdPartyLinks.insert
    intent: Link a third-party account
    question: How do I link my channel to a third-party account?
  phrasing_ops: 4
  slug: youtube-thirdpartylinks-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: The VideoAbuseReportReasons API from YouTube — 1 operation(s) for videoabusereportreasons.
  name: YouTube Video Abuse Report Reasons API
  phrasing_intents:
  - id: youtube.videoAbuseReportReasons.list
    intent: List reasons for reporting videos
    question: What reasons can I report a video for?
  phrasing_ops: 1
  slug: youtube-videoabusereportreasons-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: The VideoCategories API from YouTube — 1 operation(s) for videocategories.
  name: YouTube Video Categories API
  phrasing_intents:
  - id: youtube.videoCategories.list
    intent: List video categories
    question: What video categories can I use for tagging videos?
  phrasing_ops: 1
  slug: youtube-videocategories-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: The Videos API from YouTube — 5 operation(s) for videos.
  name: YouTube Videos API
  phrasing_intents:
  - id: youtube.videos.insert
    intent: Upload a video
    question: How do I upload a new video to YouTube?
  - id: youtube.videos.delete
    intent: Delete a video
    question: How do I remove a video from my channel?
  - id: youtube.videos.update
    intent: Update a video's details
    question: How do I change a video's title or description?
  - id: youtube.videos.list
    intent: List videos
    question: Which trending videos are in a given region?
  - id: youtube.videos.reportAbuse
    intent: Report a video as abusive
    question: How do I report a video for abuse?
  - id: youtube.videos.getRating
    intent: Get my ratings on videos
    question: What ratings have I given to specific videos?
  - id: youtube.videos.rate
    intent: Like or dislike a video
    question: How do I like a video?
  - id: youtube.videos.batchGetStats
    intent: Get statistics for several videos
    question: How do I get view counts for a batch of videos?
  phrasing_ops: 8
  slug: youtube-videos-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: The VideoTrainability API from YouTube — 1 operation(s) for videotrainability.
  name: YouTube Video Trainability API
  phrasing_intents:
  - id: youtube.videoTrainability.get
    intent: Get a video's trainability status
    question: Is a given video eligible for training?
  phrasing_ops: 1
  slug: youtube-videotrainability-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: The Youtube API from YouTube — 1 operation(s) for youtube.
  name: YouTube YouTube API
  phrasing_intents:
  - id: youtube.youtube.v3.liveChat.messages.stream
    intent: Stream live chat messages
    question: How do I stream live chat messages from a live stream?
  phrasing_ops: 1
  slug: youtube-youtube-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: The Abuse Reports API from YouTube — 1 operation(s) for abuse reports.
  name: YouTube Abuse Reports API
  phrasing_intents:
  - id: youtube.abuseReports.insert
    intent: Report abusive content
    question: How do I report a video or channel for abuse?
  phrasing_ops: 1
  slug: youtube-abuse-reports-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: The Comment Threads API from YouTube — 1 operation(s) for comment threads.
  name: YouTube Comment Threads API
  phrasing_intents:
  - id: youtube.commentThreads.list
    intent: List comment threads on a video
    question: How do I see all comments and replies on a video?
  - id: youtube.commentThreads.insert
    intent: Post a new comment thread
    question: How do I start a new comment thread on a video?
  phrasing_ops: 2
  slug: youtube-comment-threads-api
- baseURL: https://youtubeanalytics.googleapis.com
  baseurl_source: declared
  description: The Group Items API from YouTube — 1 operation(s) for group items.
  name: YouTube Group Items API
  phrasing_intents:
  - id: youtubeAnalytics.groupItems.delete
    intent: Remove an item from a group
    question: How do I take a video out of a group?
  - id: youtubeAnalytics.groupItems.list
    intent: List items in a group
    question: What videos or channels are in a particular group?
  - id: youtubeAnalytics.groupItems.insert
    intent: Add an item to a group
    question: How do I add a video to a group?
  phrasing_ops: 3
  slug: youtube-group-items-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: The Live Streams API from YouTube — 1 operation(s) for live streams.
  name: YouTube Live Streams API
  phrasing_intents:
  - id: youtube.liveStreams.delete
    intent: Delete a live stream
    question: How do I delete a live stream I no longer use?
  - id: youtube.liveStreams.insert
    intent: Create a live stream
    question: How do I create a new live stream for my channel?
  - id: youtube.liveStreams.list
    intent: List my live streams
    question: Which live streams are set up on my channel?
  - id: youtube.liveStreams.update
    intent: Update a live stream
    question: How do I change the settings of an existing live stream?
  phrasing_ops: 4
  slug: youtube-live-streams-api
- baseURL: https://youtube.googleapis.com
  baseurl_source: declared
  description: The Playlist Items API from YouTube — 1 operation(s) for playlist items.
  name: YouTube Playlist Items API
  phrasing_intents:
  - id: youtube.playlistItems.update
    intent: Update a playlist item
    question: How do I change the description of a video in a playlist?
  - id: youtube.playlistItems.list
    intent: List items in a playlist
    question: Which videos are in a particular playlist?
  - id: youtube.playlistItems.delete
    intent: Remove a video from a playlist
    question: How do I remove a video from a playlist?
  - id: youtube.playlistItems.insert
    intent: Add a video to a playlist
    question: How do I add a video to a playlist?
  phrasing_ops: 4
  slug: youtube-playlist-items-api
- baseURL: https://youtubereporting.googleapis.com
  baseurl_source: declared
  description: The Report Types API from YouTube — 1 operation(s) for report types.
  name: YouTube Report Types API
  phrasing_intents:
  - id: youtubereporting.reportTypes.list
    intent: List report types
    question: Which report types can I use to create reporting jobs?
  phrasing_ops: 1
  slug: youtube-report-types-api
arazzos:
- description: Read a channel, list the comment threads on its discussion, and reply to the first thread.
  name: YouTube Channel Comment Threads and Reply
  slug: youtube-channel-comment-threads-reply-workflow
- description: Resolve a channel, list its playlists, then list the items inside the first playlist.
  name: YouTube Channel Playlists and Items
  slug: youtube-channel-playlists-items-workflow
- description: Create a destination playlist, read items from a source playlist, and copy the first two across.
  name: YouTube Copy Playlist Items
  slug: youtube-copy-playlist-items-workflow
- description: Create a new playlist and insert two videos into it in sequence.
  name: YouTube Create Playlist and Add Items
  slug: youtube-create-playlist-add-items-workflow
- description: Search for a video, confirm its details, then post a top-level comment on it.
  name: YouTube Discover and Comment
  slug: youtube-discover-and-comment-workflow
- description: Resolve the authenticated user's uploads playlist, list its items, then batch-fetch video details.
  name: YouTube My Channel Uploads
  slug: youtube-mine-channel-uploads-workflow
- description: List held-for-review comment threads on a video and set the top one's moderation status.
  name: YouTube Moderate Comment Threads
  slug: youtube-moderate-comment-threads-workflow
- description: Post a top-level comment on a video, then immediately set its moderation status.
  name: YouTube Post and Moderate a Comment Thread
  slug: youtube-post-and-moderate-comment-workflow
- description: Post a top-level comment on a video and then add a reply to it.
  name: YouTube Post Comment Thread and Reply
  slug: youtube-post-comment-thread-reply-workflow
- description: Search for a channel, confirm it exists, then subscribe the authenticated user to it.
  name: YouTube Search Channel and Subscribe
  slug: youtube-search-channel-subscribe-workflow
- description: Search for a playlist, read its full resource, then list the videos it contains.
  name: YouTube Search Playlist and List Items
  slug: youtube-search-playlist-list-items-workflow
- description: Search for a video, read its details, then list the caption tracks available on it.
  name: YouTube Search Video and List Captions
  slug: youtube-search-video-captions-workflow
- description: Search for a video, fetch its full details, then list the comment threads on it.
  name: YouTube Search to Video Comment Threads
  slug: youtube-search-video-comment-threads-workflow
- description: Subscribe the authenticated user to a channel, then confirm by listing their subscriptions.
  name: YouTube Subscribe and Confirm
  slug: youtube-subscribe-and-confirm-workflow
- description: Pull the most popular videos for a region, create a playlist, and add the top trending video to it.
  name: YouTube Trending Videos to Playlist
  slug: youtube-trending-to-playlist-workflow
- description: Read a video's current snippet, then update its title, description, and category.
  name: YouTube Update Video Metadata
  slug: youtube-update-video-metadata-workflow
- description: Upload a draft caption track for a video, then publish it by updating its draft status.
  name: YouTube Upload and Update a Caption Track
  slug: youtube-upload-update-caption-workflow
- description: Insert a video resource, create a playlist, and add the new video to that playlist.
  name: YouTube Upload Video and Add to Playlist
  slug: youtube-upload-video-add-to-playlist-workflow
- description: Pull a video's statistics, its top comment thread, and the replies under that thread's top comment.
  name: YouTube Video Engagement Report
  slug: youtube-video-engagement-report-workflow
artifact_total: 508
asyncapis:
- description: ''
  name: Youtube Push Notifications
  slug: youtube-push-notifications
collections:
- collection_type: postman
  name: YouTube Analytics API
  slug: postman-youtube-analytics
- collection_type: postman
  name: YouTube Data API v3
  slug: postman-youtube-data-api
- collection_type: postman
  name: YouTube Live Streaming API
  slug: postman-youtube-live-streaming
- collection_type: postman
  name: YouTube Reporting API
  slug: postman-youtube-reporting
- collection_type: open
  name: YouTube Analytics Analytics Groups API
  slug: open-youtube-analytics-groups-api
- collection_type: open
  name: YouTube Analytics Analytics Groups Analytics Reports API
  slug: open-youtube-analytics-reports-api
- collection_type: open
  name: YouTube Analytics API
  slug: open-youtube-analytics
- collection_type: open
  name: YouTube Analytics Analytics Groups Captions API
  slug: open-youtube-captions-api
- collection_type: open
  name: YouTube Analytics Analytics Groups Channels API
  slug: open-youtube-channels-api
- collection_type: open
  name: YouTube Analytics Analytics Groups Comments API
  slug: open-youtube-comments-api
- collection_type: open
  name: YouTube Analytics Analytics Groups CommentThreads API
  slug: open-youtube-commentthreads-api
- collection_type: open
  name: YouTube Data API v3
  slug: open-youtube-data-api
- collection_type: open
  name: YouTube Analytics Analytics Groups Group Items API
  slug: open-youtube-group-items-api
- collection_type: open
  name: YouTube Analytics Analytics Groups GroupItems API
  slug: open-youtube-groupitems-api
- collection_type: open
  name: YouTube Analytics Analytics Groups API
  slug: open-youtube-groups-api
- collection_type: open
  name: YouTube Analytics Analytics Groups I18n API
  slug: open-youtube-i18n-api
- collection_type: open
  name: YouTube Analytics Analytics Groups Jobs API
  slug: open-youtube-jobs-api
- collection_type: open
  name: YouTube Live Streaming API
  slug: open-youtube-live-streaming
- collection_type: open
  name: YouTube Analytics Analytics Groups LiveBroadcasts API
  slug: open-youtube-livebroadcasts-api
- collection_type: open
  name: YouTube Analytics Analytics Groups LiveChatMessages API
  slug: open-youtube-livechatmessages-api
- collection_type: open
  name: YouTube Analytics Analytics Groups LiveChatModerators API
  slug: open-youtube-livechatmoderators-api
- collection_type: open
  name: YouTube Analytics Analytics Groups LiveStreams API
  slug: open-youtube-livestreams-api
- collection_type: open
  name: YouTube Analytics Analytics Groups Playlist Items API
  slug: open-youtube-playlist-items-api
- collection_type: open
  name: YouTube Analytics Analytics Groups PlaylistItems API
  slug: open-youtube-playlistitems-api
- collection_type: open
  name: YouTube Analytics Analytics Groups Playlists API
  slug: open-youtube-playlists-api
- collection_type: open
  name: YouTube Reporting API
  slug: open-youtube-reporting
- collection_type: open
  name: YouTube Analytics Analytics Groups Reports API
  slug: open-youtube-reports-api
- collection_type: open
  name: YouTube Analytics Analytics Groups ReportTypes API
  slug: open-youtube-reporttypes-api
- collection_type: open
  name: YouTube Analytics Analytics Groups Search API
  slug: open-youtube-search-api
- collection_type: open
  name: YouTube Analytics Analytics Groups Subscriptions API
  slug: open-youtube-subscriptions-api
- collection_type: open
  name: YouTube Analytics Analytics Groups VideoCategories API
  slug: open-youtube-videocategories-api
- collection_type: open
  name: YouTube Analytics Analytics Groups Videos API
  slug: open-youtube-videos-api
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://developers.google.com/youtube/v3/guides/quota_and_compliance_audits
- group: operate
  title: ''
  type: Deprecation
  url: https://developers.google.com/youtube/v3/revision_history
- group: operate
  href: https://artifacts.apis.io/youtube/rate-limits/youtube-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/youtube-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/youtube/plans/youtube-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/youtube-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/youtube/rules/youtube-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/youtube-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/youtube/rules/youtube-rules.yml
  title: ''
  type: Spectral
  url: rules/youtube-rules.yml
- group: design
  href: https://artifacts.apis.io/youtube/rules/youtube-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/youtube-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/youtube/vocabulary/youtube-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/youtube-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/youtube/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  title: ''
  type: Security
  url: https://g.co/vrp
- group: other
  href: https://artifacts.apis.io/youtube/hosts/youtube-hosts.yml
  title: ''
  type: Hosts
  url: hosts/youtube-hosts.yml
- group: build
  href: https://artifacts.apis.io/youtube/integrations/youtube-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/youtube-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/youtube/finops/youtube-finops.yml
  title: ''
  type: FinOps
  url: finops/youtube-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.youtube.com/
- group: other
  href: https://artifacts.apis.io/youtube/capabilities/youtube-capability-edges.yml
  title: Youtube Business Capability Map
  type: CapabilityMap
  url: capabilities/youtube-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/youtube/agentic-access/youtube-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/youtube-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/youtube/security/youtube-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/youtube-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/youtube/security/youtube-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/youtube-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/youtube/authentication/youtube-authentication.yml
  title: ''
  type: Authentication
  url: authentication/youtube-authentication.yml
- group: auth
  href: https://artifacts.apis.io/youtube/scopes/youtube-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/youtube-scopes.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/youtube/overview
- group: design
  href: https://artifacts.apis.io/youtube/arazzo/youtube-channel-comment-threads-reply-workflow.yml
  title: YouTube Channel Comment Threads and Reply
  type: Arazzo
  url: arazzo/youtube-channel-comment-threads-reply-workflow.yml
- group: design
  href: https://artifacts.apis.io/youtube/arazzo/youtube-channel-playlists-items-workflow.yml
  title: YouTube Channel Playlists and Items
  type: Arazzo
  url: arazzo/youtube-channel-playlists-items-workflow.yml
- group: design
  href: https://artifacts.apis.io/youtube/arazzo/youtube-copy-playlist-items-workflow.yml
  title: YouTube Copy Playlist Items
  type: Arazzo
  url: arazzo/youtube-copy-playlist-items-workflow.yml
- group: design
  href: https://artifacts.apis.io/youtube/arazzo/youtube-create-playlist-add-items-workflow.yml
  title: YouTube Create Playlist and Add Items
  type: Arazzo
  url: arazzo/youtube-create-playlist-add-items-workflow.yml
- group: design
  href: https://artifacts.apis.io/youtube/arazzo/youtube-discover-and-comment-workflow.yml
  title: YouTube Discover and Comment
  type: Arazzo
  url: arazzo/youtube-discover-and-comment-workflow.yml
- group: design
  href: https://artifacts.apis.io/youtube/arazzo/youtube-mine-channel-uploads-workflow.yml
  title: YouTube My Channel Uploads
  type: Arazzo
  url: arazzo/youtube-mine-channel-uploads-workflow.yml
- group: design
  href: https://artifacts.apis.io/youtube/arazzo/youtube-moderate-comment-threads-workflow.yml
  title: YouTube Moderate Comment Threads
  type: Arazzo
  url: arazzo/youtube-moderate-comment-threads-workflow.yml
- group: design
  href: https://artifacts.apis.io/youtube/arazzo/youtube-post-and-moderate-comment-workflow.yml
  title: YouTube Post and Moderate a Comment Thread
  type: Arazzo
  url: arazzo/youtube-post-and-moderate-comment-workflow.yml
- group: design
  href: https://artifacts.apis.io/youtube/arazzo/youtube-post-comment-thread-reply-workflow.yml
  title: YouTube Post Comment Thread and Reply
  type: Arazzo
  url: arazzo/youtube-post-comment-thread-reply-workflow.yml
- group: design
  href: https://artifacts.apis.io/youtube/arazzo/youtube-search-channel-subscribe-workflow.yml
  title: YouTube Search Channel and Subscribe
  type: Arazzo
  url: arazzo/youtube-search-channel-subscribe-workflow.yml
- group: design
  href: https://artifacts.apis.io/youtube/arazzo/youtube-search-playlist-list-items-workflow.yml
  title: YouTube Search Playlist and List Items
  type: Arazzo
  url: arazzo/youtube-search-playlist-list-items-workflow.yml
- group: design
  href: https://artifacts.apis.io/youtube/arazzo/youtube-search-video-captions-workflow.yml
  title: YouTube Search Video and List Captions
  type: Arazzo
  url: arazzo/youtube-search-video-captions-workflow.yml
- group: design
  href: https://artifacts.apis.io/youtube/arazzo/youtube-search-video-comment-threads-workflow.yml
  title: YouTube Search to Video Comment Threads
  type: Arazzo
  url: arazzo/youtube-search-video-comment-threads-workflow.yml
- group: design
  href: https://artifacts.apis.io/youtube/arazzo/youtube-subscribe-and-confirm-workflow.yml
  title: YouTube Subscribe and Confirm
  type: Arazzo
  url: arazzo/youtube-subscribe-and-confirm-workflow.yml
- group: design
  href: https://artifacts.apis.io/youtube/arazzo/youtube-trending-to-playlist-workflow.yml
  title: YouTube Trending Videos to Playlist
  type: Arazzo
  url: arazzo/youtube-trending-to-playlist-workflow.yml
- group: design
  href: https://artifacts.apis.io/youtube/arazzo/youtube-update-video-metadata-workflow.yml
  title: YouTube Update Video Metadata
  type: Arazzo
  url: arazzo/youtube-update-video-metadata-workflow.yml
- group: design
  href: https://artifacts.apis.io/youtube/arazzo/youtube-upload-update-caption-workflow.yml
  title: YouTube Upload and Update a Caption Track
  type: Arazzo
  url: arazzo/youtube-upload-update-caption-workflow.yml
- group: design
  href: https://artifacts.apis.io/youtube/arazzo/youtube-upload-video-add-to-playlist-workflow.yml
  title: YouTube Upload Video and Add to Playlist
  type: Arazzo
  url: arazzo/youtube-upload-video-add-to-playlist-workflow.yml
- group: design
  href: https://artifacts.apis.io/youtube/arazzo/youtube-video-engagement-report-workflow.yml
  title: YouTube Video Engagement Report
  type: Arazzo
  url: arazzo/youtube-video-engagement-report-workflow.yml
- group: build
  href: https://artifacts.apis.io/youtube/packages/youtube-packages.yml
  title: ''
  type: Packages
  url: packages/youtube-packages.yml
- group: agent
  href: https://artifacts.apis.io/youtube/well-known/youtube-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/youtube-well-known.yml
- group: agent
  href: https://artifacts.apis.io/youtube/mcp/youtube-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/youtube-mcp.yml
- group: other
  href: https://artifacts.apis.io/youtube/overlays/youtube-data-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/youtube-data-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/youtube/overlays/youtube-analytics-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/youtube-analytics-overlay.yaml
- group: other
  href: https://artifacts.apis.io/youtube/overlays/youtube-live-streaming-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/youtube-live-streaming-overlay.yaml
- group: other
  href: https://artifacts.apis.io/youtube/overlays/youtube-jobs-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/youtube-jobs-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/youtube/overlays/youtube-reports-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/youtube-reports-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/youtube/overlays/youtube-report-types-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/youtube-report-types-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/youtube/conformance/youtube-conformance.yml
  title: ''
  type: Conformance
  url: conformance/youtube-conformance.yml
- group: design
  href: https://artifacts.apis.io/youtube/errors/youtube-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/youtube-problem-types.yml
- group: design
  href: https://artifacts.apis.io/youtube/lifecycle/youtube-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/youtube-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/youtube/changelog/youtube-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/youtube-changelog.yml
- group: design
  href: https://artifacts.apis.io/youtube/conventions/youtube-conventions.yml
  title: ''
  type: Conventions
  url: conventions/youtube-conventions.yml
- group: design
  href: https://artifacts.apis.io/youtube/components/youtube-components.yml
  title: ''
  type: Components
  url: components/youtube-components.yml
- group: design
  href: https://artifacts.apis.io/youtube/data-model/youtube-data-model.yml
  title: ''
  type: DataModel
  url: data-model/youtube-data-model.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/youtube
- group: start
  title: Portal
  type: Portal
  url: https://developers.google.com/youtube/v3
- group: start
  title: Getting Started
  type: GettingStarted
  url: https://developers.google.com/youtube/v3/getting-started
- group: docs
  title: Documentation
  type: Documentation
  url: https://developers.google.com/youtube/v3
- group: start
  title: Guides
  type: GettingStarted
  url: https://developers.google.com/youtube/v3/getting-started
- group: build
  title: Code Examples
  type: CodeExamples
  url: https://developers.google.com/youtube/v3/code_samples
- group: operate
  title: Support
  type: Support
  url: https://developers.google.com/youtube/v3/support
- group: build
  title: SDK
  type: SDKs
  url: https://developers.google.com/youtube/v3/libraries
- group: auth
  title: Authentication
  type: Authentication
  url: https://developers.google.com/youtube/v3/guides/authentication
- group: operate
  title: Change Log
  type: ChangeLog
  url: https://developers.google.com/youtube/v3/revision_history
- group: operate
  title: Rate Limits
  type: RateLimits
  url: https://developers.google.com/youtube/v3/determine_quota_cost
- group: build
  title: GitHub Repository
  type: GitHubRepository
  url: https://github.com/youtube/api-samples
- group: build
  title: GitHub Organization
  type: GitHubOrganization
  url: https://github.com/youtube
- group: learn
  title: YouTube
  type: YouTube
  url: https://www.youtube.com/user/YouTubeDev
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://developers.google.com/youtube/terms/api-services-terms-of-service
- group: other
  title: Branding
  type: Branding
  url: https://developers.google.com/youtube/terms/branding-guidelines
- group: operate
  title: Change Log
  type: ChangeLog
  url: https://developers.google.com/youtube/terms/revision-history
- group: operate
  title: Support
  type: Support
  url: https://issuetracker.google.com/issues?q=componentid:186600
- group: operate
  title: Stack Overflow
  type: StackOverflow
  url: https://stackoverflow.com/questions/tagged/youtube-api
- group: start
  title: Sign Up
  type: Signup
  url: https://developers.google.com/youtube/registering_an_application
- group: docs
  title: API Reference
  type: APIReference
  url: https://developers.google.com/youtube/v3/docs
- group: design
  title: Errors
  type: ErrorCodes
  url: https://developers.google.com/youtube/v3/docs/errors
- group: auth
  title: Compliance
  type: Compliance
  url: https://developers.google.com/youtube/terms/developer-policies
- group: auth
  title: Compliance
  type: Compliance
  url: https://developers.google.com/youtube/v3/guides/quota_and_compliance_audits
- group: start
  title: Guides
  type: GettingStarted
  url: https://developers.google.com/youtube/v3/guides/implementation
- group: other
  title: X
  type: X
  url: https://x.com/YouTubeDev
- group: docs
  title: Documentation
  type: Documentation
  url: https://developers.google.com/youtube/documentation/
- group: operate
  title: Status Page
  type: StatusPage
  url: https://status.cloud.google.com
- group: company
  title: Blog
  type: Blog
  url: https://blog.youtube/news-and-events/
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://policies.google.com/privacy
- group: build
  title: Geo Search Tool
  type: CodeExamples
  url: https://github.com/youtube/geo-search-tool
- group: build
  title: iOS Player Helper
  type: SDKs
  url: https://github.com/youtube/youtube-ios-player-helper
- group: design
  href: https://artifacts.apis.io/youtube/json-ld/youtube-context.jsonld
  title: JSON-LD
  type: JSONLD
  url: json-ld/youtube-context.jsonld
- group: design
  href: https://artifacts.apis.io/youtube/json-ld/youtube-data-context.jsonld
  title: JSON-LD Data API
  type: JSONLD
  url: json-ld/youtube-data-context.jsonld
- group: design
  href: https://artifacts.apis.io/youtube/json-ld/youtube-analytics-context.jsonld
  title: JSON-LD Analytics API
  type: JSONLD
  url: json-ld/youtube-analytics-context.jsonld
- group: design
  href: https://artifacts.apis.io/youtube/json-ld/youtube-live-context.jsonld
  title: JSON-LD Live Streaming API
  type: JSONLD
  url: json-ld/youtube-live-context.jsonld
- group: design
  href: https://artifacts.apis.io/youtube/json-ld/youtube-reporting-context.jsonld
  title: JSON-LD Reporting API
  type: JSONLD
  url: json-ld/youtube-reporting-context.jsonld
- group: docs
  href: https://artifacts.apis.io/youtube/json-schema/youtube-video-schema.json
  title: JSON Schema
  type: JSONSchema
  url: json-schema/youtube-video-schema.json
- group: docs
  href: https://artifacts.apis.io/youtube/json-schema/youtube-channel-schema.json
  title: JSON Schema
  type: JSONSchema
  url: json-schema/youtube-channel-schema.json
- group: design
  href: https://artifacts.apis.io/youtube/rules/youtube-spectral-rules.yml
  title: Spectral Rules
  type: SpectralRules
  url: rules/youtube-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/youtube/vocabulary/youtube-vocabulary.yaml
  title: Vocabulary
  type: Vocabulary
  url: vocabulary/youtube-vocabulary.yaml
- group: commercial
  title: Plans
  type: Plans
  url: ''
- group: operate
  title: Rate Limits
  type: RateLimits
  url: https://developers.google.com/youtube/v3/determine_quota_cost
- group: start
  title: ''
  type: Portal
  url: https://developers.google.com/youtube
- group: company
  title: ''
  type: Blog
  url: https://blog.youtube/rss/
- group: commercial
  href: https://artifacts.apis.io/youtube/terms/youtube-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/youtube-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/youtube/privacy/youtube-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/youtube-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/youtube/eligibility/youtube-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/youtube-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/youtube/data-license/youtube-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/youtube-data-license.yml
created: '2025-07-29'
description: YouTube APIs provide programmatic access to YouTube data including videos, playlists, channels, user interactions, live streaming, analytics, captions, and embedded player controls.
examples:
- key_count: 3
  name: YouTube Analytics Column Header Example
  slug: youtube-analytics-column-header-example
- key_count: 1
  name: YouTube Analytics Error Response Example
  slug: youtube-analytics-error-response-example
- key_count: 2
  name: YouTube Analytics Group Content Details Example
  slug: youtube-analytics-group-content-details-example
- key_count: 5
  name: YouTube Analytics Group Example
  slug: youtube-analytics-group-example
- key_count: 5
  name: YouTube Analytics Group Item Example
  slug: youtube-analytics-group-item-example
- key_count: 3
  name: YouTube Analytics Group Item List Response Example
  slug: youtube-analytics-group-item-list-response-example
- key_count: 4
  name: YouTube Analytics Group List Response Example
  slug: youtube-analytics-group-list-response-example
- key_count: 3
  name: YouTube Analytics Query Response Example
  slug: youtube-analytics-query-response-example
- key_count: 4
  name: YouTube Data Caption Example
  slug: youtube-data-caption-example
- key_count: 3
  name: YouTube Data Caption List Response Example
  slug: youtube-data-caption-list-response-example
- key_count: 7
  name: YouTube Data Channel Example
  slug: youtube-data-channel-example
- key_count: 6
  name: YouTube Data Channel List Response Example
  slug: youtube-data-channel-list-response-example
- key_count: 7
  name: YouTube Data Channel Snippet Example
  slug: youtube-data-channel-snippet-example
- key_count: 4
  name: YouTube Data Channel Statistics Example
  slug: youtube-data-channel-statistics-example
- key_count: 4
  name: YouTube Data Comment Example
  slug: youtube-data-comment-example
- key_count: 5
  name: YouTube Data Comment List Response Example
  slug: youtube-data-comment-list-response-example
- key_count: 5
  name: YouTube Data Comment Thread Example
  slug: youtube-data-comment-thread-example
- key_count: 5
  name: YouTube Data Comment Thread List Response Example
  slug: youtube-data-comment-thread-list-response-example
- key_count: 1
  name: YouTube Data Error Response Example
  slug: youtube-data-error-response-example
- key_count: 3
  name: YouTube Data I18N Language List Response Example
  slug: youtube-data-i18n-language-list-response-example
- key_count: 3
  name: YouTube Data I18N Region List Response Example
  slug: youtube-data-i18n-region-list-response-example
- key_count: 2
  name: YouTube Data Page Info Example
  slug: youtube-data-page-info-example
- key_count: 6
  name: YouTube Data Playlist Example
  slug: youtube-data-playlist-example
- key_count: 6
  name: YouTube Data Playlist Item Example
  slug: youtube-data-playlist-item-example
- key_count: 6
  name: YouTube Data Playlist Item List Response Example
  slug: youtube-data-playlist-item-list-response-example
- key_count: 6
  name: YouTube Data Playlist List Response Example
  slug: youtube-data-playlist-list-response-example
- key_count: 7
  name: YouTube Data Search List Response Example
  slug: youtube-data-search-list-response-example
- key_count: 4
  name: YouTube Data Search Result Example
  slug: youtube-data-search-result-example
- key_count: 4
  name: YouTube Data Subscription Example
  slug: youtube-data-subscription-example
- key_count: 6
  name: YouTube Data Subscription List Response Example
  slug: youtube-data-subscription-list-response-example
- key_count: 1
  name: YouTube Live Error Response Example
  slug: youtube-live-error-response-example
- key_count: 12
  name: YouTube Live Live Broadcast Content Details Example
  slug: youtube-live-live-broadcast-content-details-example
- key_count: 7
  name: YouTube Live Live Broadcast Example
  slug: youtube-live-live-broadcast-example
- key_count: 6
  name: YouTube Live Live Broadcast List Response Example
  slug: youtube-live-live-broadcast-list-response-example
- key_count: 11
  name: YouTube Live Live Broadcast Snippet Example
  slug: youtube-live-live-broadcast-snippet-example
- key_count: 5
  name: YouTube Live Live Broadcast Status Example
  slug: youtube-live-live-broadcast-status-example
- key_count: 5
  name: YouTube Live Live Chat Message Example
  slug: youtube-live-live-chat-message-example
- key_count: 7
  name: YouTube Live Live Chat Message List Response Example
  slug: youtube-live-live-chat-message-list-response-example
- key_count: 4
  name: YouTube Live Live Chat Moderator Example
  slug: youtube-live-live-chat-moderator-example
- key_count: 6
  name: YouTube Live Live Chat Moderator List Response Example
  slug: youtube-live-live-chat-moderator-list-response-example
- key_count: 2
  name: YouTube Live Live Stream Content Details Example
  slug: youtube-live-live-stream-content-details-example
- key_count: 7
  name: YouTube Live Live Stream Example
  slug: youtube-live-live-stream-example
- key_count: 6
  name: YouTube Live Live Stream List Response Example
  slug: youtube-live-live-stream-list-response-example
- key_count: 5
  name: YouTube Live Live Stream Snippet Example
  slug: youtube-live-live-stream-snippet-example
- key_count: 2
  name: YouTube Live Live Stream Status Example
  slug: youtube-live-live-stream-status-example
- key_count: 2
  name: YouTube Live Page Info Example
  slug: youtube-live-page-info-example
- key_count: 6
  name: YouTube Reporting Job Example
  slug: youtube-reporting-job-example
- key_count: 2
  name: YouTube Reporting List Jobs Response Example
  slug: youtube-reporting-list-jobs-response-example
- key_count: 2
  name: YouTube Reporting List Report Types Response Example
  slug: youtube-reporting-list-report-types-response-example
- key_count: 2
  name: YouTube Reporting List Reports Response Example
  slug: youtube-reporting-list-reports-response-example
- key_count: 7
  name: YouTube Reporting Report Example
  slug: youtube-reporting-report-example
- key_count: 4
  name: YouTube Reporting Report Type Example
  slug: youtube-reporting-report-type-example
- key_count: 6
  name: YouTube Youtubeanalyticsgroupitemsinsert Example
  slug: youtube-youtubeanalyticsgroupitemsinsert-example
- key_count: 6
  name: YouTube Youtubeanalyticsgroupitemslist Example
  slug: youtube-youtubeanalyticsgroupitemslist-example
- key_count: 6
  name: YouTube Youtubeanalyticsgroupsinsert Example
  slug: youtube-youtubeanalyticsgroupsinsert-example
- key_count: 6
  name: YouTube Youtubeanalyticsgroupslist Example
  slug: youtube-youtubeanalyticsgroupslist-example
- key_count: 6
  name: YouTube Youtubeanalyticsgroupsupdate Example
  slug: youtube-youtubeanalyticsgroupsupdate-example
- key_count: 6
  name: YouTube Youtubeanalyticsreportsquery Example
  slug: youtube-youtubeanalyticsreportsquery-example
- key_count: 6
  name: YouTube Youtubecaptionsinsert Example
  slug: youtube-youtubecaptionsinsert-example
- key_count: 6
  name: YouTube Youtubecaptionslist Example
  slug: youtube-youtubecaptionslist-example
- key_count: 6
  name: YouTube Youtubecaptionsupdate Example
  slug: youtube-youtubecaptionsupdate-example
- key_count: 6
  name: YouTube Youtubechannelslist Example
  slug: youtube-youtubechannelslist-example
- key_count: 6
  name: YouTube Youtubechannelsupdate Example
  slug: youtube-youtubechannelsupdate-example
- key_count: 6
  name: YouTube Youtubecommentsinsert Example
  slug: youtube-youtubecommentsinsert-example
- key_count: 6
  name: YouTube Youtubecommentslist Example
  slug: youtube-youtubecommentslist-example
- key_count: 6
  name: YouTube Youtubecommentsupdate Example
  slug: youtube-youtubecommentsupdate-example
- key_count: 6
  name: YouTube Youtubecommentthreadsinsert Example
  slug: youtube-youtubecommentthreadsinsert-example
- key_count: 6
  name: YouTube Youtubecommentthreadslist Example
  slug: youtube-youtubecommentthreadslist-example
- key_count: 6
  name: YouTube Youtubecommentthreadsupdate Example
  slug: youtube-youtubecommentthreadsupdate-example
- key_count: 6
  name: YouTube Youtubei18Nlanguageslist Example
  slug: youtube-youtubei18nlanguageslist-example
- key_count: 6
  name: YouTube Youtubei18Nregionslist Example
  slug: youtube-youtubei18nregionslist-example
- key_count: 6
  name: YouTube Youtubelivebroadcastsbind Example
  slug: youtube-youtubelivebroadcastsbind-example
- key_count: 6
  name: YouTube Youtubelivebroadcastsinsert Example
  slug: youtube-youtubelivebroadcastsinsert-example
- key_count: 6
  name: YouTube Youtubelivebroadcastslist Example
  slug: youtube-youtubelivebroadcastslist-example
- key_count: 6
  name: YouTube Youtubelivebroadcaststransition Example
  slug: youtube-youtubelivebroadcaststransition-example
- key_count: 6
  name: YouTube Youtubelivebroadcastsupdate Example
  slug: youtube-youtubelivebroadcastsupdate-example
- key_count: 6
  name: YouTube Youtubelivechatmessagesinsert Example
  slug: youtube-youtubelivechatmessagesinsert-example
- key_count: 6
  name: YouTube Youtubelivechatmessageslist Example
  slug: youtube-youtubelivechatmessageslist-example
- key_count: 6
  name: YouTube Youtubelivechatmoderatorsinsert Example
  slug: youtube-youtubelivechatmoderatorsinsert-example
- key_count: 6
  name: YouTube Youtubelivechatmoderatorslist Example
  slug: youtube-youtubelivechatmoderatorslist-example
- key_count: 6
  name: YouTube Youtubelivestreamsinsert Example
  slug: youtube-youtubelivestreamsinsert-example
- key_count: 6
  name: YouTube Youtubelivestreamslist Example
  slug: youtube-youtubelivestreamslist-example
- key_count: 6
  name: YouTube Youtubelivestreamsupdate Example
  slug: youtube-youtubelivestreamsupdate-example
- key_count: 6
  name: YouTube Youtubeplaylistitemsinsert Example
  slug: youtube-youtubeplaylistitemsinsert-example
- key_count: 6
  name: YouTube Youtubeplaylistitemslist Example
  slug: youtube-youtubeplaylistitemslist-example
- key_count: 6
  name: YouTube Youtubeplaylistsinsert Example
  slug: youtube-youtubeplaylistsinsert-example
- key_count: 6
  name: YouTube Youtubeplaylistslist Example
  slug: youtube-youtubeplaylistslist-example
- key_count: 6
  name: YouTube Youtubeplaylistsupdate Example
  slug: youtube-youtubeplaylistsupdate-example
- key_count: 6
  name: YouTube Youtubereportingjobscreate Example
  slug: youtube-youtubereportingjobscreate-example
- key_count: 6
  name: YouTube Youtubereportingjobsget Example
  slug: youtube-youtubereportingjobsget-example
- key_count: 6
  name: YouTube Youtubereportingjobslist Example
  slug: youtube-youtubereportingjobslist-example
- key_count: 6
  name: YouTube Youtubereportingreportsget Example
  slug: youtube-youtubereportingreportsget-example
- key_count: 6
  name: YouTube Youtubereportingreportslist Example
  slug: youtube-youtubereportingreportslist-example
- key_count: 6
  name: YouTube Youtubereportingreporttypeslist Example
  slug: youtube-youtubereportingreporttypeslist-example
- key_count: 6
  name: YouTube Youtubesearchlist Example
  slug: youtube-youtubesearchlist-example
- key_count: 6
  name: YouTube Youtubesubscriptionsinsert Example
  slug: youtube-youtubesubscriptionsinsert-example
- key_count: 6
  name: YouTube Youtubesubscriptionslist Example
  slug: youtube-youtubesubscriptionslist-example
- key_count: 6
  name: YouTube Youtubevideocategorieslist Example
  slug: youtube-youtubevideocategorieslist-example
- key_count: 6
  name: YouTube Youtubevideosinsert Example
  slug: youtube-youtubevideosinsert-example
- key_count: 6
  name: YouTube Youtubevideoslist Example
  slug: youtube-youtubevideoslist-example
- key_count: 6
  name: YouTube Youtubevideosupdate Example
  slug: youtube-youtubevideosupdate-example
features:
- 'YouTube (Google): hundreds of services across Video Platform'
- 'Detailed pricing: see https://developers.google.com/youtube/v3/getting-started'
- 'Service: YouTube Data API v3 (free, quota-limited at 10K units/day)'
- 'Service: YouTube Live Streaming API'
- 'Service: YouTube Analytics API'
- 'Service: YouTube Reporting API'
- 'Service: YouTube Player API'
- 'Service: YouTube oEmbed'
- 'Service: Google Cloud quota increases via cloud console'
finops:
- has_sources: true
  method: generated
  name: YouTube Finops
  primary_unit: ''
  service_category: Video Platform
  slug: youtube-finops
  template: false
graphqls:
- description: YouTube does not expose a native public GraphQL API. The YouTube Data API v3 is a REST-based API served at `https://www.googleapis.com/youtube/v3`. This GraphQL schema is a community-defined type mapp
  name: YouTube GraphQL Schema
  slug: youtube-graphql
image: https://www.youtube.com/img/desktop/yt_1200.png
integrations:
- description: Integrates with GCP for authentication, hosting, and infrastructure services.
  name: Google Cloud Platform
- description: Combine YouTube Analytics data with Google Analytics for comprehensive web and video metrics.
  name: Google Analytics
- description: Connect YouTube content with Google Ads for video advertising campaigns.
  name: Google Ads
- description: Use Firebase with YouTube APIs for mobile app development with video features.
  name: Firebase
- description: Embed YouTube videos in Google Docs, Slides, and Sites for collaborative content.
  name: Google Workspace
json_schemas:
- name: AbuseReport
  property_count: 4
  slug: youtube-abuse-report
- name: ActivityListResponse
  property_count: 9
  slug: youtube-activity-list-response
- name: ColumnHeader
  property_count: 3
  slug: youtube-analytics-column-header
- name: ErrorResponse
  property_count: 1
  slug: youtube-analytics-error-response
- name: GroupContentDetails
  property_count: 2
  slug: youtube-analytics-group-content-details
- name: GroupItemListResponse
  property_count: 3
  slug: youtube-analytics-group-item-list-response
- name: GroupItem
  property_count: 5
  slug: youtube-analytics-group-item
- name: GroupListResponse
  property_count: 4
  slug: youtube-analytics-group-list-response
- name: Group
  property_count: 5
  slug: youtube-analytics-group
- name: QueryResponse
  property_count: 3
  slug: youtube-analytics-query-response
- name: AnalyticsReportResponse
  property_count: 3
  slug: youtube-analyticsreportresponse
- name: BatchGetStatsResponse
  property_count: 3
  slug: youtube-batch-get-stats-response
- name: CaptionListResponse
  property_count: 5
  slug: youtube-caption-list-response
- name: Caption
  property_count: 4
  slug: youtube-caption
- name: CaptionListResponse
  property_count: 3
  slug: youtube-captionlistresponse
- name: CaptionSnippet
  property_count: 12
  slug: youtube-captionsnippet
- name: ChannelBannerResource
  property_count: 3
  slug: youtube-channel-banner-resource
- name: ChannelListResponse
  property_count: 9
  slug: youtube-channel-list-response
- name: YouTube Channel
  property_count: 10
  slug: youtube-channel
- name: ChannelSectionListResponse
  property_count: 5
  slug: youtube-channel-section-list-response
- name: ChannelSection
  property_count: 7
  slug: youtube-channel-section
- name: ChannelContentDetails
  property_count: 1
  slug: youtube-channelcontentdetails
- name: ChannelListResponse
  property_count: 6
  slug: youtube-channellistresponse
- name: ChannelSnippet
  property_count: 7
  slug: youtube-channelsnippet
- name: ChannelStatistics
  property_count: 4
  slug: youtube-channelstatistics
- name: ColumnHeader
  property_count: 3
  slug: youtube-columnheader
- name: CommentListResponse
  property_count: 8
  slug: youtube-comment-list-response
- name: Comment
  property_count: 4
  slug: youtube-comment
- name: CommentThreadListResponse
  property_count: 8
  slug: youtube-comment-thread-list-response
- name: CommentThread
  property_count: 5
  slug: youtube-comment-thread
- name: CommentListResponse
  property_count: 5
  slug: youtube-commentlistresponse
- name: CommentSnippet
  property_count: 9
  slug: youtube-commentsnippet
- name: CommentThread
  property_count: 5
  slug: youtube-commentthread
- name: CommentThreadListResponse
  property_count: 5
  slug: youtube-commentthreadlistresponse
- name: CommentThreadReplies
  property_count: 1
  slug: youtube-commentthreadreplies
- name: CommentThreadSnippet
  property_count: 6
  slug: youtube-commentthreadsnippet
- name: Cuepoint
  property_count: 6
  slug: youtube-cuepoint
- name: CaptionListResponse
  property_count: 3
  slug: youtube-data-caption-list-response
- name: Caption
  property_count: 4
  slug: youtube-data-caption
- name: ChannelListResponse
  property_count: 6
  slug: youtube-data-channel-list-response
- name: Channel
  property_count: 7
  slug: youtube-data-channel
- name: ChannelSnippet
  property_count: 7
  slug: youtube-data-channel-snippet
- name: ChannelStatistics
  property_count: 4
  slug: youtube-data-channel-statistics
- name: CommentListResponse
  property_count: 5
  slug: youtube-data-comment-list-response
- name: Comment
  property_count: 4
  slug: youtube-data-comment
- name: CommentThreadListResponse
  property_count: 5
  slug: youtube-data-comment-thread-list-response
- name: CommentThread
  property_count: 5
  slug: youtube-data-comment-thread
- name: ErrorResponse
  property_count: 1
  slug: youtube-data-error-response
- name: I18nLanguageListResponse
  property_count: 3
  slug: youtube-data-i18n-language-list-response
- name: I18nRegionListResponse
  property_count: 3
  slug: youtube-data-i18n-region-list-response
- name: PageInfo
  property_count: 2
  slug: youtube-data-page-info
- name: PlaylistItemListResponse
  property_count: 6
  slug: youtube-data-playlist-item-list-response
- name: PlaylistItem
  property_count: 6
  slug: youtube-data-playlist-item
- name: PlaylistListResponse
  property_count: 6
  slug: youtube-data-playlist-list-response
- name: Playlist
  property_count: 6
  slug: youtube-data-playlist
- name: SearchListResponse
  property_count: 7
  slug: youtube-data-search-list-response
- name: SearchResult
  property_count: 4
  slug: youtube-data-search-result
- name: SubscriptionListResponse
  property_count: 6
  slug: youtube-data-subscription-list-response
- name: Subscription
  property_count: 4
  slug: youtube-data-subscription
- name: VideoCategoryListResponse
  property_count: 3
  slug: youtube-data-video-category-list-response
- name: VideoCategory
  property_count: 4
  slug: youtube-data-video-category
- name: VideoContentDetails
  property_count: 6
  slug: youtube-data-video-content-details
- name: VideoListResponse
  property_count: 6
  slug: youtube-data-video-list-response
- name: VideoPlayer
  property_count: 3
  slug: youtube-data-video-player
- name: Video
  property_count: 9
  slug: youtube-data-video
- name: VideoSnippet
  property_count: 11
  slug: youtube-data-video-snippet
- name: VideoStatistics
  property_count: 5
  slug: youtube-data-video-statistics
- name: VideoStatus
  property_count: 6
  slug: youtube-data-video-status
- name: EmptyResponse
  property_count: 1
  slug: youtube-empty-response
- name: ErrorDetails
  property_count: 3
  slug: youtube-errordetails
- name: ErrorItem
  property_count: 5
  slug: youtube-erroritem
- name: ErrorResponse
  property_count: 1
  slug: youtube-errorresponse
- name: GdataMedia
  property_count: 31
  slug: youtube-gdata-media
- name: GroupItem
  property_count: 6
  slug: youtube-group-item
- name: Group
  property_count: 5
  slug: youtube-group
- name: GroupContentDetails
  property_count: 2
  slug: youtube-groupcontentdetails
- name: GroupCreateRequest
  property_count: 2
  slug: youtube-groupcreaterequest
- name: GroupItem
  property_count: 5
  slug: youtube-groupitem
- name: GroupItemCreateRequest
  property_count: 2
  slug: youtube-groupitemcreaterequest
- name: GroupItemListResponse
  property_count: 3
  slug: youtube-groupitemlistresponse
- name: GroupItemResource
  property_count: 2
  slug: youtube-groupitemresource
- name: GroupListResponse
  property_count: 4
  slug: youtube-grouplistresponse
- name: GroupSnippet
  property_count: 2
  slug: youtube-groupsnippet
- name: GroupUpdateRequest
  property_count: 2
  slug: youtube-groupupdaterequest
- name: I18nLanguageListResponse
  property_count: 5
  slug: youtube-i18n-language-list-response
- name: I18nRegionListResponse
  property_count: 5
  slug: youtube-i18n-region-list-response
- name: I18nLanguageListResponse
  property_count: 3
  slug: youtube-i18nlanguagelistresponse
- name: I18nRegionListResponse
  property_count: 3
  slug: youtube-i18nregionlistresponse
- name: InvideoBranding
  property_count: 5
  slug: youtube-invideo-branding
- name: Job
  property_count: 6
  slug: youtube-job
- name: ListGroupItemsResponse
  property_count: 4
  slug: youtube-list-group-items-response
- name: ListGroupsResponse
  property_count: 5
  slug: youtube-list-groups-response
- name: ListJobsResponse
  property_count: 2
  slug: youtube-list-jobs-response
- name: ListReportTypesResponse
  property_count: 2
  slug: youtube-list-report-types-response
- name: ListReportsResponse
  property_count: 2
  slug: youtube-list-reports-response
- name: ListJobsResponse
  property_count: 2
  slug: youtube-listjobsresponse
- name: ListReportsResponse
  property_count: 2
  slug: youtube-listreportsresponse
- name: ListReportTypesResponse
  property_count: 2
  slug: youtube-listreporttypesresponse
- name: LiveBroadcastListResponse
  property_count: 9
  slug: youtube-live-broadcast-list-response
- name: LiveBroadcast
  property_count: 8
  slug: youtube-live-broadcast
- name: LiveChatBan
  property_count: 4
  slug: youtube-live-chat-ban
- name: LiveChatMessageListResponse
  property_count: 11
  slug: youtube-live-chat-message-list-response
- name: LiveChatMessage
  property_count: 5
  slug: youtube-live-chat-message
- name: LiveChatModeratorListResponse
  property_count: 9
  slug: youtube-live-chat-moderator-list-response
- name: LiveChatModerator
  property_count: 4
  slug: youtube-live-chat-moderator
- name: ErrorResponse
  property_count: 1
  slug: youtube-live-error-response
- name: LiveBroadcastContentDetails
  property_count: 12
  slug: youtube-live-live-broadcast-content-details
- name: LiveBroadcastListResponse
  property_count: 6
  slug: youtube-live-live-broadcast-list-response
- name: LiveBroadcast
  property_count: 7
  slug: youtube-live-live-broadcast
- name: LiveBroadcastSnippet
  property_count: 11
  slug: youtube-live-live-broadcast-snippet
- name: LiveBroadcastStatus
  property_count: 5
  slug: youtube-live-live-broadcast-status
- name: LiveChatMessageListResponse
  property_count: 7
  slug: youtube-live-live-chat-message-list-response
- name: LiveChatMessage
  property_count: 5
  slug: youtube-live-live-chat-message
- name: LiveChatModeratorListResponse
  property_count: 6
  slug: youtube-live-live-chat-moderator-list-response
- name: LiveChatModerator
  property_count: 4
  slug: youtube-live-live-chat-moderator
- name: LiveStreamContentDetails
  property_count: 2
  slug: youtube-live-live-stream-content-details
- name: LiveStreamListResponse
  property_count: 6
  slug: youtube-live-live-stream-list-response
- name: LiveStream
  property_count: 7
  slug: youtube-live-live-stream
- name: LiveStreamSnippet
  property_count: 5
  slug: youtube-live-live-stream-snippet
- name: LiveStreamStatus
  property_count: 2
  slug: youtube-live-live-stream-status
- name: PageInfo
  property_count: 2
  slug: youtube-live-page-info
- name: LiveStreamListResponse
  property_count: 9
  slug: youtube-live-stream-list-response
- name: LiveStream
  property_count: 7
  slug: youtube-live-stream
- name: LiveBroadcast
  property_count: 7
  slug: youtube-livebroadcast
- name: LiveBroadcastContentDetails
  property_count: 12
  slug: youtube-livebroadcastcontentdetails
- name: LiveBroadcastListResponse
  property_count: 6
  slug: youtube-livebroadcastlistresponse
- name: LiveBroadcastSnippet
  property_count: 11
  slug: youtube-livebroadcastsnippet
- name: LiveBroadcastStatus
  property_count: 5
  slug: youtube-livebroadcaststatus
- name: LiveChatMessage
  property_count: 5
  slug: youtube-livechatmessage
- name: LiveChatMessageListResponse
  property_count: 7
  slug: youtube-livechatmessagelistresponse
- name: LiveChatModerator
  property_count: 4
  slug: youtube-livechatmoderator
- name: LiveChatModeratorListResponse
  property_count: 6
  slug: youtube-livechatmoderatorlistresponse
- name: LiveStream
  property_count: 7
  slug: youtube-livestream
- name: LiveStreamContentDetails
  property_count: 2
  slug: youtube-livestreamcontentdetails
- name: LiveStreamListResponse
  property_count: 6
  slug: youtube-livestreamlistresponse
- name: LiveStreamSnippet
  property_count: 5
  slug: youtube-livestreamsnippet
- name: LiveStreamStatus
  property_count: 2
  slug: youtube-livestreamstatus
- name: MemberListResponse
  property_count: 8
  slug: youtube-member-list-response
- name: MembershipsLevelListResponse
  property_count: 5
  slug: youtube-memberships-level-list-response
- name: PageInfo
  property_count: 2
  slug: youtube-pageinfo
- name: PlaylistImageListResponse
  property_count: 5
  slug: youtube-playlist-image-list-response
- name: PlaylistImage
  property_count: 3
  slug: youtube-playlist-image
- name: PlaylistItemListResponse
  property_count: 9
  slug: youtube-playlist-item-list-response
- name: PlaylistItem
  property_count: 6
  slug: youtube-playlist-item
- name: PlaylistListResponse
  property_count: 9
  slug: youtube-playlist-list-response
- name: Playlist
  property_count: 6
  slug: youtube-playlist
- name: PlaylistContentDetails
  property_count: 1
  slug: youtube-playlistcontentdetails
- name: PlaylistInsertRequest
  property_count: 2
  slug: youtube-playlistinsertrequest
- name: PlaylistItem
  property_count: 6
  slug: youtube-playlistitem
- name: PlaylistItemContentDetails
  property_count: 2
  slug: youtube-playlistitemcontentdetails
- name: PlaylistItemInsertRequest
  property_count: 1
  slug: youtube-playlistiteminsertrequest
- name: PlaylistItemListResponse
  property_count: 6
  slug: youtube-playlistitemlistresponse
- name: PlaylistItemSnippet
  property_count: 9
  slug: youtube-playlistitemsnippet
- name: PlaylistListResponse
  property_count: 6
  slug: youtube-playlistlistresponse
- name: PlaylistSnippet
  property_count: 6
  slug: youtube-playlistsnippet
- name: PlaylistStatus
  property_count: 1
  slug: youtube-playliststatus
- name: PlaylistUpdateRequest
  property_count: 2
  slug: youtube-playlistupdaterequest
- name: QueryResponse
  property_count: 4
  slug: youtube-query-response
- name: QueryResponse
  property_count: 3
  slug: youtube-queryresponse
- name: Report
  property_count: 7
  slug: youtube-report
- name: Job
  property_count: 6
  slug: youtube-reporting-job
- name: ListJobsResponse
  property_count: 2
  slug: youtube-reporting-list-jobs-response
- name: ListReportTypesResponse
  property_count: 2
  slug: youtube-reporting-list-report-types-response
- name: ListReportsResponse
  property_count: 2
  slug: youtube-reporting-list-reports-response
- name: Report
  property_count: 7
  slug: youtube-reporting-report
- name: ReportType
  property_count: 4
  slug: youtube-reporting-report-type
- name: ReportType
  property_count: 4
  slug: youtube-reporttype
- name: ResourceId
  property_count: 4
  slug: youtube-resourceid
- name: SearchListResponse
  property_count: 10
  slug: youtube-search-list-response
- name: SearchListResponse
  property_count: 7
  slug: youtube-searchlistresponse
- name: SearchResult
  property_count: 4
  slug: youtube-searchresult
- name: SearchResultSnippet
  property_count: 6
  slug: youtube-searchresultsnippet
- name: SubscriptionListResponse
  property_count: 9
  slug: youtube-subscription-list-response
- name: Subscription
  property_count: 4
  slug: youtube-subscription
- name: SubscriptionContentDetails
  property_count: 2
  slug: youtube-subscriptioncontentdetails
- name: SubscriptionInsertRequest
  property_count: 1
  slug: youtube-subscriptioninsertrequest
- name: SubscriptionListResponse
  property_count: 6
  slug: youtube-subscriptionlistresponse
- name: SubscriptionSnippet
  property_count: 6
  slug: youtube-subscriptionsnippet
- name: SuperChatEventListResponse
  property_count: 8
  slug: youtube-super-chat-event-list-response
- name: TestItem
  property_count: 5
  slug: youtube-test-item
- name: ThirdPartyLinkListResponse
  property_count: 3
  slug: youtube-third-party-link-list-response
- name: ThirdPartyLink
  property_count: 5
  slug: youtube-third-party-link
- name: Thumbnail
  property_count: 3
  slug: youtube-thumbnail
- name: ThumbnailSetResponse
  property_count: 5
  slug: youtube-thumbnail-set-response
- name: ThumbnailDetails
  property_count: 5
  slug: youtube-thumbnaildetails
- name: VideoAbuseReportReasonListResponse
  property_count: 5
  slug: youtube-video-abuse-report-reason-list-response
- name: VideoAbuseReport
  property_count: 5
  slug: youtube-video-abuse-report
- name: VideoCategoryListResponse
  property_count: 9
  slug: youtube-video-category-list-response
- name: VideoGetRatingResponse
  property_count: 5
  slug: youtube-video-get-rating-response
- name: VideoListResponse
  property_count: 9
  slug: youtube-video-list-response
- name: YouTube Video
  property_count: 10
  slug: youtube-video
- name: VideoTrainability
  property_count: 4
  slug: youtube-video-trainability
- name: VideoCategory
  property_count: 4
  slug: youtube-videocategory
- name: VideoCategoryListResponse
  property_count: 3
  slug: youtube-videocategorylistresponse
- name: VideoContentDetails
  property_count: 6
  slug: youtube-videocontentdetails
- name: VideoInsertRequest
  property_count: 2
  slug: youtube-videoinsertrequest
- name: VideoListResponse
  property_count: 6
  slug: youtube-videolistresponse
- name: VideoPlayer
  property_count: 3
  slug: youtube-videoplayer
- name: VideoSnippet
  property_count: 11
  slug: youtube-videosnippet
- name: VideoStatistics
  property_count: 5
  slug: youtube-videostatistics
- name: VideoStatus
  property_count: 6
  slug: youtube-videostatus
- name: VideoUpdateRequest
  property_count: 2
  slug: youtube-videoupdaterequest
json_structures:
- name: YouTube Analytics Column Header Structure
  property_count: 3
  slug: youtube-analytics-column-header-structure
- name: YouTube Analytics Error Response Structure
  property_count: 1
  slug: youtube-analytics-error-response-structure
- name: YouTube Analytics Group Content Details Structure
  property_count: 2
  slug: youtube-analytics-group-content-details-structure
- name: YouTube Analytics Group Item List Response Structure
  property_count: 3
  slug: youtube-analytics-group-item-list-response-structure
- name: YouTube Analytics Group Item Structure
  property_count: 5
  slug: youtube-analytics-group-item-structure
- name: YouTube Analytics Group List Response Structure
  property_count: 4
  slug: youtube-analytics-group-list-response-structure
- name: YouTube Analytics Group Structure
  property_count: 5
  slug: youtube-analytics-group-structure
- name: YouTube Analytics Query Response Structure
  property_count: 3
  slug: youtube-analytics-query-response-structure
- name: YouTube Data Caption List Response Structure
  property_count: 3
  slug: youtube-data-caption-list-response-structure
- name: YouTube Data Caption Structure
  property_count: 4
  slug: youtube-data-caption-structure
- name: YouTube Data Channel List Response Structure
  property_count: 6
  slug: youtube-data-channel-list-response-structure
- name: YouTube Data Channel Snippet Structure
  property_count: 7
  slug: youtube-data-channel-snippet-structure
- name: YouTube Data Channel Statistics Structure
  property_count: 4
  slug: youtube-data-channel-statistics-structure
- name: YouTube Data Channel Structure
  property_count: 7
  slug: youtube-data-channel-structure
- name: YouTube Data Comment List Response Structure
  property_count: 5
  slug: youtube-data-comment-list-response-structure
- name: YouTube Data Comment Structure
  property_count: 4
  slug: youtube-data-comment-structure
- name: YouTube Data Comment Thread List Response Structure
  property_count: 5
  slug: youtube-data-comment-thread-list-response-structure
- name: YouTube Data Comment Thread Structure
  property_count: 5
  slug: youtube-data-comment-thread-structure
- name: YouTube Data Error Response Structure
  property_count: 1
  slug: youtube-data-error-response-structure
- name: YouTube Data I18N Language List Response Structure
  property_count: 3
  slug: youtube-data-i18n-language-list-response-structure
- name: YouTube Data I18N Region List Response Structure
  property_count: 3
  slug: youtube-data-i18n-region-list-response-structure
- name: YouTube Data Page Info Structure
  property_count: 2
  slug: youtube-data-page-info-structure
- name: YouTube Data Playlist Item List Response Structure
  property_count: 6
  slug: youtube-data-playlist-item-list-response-structure
- name: YouTube Data Playlist Item Structure
  property_count: 6
  slug: youtube-data-playlist-item-structure
- name: YouTube Data Playlist List Response Structure
  property_count: 6
  slug: youtube-data-playlist-list-response-structure
- name: YouTube Data Playlist Structure
  property_count: 6
  slug: youtube-data-playlist-structure
- name: YouTube Data Search List Response Structure
  property_count: 7
  slug: youtube-data-search-list-response-structure
- name: YouTube Data Search Result Structure
  property_count: 4
  slug: youtube-data-search-result-structure
- name: YouTube Data Subscription List Response Structure
  property_count: 6
  slug: youtube-data-subscription-list-response-structure
- name: YouTube Data Subscription Structure
  property_count: 4
  slug: youtube-data-subscription-structure
- name: YouTube Data Video Category List Response Structure
  property_count: 3
  slug: youtube-data-video-category-list-response-structure
- name: YouTube Data Video Category Structure
  property_count: 4
  slug: youtube-data-video-category-structure
- name: YouTube Data Video Content Details Structure
  property_count: 6
  slug: youtube-data-video-content-details-structure
- name: YouTube Data Video List Response Structure
  property_count: 6
  slug: youtube-data-video-list-response-structure
- name: YouTube Data Video Player Structure
  property_count: 3
  slug: youtube-data-video-player-structure
- name: YouTube Data Video Snippet Structure
  property_count: 11
  slug: youtube-data-video-snippet-structure
- name: YouTube Data Video Statistics Structure
  property_count: 5
  slug: youtube-data-video-statistics-structure
- name: YouTube Data Video Status Structure
  property_count: 6
  slug: youtube-data-video-status-structure
- name: YouTube Data Video Structure
  property_count: 9
  slug: youtube-data-video-structure
- name: YouTube Live Error Response Structure
  property_count: 1
  slug: youtube-live-error-response-structure
- name: YouTube Live Live Broadcast Content Details Structure
  property_count: 12
  slug: youtube-live-live-broadcast-content-details-structure
- name: YouTube Live Live Broadcast List Response Structure
  property_count: 6
  slug: youtube-live-live-broadcast-list-response-structure
- name: YouTube Live Live Broadcast Snippet Structure
  property_count: 11
  slug: youtube-live-live-broadcast-snippet-structure
- name: YouTube Live Live Broadcast Status Structure
  property_count: 5
  slug: youtube-live-live-broadcast-status-structure
- name: YouTube Live Live Broadcast Structure
  property_count: 7
  slug: youtube-live-live-broadcast-structure
- name: YouTube Live Live Chat Message List Response Structure
  property_count: 7
  slug: youtube-live-live-chat-message-list-response-structure
- name: YouTube Live Live Chat Message Structure
  property_count: 5
  slug: youtube-live-live-chat-message-structure
- name: YouTube Live Live Chat Moderator List Response Structure
  property_count: 6
  slug: youtube-live-live-chat-moderator-list-response-structure
- name: YouTube Live Live Chat Moderator Structure
  property_count: 4
  slug: youtube-live-live-chat-moderator-structure
- name: YouTube Live Live Stream Content Details Structure
  property_count: 2
  slug: youtube-live-live-stream-content-details-structure
- name: YouTube Live Live Stream List Response Structure
  property_count: 6
  slug: youtube-live-live-stream-list-response-structure
- name: YouTube Live Live Stream Snippet Structure
  property_count: 5
  slug: youtube-live-live-stream-snippet-structure
- name: YouTube Live Live Stream Status Structure
  property_count: 2
  slug: youtube-live-live-stream-status-structure
- name: YouTube Live Live Stream Structure
  property_count: 7
  slug: youtube-live-live-stream-structure
- name: YouTube Live Page Info Structure
  property_count: 2
  slug: youtube-live-page-info-structure
- name: YouTube Reporting Job Structure
  property_count: 6
  slug: youtube-reporting-job-structure
- name: YouTube Reporting List Jobs Response Structure
  property_count: 2
  slug: youtube-reporting-list-jobs-response-structure
- name: YouTube Reporting List Report Types Response Structure
  property_count: 2
  slug: youtube-reporting-list-report-types-response-structure
- name: YouTube Reporting List Reports Response Structure
  property_count: 2
  slug: youtube-reporting-list-reports-response-structure
- name: YouTube Reporting Report Structure
  property_count: 7
  slug: youtube-reporting-report-structure
- name: YouTube Reporting Report Type Structure
  property_count: 4
  slug: youtube-reporting-report-type-structure
- name: YouTube Structure
  property_count: 0
  slug: youtube-structure
jsonld:
- class_count: 0
  name: Youtube Analytics Context
  property_count: 8
  slug: youtube-analytics-context
- class_count: 0
  name: Youtube Context
  property_count: 10
  slug: youtube-context
- class_count: 0
  name: Youtube Data Context
  property_count: 31
  slug: youtube-data-context
- class_count: 0
  name: Youtube Live Context
  property_count: 16
  slug: youtube-live-context
- class_count: 0
  name: Youtube Reporting Context
  property_count: 6
  slug: youtube-reporting-context
layout: provider
modified: '2026-06-20'
name: YouTube
nav: Providers
network: true
overview: 'YouTube publishes 38 API contracts, indexed on the [APIs.io](https://apis.io/) network as 47 APIs, including Members API, Thumbnails API, Watermarks API, and 44 more. Tagged areas include Video, YouTube, Google, Media, and Social.


  The YouTube catalog on APIs.io includes 1 event-driven AsyncAPI specification, 5 JSON-LD contexts, and 3 Spectral governance rulesets.


  YouTube''s developer surface includes pricing, authentication, changelog, developer portal, getting-started guide, documentation, code examples, and 97 more developer resources.'
plans:
- name: YouTube Plans Pricing
  plan_count: 3
  slug: youtube-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 2
  name: YouTube Rate Limits
  slug: youtube-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: YouTube — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: youtube-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: YouTube API Rules
  rule_count: 65
  severity_counts:
    error: 54
    hint: 0
    info: 2
    warn: 9
  slug: youtube-rules
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: YouTube API Rules
  rule_count: 58
  severity_counts:
    error: 22
    hint: 0
    info: 13
    warn: 23
  slug: youtube-spectral-rules
scopes:
- name: YouTube Scopes
  scope_count: 7
  slug: youtube-scopes
  summary_line: 7 scopes · authorizationCode
score:
  band: strong
  composite: 66.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.62
      facet: regulatory
      mean: 15.1
      score: 45.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 62.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.02
  coverage:
    artifact_dirs: 52
    catalog_earned: 57.4
    catalog_earned_first_party: 0.0
    catalog_gap: 57.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 31.8
    contract_quality: 81.3
    developer_ergonomics: 65.7
    discoverability: 53.6
    operational_transparency: 54.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 66.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 38
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 45.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/youtube/youtube-2026-06-20T201752.png
security:
- kind: authentication
  name: YouTube Authentication
  slug: youtube-authentication
  summary_line: apiKey/oauth2 · 2 schemes
- kind: domain-security
  name: YouTube Domain Security
  slug: youtube-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: YouTube Vulnerability Disclosure
  slug: youtube-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: youtube-manage-playlist
  slug: youtube-manage-playlist
  url: https://artifacts.apis.io/youtube/skills/youtube-manage-playlist.md
- name: youtube-moderate-comments
  slug: youtube-moderate-comments
  url: https://artifacts.apis.io/youtube/skills/youtube-moderate-comments.md
- name: youtube-search-and-inspect-videos
  slug: youtube-search-and-inspect-videos
  url: https://artifacts.apis.io/youtube/skills/youtube-search-and-inspect-videos.md
slug: youtube
tags:
- Video
- YouTube
- Google
- Media
- Social
- Streaming
- Live Streaming
- Channels
- Playlists
- Search
use_cases:
- description: Build automated video upload and management workflows for content creators and media companies.
  name: Video Publishing Platform
- description: Aggregate YouTube analytics with other social platforms for unified performance monitoring.
  name: Social Media Dashboard
- description: Automate comment moderation and abuse reporting for community management at scale.
  name: Content Moderation
- description: Schedule and manage live streaming events with real-time chat and audience interaction.
  name: Live Event Management
- description: Organize educational video content into playlists with searchable course catalogs.
  name: Education Platform
- description: Track and manage content ownership, claims, and monetization policies using Content ID.
  name: Digital Rights Management
- description: Build custom video search experiences with filters for topics, dates, and regions.
  name: Video Search Application
- description: Create custom reporting dashboards with channel and video performance metrics.
  name: Analytics Dashboard
- description: Manage captions and translations to improve video accessibility across languages.
  name: Accessibility Tools
- description: Create branded video experiences with customized embedded players on external websites.
  name: Embedded Video Experience
website: https://www.youtube.com/
---
