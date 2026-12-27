---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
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
    openapi_examples: verified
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
  score: 34.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 64
  human_in_the_loop: 2
  name: StreamElements Agentic Access
  operation_count: 137
  slug: streamelements-agentic-access
  summary_line: 137 operations · 64 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.streamelements.com/kappa/v2
  baseurl_source: declared
  description: Endpoints to interract with activities collected by StreamElements
  name: StreamElements Activities API
  phrasing_intents:
  - id: /:channel
    intent: List a channel's activities
    question: What cheers, tips and raids happened on my channel last month?
  - id: /:channel/top
    intent: Rank a channel's top activities
    question: Who are my channel's top cheerers and tip-earners over the last week?
  - id: /:channel/:activityId
    intent: Get a channel activity
    question: Can I look up the details of one activity on my channel?
  - id: /:channel/:activityId1
    intent: Update a channel activity
    question: Can I edit an activity record on my channel?
  - id: /:channel/:activityId/replay
    intent: Replay a channel activity
    question: Can I replay an activity on my channel?
  phrasing_ops: 5
  slug: streamelements-activities-api
- baseURL: https://api.streamelements.com/kappa/v2
  baseurl_source: declared
  description: Endpoints to manage StreamElements chat bot
  name: StreamElements Bot API
  phrasing_intents:
  - id: Get/:channel
    intent: List a channel's custom commands
    question: What custom chat commands have I set up for my channel?
  - id: /:channel/public
    intent: List a channel's public commands
    question: Which of my custom commands are visible to viewers?
  - id: /:channel/default
    intent: List default commands in a language
    question: What default commands come with the bot in English?
  - id: Get/:channel1234
    intent: Get bot info for a channel
    question: What bot info is stored for my channel?
  - id: /:channel/join
    intent: Join the bot to a channel
    question: How do I get the bot to join my channel?
  - id: /:channel/part
    intent: Leave the bot from a channel
    question: How do I make the bot leave a channel?
  - id: /:channel/mute
    intent: Mute the bot on a channel
    question: Can I mute the bot so it stops talking in my channel?
  - id: /:channel/unmute
    intent: Unmute the bot on a channel
    question: How do I unmute the bot on a channel?
  phrasing_ops: 14
  slug: streamelements-bot-api
- baseURL: https://api.streamelements.com/kappa/v2
  baseurl_source: declared
  description: Endpoints to get channel data
  name: StreamElements Channels API
  phrasing_intents:
  - id: /me
    intent: Get the channel linked to my JWT token
    question: Which channel is linked to the JWT token I'm using?
  - id: Get/:channel12345
    intent: Look up a channel by name or ID
    question: How do I look up a channel by its name instead of its ID?
  - id: /:channel/details
    intent: Get a channel's details by channel ID
    question: What details are stored for a channel when I have its channel ID?
  - id: /:channel/emotes
    intent: List emotes usable on a channel
    question: Which emotes can be used on my channel?
  - id: /:channel/socket
    intent: Open a socket connection for a channel
    question: How do I get a realtime socket connection for my channel?
  - id: /:channelId/accesstoken
    intent: Delete a channel's access token
    question: How do I remove the access token for a channel?
  phrasing_ops: 6
  slug: streamelements-channels-api
- baseURL: https://api.streamelements.com/kappa/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Endpoint to get chat statistics
  name: StreamElements Chatstats API
  phrasing_intents:
  - id: /
    intent: List global chat stats across all channels
    question: What are the global chat stats across all of StreamElements, not just one channel?
  - id: /search
    intent: Search chat stats by channel name
    question: How do I find chat stats for a channel by its name?
  - id: /:username
    intent: Get chat stats for a channel
    question: How do I get the chat stats for one streamer's channel?
  - id: /:username/epm
    intent: Get emotes per minute for a channel
    question: How many emotes does a streamer send per minute?
  - id: /:username/stats
    intent: Get extended stats for a channel
    question: What extended chat metrics does a channel have?
  - id: /:username/:category/:item
    intent: Get a chat stats detail by category and item
    question: How do I look up a specific chat stats detail by category and item?
  phrasing_ops: 6
  slug: streamelements-chatstats-api
