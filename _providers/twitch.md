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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: half
    consent_identity: false
    delegated_identity: documented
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 40.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 38
  human_in_the_loop: 0
  name: Twitch Agentic Access
  operation_count: 106
  slug: twitch-agentic-access
  summary_line: 106 operations · 38 acting
api_count: 6
apis:
- baseURL: https://api.twitch.tv/helix/eventsub
  baseurl_source: declared
  description: EventSub is Twitch's webhook-based subscription service for receiving real-time notifications about events on Twitch.
  name: Twitch EventSub
  slug: twitch-eventsub
- description: IRC and WebSocket-based APIs for integrating with Twitch chat.
  name: Twitch Chat API
  slug: twitch-chat-api-2
- description: APIs for embedding Twitch live streams, video on demand, clips, and chat into external websites.
  name: Twitch Embed API
  slug: twitch-embed-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Manage and start commercial ad breaks
  name: Twitch Ads API
  phrasing_intents:
  - id: startCommercial
    intent: Run a commercial on a broadcaster's channel
    question: How do I start a 30-second commercial on a streamer's channel?
  phrasing_ops: 1
  slug: twitch-ads-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Retrieve Drops analytics
  name: Twitch Analytics API
  phrasing_intents:
  - id: getGameAnalytics
    intent: Get Drops analytics for a game
    question: How many viewers watched a game's Drops campaign?
  phrasing_ops: 1
  slug: twitch-analytics-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Retrieve Bits leaderboard and Cheermote information
  name: Twitch Bits API
  phrasing_intents:
  - id: getBitsLeaderboard
    intent: Get the Bits leaderboard
    question: Who is my top supporter in Bits this month?
  - id: getCheermotes
    intent: List Bits cheer emotes
    question: Which cheer emotes can viewers use to cheer Bits?
  phrasing_ops: 2
  slug: twitch-bits-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Manage custom channel point rewards and redemptions
  name: Twitch Channel Points API
  phrasing_intents:
  - id: getCustomRewards
    intent: List a broadcaster's channel points rewards
    question: What custom channel points rewards exist on my channel?
  - id: createCustomReward
    intent: Create a custom channel points reward
    question: How do I add a new reward that viewers can spend channel points on?
  phrasing_ops: 2
  slug: twitch-channel-points-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Manage channel information and editors
  name: Twitch Channels API
  phrasing_intents:
  - id: getChannelInformation
    intent: Get a broadcaster's channel information
    question: What is the title and game of a broadcaster's channel?
  - id: modifyChannelInformation
    intent: Update a broadcaster's channel settings
    question: How do I change the title of my stream?
  - id: getChannelEditors
    intent: List a broadcaster's channel editors
    question: Who has editor access to my channel?
  - id: getChannelFollowers
    intent: List a broadcaster's followers
    question: Who follows a particular broadcaster?
  phrasing_ops: 4
  slug: twitch-channels-api
- baseURL: https://api.igdb.com/v4
  baseurl_source: contract
  description: Game character data
  name: Twitch Characters API
  phrasing_intents:
  - id: queryCharacters
    intent: Search video game characters in IGDB
    question: Can I look up video game characters in the Internet Game Database?
  phrasing_ops: 1
  slug: twitch-characters-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Retrieve charity campaign information
  name: Twitch Charity API
  phrasing_intents:
  - id: getCharityCampaign
    intent: Get the broadcaster's active charity campaign
    question: What charity campaign is my channel running right now?
  phrasing_ops: 1
  slug: twitch-charity-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Manage chat settings, emotes, badges, and announcements
  name: Twitch Chat API
  phrasing_intents:
  - id: getChannelEmotes
    intent: List a channel's emotes
    question: Which emotes does a specific streamer have in their chat?
  - id: getGlobalEmotes
    intent: List global Twitch emotes
    question: What global emotes can anyone use in Twitch chat?
  - id: getEmoteSets
    intent: Get emotes for emote sets
    question: Can I fetch emotes for several emote sets at once?
  - id: getChannelChatBadges
    intent: List a channel's chat badges
    question: Which chat badges does a streamer have?
  - id: getGlobalChatBadges
    intent: List global Twitch chat badges
    question: What global chat badges does Twitch offer?
  - id: getChatSettings
    intent: Get a channel's chat settings
    question: What chat settings are enabled on a streamer's channel?
  - id: updateChatSettings
    intent: Update a channel's chat settings
    question: How do I turn on follower-only chat for a streamer?
  - id: sendChatAnnouncement
    intent: Send an announcement to a streamer's chat
    question: Can I post a colored announcement in a streamer's chat?
  phrasing_ops: 10
  slug: twitch-chat-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Create and retrieve clips
  name: Twitch Clips API
  phrasing_intents:
  - id: getClips
    intent: Get clips by broadcaster or game
    question: Can I get the highlights a streamer has already clipped?
  - id: createClip
    intent: Clip a highlight from a stream
    question: How do I create a clip from a broadcaster's live stream?
  phrasing_ops: 2
  slug: twitch-clips-api
- baseURL: https://api.igdb.com/v4
  baseurl_source: contract
  description: Game collections and franchises
  name: Twitch Collections API
  phrasing_intents:
  - id: queryCollections
    intent: Query game collections and series
    question: How do I find which collection a video game belongs to?
  - id: queryFranchises
    intent: Query game franchises
    question: Which franchises does a particular game belong to?
  phrasing_ops: 2
  slug: twitch-collections-api
- baseURL: https://api.igdb.com/v4
  baseurl_source: contract
  description: Game company data
  name: Twitch Companies API
  phrasing_intents:
  - id: queryCompanies
    intent: Look up game companies in IGDB
    question: Which game companies are listed in the IGDB database?
  - id: queryInvolvedCompanies
    intent: Find companies involved in a game's development
    question: Which companies were involved in developing or publishing a particular game?
  phrasing_ops: 2
  slug: twitch-companies-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Manage EventSub conduits and shards
  name: Twitch Conduits API
  phrasing_intents:
  - id: getConduits
    intent: List Conduits for a client ID
    question: Which conduits does my client ID have?
  - id: createConduit
    intent: Create a Conduit
    question: How do I create a new conduit for my app?
  - id: updateConduit
    intent: Change a Conduit's Shard Count
    question: Can I change how many shards a conduit has?
  - id: deleteConduit
    intent: Delete a Conduit
    question: How do I delete a conduit?
  - id: getConduitShards
    intent: List a Conduit's Shards
    question: What shards make up a conduit?
  - id: updateConduitShards
    intent: Update a Conduit's Shard Transport
    question: How do I change which shards a conduit uses for transport?
  phrasing_ops: 6
  slug: twitch-conduits-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Extension configuration service
  name: Twitch Configuration API
  phrasing_intents:
  - id: getExtensionConfigurationSegment
    intent: Get an extension's configuration segment
    question: How do I read a saved configuration segment from a broadcaster's extension?
  - id: setExtensionConfigurationSegment
    intent: Set an extension's configuration segment
    question: How do I save a new configuration segment for a broadcaster's extension?
  - id: setExtensionRequiredConfiguration
    intent: Mark an extension's required config as set
    question: How do I mark that a broadcaster has completed an extension's required configuration?
  phrasing_ops: 3
  slug: twitch-configuration-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Manage EventSub subscriptions
  name: Twitch EventSub API
  phrasing_intents:
  - id: getEventSubSubscriptions
    intent: List my EventSub subscriptions
    question: Which EventSub subscriptions do I have set up?
  - id: createEventSubSubscription
    intent: Subscribe to an EventSub event
    question: How do I get notified when a streamer goes live?
  - id: deleteEventSubSubscription
    intent: Delete an EventSub subscription
    question: How do I stop an EventSub subscription?
  phrasing_ops: 3
  slug: twitch-eventsub-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Analytics data for extensions
  name: Twitch Extension Analytics API
  phrasing_intents:
  - id: getExtensionAnalytics
    intent: Get extension analytics as a CSV report
    question: How many views and clicks did my extension get over a date range?
  phrasing_ops: 1
  slug: twitch-extension-analytics-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Manage and query extension information
  name: Twitch Extensions API
  phrasing_intents:
  - id: getExtensions
    intent: Get an extension's information
    question: How do I look up the details of an extension by its ID?
  - id: getReleasedExtensions
    intent: Get a released extension's details
    question: What information is available about a released extension?
  - id: getUserExtensions
    intent: List a broadcaster's installed extensions
    question: Which extensions has a broadcaster installed, including ones that aren't turned on?
  - id: getUserActiveExtensions
    intent: List a broadcaster's active extensions
    question: Which extensions are currently active on a broadcaster's channel?
  - id: updateUserExtensions
    intent: Update a broadcaster's active extensions
    question: How do I change which extensions are active on a broadcaster's channel?
  - id: sendExtensionChatMessage
    intent: Send a chat message from an extension
    question: How do I send a chat message from my extension to a broadcaster's channel?
  - id: getExtensionLiveChannels
    intent: List channels with an active extension
    question: Which channels are currently running a given extension?
  phrasing_ops: 7
  slug: twitch-extensions-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Analytics data for games
  name: Twitch Game Analytics API
  phrasing_intents:
  - id: getGameAnalytics
    intent: Get a game analytics report
    question: How many hours did a game's viewership watch over a date range?
  phrasing_ops: 1
  slug: twitch-game-analytics-api
- baseURL: https://api.igdb.com/v4
  baseurl_source: contract
  description: Game genre data
  name: Twitch Genres API
  phrasing_intents:
  - id: queryGenres
    intent: Query video game genres
    question: Can I search the IGDB game genre list with Apicalypse?
  phrasing_ops: 1
  slug: twitch-genres-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Retrieve creator goals
  name: Twitch Goals API
  phrasing_intents:
  - id: getCreatorGoals
    intent: List a broadcaster's active goals
    question: What active goals has a broadcaster set?
  phrasing_ops: 1
  slug: twitch-goals-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Retrieve Hype Train events
  name: Twitch Hype Train API
  phrasing_intents:
  - id: getHypeTrainEvents
    intent: Get a broadcaster's Hype Train event
    question: What is the most recent Hype Train event for a broadcaster?
  phrasing_ops: 1
  slug: twitch-hype-train-api