- baseURL: https://api.streamelements.com/kappa/v2
  baseurl_source: declared
  description: Bot commands management
  name: StreamElements Commands API
  phrasing_intents:
  - id: Get/:channel
    intent: List a channel's custom commands
    question: What custom commands have I set up for my channel?
  - id: Post/:channel
    intent: Create a chat command
    question: How do I add a new chat command to a channel?
  - id: /:channel/public
    intent: List a channel's public commands
    question: Which of my commands are visible to viewers?
  - id: /:channel/default
    intent: List default commands in a language
    question: What default commands does my channel have in English?
  - id: /:channel/default/:commandId
    intent: Update a default command
    question: How do I change a default command on my channel?
  - id: /:channel/:commandId
    intent: Get a custom command's details
    question: What are the settings of one custom command?
  - id: Put/:channel/:commandId
    intent: Update a chat command's settings
    question: How do I change the cooldown or access level of a command?
  - id: /:channel/:commandId1
    intent: Delete a custom command
    question: How do I remove a custom command from my bot?
  phrasing_ops: 8
  slug: streamelements-commands-api
- baseURL: https://api.streamelements.com/kappa/v2
  baseurl_source: declared
  description: Endpoints to interract with contests
  name: StreamElements Contests API
  phrasing_intents:
  - id: /:channel/:contestId
    intent: Get one contest
    question: How do I look up a single contest by its ID?
  - id: Get/:channel/:contestId/bet
    intent: List bets on a contest
    question: Who has bet on a particular contest?
  - id: /:channel/:contestId/start
    intent: Start a contest
    question: How do I start a contest so people can bet?
  - id: /:channel/:contestId/winner
    intent: Draw a contest winner
    question: How do I draw a winner for a contest?
  - id: /:channel/:contestId/refund
    intent: Refund participants in a contest
    question: How do I refund everyone who bet on a contest?
  - id: /:channel/:contestId/close
    intent: Close a contest
    question: How do I close a contest so no more bets can be placed?
  - id: Get/:channel123456
    intent: List a channel's contests
    question: What contests are running on my channel?
  - id: Post/:channel12
    intent: Create a contest
    question: How do I create a new contest on my channel?
  phrasing_ops: 9
  slug: streamelements-contests-api
- baseURL: https://api.streamelements.com/kappa/v2
  baseurl_source: declared
  description: Bot spam filters management
  name: StreamElements Filters API
  phrasing_intents:
  - id: /banphrases/search
    intent: Look up a banned phrase by its ID
    question: How do I look up the details of a single banned phrase?
  - id: Get/:channel123
    intent: List a channel's filters
    question: What filters are set up on my channel?
  - id: Put/:channel
    intent: Update a channel's filter settings
    question: How do I change the filter settings of a channel?
  - id: /:channel/banphrases
    intent: Create a new banned phrases group
    question: How do I add a new group of banned phrases to my channel?
  - id: /:channel/test
    intent: Test a message against channel filters
    question: How can I check whether a chat message would be caught by my filters?
  - id: /:channel/banphrases/:groupId
    intent: Update a banned phrases group
    question: How do I edit an existing banned phrases group?
  - id: Delete/:channel/banphrases/:groupId
    intent: Delete a banned phrase group
    question: How do I remove a banned phrase group?
  - id: /:channel/:filter
    intent: Start a contest on a channel
    question: How do I start a contest on my channel?
  phrasing_ops: 8
  slug: streamelements-filters-api
- baseURL: https://api.streamelements.com/kappa/v2
  baseurl_source: declared
  description: 'This endpoint is available only in the API version 3. Make sure to use the v3 base URL: https://api.streamelements.com/kappa/v3.'
  name: StreamElements Giveaways API
  phrasing_intents:
  - id: /:channel/:giveawayId
    intent: Get a giveaway's details
    question: How do I see the details of a giveaway I created?
  - id: /:channel/:giveawayId/joined
    intent: List users who joined a giveaway
    question: Who has entered a particular giveaway?
  - id: /:channel/:giveawayId/start
    intent: Start a giveaway
    question: How do I start a giveaway that is still in draft?
  - id: /:channel/:giveawayId/winner
    intent: Draw a giveaway winner
    question: How do I pick a winner from a giveaway?
  - id: /:channel/:giveawayId/complete
    intent: Mark a giveaway as complete
    question: How do I close out a giveaway once the winner is drawn?
  - id: /:channel/:giveawayId/reopen
    intent: Reopen a giveaway
    question: Can I reopen a giveaway that was already closed?
  - id: /:channel/:giveawayId/refund
    intent: Refund a giveaway
    question: How do I refund a giveaway that was canceled?
  - id: /:channel/:giveawayId/close
    intent: Close a giveaway
    question: How do I close a giveaway early?
  phrasing_ops: 11
  slug: streamelements-giveaways-api
- baseURL: https://api.streamelements.com/kappa/v2
  baseurl_source: declared
  description: Endpoints to manage loyalty settings
  name: StreamElements Loyalties API
  phrasing_intents:
  - id: Get/:channel12345678
    intent: Get a channel's loyalty settings
    question: What are the current loyalty settings for my channel?
  - id: /:channel1
    intent: Update a channel's loyalty settings
    question: How do I change the loyalty settings for my channel?
  phrasing_ops: 2
  slug: streamelements-loyalties-api
- baseURL: https://api.streamelements.com/kappa/v2
  baseurl_source: declared
  description: Endpoints to manage bot modules
  name: StreamElements Modules API
  phrasing_intents:
  - id: Get/:channel12
    intent: Get a bot module for a channel
    question: What bot modules are configured for my channel?
  phrasing_ops: 1
  slug: streamelements-modules-api
- baseURL: https://api.streamelements.com/kappa/v2
  baseurl_source: declared
  description: Endpoints to manage overlays assigned to channel
  name: StreamElements Overlays API
  phrasing_intents:
  - id: Get/:channel123456789
    intent: List overlays of a channel
    question: Which overlays are on my channel?
  - id: /:channel/:overlayId
    intent: Get an overlay and its widgets
    question: What widgets are on a particular overlay?
  - id: /:channel/reload
    intent: Reload a channel's overlays
    question: How do I force StreamElements to reload my overlays?
  - id: /:channel/action/:action
    intent: Control overlays with an action
    question: Can I mute or unmute overlays on my channel?
  phrasing_ops: 4
  slug: streamelements-overlays-api
- baseURL: https://api.streamelements.com/kappa/v2
  baseurl_source: declared
  description: Endpoints to manage loyalty points
  name: StreamElements Points API
  phrasing_intents:
  - id: /:channel/:user
    intent: Get a user's point balance
    question: How many points does a specific viewer have on my stream?
  - id: /:channel/:user/rank
    intent: Get a user's point rank
    question: What rank is a viewer currently holding in my point leaderboard?
  - id: /:channel/:user/:amount
    intent: Add or remove points from a user
    question: How do I give a viewer some points for a donation?
  - id: /:channel/alltime/:user/:amount
    intent: Set a user's all-time points
    question: How do I set a viewer's all-time point total?
  - id: /:channel/alltime
    intent: List all-time point totals
    question: Who has the most all-time points on my channel?
  - id: Get/:channel/top
    intent: List the top point-ranked users
    question: Who has the most points on my channel?
  - id: /:channel/watchtime
    intent: List users by watch time
    question: How much time have my viewers spent watching?
  - id: Put/:channel1
    intent: Bulk add or set points for many users
    question: How do I give points to several viewers in one request?
  phrasing_ops: 9
  slug: streamelements-points-api