- baseURL: https://ingest.twitch.tv
  baseurl_source: contract
  conformant_ops: 1
  description: Ingest server information for broadcasting
  name: Twitch Ingest API
  phrasing_intents:
  - id: getIngests
    intent: Get ingest servers for live broadcasting
    question: Which ingest servers can I send my live stream to?
  phrasing_ops: 1
  slug: twitch-ingest-api
- baseURL: https://api.igdb.com/v4
  baseurl_source: contract
  description: Screenshots, artwork, and videos
  name: Twitch Media API
  phrasing_intents:
  - id: queryScreenshots
    intent: Query game screenshots
    question: How do I look up game screenshots in IGDB using an Apicalypse query?
  - id: queryArtworks
    intent: Query game artworks
    question: How do I search for game artwork in IGDB with an Apicalypse query?
  - id: queryGameVideos
    intent: Query game video references
    question: How do I find video references for a game in IGDB using Apicalypse?
  - id: queryCovers
    intent: Query game cover art
    question: How do I look up game cover art in IGDB with an Apicalypse query?
  phrasing_ops: 4
  slug: twitch-media-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Manage channel moderation including bans, blocks, and AutoMod
  name: Twitch Moderation API
  phrasing_intents:
  - id: getBannedUsers
    intent: List users banned or timed out
    question: Who has been banned or timed out from my stream?
  - id: banUser
    intent: Ban a chat user or time out a user
    question: How do I ban someone from a streamer's chat?
  - id: unbanUser
    intent: Remove a ban or timeout
    question: How do I lift a ban I placed on a viewer?
  - id: getModerators
    intent: List a channel's moderators
    question: Who are the moderators on my channel?
  - id: addChannelModerator
    intent: Add a moderator to a channel
    question: How do I make a trusted viewer a moderator?
  - id: removeChannelModerator
    intent: Remove a moderator from a channel
    question: How do I take away moderator status from a user?
  - id: manageAutoModHeldMessage
    intent: Allow or deny a message held by AutoMod
    question: Can I release a message AutoMod held?
  phrasing_ops: 7
  slug: twitch-moderation-api
- baseURL: https://api.igdb.com/v4
  baseurl_source: contract
  description: Gaming platform data
  name: Twitch Platforms API
  phrasing_intents:
  - id: queryPlatforms
    intent: Query IGDB gaming platforms
    question: Which gaming platforms does IGDB have on record?
  phrasing_ops: 1
  slug: twitch-platforms-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Create and manage channel polls
  name: Twitch Polls API
  phrasing_intents:
  - id: getPolls
    intent: List polls in a channel
    question: What polls have been run in my channel?
  - id: createPoll
    intent: Create a poll in a channel
    question: How do I ask my viewers to vote on a choice in a poll?
  - id: endPoll
    intent: End an active poll
    question: How do I close a poll that's still live?
  phrasing_ops: 3
  slug: twitch-polls-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Create and manage channel predictions
  name: Twitch Predictions API
  phrasing_intents:
  - id: getPredictions
    intent: List a broadcaster's predictions
    question: What predictions are open on a broadcaster's channel?
  - id: createPrediction
    intent: Create a prediction on a channel
    question: How do I let my viewers predict the outcome of an event on my channel?
  phrasing_ops: 2
  slug: twitch-predictions-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Extension PubSub messaging
  name: Twitch Pubsub API
  phrasing_intents:
  - id: sendExtensionPubSubMessage
    intent: Send a PubSub message to channels
    question: How do I broadcast a message to every channel my extension is installed on?
  phrasing_ops: 1
  slug: twitch-pubsub-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Start and cancel raids
  name: Twitch Raids API
  phrasing_intents:
  - id: startRaid
    intent: Raid another channel
    question: How do I send my viewers to another streamer's channel?
  - id: cancelRaid
    intent: Cancel a pending raid
    question: Can I stop a raid I started but haven't sent yet?
  phrasing_ops: 2
  slug: twitch-raids-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Manage channel stream schedules
  name: Twitch Schedule API
  phrasing_intents:
  - id: getChannelStreamSchedule
    intent: Get a broadcaster's stream schedule
    question: What days and times does my stream go live?
  - id: updateChannelStreamSchedule
    intent: Update a broadcaster's stream schedule settings
    question: How do I turn on vacation mode for my stream schedule?
  phrasing_ops: 2
  slug: twitch-schedule-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Retrieve stream information and markers
  name: Twitch Streams API
  phrasing_intents:
  - id: getStreams
    intent: List live streams
    question: Which live streams are currently on?
  - id: getFollowedStreams
    intent: List streams of followed channels
    question: Which live streams are the channels I follow currently broadcasting?
  - id: getStreamMarkers
    intent: List markers in a stream
    question: Where are the markers in a streamer's recent stream?
  - id: createStreamMarker
    intent: Mark a spot in a stream
    question: How do I mark a moment in my stream?
  - id: getStreamKey
    intent: Get a broadcaster's stream key
    question: What is my stream key?
  - id: getStreamTags
    intent: List stream tags for a broadcaster
    question: What tags are set on a broadcaster's stream?
  phrasing_ops: 6
  slug: twitch-streams-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Retrieve subscription information
  name: Twitch Subscriptions API
  phrasing_intents:
  - id: getBroadcasterSubscriptions
    intent: List subscribers to a broadcaster
    question: Who is subscribed to my channel?
  phrasing_ops: 1
  slug: twitch-subscriptions-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Retrieve team information
  name: Twitch Teams API
  phrasing_intents:
  - id: getTeams
    intent: Get a team by name or ID
    question: How do I look up a team by its name?
  - id: getChannelTeams
    intent: List the teams a broadcaster belongs to
    question: Which teams is a particular streamer a member of?
  phrasing_ops: 2
  slug: twitch-teams-api