- baseURL: https://api.streamelements.com/kappa/v2
  baseurl_source: declared
  description: The redemptions API from StreamElements — 4 operation(s) for redemptions.
  name: StreamElements Redemptions API
  phrasing_intents:
  - id: /:channel/redemptions
    intent: List redemptions for a channel
    question: How do I list every redemption on my channel?
  - id: /:channel/redemptions/search
    intent: Search redemptions on a channel
    question: How do I search a channel's redemptions for a keyword?
  - id: /:channel/redemptions/me
    intent: List my own redemptions
    question: How do I see the redemptions I've made?
  - id: /:channel/redemptions/:redemptionId
    intent: Update a redemption
    question: How do I update a redemption's status or details?
  - id: Delete/:channel/redemptions/:redemptionId
    intent: Delete a redemption
    question: How do I delete a redemption?
  - id: /:channel/redemptions/:redemptionId1
    intent: Get a redemption's details
    question: How do I see the details of one redemption?
  phrasing_ops: 6
  slug: streamelements-redemptions-api
- baseURL: https://api.streamelements.com/kappa/v2
  baseurl_source: declared
  description: Endpoints to manage session data
  name: StreamElements Sessions API
  phrasing_intents:
  - id: Get/:channel12345678910
    intent: Get a channel's session data
    question: What is the current session data for my channel?
  - id: Put/:channel12
    intent: Update a channel's session data
    question: How do I update the session data for a channel?
  - id: /:channel/settings
    intent: Get a channel's session settings
    question: How do I see the session settings of a streamer channel?
  - id: Put/:channel/settings
    intent: Update a channel's session settings
    question: How do I change the session settings for a channel?
  - id: /:channel/reset
    intent: Reset a channel's session data
    question: How do I reset a channel's session data back to defaults?
  - id: Get/:channel/top1
    intent: Get a channel's top events leaderboard
    question: What are the top tips or cheers on a streamer's channel for the current session?
  phrasing_ops: 6
  slug: streamelements-sessions-api
- baseURL: https://api.streamelements.com/kappa/v2
  baseurl_source: declared
  description: The single contest API from StreamElements — 6 operation(s) for single contest.
  name: StreamElements single contest API
  phrasing_intents:
  - id: /:channel/:contestId
    intent: Get a contest
    question: What are the details of a contest on my channel?
  - id: Put/:channel/:contestId
    intent: Update a contest
    question: Can I edit the details of an existing contest?
  - id: /:channel/:contestId1
    intent: Close a contest
    question: How do I close a contest early?
  - id: /:channel/:contestId/bet
    intent: Place a bet on a contest
    question: How do I bet on a contest option?
  - id: Get/:channel/:contestId/bet
    intent: List bets on a contest
    question: Which users have bet on a particular contest?
  - id: /:channel/:contestId/start
    intent: Start a contest
    question: How do I start a contest?
  - id: /:channel/:contestId/winner
    intent: Draw a winner for a contest
    question: How do I draw a winner for a contest?
  - id: /:channel/:contestId/refund
    intent: Refund users in a contest
    question: How do I refund users who bet on a contest?
  phrasing_ops: 9
  slug: streamelements-single-contest-api