- baseURL: https://api.igdb.com/v4
  baseurl_source: contract
  description: Game theme data
  name: Twitch Themes API
  phrasing_intents:
  - id: queryThemes
    intent: Get game themes with a query
    question: How do I fetch video game themes for my Twitch app?
  phrasing_ops: 1
  slug: twitch-themes-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Extension Bits transactions
  name: Twitch Transactions API
  phrasing_intents:
  - id: getExtensionTransactions
    intent: List an extension's Bits transactions
    question: Which Bits purchases has my extension received?
  - id: getExtensionBitsProducts
    intent: List an extension's Bits products
    question: What Bits products has my extension registered?
  - id: updateExtensionBitsProduct
    intent: Add or update a Bits product
    question: How do I register a new Bits product for my extension?
  phrasing_ops: 3
  slug: twitch-transactions-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Manage user information and blocks
  name: Twitch Users API
  phrasing_intents:
  - id: getUsers
    intent: Look up Twitch users by login or ID
    question: How do I get a broadcaster's user ID from their login name?
  - id: updateUser
    intent: Update my own Twitch user profile
    question: How do I change the bio on my Twitch channel?
  - id: getUserBlockList
    intent: List users I have blocked
    question: Who has the broadcaster blocked?
  - id: blockUser
    intent: Block a user who harasses my stream
    question: How do I block a viewer who is spamming my chat?
  - id: unblockUser
    intent: Unblock a previously blocked user
    question: How do I let someone back on my stream after blocking them?
  phrasing_ops: 5
  slug: twitch-users-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Manage and retrieve videos
  name: Twitch Videos API
  phrasing_intents:
  - id: getVideos
    intent: Get a streamer's published videos
    question: How do I get a streamer's past highlights videos?
  - id: deleteVideos
    intent: Delete a published video
    question: How do I delete a highlight video I uploaded by mistake?
  phrasing_ops: 2
  slug: twitch-videos-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Send whisper messages
  name: Twitch Whispers API
  phrasing_intents:
  - id: sendWhisper
    intent: Send a whisper to a user
    question: How do I send a private message to a Twitch user?
  phrasing_ops: 1
  slug: twitch-whispers-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Manage Drops entitlements and fulfillment
  name: Twitch Entitlements API
  phrasing_intents:
  - id: getDropsEntitlements
    intent: List drops entitlements for a game
    question: Which drops rewards have been granted to players of my game?
  - id: updateDropsEntitlements
    intent: Mark drops entitlements as fulfilled
    question: How do I mark a player's drops reward as delivered?
  phrasing_ops: 2
  slug: twitch-entitlements-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Retrieve game/category information
  name: Twitch Games API
  phrasing_intents:
  - id: getGames
    intent: Look up games by name or IGDB ID
    question: How do I get the Twitch game ID for a game by its name?
  - id: queryGames
    intent: Search the games catalog with a custom query
    question: Can I search Twitch's game catalog with my own Apicalypse query?
  - id: getTopGames
    intent: List the most-watched games
    question: Which games are currently the most-watched on Twitch?
  - id: countGames
    intent: Count games matching a query
    question: Can I get just the number of games that match my query?
  - id: queryReleaseDates
    intent: Look up game release dates by platform and region
    question: Which platforms and regions is a game releasing on, and when?
  phrasing_ops: 5
  slug: twitch-games-api
- baseURL: https://api.twitch.tv/helix
  baseurl_source: declared
  description: Search for channels and categories
  name: Twitch Search API
  phrasing_intents:
  - id: searchCategories
    intent: Search games and categories by keyword
    question: Which games or categories match a search term?
  - id: searchChannels
    intent: Search live and VOD channels by keyword
    question: How do I find a live stream by keyword?
  - id: multiSearch
    intent: Search several IGDB resources at once
    question: Can I search several IGDB game database resources in a single request?
  phrasing_ops: 3
  slug: twitch-search-api