- baseURL: https://api.streamelements.com/kappa/v2
  baseurl_source: declared
  description: 'This endpoint is available only in the API version 3. Make sure to use the v3 base URL: https://api.streamelements.com/kappa/v3.'
  name: StreamElements single giveaway API
  phrasing_intents:
  - id: /:channel/:giveawayId
    intent: Get a giveaway's details
    question: What are the details of a giveaway on my channel?
  - id: Post/:channel/:giveawayId
    intent: Create a new giveaway
    question: How do I start a new giveaway on my channel?
  - id: /:channel/:giveawayId1
    intent: Update a giveaway's details
    question: Can I edit the details of a giveaway I already created?
  - id: Delete/:channel/:giveawayId
    intent: Delete a giveaway
    question: How do I delete a giveaway I no longer run?
  - id: /:channel/:giveawayId/joined
    intent: List users who joined a giveaway
    question: Who has joined a particular giveaway on my channel?
  - id: /:channel/:giveawayId/start
    intent: Start a giveaway
    question: How do I start a giveaway I've created?
  - id: /:channel/:giveawayId/winner
    intent: Draw a giveaway winner
    question: How do I draw a winner from a giveaway I started?
  - id: /:channel/:giveawayId/complete
    intent: Mark a giveaway as complete
    question: How do I close out a giveaway after the winner has been drawn?
  phrasing_ops: 11
  slug: streamelements-single-giveaway-api
- baseURL: https://api.streamelements.com/kappa/v2
  baseurl_source: declared
  description: Endpoints to manage single user points data
  name: StreamElements single user API
  phrasing_intents:
  - id: /:channel/:user
    intent: Get a user's point total
    question: How many points does a specific viewer have?
  - id: /:channel/:user1
    intent: Reset a user's points
    question: How do I wipe a viewer's points clean?
  - id: /:channel/:user/rank
    intent: Get a user's rank
    question: What rank is a viewer currently at?
  - id: /:channel/:user/:amount
    intent: Add or remove points from a user
    question: How do I give a viewer some points?
  - id: /:channel/alltime/:user/:amount
    intent: Set a user's all-time points
    question: How do I set a viewer's all-time point total?
  - id: /:channel/alltime/:user
    intent: Delete a user's all-time points record
    question: How do I delete a viewer's all-time points entry from my channel?
  phrasing_ops: 6
  slug: streamelements-single-user-api
- baseURL: https://api.streamelements.com/kappa/v2
  baseurl_source: declared
  description: Endpoints to interact with StreamElements Mediashare
  name: StreamElements Songrequests API
  phrasing_intents:
  - id: /playing
    intent: Check what's playing on a platform
    question: What song is currently playing on my channel's music request player?
  - id: /youtube
    intent: Search and get YouTube song details
    question: How do I get the details of a YouTube video for my music requests?
  - id: Get/:channel/settings
    intent: Get a channel's song request settings
    question: What are the song request settings for my channel?
  - id: /:channel/settings/public
    intent: Get a channel's public music settings
    question: What public music request settings does my channel have?
  - id: /:channel/queue
    intent: Get a channel's music request queue
    question: What songs are queued on my channel?
  - id: Post/:channel/queue
    intent: Add a song to a channel's queue
    question: How do I add a song request to my channel's queue?
  - id: /:channel/queue/:song
    intent: Remove a song from a channel's queue
    question: How do I remove a specific song from a channel's music queue?
  - id: /:channel/queue/public
    intent: Get a channel's public song queue without video details
    question: Can I expose my song request queue to viewers without the video details?
  phrasing_ops: 15
  slug: streamelements-songrequests-api
- baseURL: https://api.streamelements.com/kappa/v2
  baseurl_source: declared
  description: Folder for loyalty
  name: StreamElements Stats API
  phrasing_intents:
  - id: Get/:channel1234567891011
    intent: Get a channel's stats for a date
    question: How many viewers did a channel have on a specific day?
  phrasing_ops: 1
  slug: streamelements-stats-api
- baseURL: https://api.streamelements.com/kappa/v2
  baseurl_source: declared
  description: Store items management
  name: StreamElements Store API
  phrasing_intents:
  - id: /:channel/items
    intent: List a store's items
    question: What items are in my store?
  - id: Post/:channel/items
    intent: Add an item to the store
    question: How do I add a new item to my store?
  - id: /:channel/items/:itemId
    intent: Get a store item
    question: What are the details of one store item?
  - id: Put/:channel/items/:itemId
    intent: Update a store item
    question: How do I change an existing store item?
  - id: /:channel/items/:itemId1
    intent: Delete a store item
    question: How do I remove an item from my store?
  phrasing_ops: 5
  slug: streamelements-store-api