artifact_total: 179
asyncapis:
- description: EventSub is Twitch's event-driven subscription service for receiving real-time notifications about events on Twitch. Supports webhook, WebSocket, and conduit transport methods. Subscribe to events suc
  name: Twitch EventSub
  slug: twitch-eventsub-asyncapi
- description: ''
  name: Twitch Webhooks
  slug: twitch-webhooks
collections:
- collection_type: open
  name: Twitch Drops Ads API
  slug: open-twitch-ads-api
- collection_type: open
  name: Twitch Drops Ads Analytics API
  slug: open-twitch-analytics-api
- collection_type: open
  name: Twitch Drops Ads Bits API
  slug: open-twitch-bits-api
- collection_type: open
  name: Twitch Drops Ads Channel Points API
  slug: open-twitch-channel-points-api
- collection_type: open
  name: Twitch Drops Ads Channels API
  slug: open-twitch-channels-api
- collection_type: open
  name: Twitch Drops Ads Characters API
  slug: open-twitch-characters-api
- collection_type: open
  name: Twitch Drops Ads Charity API
  slug: open-twitch-charity-api
- collection_type: open
  name: Twitch Drops Ads Chat API
  slug: open-twitch-chat-api
- collection_type: open
  name: Twitch Drops Ads Clips API
  slug: open-twitch-clips-api
- collection_type: open
  name: Twitch Drops Ads Collections API
  slug: open-twitch-collections-api
- collection_type: open
  name: Twitch Drops Ads Companies API
  slug: open-twitch-companies-api
- collection_type: open
  name: Twitch Drops Ads Conduits API
  slug: open-twitch-conduits-api
- collection_type: open
  name: Twitch Drops Ads Configuration API
  slug: open-twitch-configuration-api
- collection_type: open
  name: Twitch Drops API
  slug: open-twitch-drops
- collection_type: open
  name: Twitch Drops Ads Entitlements API
  slug: open-twitch-entitlements-api
- collection_type: open
  name: Twitch Drops Ads EventSub API
  slug: open-twitch-eventsub-api
- collection_type: open
  name: Twitch Drops Ads Extension Analytics API
  slug: open-twitch-extension-analytics-api
- collection_type: open
  name: Twitch Drops Ads Extensions API
  slug: open-twitch-extensions-api
- collection_type: open
  name: Twitch Extensions API
  slug: open-twitch-extensions
- collection_type: open
  name: Twitch Drops Ads Game Analytics API
  slug: open-twitch-game-analytics-api
- collection_type: open
  name: Twitch Drops Ads Games API
  slug: open-twitch-games-api
- collection_type: open
  name: Twitch Drops Ads Genres API
  slug: open-twitch-genres-api
- collection_type: open
  name: Twitch Drops Ads Goals API
  slug: open-twitch-goals-api
- collection_type: open
  name: Twitch Helix API
  slug: open-twitch-helix
- collection_type: open
  name: Twitch Drops Ads Hype Train API
  slug: open-twitch-hype-train-api
- collection_type: open
  name: Twitch IGDB API
  slug: open-twitch-igdb
- collection_type: open
  name: Twitch Drops Ads Ingest API
  slug: open-twitch-ingest-api
- collection_type: open
  name: Twitch Insights and Analytics API
  slug: open-twitch-insights-analytics
- collection_type: open
  name: Twitch Drops Ads Media API
  slug: open-twitch-media-api
- collection_type: open
  name: Twitch Drops Ads Moderation API
  slug: open-twitch-moderation-api
- collection_type: open
  name: Twitch Drops Ads Platforms API
  slug: open-twitch-platforms-api
- collection_type: open
  name: Twitch Drops Ads Polls API
  slug: open-twitch-polls-api
- collection_type: open
  name: Twitch Drops Ads Predictions API
  slug: open-twitch-predictions-api
- collection_type: open
  name: Twitch Drops Ads Pubsub API
  slug: open-twitch-pubsub-api
- collection_type: open
  name: Twitch Drops Ads Raids API
  slug: open-twitch-raids-api
- collection_type: open
  name: Twitch Drops Ads Schedule API
  slug: open-twitch-schedule-api
- collection_type: open
  name: Twitch Drops Ads Search API
  slug: open-twitch-search-api
- collection_type: open
  name: Twitch Drops Ads Streams API
  slug: open-twitch-streams-api
- collection_type: open
  name: Twitch Drops Ads Subscriptions API
  slug: open-twitch-subscriptions-api
- collection_type: open
  name: Twitch Drops Ads Teams API
  slug: open-twitch-teams-api
- collection_type: open
  name: Twitch Drops Ads Themes API
  slug: open-twitch-themes-api
- collection_type: open
  name: Twitch Drops Ads Transactions API
  slug: open-twitch-transactions-api
- collection_type: open
  name: Twitch Drops Ads Users API
  slug: open-twitch-users-api
- collection_type: open
  name: Twitch Video Broadcast API
  slug: open-twitch-video-broadcast
- collection_type: open
  name: Twitch Drops Ads Videos API
  slug: open-twitch-videos-api
- collection_type: open
  name: Twitch Drops Ads Whispers API
  slug: open-twitch-whispers-api
common:
- group: design
  href: https://artifacts.apis.io/twitch/rules/twitch-rules.yml
  title: ''
  type: Spectral
  url: rules/twitch-rules.yml
- group: design
  href: https://artifacts.apis.io/twitch/rules/twitch-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/twitch-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/twitch/rules/twitch-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/twitch-asyncapi-spectral-rules.yml
- group: agent
  href: https://artifacts.apis.io/twitch/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/twitch/asyncapi/twitch-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/twitch-webhooks.yml
- group: design
  href: https://artifacts.apis.io/twitch/data-model/twitch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/twitch-data-model.yml
- group: build
  href: https://artifacts.apis.io/twitch/cli/twitch-cli.yml
  title: ''
  type: CLI
  url: cli/twitch-cli.yml
- group: operate
  href: https://artifacts.apis.io/twitch/changelog/twitch-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/twitch-changelog.yml
- group: design
  href: https://artifacts.apis.io/twitch/errors/twitch-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/twitch-problem-types.yml
- group: design
  href: https://artifacts.apis.io/twitch/conformance/twitch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/twitch-conformance.yml
- group: other
  href: https://artifacts.apis.io/twitch/overlays/twitch-ads-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/twitch-ads-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/twitch/llms/twitch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/twitch-llms.txt
- group: other
  href: https://artifacts.apis.io/twitch/hosts/twitch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/twitch-hosts.yml
- group: build
  href: https://artifacts.apis.io/twitch/integrations/twitch-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/twitch-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/twitch/vendors/twitch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/twitch-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.twitch.tv/p/security/
- group: company
  title: ''
  type: Newsroom
  url: https://www.twitch.tv/p/about/news/
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.twitch.tv/docs/game-engine-plugins/unity-guide
- group: commercial
  href: https://artifacts.apis.io/twitch/plans/twitch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/twitch-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/twitch/rate-limits/twitch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/twitch-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/twitch/finops/twitch-finops.yml
  title: ''
  type: FinOps
  url: finops/twitch-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.twitch.tv/
- group: other
  href: https://artifacts.apis.io/twitch/capabilities/twitch-capability-edges.yml
  title: Twitch Business Capability Map
  type: CapabilityMap
  url: capabilities/twitch-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/twitch/agentic-access/twitch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/twitch-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/twitch/security/twitch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/twitch-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/twitch/authentication/twitch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/twitch-authentication.yml
- group: auth
  href: https://artifacts.apis.io/twitch/scopes/twitch-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/twitch-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/twitch-tv
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.twitch.tv/
- group: start
  title: ''
  type: Console
  url: https://dev.twitch.tv/console
- group: company
  title: ''
  type: Blog
  url: https://blog.twitch.tv/en/tags/developers/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/twitchdev
- group: build
  title: ''
  type: Extensions
  url: https://dev.twitch.tv/docs/extensions
- group: build
  title: ''
  type: CLI Tools
  url: https://dev.twitch.tv/docs/cli
- group: operate
  title: ''
  type: Support
  url: https://dev.twitch.tv/support/
- group: operate
  title: ''
  type: Forums
  url: https://discuss.dev.twitch.com/
- group: other
  title: ''
  type: Feedback
  url: https://twitch.uservoice.com/forums/310213-developers
- group: operate
  title: ''
  type: Community Resources
  url: https://dev.twitch.tv/code/
- group: other
  title: ''
  type: Products
  url: https://dev.twitch.tv/products/
- group: operate
  title: ''
  type: ChangeLog
  url: https://dev.twitch.tv/docs/change-log/
- group: auth
  title: ''
  type: Authentication
  url: https://dev.twitch.tv/docs/authentication
- group: other
  title: ''
  type: Mobile Deep Links
  url: https://dev.twitch.tv/docs/mobile-deeplinks/
- group: build
  title: ''
  type: Game Engine Plugins
  url: https://dev.twitch.tv/docs/game-engine-plugins/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.twitch.tv/p/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.twitch.tv/p/legal/privacy-notice/
- group: design
  href: https://artifacts.apis.io/twitch/json-ld/twitch-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/twitch-context.jsonld
- group: docs
  href: https://artifacts.apis.io/twitch/json-schema/twitch-stream-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/twitch-stream-schema.json
- group: docs
  href: https://artifacts.apis.io/twitch/json-schema/twitch-user-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/twitch-user-schema.json
- group: docs
  href: https://artifacts.apis.io/twitch/json-schema/twitch-channel-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/twitch-channel-schema.json
- group: docs
  href: https://artifacts.apis.io/twitch/json-schema/twitch-clip-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/twitch-clip-schema.json
- group: docs
  href: https://artifacts.apis.io/twitch/json-schema/twitch-subscription-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/twitch-subscription-schema.json