- baseURL: https://api.streamelements.com/kappa/v2
  baseurl_source: declared
  description: Endpoints to browse StreamElements themes
  name: StreamElements Themes API
  phrasing_intents:
  - id: Get/
    intent: List available themes
    question: Which alert themes are available for my channel?
  - id: /:themeId
    intent: Get a theme
    question: What are the details of a specific theme?
  phrasing_ops: 2
  slug: streamelements-themes-api
- baseURL: https://api.streamelements.com/kappa/v2
  baseurl_source: declared
  description: Bot timers (chat "cron" messages) management
  name: StreamElements Timers API
  phrasing_intents:
  - id: Get/:channel1
    intent: List a channel's timers
    question: What timers are set up for my channel?
  - id: Post/:channel1
    intent: Create a channel timer
    question: How do I set up a timer that runs when my stream goes online and another when it goes offline?
  - id: /:channel/:timerId
    intent: Get a timer's details
    question: What message and settings does a specific timer have?
  - id: Put/:channel/:timerId
    intent: Update a broadcaster timer
    question: How do I change the text or delay of a timer for my stream?
  - id: /:channel/:timerId1
    intent: Delete a timer
    question: How do I remove a timer I no longer need?
  phrasing_ops: 5
  slug: streamelements-timers-api
- baseURL: https://api.streamelements.com/kappa/v2
  baseurl_source: declared
  description: Endpoints to interract with tips
  name: StreamElements Tips API
  phrasing_intents:
  - id: Get/:channel123456789101112
    intent: List tips received by a channel
    question: How do I see all the tips my channel has received?
  - id: Post/:channel1234
    intent: Send a tip to a channel
    question: How do I send a tip to a streamer's channel?
  - id: Get/:channel/top12
    intent: Get a channel's top tippers
    question: Who are the biggest supporters of my channel?
  - id: /:channel/leaderboard
    intent: Get the tip leaderboard for a channel
    question: Who tipped the most on my channel this month?
  - id: /:channel/moderation
    intent: List tips waiting for moderation
    question: Which tips on my channel are still pending moderation?
  - id: /:channel/:tipId
    intent: Get a tip's details
    question: Who sent a specific tip and how much was it?
  phrasing_ops: 6
  slug: streamelements-tips-api
- baseURL: https://api.streamelements.com/kappa/v2
  baseurl_source: declared
  description: Folder for loyalty
  name: StreamElements Users API
  phrasing_intents:
  - id: /current
    intent: Get my current user channel
    question: How do I look up the channel for the user I'm currently signed in as?
  - id: /channels
    intent: List channels by type
    question: How do I list the channels available to my user by type?
  - id: /access
    intent: List a channel's access list
    question: Who has access to my channel?
  phrasing_ops: 3
  slug: streamelements-users-api
artifact_total: 57
asyncapis:
- description: StreamElements' dedicated pubsub WebSocket gateway. Subscribe to per-channel topics to receive live stream events (tips, activities, session updates, overlay/chatbot events) the moment they happen. Ca
  name: StreamElements Astro Real-Time Gateway
  slug: streamelements-astro-asyncapi
collections:
- collection_type: open
  name: SE API Docs activities API
  slug: open-streamelements-activities-api
- collection_type: open
  name: SE API Docs activities bot API
  slug: open-streamelements-bot-api
- collection_type: open
  name: SE API Docs activities channels API
  slug: open-streamelements-channels-api
- collection_type: open
  name: SE API Docs activities chatstats API
  slug: open-streamelements-chatstats-api
- collection_type: open
  name: SE API Docs activities commands API
  slug: open-streamelements-commands-api
- collection_type: open
  name: SE API Docs activities contests API
  slug: open-streamelements-contests-api
- collection_type: open
  name: SE API Docs activities filters API
  slug: open-streamelements-filters-api
- collection_type: open
  name: SE API Docs activities giveaways API
  slug: open-streamelements-giveaways-api
- collection_type: open
  name: SE API Docs activities loyalties API
  slug: open-streamelements-loyalties-api
- collection_type: open
  name: SE API Docs activities modules API
  slug: open-streamelements-modules-api
- collection_type: open
  name: SE API Docs activities overlays API
  slug: open-streamelements-overlays-api
- collection_type: open
  name: SE API Docs activities points API
  slug: open-streamelements-points-api
- collection_type: open
  name: SE API Docs activities redemptions API
  slug: open-streamelements-redemptions-api
- collection_type: open
  name: SE API Docs activities sessions API
  slug: open-streamelements-sessions-api
- collection_type: open
  name: SE API Docs activities single contest API
  slug: open-streamelements-single-contest-api
- collection_type: open
  name: SE API Docs activities single giveaway API
  slug: open-streamelements-single-giveaway-api
- collection_type: open
  name: SE API Docs activities single user API
  slug: open-streamelements-single-user-api
- collection_type: open
  name: SE API Docs activities songrequests API
  slug: open-streamelements-songrequests-api
- collection_type: open
  name: SE API Docs activities stats API
  slug: open-streamelements-stats-api
- collection_type: open
  name: SE API Docs activities store API
  slug: open-streamelements-store-api
- collection_type: open
  name: SE API Docs activities themes API
  slug: open-streamelements-themes-api
- collection_type: open
  name: SE API Docs activities timers API
  slug: open-streamelements-timers-api
- collection_type: open
  name: SE API Docs activities tips API
  slug: open-streamelements-tips-api
- collection_type: open
  name: SE API Docs activities users API
  slug: open-streamelements-users-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://blog.streamelements.com/feed
- group: company
  title: ''
  type: Website
  url: https://www.streamelements.com/
- group: other
  href: https://artifacts.apis.io/streamelements/capabilities/streamelements-capability-edges.yml
  title: StreamElements Business Capability Map
  type: CapabilityMap
  url: capabilities/streamelements-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/streamelements/overlays/streamelements-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/streamelements-api-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/streamelements/security/streamelements-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/streamelements-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/streamelements/agentic-access/streamelements-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/streamelements-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/streamelements/scopes/streamelements-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/streamelements-scopes.yml
- group: auth
  href: https://artifacts.apis.io/streamelements/authentication/streamelements-authentication.yml
  title: ''
  type: Authentication
  url: authentication/streamelements-authentication.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.streamelements.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.streamelements.com/docs/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://dev.streamelements.com/docs/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.streamelements.com/docs/api-docs/authentication
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/StreamElements
- group: operate
  title: ''
  type: Support
  url: https://support.streamelements.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.streamelements.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://streamelements.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://streamelements.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://streamelements.com/login
- group: operate
  title: ''
  type: StatusPage
  url: https://status.streamelements.com/
- group: design
  href: https://artifacts.apis.io/streamelements/conventions/streamelements-conventions.yml
  title: ''
  type: Conventions
  url: conventions/streamelements-conventions.yml
- group: design
  href: https://artifacts.apis.io/streamelements/errors/streamelements-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/streamelements-problem-types.yml
- group: design
  href: https://artifacts.apis.io/streamelements/lifecycle/streamelements-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/streamelements-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/streamelements/conformance/streamelements-conformance.yml
  title: ''
  type: Conformance
  url: conformance/streamelements-conformance.yml
- group: design
  href: https://artifacts.apis.io/streamelements/data-model/streamelements-data-model.yml
  title: ''
  type: DataModel
  url: data-model/streamelements-data-model.yml
- group: agent
  href: https://artifacts.apis.io/streamelements/mcp/streamelements-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/streamelements-mcp.yml