- group: docs
  href: https://artifacts.apis.io/twitch/json-schema/twitch-video-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/twitch-video-schema.json
- group: design
  href: https://artifacts.apis.io/twitch/json-structure/twitch-stream-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/twitch-stream-structure.json
- group: design
  href: https://artifacts.apis.io/twitch/json-structure/twitch-channel-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/twitch-channel-structure.json
- group: design
  href: https://artifacts.apis.io/twitch/json-structure/twitch-user-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/twitch-user-structure.json
- group: design
  href: https://artifacts.apis.io/twitch/vocabulary/twitch-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/twitch-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/twitch/rules/twitch-rules.yml
  title: ''
  type: SpectralRules
  url: rules/twitch-rules.yml
created: '2024'
description: Twitch is a live streaming platform where millions of people gather daily to watch, chat, and create entertainment. It supports gaming, music, talk shows, sports, and various community events, offering tools for creators, advertisers, and developers to build and engage audiences worldwide.
examples:
- key_count: 2
  name: Twitch Create Clip Example
  slug: twitch-create-clip-example
- key_count: 2
  name: Twitch Get Clips Example
  slug: twitch-get-clips-example
- key_count: 2
  name: Twitch Get Streams Example
  slug: twitch-get-streams-example
- key_count: 2
  name: Twitch Get Users Example
  slug: twitch-get-users-example
- key_count: 2
  name: Twitch Search Channels Example
  slug: twitch-search-channels-example
finops:
- has_sources: true
  method: generated
  name: Twitch Finops
  primary_unit: ''
  service_category: Streaming Developer API
  slug: twitch-finops
  template: false
image: https://www.twitch.tv/favicon.ico
json_schemas:
- name: ActiveExtensions
  property_count: 3
  slug: twitch-active-extensions
- name: Artwork
  property_count: 6
  slug: twitch-artwork
- name: BanResponse
  property_count: 5
  slug: twitch-ban-response
- name: BannedUser
  property_count: 9
  slug: twitch-banned-user
- name: BitsLeaderboardEntry
  property_count: 5
  slug: twitch-bits-leaderboard-entry
- name: BitsProductInput
  property_count: 6
  slug: twitch-bits-product-input
- name: BitsProduct
  property_count: 6
  slug: twitch-bits-product
- name: BlockedUser
  property_count: 3
  slug: twitch-blocked-user
- name: ChannelEditor
  property_count: 3
  slug: twitch-channel-editor
- name: Twitch Channel
  property_count: 11
  slug: twitch-channel
- name: ChannelSearchResult
  property_count: 11
  slug: twitch-channel-search-result
- name: Character
  property_count: 11
  slug: twitch-character
- name: CharityCampaign
  property_count: 10
  slug: twitch-charity-campaign
- name: ChatBadgeSet
  property_count: 2
  slug: twitch-chat-badge-set
- name: ChatSettings
  property_count: 11
  slug: twitch-chat-settings
- name: ChatSettingsUpdate
  property_count: 9
  slug: twitch-chat-settings-update
- name: Chatter
  property_count: 3
  slug: twitch-chatter
- name: Cheermote
  property_count: 6
  slug: twitch-cheermote
- name: Twitch Clip
  property_count: 16
  slug: twitch-clip
- name: Collection
  property_count: 7
  slug: twitch-collection
- name: Commercial
  property_count: 3
  slug: twitch-commercial
- name: Company
  property_count: 13
  slug: twitch-company
- name: Conduit
  property_count: 2
  slug: twitch-conduit
- name: ConduitShard
  property_count: 3
  slug: twitch-conduit-shard
- name: Cover
  property_count: 6
  slug: twitch-cover
- name: CreatorGoal
  property_count: 9
  slug: twitch-creator-goal
- name: CustomRewardInput
  property_count: 13
  slug: twitch-custom-reward-input
- name: CustomReward
  property_count: 19
  slug: twitch-custom-reward
- name: DropsEntitlement
  property_count: 7
  slug: twitch-drops-entitlement
- name: Emote
  property_count: 9
  slug: twitch-emote
- name: EventSubSubscriptionInput
  property_count: 4
  slug: twitch-event-sub-subscription-input
- name: EventSubSubscription
  property_count: 8
  slug: twitch-event-sub-subscription
- name: ExtensionAnalyticsReport
  property_count: 4
  slug: twitch-extension-analytics-report
- name: ExtensionConfigurationSegment
  property_count: 4
  slug: twitch-extension-configuration-segment
- name: Extension
  property_count: 21
  slug: twitch-extension
- name: ExtensionTransaction
  property_count: 10
  slug: twitch-extension-transaction
- name: Follower
  property_count: 4
  slug: twitch-follower
- name: Franchise
  property_count: 7
  slug: twitch-franchise
- name: Game_2
  property_count: 28
  slug: twitch-game-2
- name: GameAnalyticsReport
  property_count: 4
  slug: twitch-game-analytics-report
- name: Game
  property_count: 4
  slug: twitch-game
- name: GameVideo
  property_count: 4
  slug: twitch-game-video