- group: agent
  href: https://artifacts.apis.io/streamelements/llms/streamelements-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/streamelements-llms.txt
- group: docs
  href: https://artifacts.apis.io/streamelements/asyncapi/streamelements-astro-asyncapi.yml
  title: StreamElements Astro real-time gateway
  type: AsyncAPI
  url: asyncapi/streamelements-astro-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/streamelements/asyncapi/streamelements-astro-asyncapi.yml
  title: StreamElements real-time event topics
  type: Webhooks
  url: asyncapi/streamelements-astro-asyncapi.yml
- group: operate
  href: https://artifacts.apis.io/streamelements/changelog/streamelements-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/streamelements-changelog.yml
- group: start
  href: https://artifacts.apis.io/streamelements/sandbox/streamelements-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/streamelements-sandbox.yml
- group: design
  href: https://artifacts.apis.io/streamelements/components/streamelements-components.yml
  title: ''
  type: Components
  url: components/streamelements-components.yml
- group: agent
  href: https://artifacts.apis.io/streamelements/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/streamelements/terms/streamelements-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/streamelements-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/streamelements/privacy/streamelements-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/streamelements-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/streamelements/eligibility/streamelements-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/streamelements-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/streamelements/ai-preferences/streamelements-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/streamelements-ai-preferences.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/streamelements/obs-streamelements-core
created: '2026-07-17'
description: StreamElements is a cloud-based platform for live streamers and content creators on Twitch, YouTube, Kick and Facebook, offering 100% free customizable overlays and alerts, a chatbot, tipping and donations, loyalty points, giveaways and contests, song requests, a media/merch store, brand sponsorships, and analytics — all managed from the StreamElements dashboard. Developers integrate through a public REST API at api.streamelements.com (kappa v2/v3) authenticated with JWT, overlay API keys, or OAuth2, plus the Astro real-time WebSocket gateway (wss://astro.streamelements.com) for live event topics.
image: https://streamelements.com/logo.png
layout: provider
modified: '2026-10-06'
name: StreamElements
nav: Providers
network: true
overview: 'StreamElements publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Activities API, Bot API, Channels API, and 21 more. Tagged areas include Company, Consumer, Live Streaming, Creator Economy, and Overlays.


  The StreamElements catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  StreamElements'' developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 30 more developer resources.'
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: StreamElements API Rules
  rule_count: 67
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 8
  slug: streamelements-rules
scopes:
- name: StreamElements Scopes
  scope_count: 20
  slug: streamelements-scopes
  summary_line: 20 scopes · authorizationCode
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.85
      facet: regulatory
      mean: 17.9
      score: 30.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.92
  coverage:
    artifact_dirs: 36
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 62.2
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 33.3
  previous_composite: 45.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 24
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/streamelements/streamelements-2026-08-17T082134.png
security:
- kind: authentication
  name: StreamElements Authentication
  slug: streamelements-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: StreamElements Domain Security
  slug: streamelements-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: Manage channel loyalty points and store
  slug: streamelements-manage-loyalty-points
  url: https://artifacts.apis.io/streamelements/skills/streamelements-manage-loyalty-points.md
- name: Read channel activities and tips
  slug: streamelements-read-channel-activities
  url: https://artifacts.apis.io/streamelements/skills/streamelements-read-channel-activities.md
- name: Subscribe to real-time channel events (Astro)
  slug: streamelements-subscribe-realtime-events
  url: https://artifacts.apis.io/streamelements/skills/streamelements-subscribe-realtime-events.md
slug: streamelements
tags:
- Company
- Consumer
- Live Streaming
- Creator Economy
- Overlays
- Chatbots
- Monetization
- Donations
- Loyalty Points
- Giveaways
- Video
- Twitch
- YouTube
- Real-Time
- WebSocket
- Webhook
- REST
website: https://www.streamelements.com/
---