- name: Genre
  property_count: 6
  slug: twitch-genre
- name: HypeTrainEvent
  property_count: 5
  slug: twitch-hype-train-event
- name: IngestServer
  property_count: 7
  slug: twitch-ingest-server
- name: InstalledExtension
  property_count: 5
  slug: twitch-installed-extension
- name: InvolvedCompany
  property_count: 9
  slug: twitch-involved-company
- name: Moderator
  property_count: 3
  slug: twitch-moderator
- name: Pagination
  property_count: 1
  slug: twitch-pagination
- name: Platform
  property_count: 13
  slug: twitch-platform
- name: PollInput
  property_count: 6
  slug: twitch-poll-input
- name: Poll
  property_count: 14
  slug: twitch-poll
- name: PredictionInput
  property_count: 4
  slug: twitch-prediction-input
- name: Prediction
  property_count: 12
  slug: twitch-prediction
- name: ReleaseDate
  property_count: 9
  slug: twitch-release-date
- name: Screenshot
  property_count: 6
  slug: twitch-screenshot
- name: StreamMarkerGroup
  property_count: 4
  slug: twitch-stream-marker-group
- name: StreamMarker
  property_count: 4
  slug: twitch-stream-marker
- name: StreamSchedule
  property_count: 5
  slug: twitch-stream-schedule
- name: Twitch Stream
  property_count: 14
  slug: twitch-stream
- name: StreamTag
  property_count: 4
  slug: twitch-stream-tag
- name: Twitch Subscription
  property_count: 12
  slug: twitch-subscription
- name: Team
  property_count: 10
  slug: twitch-team
- name: Theme
  property_count: 6
  slug: twitch-theme
- name: Twitch User
  property_count: 10
  slug: twitch-user
- name: Twitch Video
  property_count: 17
  slug: twitch-video
json_structures:
- name: Twitch Channel Structure
  property_count: 11
  slug: twitch-channel-structure
- name: Twitch Stream Structure
  property_count: 14
  slug: twitch-stream-structure
- name: Twitch User Structure
  property_count: 11
  slug: twitch-user-structure
jsonld:
- class_count: 0
  name: Twitch Context
  property_count: 11
  slug: twitch-context
layout: provider
modified: '2026-05-19'
name: Twitch
nav: Providers
network: true
overview: 'Twitch publishes 6 API contracts, indexed on the [APIs.io](https://apis.io/) network as 43 APIs, including EventSub, Ads API, Analytics API, and 40 more. Tagged areas include Entertainment, Gaming, Live Streaming, Streaming, and Video.


  The Twitch catalog on APIs.io includes 2 event-driven AsyncAPI specifications, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Twitch''s developer surface includes CLI, changelog, getting-started guide, authentication, developer console, engineering blog, GitHub presence, and 50 more developer resources.'
plans:
- name: Twitch Plans Pricing
  plan_count: 1
  slug: twitch-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 4
  name: Twitch Rate Limits
  slug: twitch-rate-limits
rules:
- authorship: generated
  effective_rule_count: 34
  extends:
  - spectral:asyncapi
  name: Twitch — asyncapi rules
  rule_count: 7
  severity_counts:
    error: 1
    hint: 0
    info: 0
    warn: 6
  slug: twitch-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Twitch — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: twitch-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 51
  extends:
  - spectral:oas
  name: Twitch API Rules
  rule_count: 10
  severity_counts:
    error: 2
    hint: 4
    info: 0
    warn: 4
  slug: twitch-rules
scopes:
- name: Twitch Scopes
  scope_count: 42
  slug: twitch-scopes
  summary_line: 42 scopes · clientCredentials/authorizationCode
score:
  band: strong
  composite: 55.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.02
      facet: regulatory
      mean: 15.1
      score: 35.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 53.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.71
  coverage:
    artifact_dirs: 40
    catalog_earned: 71.0
    catalog_earned_first_party: 0.0
    catalog_gap: 44.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 21.3
    contract_governance: 31.8
    contract_quality: 67.8
    developer_ergonomics: 73.8
    discoverability: 80.4
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 40
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/twitch/twitch-2026-06-20T195857.png
security:
- kind: authentication
  name: Twitch Authentication
  slug: twitch-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Twitch Domain Security
  slug: twitch-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: twitch-get-stream-and-key
  slug: twitch-get-stream-and-key
  url: https://artifacts.apis.io/twitch/skills/twitch-get-stream-and-key.md
- name: twitch-manage-eventsub-subscription
  slug: twitch-manage-eventsub-subscription
  url: https://artifacts.apis.io/twitch/skills/twitch-manage-eventsub-subscription.md
- name: twitch-manage-user-extensions
  slug: twitch-manage-user-extensions
  url: https://artifacts.apis.io/twitch/skills/twitch-manage-user-extensions.md
slug: twitch
tags:
- Entertainment
- Gaming
- Live Streaming
- Streaming
- Video
- Twitch
- Real-Time
website: https://www.twitch.tv/
---
