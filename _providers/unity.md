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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: true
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
  score: 27.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 60
  human_in_the_loop: 3
  name: Unity Agentic Access
  operation_count: 99
  slug: unity-agentic-access
  summary_line: 99 operations · 60 acting · 3 human-in-the-loop
api_count: 12
apis:
- description: Vivox provides voice and text-based communication services for games, with APIs for managing channels, participants, and communication sessions across platforms. Supports 2D and 3D positional audio.
  name: Unity Vivox Voice and Text Chat API
  slug: vivox
- description: 'The User Generated Content (UGC) API is a format and content-agnostic service for incorporating user-generated content features into games, handling content storage, discovery, ingestion, moderation, '
  name: Unity User Generated Content API
  slug: user-generated-content
- baseURL: https://multiplay.services.api.unity.com
  baseurl_source: spec
  description: Allocate servers for game sessions
  name: Unity Allocations API
  phrasing_intents:
  - id: allocateServer
    intent: Allocate a game server from a fleet
    question: How do I get a dedicated server for a new match?
  phrasing_ops: 1
  slug: unity-allocations-api
- baseURL: https://player-auth.services.api.unity.com
  baseurl_source: spec
  description: Player sign-in and token management
  name: Unity Authentication API
  phrasing_intents:
  - id: signInAnonymously
    intent: Sign a player in anonymously
    question: Can players start playing without creating an account?
  - id: signInWithUsernamePassword
    intent: Sign a player in with username and password
    question: How do I log an existing player in with a username and password?
  - id: signUpWithUsernamePassword
    intent: Register a player with username and password
    question: Can new players create an account with a username and password?
  - id: signInWithExternalToken
    intent: Sign a player in with an external identity token
    question: Can players sign in to my Unity game with their Google, Apple or Steam account?
  - id: refreshToken
    intent: Refresh a player's access token
    question: My player's access token expired; can I get a new one without logging in again?
  phrasing_ops: 5
  slug: unity-authentication-api
- baseURL: https://social.services.api.unity.com
  baseurl_source: spec
  description: Manage blocked players
  name: Unity Blocks API
  phrasing_intents:
  - id: listBlockedPlayers
    intent: List players I've blocked
    question: Which players have I blocked?
  - id: blockPlayer
    intent: Block a player
    question: How do I stop a player from sending me friend requests or messages?
  - id: unblockPlayer
    intent: Unblock a player
    question: Can I undo a block on a player?
  phrasing_ops: 3
  slug: unity-blocks-api
- baseURL: https://build-api.cloud.unity3d.com/api/v1
  baseurl_source: spec
  description: Configure build targets and platforms
  name: Unity Build Targets API
  phrasing_intents:
  - id: listBuildTargets
    intent: List a project's Cloud Build targets
    question: Which build targets are configured for my Unity Cloud Build project?
  - id: createBuildTarget
    intent: Create a build target for a platform
    question: How do I add a new platform build target to my project?
  - id: getBuildTarget
    intent: Get a build target's configuration
    question: What settings does one of my build targets use?
  - id: updateBuildTarget
    intent: Update a build target's settings
    question: Can I disable a build target without deleting it?
  - id: deleteBuildTarget
    intent: Delete a build target
    question: Can I remove a build target I no longer need?
  phrasing_ops: 5
  slug: unity-build-targets-api
- baseURL: https://remote-config.services.api.unity.com
  baseurl_source: spec
  description: Manage remote configuration key-value pairs
  name: Unity Config API
  phrasing_intents:
  - id: listRemoteConfigs
    intent: List Remote Config configurations
    question: Which Remote Config configurations exist in an environment?
  - id: getRemoteConfig
    intent: Get a Remote Config with its settings
    question: What settings are in one particular Remote Config?
  - id: updateRemoteConfig
    intent: Replace a Remote Config's full settings
    question: Can I overwrite every setting in a configuration at once?
  phrasing_ops: 3
  slug: unity-config-api
- baseURL: https://economy.services.api.unity.com
  baseurl_source: spec
  description: Admin endpoints for managing economy resources
  name: Unity Configuration API
  phrasing_intents:
  - id: listEconomyConfigs
    intent: List economy resource configurations
    question: Which currencies, items and purchases are configured in my economy?
  - id: getEconomyConfig
    intent: Get one economy resource's configuration
    question: What is the configuration of a single economy resource?
  phrasing_ops: 2
  slug: unity-configuration-api
- baseURL: https://economy.services.api.unity.com
  baseurl_source: spec
  description: Manage virtual currencies and player balances
  name: Unity Currencies API
  phrasing_intents:
  - id: getPlayerCurrencyBalances
    intent: Get a player's currency balances
    question: How many coins and gems does a particular player have?
  - id: incrementPlayerCurrencyBalance
    intent: Add currency to a player's balance
    question: Can I grant a player extra coins as a reward?
  - id: decrementPlayerCurrencyBalance
    intent: Deduct currency from a player's balance
    question: Can I take coins away from a player's balance?
  phrasing_ops: 3
  slug: unity-currencies-api
- baseURL: https://cloud-save.services.api.unity.com
  baseurl_source: spec
  description: Manage custom data with access class controls
  name: Unity Custom Data API
  phrasing_intents:
  - id: setProtectedPlayerData
    intent: Save server-only protected player data
    question: Can I store player data that only the server can write but the player can read?
  - id: setPublicPlayerData
    intent: Save public player data visible to everyone
    question: Can I store player data that every other player can see?
  phrasing_ops: 2
  slug: unity-custom-data-api
- baseURL: https://analytics.services.api.unity.com
  baseurl_source: spec
  description: Ingest analytics events
  name: Unity Events API
  phrasing_intents:
  - id: recordEvents
    intent: Record analytics events
    question: How do I send gameplay analytics events from my game?
  - id: validateEvents
    intent: Validate analytics events without recording
    question: Can I test my event schema without recording the events?
  phrasing_ops: 2
  slug: unity-events-api
- baseURL: https://cloud-code.services.api.unity.com
  baseurl_source: spec
  description: Execute cloud code scripts
  name: Unity Executions API
  phrasing_intents:
  - id: runScript
    intent: Run a Cloud Code script
    question: Can I execute a Cloud Code script and get its result?
  phrasing_ops: 1
  slug: unity-executions-api
- baseURL: https://multiplay.services.api.unity.com
  baseurl_source: spec
  description: Manage server fleets
  name: Unity Fleets API
  phrasing_intents:
  - id: listFleets
    intent: List game server fleets in a region
    question: Which server fleets do I have running in a given region?
  - id: createFleet
    intent: Create a game server fleet
    question: How do I set up a new fleet of game servers in a region?
  - id: getFleet
    intent: Get a fleet's configuration and status
    question: What is the status of one of my game server fleets?
  - id: updateFleet
    intent: Update a fleet's scaling or build version
    question: Can I change the scaling settings on an existing fleet?
  - id: deleteFleet
    intent: Delete a fleet and terminate its servers
    question: What happens to running servers when I delete a fleet?
  phrasing_ops: 5
  slug: unity-fleets-api
- baseURL: https://social.services.api.unity.com
  baseurl_source: spec
  description: Send and receive friend requests
  name: Unity Friend Requests API
  phrasing_intents:
  - id: listIncomingFriendRequests
    intent: List friend requests I've received
    question: Who has sent me a friend request that I haven't answered yet?
  - id: listOutgoingFriendRequests
    intent: List friend requests I've sent
    question: Which friend requests did I send that are still pending?
  - id: sendFriendRequest
    intent: Send a friend request to a player
    question: How do I send a friend request to another player?
  - id: acceptFriendRequest
    intent: Accept an incoming friend request
    question: How do I accept a friend request someone sent me?
  phrasing_ops: 4
  slug: unity-friend-requests-api
- baseURL: https://social.services.api.unity.com
  baseurl_source: spec
  description: Manage player friend lists
  name: Unity Friends API
  phrasing_intents:
  - id: listFriends
    intent: List my friends with presence
    question: Which of my friends are online right now?
  - id: removeFriendOrRequest
    intent: Remove a friend or reject a request
    question: How do I unfriend a player?
  phrasing_ops: 2
  slug: unity-friends-api
- baseURL: https://player-auth.services.api.unity.com
  baseurl_source: spec
  description: External identity provider linking
  name: Unity Identity Providers API
  phrasing_intents:
  - id: signInWithExternalToken
    intent: Sign in with an external identity provider token
    question: Can a player log in using an identity token from Google, Apple, Steam or Facebook?
  - id: linkExternalIdentity
    intent: Link an external identity to a player
    question: Can an existing player attach their Apple or Google login to their account?
  - id: unlinkExternalIdentity
    intent: Unlink an external identity from a player
    question: Can I disconnect a linked login provider from a player account?
  phrasing_ops: 3
  slug: unity-identity-providers-api
- baseURL: https://economy.services.api.unity.com
  baseurl_source: spec
  description: Manage inventory items and player inventory
  name: Unity Inventory API
  phrasing_intents:
  - id: getPlayerInventory
    intent: Get a player's inventory items
    question: What items does a player currently own?
  phrasing_ops: 1
  slug: unity-inventory-api
- baseURL: https://leaderboards.services.api.unity.com
  baseurl_source: spec
  description: Manage leaderboard definitions and configuration
  name: Unity Leaderboards API
  phrasing_intents:
  - id: listLeaderboards
    intent: List leaderboards in an environment
    question: Which leaderboards have I defined for my game environment?
  - id: createLeaderboard
    intent: Create a leaderboard
    question: How do I create a new leaderboard for my game?
  - id: getLeaderboard
    intent: Get a leaderboard's configuration
    question: What are the settings of one specific leaderboard?
  - id: updateLeaderboard
    intent: Update a leaderboard's settings
    question: Can I change the reset schedule of an existing leaderboard?
  - id: deleteLeaderboard
    intent: Delete a leaderboard and its scores
    question: Does deleting a leaderboard also wipe its scores?
  phrasing_ops: 5
  slug: unity-leaderboards-api
- baseURL: https://lobby.services.api.unity.com
  baseurl_source: spec
  description: Create and manage game lobbies
  name: Unity Lobbies API
  phrasing_intents:
  - id: createLobby
    intent: Create a new game lobby
    question: How do I create a lobby that other players can join?
  - id: getLobby
    intent: Get a lobby's current state
    question: What is the current state and configuration of my lobby?
  - id: updateLobby
    intent: Update a lobby's settings or host
    question: Can I lock a lobby so nobody else can join?
  - id: deleteLobby
    intent: Delete a lobby as its host
    question: Can the host shut down and delete a lobby?
  - id: joinLobbyById
    intent: Join a lobby by its lobby ID
    question: Can a player join a lobby if they know its lobby ID?
  - id: joinLobbyByCode
    intent: Join a private lobby with a join code
    question: How do I join a friend's private lobby with the code they shared?
  - id: heartbeatLobby
    intent: Keep a lobby alive with a heartbeat
    question: Why did my lobby disappear after a while with no activity?
  phrasing_ops: 7
  slug: unity-lobbies-api
- baseURL: https://cloud-code.services.api.unity.com
  baseurl_source: spec
  description: Manage C# cloud code modules
  name: Unity Modules API
  phrasing_intents:
  - id: listModules
    intent: List Cloud Code C# modules
    question: Which C# modules are deployed to Cloud Code in my project?
  - id: uploadModule
    intent: Upload a compiled C# Cloud Code module
    question: How do I deploy a compiled .ccm module to Cloud Code?
  - id: getModule
    intent: Get a Cloud Code C# module's details
    question: What are the details of one deployed C# module?
  - id: deleteModule
    intent: Delete a Cloud Code C# module
    question: Can I remove a C# module from Cloud Code?
  phrasing_ops: 4
  slug: unity-modules-api
- baseURL: https://remote-config.services.api.unity.com
  baseurl_source: spec
  description: Manage targeting rules for configuration overrides
  name: Unity Override Rules API
  phrasing_intents:
  - id: listOverrideRules
    intent: List Remote Config override rules
    question: Which targeting rules override config values for player segments?
  - id: createOverrideRule
    intent: Create a segment override rule
    question: How do I give a specific player segment different config values?
  - id: updateOverrideRule
    intent: Update an override rule
    question: Can I change the rollout percentage of an existing override rule?
  - id: deleteOverrideRule
    intent: Delete an override rule
    question: Can I permanently remove a targeting override rule?
  phrasing_ops: 4
  slug: unity-override-rules-api
- baseURL: https://cloud-save.services.api.unity.com
  baseurl_source: spec
  description: Manage player-scoped key-value data
  name: Unity Player Data API
  phrasing_intents:
  - id: getPlayerData
    intent: Get a player's saved data items
    question: What save data is stored for a player in Cloud Save?
  - id: setPlayerData
    intent: Save key-value data items for a player
    question: How do I save a player's progress as key-value items?
  - id: deletePlayerDataItem
    intent: Delete one of a player's data items
    question: Can I remove a single saved key for a player?
  phrasing_ops: 3
  slug: unity-player-data-api
- baseURL: https://economy.services.api.unity.com
  baseurl_source: spec
  description: Process virtual and real-money purchases
  name: Unity Purchases API
  phrasing_intents:
  - id: makeVirtualPurchase
    intent: Make a virtual purchase for a player
    question: How does a player buy an item with in-game currency?
  phrasing_ops: 1
  slug: unity-purchases-api
- baseURL: https://cloud-save.services.api.unity.com
  baseurl_source: spec
  description: Query stored data using indexes
  name: Unity Queries API
  phrasing_intents:
  - id: queryPlayerData
    intent: Query player data by indexed fields
    question: Can I search player data using filters on indexed fields?
  phrasing_ops: 1
  slug: unity-queries-api
- baseURL: https://matchmaker.services.api.unity.com
  baseurl_source: spec
  description: Configure matchmaking queues and pools
  name: Unity Queues API
  phrasing_intents:
  - id: listQueues
    intent: List matchmaking queues
    question: Which matchmaking queues are set up in my environment?
  - id: createQueue
    intent: Create a matchmaking queue
    question: How do I create a new matchmaking queue with its own pools?
  - id: getQueue
    intent: Get a matchmaking queue's configuration
    question: What rules and pools does a particular matchmaking queue use?
  - id: updateQueue
    intent: Update a matchmaking queue
    question: Can I temporarily disable a matchmaking queue?
  - id: deleteQueue
    intent: Delete a matchmaking queue
    question: Can I remove a matchmaking queue I no longer use?
  phrasing_ops: 5
  slug: unity-queues-api
- baseURL: https://leaderboards.services.api.unity.com
  baseurl_source: spec
  description: Submit and retrieve leaderboard scores
  name: Unity Scores API
  phrasing_intents:
  - id: addLeaderboardPlayerScore
    intent: Submit a player's score to a leaderboard
    question: How do I post a player's score to a leaderboard?
  - id: getLeaderboardPlayerScore
    intent: Get a player's score and rank on a leaderboard
    question: What rank and score does a specific player have on a leaderboard?
  - id: getLeaderboardScores
    intent: Get the top scores on a leaderboard
    question: Who are the top players on a leaderboard?
  phrasing_ops: 3
  slug: unity-scores-api
- baseURL: https://cloud-code.services.api.unity.com
  baseurl_source: spec
  description: Manage JavaScript cloud code scripts
  name: Unity Scripts API
  phrasing_intents:
  - id: listScripts
    intent: List Cloud Code scripts
    question: Which Cloud Code JavaScript scripts exist in my project?
  - id: createScript
    intent: Create a Cloud Code script
    question: How do I add a new server-side JavaScript script to Cloud Code?
  - id: getScript
    intent: Get a Cloud Code script and its latest code
    question: What does the latest version of a Cloud Code script look like?
  - id: updateScript
    intent: Update a Cloud Code script's code
    question: Can I push new code to an existing Cloud Code script?
  - id: deleteScript
    intent: Delete a Cloud Code script
    question: Does deleting a Cloud Code script remove all its versions?
  phrasing_ops: 5
  slug: unity-scripts-api
- baseURL: https://lobby.services.api.unity.com
  baseurl_source: spec
  description: Discover and join lobbies
  name: Unity Search API
  phrasing_intents:
  - id: queryLobbies
    intent: Search public lobbies
    question: How do I find open public lobbies to join?
  phrasing_ops: 1
  slug: unity-search-api
- baseURL: https://multiplay.services.api.unity.com
  baseurl_source: spec
  description: Manage individual server instances
  name: Unity Servers API
  phrasing_intents:
  - id: listServers
    intent: List server instances in a fleet
    question: Which server instances are running in a fleet?
  phrasing_ops: 1
  slug: unity-servers-api
- baseURL: https://remote-config.services.api.unity.com
  baseurl_source: spec
  description: Manage configuration settings and schemas
  name: Unity Settings API
  phrasing_intents:
  - id: listSettings
    intent: List the settings in a config
    question: What key-value settings are in a configuration?
  - id: addSetting
    intent: Add a key-value setting to a config
    question: How do I add a new setting to an existing configuration?
  phrasing_ops: 2
  slug: unity-settings-api
- baseURL: https://matchmaker.services.api.unity.com
  baseurl_source: spec
  description: Create and manage matchmaking tickets
  name: Unity Tickets API
  phrasing_intents:
  - id: createTicket
    intent: Put players into matchmaking with a ticket
    question: How do I start matchmaking for a player or a party?
  - id: getTicket
    intent: Check a matchmaking ticket's status
    question: Has my matchmaking ticket found a match yet?
  - id: deleteTicket
    intent: Cancel a matchmaking ticket
    question: How does a player leave the matchmaking queue?
  phrasing_ops: 3
  slug: unity-tickets-api
- baseURL: https://build-api.cloud.unity3d.com/api/v1
  baseurl_source: declared
  description: Manage and trigger builds
  name: Unity Builds API
  phrasing_intents:
  - id: getBuilds
    intent: List a build target's Cloud Build history
    question: What builds have already run for one of my Cloud Build targets?
  - id: startBuild
    intent: Start a new Cloud Build for a build target
    question: How do I kick off a new Unity Cloud Build for a build target?
  - id: getBuild
    intent: Get a numbered Cloud Build's status and artifacts
    question: Did Cloud Build number 42 for my build target succeed or fail?
  - id: cancelBuild
    intent: Cancel an in-progress Cloud Build
    question: Can I stop a Cloud Build that is still running?
  - id: listBuilds
    intent: List a project's game server builds
    question: Which game server builds exist in my Multiplay hosting project?
  - id: createBuild
    intent: Create a game server build
    question: Can I register a new dedicated game server build for a Linux or Windows server?
  - id: getBuild
    intent: Get a game server build's details
    question: What are the details of one particular game server build in my hosting project?
  phrasing_ops: 7
  slug: unity-builds-api
- baseURL: https://lobby.services.api.unity.com
  baseurl_source: declared
  description: Manage players within a lobby
  name: Unity Players API
  phrasing_intents:
  - id: removePlayer
    intent: Remove a player from a lobby
    question: Can the lobby host kick a player out?
  - id: updatePlayerData
    intent: Update a player's data inside a lobby
    question: Can I store per-player info like a selected character inside a lobby?
  - id: listPlayers
    intent: List all players in the project
    question: Can an admin get a list of every player account in the project?
  - id: getPlayer
    intent: Get a player account's details
    question: What information is stored for a specific player account?
  - id: deletePlayer
    intent: Delete a player account and its data
    question: Can I delete a player account along with all their data?
  phrasing_ops: 5
  slug: unity-players-api
arazzos:
- description: Validate an analytics event batch against the schema, then record it only when validation passes.
  name: Unity Analytics Validate and Record
  slug: unity-analytics-validate-and-record-workflow
- description: Sign a player in anonymously and immediately exchange the session for a refreshed access token.
  name: Unity Anonymous Sign-In and Token Refresh
  slug: unity-anonymous-signin-refresh-workflow
- description: Confirm a build target, start a clean build, then poll the build until it succeeds or fails.
  name: Unity Build Automation Trigger and Poll
  slug: unity-build-trigger-and-poll-workflow
- description: Create a JavaScript Cloud Code script, confirm it deployed, then execute it with parameters.
  name: Unity Cloud Code Deploy and Run
  slug: unity-cloudcode-deploy-and-run-workflow
- description: Write a server-protected stat, publish a public profile item, then read the player's data back.
  name: Unity Cloud Save Publish Public Profile
  slug: unity-cloudsave-publish-public-profile-workflow
- description: Write player data items, query them by an indexed field, then read the full item list back.
  name: Unity Cloud Save Set and Query
  slug: unity-cloudsave-set-and-query-workflow
- description: Resolve a currency configuration, increment a player's balance, then read back the updated balances.
  name: Unity Economy Grant Currency
  slug: unity-economy-grant-currency-workflow
- description: Check a player's currency balances, make a virtual purchase, then confirm the resulting inventory.
  name: Unity Economy Virtual Purchase
  slug: unity-economy-virtual-purchase-workflow
- description: List incoming friend requests, accept the first pending one, then confirm it appears in the friend list.
  name: Unity Friends Accept Incoming Request
  slug: unity-friends-accept-request-workflow
- description: Create a leaderboard, seed it with an initial player score, then read the top scores.
  name: Unity Leaderboard Provisioning
  slug: unity-leaderboard-provision-workflow
- description: Confirm a leaderboard exists, submit a player's score, then read back the player's rank.
  name: Unity Leaderboard Submit Score and Read Rank
  slug: unity-leaderboard-submit-score-workflow
- description: Create a public lobby, send a keep-alive heartbeat, then confirm it is discoverable via query.
  name: Unity Lobby Host and Query
  slug: unity-lobby-host-and-query-workflow
- description: Join a private lobby by code, set the joining player's data, then heartbeat to stay active.
  name: Unity Lobby Join By Code
  slug: unity-lobby-join-by-code-workflow
- description: Create a matchmaking queue, read it back, then list all queues to confirm it is registered.
  name: Unity Matchmaker Queue Provisioning
  slug: unity-matchmaker-queue-provision-workflow
- description: Create a matchmaking ticket, poll until matched, then allocate a Multiplay game server for the session.
  name: Unity Matchmaking to Server Allocation
  slug: unity-matchmaking-allocate-server-workflow
- description: Create a matchmaking ticket and poll its status until a match is found or matchmaking fails.
  name: Unity Matchmaking Ticket and Poll
  slug: unity-matchmaking-ticket-poll-workflow
- description: Register a server build, create a fleet that runs it, then allocate a server from the fleet.
  name: Unity Multiplay Fleet Provisioning and Allocation
  slug: unity-multiplay-fleet-allocate-workflow
- description: Create a username/password player account, link an external identity, then read back the admin player record.
  name: Unity Player Sign-Up and Identity Linking
  slug: unity-player-signup-and-link-workflow
- description: Add a config setting, create a targeted override rule for it, then confirm the rule is listed.
  name: Unity Remote Config Feature Rollout
  slug: unity-remote-config-rollout-workflow
artifact_total: 321
collections:
- collection_type: postman
  name: Unity Analytics Allocations API
  slug: postman-unity-allocations-api
- collection_type: postman
  name: Unity Analytics Allocations Authentication API
  slug: postman-unity-authentication-api
- collection_type: postman
  name: Unity Analytics Allocations Blocks API
  slug: postman-unity-blocks-api
- collection_type: postman
  name: Unity Analytics Allocations Build Targets API
  slug: postman-unity-build-targets-api
- collection_type: postman
  name: Unity Analytics Allocations Builds API
  slug: postman-unity-builds-api
- collection_type: postman
  name: Unity Analytics Allocations Config API
  slug: postman-unity-config-api
- collection_type: postman
  name: Unity Analytics Allocations Configuration API
  slug: postman-unity-configuration-api
- collection_type: postman
  name: Unity Analytics Allocations Currencies API
  slug: postman-unity-currencies-api
- collection_type: postman
  name: Unity Analytics Allocations Custom Data API
  slug: postman-unity-custom-data-api
- collection_type: postman
  name: Unity Analytics Allocations Events API
  slug: postman-unity-events-api
- collection_type: postman
  name: Unity Analytics Allocations Executions API
  slug: postman-unity-executions-api
- collection_type: postman
  name: Unity Analytics Allocations Fleets API
  slug: postman-unity-fleets-api
- collection_type: postman
  name: Unity Analytics Allocations Friend Requests API
  slug: postman-unity-friend-requests-api
- collection_type: postman
  name: Unity Analytics Allocations Friends API
  slug: postman-unity-friends-api
- collection_type: postman
  name: Unity Analytics Allocations Identity Providers API
  slug: postman-unity-identity-providers-api
- collection_type: postman
  name: Unity Analytics Allocations Inventory API
  slug: postman-unity-inventory-api
- collection_type: postman
  name: Unity Analytics Allocations Leaderboards API
  slug: postman-unity-leaderboards-api
- collection_type: postman
  name: Unity Analytics Allocations Lobbies API
  slug: postman-unity-lobbies-api
- collection_type: postman
  name: Unity Analytics Allocations Modules API
  slug: postman-unity-modules-api
- collection_type: postman
  name: Unity Analytics Allocations Override Rules API
  slug: postman-unity-override-rules-api
- collection_type: postman
  name: Unity Analytics Allocations Player Data API
  slug: postman-unity-player-data-api
- collection_type: postman
  name: Unity Analytics Allocations Players API
  slug: postman-unity-players-api
- collection_type: postman
  name: Unity Analytics Allocations Purchases API
  slug: postman-unity-purchases-api
- collection_type: postman
  name: Unity Analytics Allocations Queries API
  slug: postman-unity-queries-api
- collection_type: postman
  name: Unity Analytics Allocations Queues API
  slug: postman-unity-queues-api
- collection_type: postman
  name: Unity Analytics Allocations Scores API
  slug: postman-unity-scores-api
- collection_type: postman
  name: Unity Analytics Allocations Scripts API
  slug: postman-unity-scripts-api
- collection_type: postman
  name: Unity Analytics Allocations Search API
  slug: postman-unity-search-api
- collection_type: postman
  name: Unity Analytics Allocations Servers API
  slug: postman-unity-servers-api
- collection_type: postman
  name: Unity Analytics Allocations Settings API
  slug: postman-unity-settings-api
- collection_type: postman
  name: Unity Analytics Allocations Tickets API
  slug: postman-unity-tickets-api
- collection_type: open
  name: Unity Analytics Allocations API
  slug: open-unity-allocations-api
- collection_type: open
  name: Unity Analytics API
  slug: open-unity-analytics
- collection_type: open
  name: Unity Analytics Allocations Authentication API
  slug: open-unity-authentication-api
- collection_type: open
  name: Unity Analytics Allocations Blocks API
  slug: open-unity-blocks-api
- collection_type: open
  name: Unity Build Automation API
  slug: open-unity-build-automation
- collection_type: open
  name: Unity Analytics Allocations Build Targets API
  slug: open-unity-build-targets-api
- collection_type: open
  name: Unity Analytics Allocations Builds API
  slug: open-unity-builds-api
- collection_type: open
  name: Unity Cloud Code API
  slug: open-unity-cloud-code
- collection_type: open
  name: Unity Cloud Save API
  slug: open-unity-cloud-save
- collection_type: open
  name: Unity Analytics Allocations Config API
  slug: open-unity-config-api
- collection_type: open
  name: Unity Analytics Allocations Configuration API
  slug: open-unity-configuration-api
- collection_type: open
  name: Unity Analytics Allocations Currencies API
  slug: open-unity-currencies-api
- collection_type: open
  name: Unity Analytics Allocations Custom Data API
  slug: open-unity-custom-data-api
- collection_type: open
  name: Unity Economy API
  slug: open-unity-economy
- collection_type: open
  name: Unity Analytics Allocations Events API
  slug: open-unity-events-api
- collection_type: open
  name: Unity Analytics Allocations Executions API
  slug: open-unity-executions-api
- collection_type: open
  name: Unity Analytics Allocations Fleets API
  slug: open-unity-fleets-api
- collection_type: open
  name: Unity Analytics Allocations Friend Requests API
  slug: open-unity-friend-requests-api
- collection_type: open
  name: Unity Analytics Allocations Friends API
  slug: open-unity-friends-api
- collection_type: open
  name: Unity Friends API
  slug: open-unity-friends
- collection_type: open
  name: Unity Analytics Allocations Identity Providers API
  slug: open-unity-identity-providers-api
- collection_type: open
  name: Unity Analytics Allocations Inventory API
  slug: open-unity-inventory-api
- collection_type: open
  name: Unity Analytics Allocations Leaderboards API
  slug: open-unity-leaderboards-api
- collection_type: open
  name: Unity Leaderboards API
  slug: open-unity-leaderboards
- collection_type: open
  name: Unity Analytics Allocations Lobbies API
  slug: open-unity-lobbies-api
- collection_type: open
  name: Unity Lobby API
  slug: open-unity-lobby
- collection_type: open
  name: Unity Matchmaker API
  slug: open-unity-matchmaker
- collection_type: open
  name: Unity Analytics Allocations Modules API
  slug: open-unity-modules-api
- collection_type: open
  name: Unity Multiplay Game Server Hosting API
  slug: open-unity-multiplay
- collection_type: open
  name: Unity Analytics Allocations Override Rules API
  slug: open-unity-override-rules-api
- collection_type: open
  name: Unity Player Authentication API
  slug: open-unity-player-authentication
- collection_type: open
  name: Unity Analytics Allocations Player Data API
  slug: open-unity-player-data-api
- collection_type: open
  name: Unity Analytics Allocations Players API
  slug: open-unity-players-api
- collection_type: open
  name: Unity Analytics Allocations Purchases API
  slug: open-unity-purchases-api
- collection_type: open
  name: Unity Analytics Allocations Queries API
  slug: open-unity-queries-api
- collection_type: open
  name: Unity Analytics Allocations Queues API
  slug: open-unity-queues-api
- collection_type: open
  name: Unity Remote Config API
  slug: open-unity-remote-config
- collection_type: open
  name: Unity Analytics Allocations Scores API
  slug: open-unity-scores-api
- collection_type: open
  name: Unity Analytics Allocations Scripts API
  slug: open-unity-scripts-api
- collection_type: open
  name: Unity Analytics Allocations Search API
  slug: open-unity-search-api
- collection_type: open
  name: Unity Analytics Allocations Servers API
  slug: open-unity-servers-api
- collection_type: open
  name: Unity Analytics Allocations Settings API
  slug: open-unity-settings-api
- collection_type: open
  name: Unity Analytics Allocations Tickets API
  slug: open-unity-tickets-api
common:
- group: design
  href: https://artifacts.apis.io/unity/rules/unity-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/unity-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/unity/rules/unity-rules.yml
  title: ''
  type: Spectral
  url: rules/unity-rules.yml
- group: design
  href: https://artifacts.apis.io/unity/rules/unity-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/unity-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/unity/json-ld/unity-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/unity-context.jsonld
- group: design
  href: https://artifacts.apis.io/unity/vocabulary/unity-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/unity-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/unity/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/unity/data-model/unity-data-model.yml
  title: ''
  type: DataModel
  url: data-model/unity-data-model.yml
- group: operate
  href: https://artifacts.apis.io/unity/changelog/unity-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/unity-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.unity.com/
- group: design
  href: https://artifacts.apis.io/unity/errors/unity-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/unity-problem-types.yml
- group: design
  href: https://artifacts.apis.io/unity/conformance/unity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unity-conformance.yml
- group: other
  href: https://artifacts.apis.io/unity/overlays/unity-allocations-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/unity-allocations-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/unity/llms/unity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unity-llms.txt
- group: agent
  href: https://artifacts.apis.io/unity/well-known/unity-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unity-well-known.yml
- group: other
  href: https://artifacts.apis.io/unity/hosts/unity-hosts.yml
  title: ''
  type: Hosts
  url: hosts/unity-hosts.yml
- group: build
  href: https://artifacts.apis.io/unity/integrations/unity-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/unity-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/unity/vendors/unity-vendors.yml
  title: ''
  type: Vendors
  url: vendors/unity-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://unity.com/security
- group: build
  title: ''
  type: SDKs
  url: https://unity.com/glossary/sdk
- group: operate
  title: ''
  type: Roadmap
  url: https://unity.com/roadmap
- group: company
  title: ''
  type: Newsroom
  url: https://unity.com/news
- group: commercial
  href: https://artifacts.apis.io/unity/finops/unity-finops.yml
  title: ''
  type: FinOps
  url: finops/unity-finops.yml
- group: operate
  href: https://artifacts.apis.io/unity/rate-limits/unity-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unity-rate-limits.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://unity.com/products
- group: commercial
  href: https://artifacts.apis.io/unity/plans/unity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unity-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://unity.com
- group: other
  href: https://artifacts.apis.io/unity/capabilities/unity-capability-edges.yml
  title: Unity Business Capability Map
  type: CapabilityMap
  url: capabilities/unity-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/unity/overview
- group: agent
  href: https://artifacts.apis.io/unity/agentic-access/unity-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/unity-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/unity/security/unity-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/unity-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/unity/security/unity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unity-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/unity/authentication/unity-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unity-authentication.yml
- group: design
  href: https://artifacts.apis.io/unity/arazzo/unity-analytics-validate-and-record-workflow.yml
  title: Unity Analytics Validate and Record
  type: Arazzo
  url: arazzo/unity-analytics-validate-and-record-workflow.yml
- group: design
  href: https://artifacts.apis.io/unity/arazzo/unity-anonymous-signin-refresh-workflow.yml
  title: Unity Anonymous Sign-In and Token Refresh
  type: Arazzo
  url: arazzo/unity-anonymous-signin-refresh-workflow.yml
- group: design
  href: https://artifacts.apis.io/unity/arazzo/unity-build-trigger-and-poll-workflow.yml
  title: Unity Build Automation Trigger and Poll
  type: Arazzo
  url: arazzo/unity-build-trigger-and-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/unity/arazzo/unity-cloudcode-deploy-and-run-workflow.yml
  title: Unity Cloud Code Deploy and Run
  type: Arazzo
  url: arazzo/unity-cloudcode-deploy-and-run-workflow.yml
- group: design
  href: https://artifacts.apis.io/unity/arazzo/unity-cloudsave-publish-public-profile-workflow.yml
  title: Unity Cloud Save Publish Public Profile
  type: Arazzo
  url: arazzo/unity-cloudsave-publish-public-profile-workflow.yml
- group: design
  href: https://artifacts.apis.io/unity/arazzo/unity-cloudsave-set-and-query-workflow.yml
  title: Unity Cloud Save Set and Query
  type: Arazzo
  url: arazzo/unity-cloudsave-set-and-query-workflow.yml
- group: design
  href: https://artifacts.apis.io/unity/arazzo/unity-economy-grant-currency-workflow.yml
  title: Unity Economy Grant Currency
  type: Arazzo
  url: arazzo/unity-economy-grant-currency-workflow.yml
- group: design
  href: https://artifacts.apis.io/unity/arazzo/unity-economy-virtual-purchase-workflow.yml
  title: Unity Economy Virtual Purchase
  type: Arazzo
  url: arazzo/unity-economy-virtual-purchase-workflow.yml
- group: design
  href: https://artifacts.apis.io/unity/arazzo/unity-friends-accept-request-workflow.yml
  title: Unity Friends Accept Incoming Request
  type: Arazzo
  url: arazzo/unity-friends-accept-request-workflow.yml
- group: design
  href: https://artifacts.apis.io/unity/arazzo/unity-leaderboard-provision-workflow.yml
  title: Unity Leaderboard Provisioning
  type: Arazzo
  url: arazzo/unity-leaderboard-provision-workflow.yml
- group: design
  href: https://artifacts.apis.io/unity/arazzo/unity-leaderboard-submit-score-workflow.yml
  title: Unity Leaderboard Submit Score and Read Rank
  type: Arazzo
  url: arazzo/unity-leaderboard-submit-score-workflow.yml
- group: design
  href: https://artifacts.apis.io/unity/arazzo/unity-lobby-host-and-query-workflow.yml
  title: Unity Lobby Host and Query
  type: Arazzo
  url: arazzo/unity-lobby-host-and-query-workflow.yml
- group: design
  href: https://artifacts.apis.io/unity/arazzo/unity-lobby-join-by-code-workflow.yml
  title: Unity Lobby Join By Code
  type: Arazzo
  url: arazzo/unity-lobby-join-by-code-workflow.yml
- group: design
  href: https://artifacts.apis.io/unity/arazzo/unity-matchmaker-queue-provision-workflow.yml
  title: Unity Matchmaker Queue Provisioning
  type: Arazzo
  url: arazzo/unity-matchmaker-queue-provision-workflow.yml
- group: design
  href: https://artifacts.apis.io/unity/arazzo/unity-matchmaking-allocate-server-workflow.yml
  title: Unity Matchmaking to Server Allocation
  type: Arazzo
  url: arazzo/unity-matchmaking-allocate-server-workflow.yml
- group: design
  href: https://artifacts.apis.io/unity/arazzo/unity-matchmaking-ticket-poll-workflow.yml
  title: Unity Matchmaking Ticket and Poll
  type: Arazzo
  url: arazzo/unity-matchmaking-ticket-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/unity/arazzo/unity-multiplay-fleet-allocate-workflow.yml
  title: Unity Multiplay Fleet Provisioning and Allocation
  type: Arazzo
  url: arazzo/unity-multiplay-fleet-allocate-workflow.yml
- group: design
  href: https://artifacts.apis.io/unity/arazzo/unity-player-signup-and-link-workflow.yml
  title: Unity Player Sign-Up and Identity Linking
  type: Arazzo
  url: arazzo/unity-player-signup-and-link-workflow.yml
- group: design
  href: https://artifacts.apis.io/unity/arazzo/unity-remote-config-rollout-workflow.yml
  title: Unity Remote Config Feature Rollout
  type: Arazzo
  url: arazzo/unity-remote-config-rollout-workflow.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unity
- group: start
  title: ''
  type: Portal
  url: https://cloud.unity.com
- group: other
  title: ''
  type: Dashboard
  url: https://dashboard.unity3d.com
- group: start
  title: ''
  type: Signup
  url: https://id.unity.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.unity.com
- group: operate
  title: ''
  type: Support
  url: https://support.unity.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unity.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unity.com/legal/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://blog.unity.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Unity-Technologies
- group: docs
  title: ''
  type: APIReference
  url: https://services.docs.unity.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.unity.com/ugs
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.unity.com/ugs/en-us/manual/overview/manual/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://services.docs.unity.com/docs/service-account-auth/
- group: auth
  title: ''
  type: Authentication
  url: https://services.docs.unity.com/docs/client-auth/
- group: commercial
  title: ''
  type: Pricing
  url: https://unity.com/products/gaming-services/pricing
- group: operate
  title: ''
  type: Forums
  url: https://discussions.unity.com/
- group: operate
  title: ''
  type: Community
  url: https://unity.com/community
- group: build
  title: ''
  type: Developer Tools
  url: https://unity.com/developer-tools
- group: operate
  title: ''
  type: FAQ
  url: https://unity.com/faq
- group: design
  title: ''
  type: ErrorCodes
  url: https://services.docs.unity.com/docs/errors/
- group: design
  title: ''
  type: API Lifecycle
  url: https://services.docs.unity.com/docs/api-lifecycle/
- group: operate
  title: ''
  type: ChangeLog
  url: https://unity.com/releases/unity-6/support
- group: other
  title: ''
  type: Marketplace
  url: https://assetstore.unity.com
- group: learn
  title: ''
  type: Learning
  url: https://learn.unity.com
- group: design
  title: ''
  type: SpectralRules
  url: https://raw.githubusercontent.com/api-evangelist/unity/refs/heads/main/rules/unity-spectral-rules.yml
- group: design
  title: ''
  type: Vocabulary
  url: https://raw.githubusercontent.com/api-evangelist/unity/refs/heads/main/vocabulary/unity-vocabulary.yml
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/unity/refs/heads/main/json-ld/unity-context.jsonld
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.unity.com/llms.txt
- group: commercial
  href: https://artifacts.apis.io/unity/terms/unity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/unity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/unity/privacy/unity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/unity-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/unity/compliance/unity-compliance.yml
  title: ''
  type: Attestations
  url: compliance/unity-compliance.yml
- group: other
  href: https://artifacts.apis.io/unity/eligibility/unity-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/unity-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/unity/ai-preferences/unity-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/unity-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/unity/data-license/unity-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/unity-data-license.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.unity.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dashboard.unity3d.com
coverage:
  checked: '2026-12-13'
  detail: Unity documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec could be located.
  evidence:
  - status: 301
    url: https://services.docs.unity.com/
  reason: js-rendered-docs
  state: unreadable
created: '2025-01-08'
description: Unity is a cross‑platform real‑time development platform that provides a comprehensive suite of APIs and services for game development, interactive 3D content creation, and live game operations including multiplayer, analytics, economy, authentication, and DevOps tooling. It powers the world’s leading 3D game engine, enabling developers to build for mobile, PC, console, and XR, acquire players, monetize games, and support industrial applications across a global ecosystem.
examples:
- key_count: 4
  name: Unity Cloud Save Set Player Data Example
  slug: unity-cloud-save-set-player-data-example
- key_count: 4
  name: Unity Economy Make Virtual Purchase Example
  slug: unity-economy-make-virtual-purchase-example
- key_count: 4
  name: Unity Leaderboards Add Player Score Example
  slug: unity-leaderboards-add-player-score-example
- key_count: 4
  name: Unity Lobby Create Lobby Example
  slug: unity-lobby-create-lobby-example
- key_count: 4
  name: Unity Matchmaker Create Ticket Example
  slug: unity-matchmaker-create-ticket-example
- key_count: 4
  name: Unity Player Authentication Sign In Anonymously Example
  slug: unity-player-authentication-sign-in-anonymously-example
finops:
- has_sources: true
  method: derived
  name: Unity Finops
  primary_unit: subscription
  service_category: ''
  slug: unity-finops
  template: false
image: https://unity.com/logo.png
json_schemas:
- name: AllocateServerRequest
  property_count: 1
  slug: unity-allocate-server-request
- name: AllocateServerRequest
  property_count: 1
  slug: unity-allocateserverrequest
- name: Allocation
  property_count: 5
  slug: unity-allocation
- name: AnalyticsEvent
  property_count: 13
  slug: unity-analyticsevent
- name: AnonymousSignInRequest
  property_count: 1
  slug: unity-anonymous-sign-in-request
- name: AnonymousSignInRequest
  property_count: 1
  slug: unity-anonymoussigninrequest
- name: AuthResponse
  property_count: 5
  slug: unity-auth-response
- name: AuthResponse
  property_count: 5
  slug: unity-authresponse
- name: Build_2
  property_count: 6
  slug: unity-build-2
- name: BuildList
  property_count: 1
  slug: unity-build-list
- name: Build
  property_count: 10
  slug: unity-build
- name: BuildTarget
  property_count: 7
  slug: unity-build-target
- name: BuildArtifact
  property_count: 5
  slug: unity-buildartifact
- name: BuildConfiguration
  property_count: 7
  slug: unity-buildconfiguration
- name: BuildList
  property_count: 1
  slug: unity-buildlist
- name: BuildTarget
  property_count: 7
  slug: unity-buildtarget
- name: ConfigList
  property_count: 1
  slug: unity-config-list
- name: Config
  property_count: 7
  slug: unity-config
- name: ConfigList
  property_count: 1
  slug: unity-configlist
- name: CreateBuildRequest
  property_count: 2
  slug: unity-create-build-request
- name: CreateBuildTargetRequest
  property_count: 4
  slug: unity-create-build-target-request
- name: CreateFleetRequest
  property_count: 3
  slug: unity-create-fleet-request
- name: CreateLobbyRequest
  property_count: 5
  slug: unity-create-lobby-request
- name: CreateQueueRequest
  property_count: 4
  slug: unity-create-queue-request
- name: CreateRuleRequest
  property_count: 8
  slug: unity-create-rule-request
- name: CreateScriptRequest
  property_count: 4
  slug: unity-create-script-request
- name: CreateTicketRequest
  property_count: 3
  slug: unity-create-ticket-request
- name: CreateBuildRequest
  property_count: 2
  slug: unity-createbuildrequest
- name: CreateBuildTargetRequest
  property_count: 4
  slug: unity-createbuildtargetrequest
- name: CreateFleetRequest
  property_count: 3
  slug: unity-createfleetrequest
- name: CreateLobbyRequest
  property_count: 5
  slug: unity-createlobbyrequest
- name: CreatePlayerRequest
  property_count: 2
  slug: unity-createplayerrequest
- name: CreateQueueRequest
  property_count: 4
  slug: unity-createqueuerequest
- name: CreateRuleRequest
  property_count: 8
  slug: unity-createrulerequest
- name: CreateScriptRequest
  property_count: 4
  slug: unity-createscriptrequest
- name: CreateTicketRequest
  property_count: 3
  slug: unity-createticketrequest
- name: CurrencyBalance
  property_count: 5
  slug: unity-currency-balance
- name: CurrencyBalanceUpdate
  property_count: 2
  slug: unity-currency-balance-update
- name: CurrencyBalance
  property_count: 5
  slug: unity-currencybalance
- name: CurrencyBalanceUpdate
  property_count: 2
  slug: unity-currencybalanceupdate
- name: DataItem
  property_count: 5
  slug: unity-dataitem
- name: DataObject
  property_count: 3
  slug: unity-dataobject
- name: EconomyConfigList
  property_count: 2
  slug: unity-economy-config-list
- name: Unity Economy Configuration
  property_count: 8
  slug: unity-economy-config
- name: EconomyConfig
  property_count: 8
  slug: unity-economyconfig
- name: EconomyConfigList
  property_count: 2
  slug: unity-economyconfiglist
- name: EscalationRules
  property_count: 2
  slug: unity-escalationrules
- name: ExternalTokenSignInRequest
  property_count: 3
  slug: unity-external-token-sign-in-request
- name: ExternalTokenSignInRequest
  property_count: 3
  slug: unity-externaltokensigninrequest
- name: FieldFilter
  property_count: 3
  slug: unity-fieldfilter
- name: FleetList
  property_count: 1
  slug: unity-fleet-list
- name: Fleet
  property_count: 10
  slug: unity-fleet
- name: FleetList
  property_count: 1
  slug: unity-fleetlist
- name: FriendList
  property_count: 2
  slug: unity-friend-list
- name: FriendRequestList
  property_count: 2
  slug: unity-friend-request-list
- name: FriendList
  property_count: 2
  slug: unity-friendlist
- name: FriendRequestList
  property_count: 2
  slug: unity-friendrequestlist
- name: InventoryItem
  property_count: 7
  slug: unity-inventoryitem
- name: JoinLobbyRequest
  property_count: 2
  slug: unity-join-lobby-request
- name: JoinLobbyRequest
  property_count: 2
  slug: unity-joinlobbyrequest
- name: LeaderboardCreate
  property_count: 5
  slug: unity-leaderboard-create
- name: LeaderboardList
  property_count: 2
  slug: unity-leaderboard-list
- name: Unity Leaderboard
  property_count: 8
  slug: unity-leaderboard
- name: LeaderboardScoreList
  property_count: 4
  slug: unity-leaderboard-score-list
- name: LeaderboardUpdate
  property_count: 3
  slug: unity-leaderboard-update
- name: LeaderboardCreate
  property_count: 5
  slug: unity-leaderboardcreate
- name: LeaderboardList
  property_count: 2
  slug: unity-leaderboardlist
- name: LeaderboardScoreList
  property_count: 4
  slug: unity-leaderboardscorelist
- name: LeaderboardUpdate
  property_count: 3
  slug: unity-leaderboardupdate
- name: LobbyList
  property_count: 2
  slug: unity-lobby-list
- name: Lobby
  property_count: 12
  slug: unity-lobby
- name: LobbyList
  property_count: 2
  slug: unity-lobbylist
- name: LobbyPlayer
  property_count: 4
  slug: unity-lobbyplayer
- name: MatchAssignment
  property_count: 2
  slug: unity-matchassignment
- name: MatchLogic
  property_count: 2
  slug: unity-matchlogic
- name: ModuleList
  property_count: 1
  slug: unity-module-list
- name: Module
  property_count: 6
  slug: unity-module
- name: ModuleList
  property_count: 1
  slug: unity-modulelist
- name: PlayerCurrencyBalances
  property_count: 1
  slug: unity-player-currency-balances
- name: PlayerDataList
  property_count: 2
  slug: unity-player-data-list
- name: PlayerInventory
  property_count: 1
  slug: unity-player-inventory
- name: PlayerList
  property_count: 2
  slug: unity-player-list
- name: Unity Player
  property_count: 5
  slug: unity-player
- name: PlayerScore
  property_count: 7
  slug: unity-player-score
- name: PlayerCurrencyBalances
  property_count: 1
  slug: unity-playercurrencybalances
- name: PlayerDataList
  property_count: 2
  slug: unity-playerdatalist
- name: PlayerInventory
  property_count: 1
  slug: unity-playerinventory
- name: PlayerList
  property_count: 2
  slug: unity-playerlist
- name: PlayerProfile
  property_count: 3
  slug: unity-playerprofile
- name: PlayerScore
  property_count: 7
  slug: unity-playerscore
- name: Pool
  property_count: 4
  slug: unity-pool
- name: Presence
  property_count: 2
  slug: unity-presence
- name: QueryLobbiesRequest
  property_count: 4
  slug: unity-query-lobbies-request
- name: QueryRequest
  property_count: 4
  slug: unity-query-request
- name: QueryFilter
  property_count: 3
  slug: unity-queryfilter
- name: QueryLobbiesRequest
  property_count: 4
  slug: unity-querylobbiesrequest
- name: QueryOrder
  property_count: 2
  slug: unity-queryorder
- name: QueryRequest
  property_count: 4
  slug: unity-queryrequest
- name: QueryResult
  property_count: 4
  slug: unity-queryresult
- name: QueueList
  property_count: 1
  slug: unity-queue-list
- name: Queue
  property_count: 6
  slug: unity-queue
- name: QueueList
  property_count: 1
  slug: unity-queuelist
- name: RecordEventsRequest
  property_count: 1
  slug: unity-record-events-request
- name: RecordEventsRequest
  property_count: 1
  slug: unity-recordeventsrequest
- name: RefreshTokenRequest
  property_count: 1
  slug: unity-refresh-token-request
- name: RefreshTokenRequest
  property_count: 1
  slug: unity-refreshtokenrequest
- name: RelationshipList
  property_count: 1
  slug: unity-relationship-list
- name: Relationship
  property_count: 4
  slug: unity-relationship
- name: RelationshipList
  property_count: 1
  slug: unity-relationshiplist
- name: ResetConfig
  property_count: 3
  slug: unity-resetconfig
- name: RuleList
  property_count: 1
  slug: unity-rule-list
- name: Rule
  property_count: 9
  slug: unity-rule
- name: RuleList
  property_count: 1
  slug: unity-rulelist
- name: RunScriptRequest
  property_count: 1
  slug: unity-run-script-request
- name: RunScriptRequest
  property_count: 1
  slug: unity-runscriptrequest
- name: ScalingSettings
  property_count: 2
  slug: unity-scalingsettings
- name: ScoreSubmission
  property_count: 2
  slug: unity-score-submission
- name: ScoreSubmission
  property_count: 2
  slug: unity-scoresubmission
- name: ScriptList
  property_count: 2
  slug: unity-script-list
- name: ScriptRunResult
  property_count: 1
  slug: unity-script-run-result
- name: Script
  property_count: 7
  slug: unity-script
- name: ScriptList
  property_count: 2
  slug: unity-scriptlist
- name: ScriptParameter
  property_count: 3
  slug: unity-scriptparameter
- name: ScriptRunResult
  property_count: 1
  slug: unity-scriptrunresult
- name: ScriptVersion
  property_count: 2
  slug: unity-scriptversion
- name: ServerList
  property_count: 1
  slug: unity-server-list
- name: Server
  property_count: 7
  slug: unity-server
- name: ServerList
  property_count: 1
  slug: unity-serverlist
- name: SetPlayerDataRequest
  property_count: 1
  slug: unity-set-player-data-request
- name: SetPlayerDataRequest
  property_count: 1
  slug: unity-setplayerdatarequest
- name: Setting
  property_count: 4
  slug: unity-setting
- name: SettingsList
  property_count: 1
  slug: unity-settings-list
- name: SettingsList
  property_count: 1
  slug: unity-settingslist
- name: StartBuildRequest
  property_count: 2
  slug: unity-start-build-request
- name: StartBuildRequest
  property_count: 2
  slug: unity-startbuildrequest
- name: TicketCreated
  property_count: 1
  slug: unity-ticket-created
- name: TicketStatus
  property_count: 3
  slug: unity-ticket-status
- name: TicketAttributes
  property_count: 2
  slug: unity-ticketattributes
- name: TicketCreated
  property_count: 1
  slug: unity-ticketcreated
- name: TicketStatus
  property_count: 3
  slug: unity-ticketstatus
- name: TieringConfig
  property_count: 2
  slug: unity-tieringconfig
- name: Timestamp
  property_count: 1
  slug: unity-timestamp
- name: UnlinkIdentityRequest
  property_count: 1
  slug: unity-unlink-identity-request
- name: UnlinkIdentityRequest
  property_count: 1
  slug: unity-unlinkidentityrequest
- name: UpdateBuildTargetRequest
  property_count: 3
  slug: unity-update-build-target-request
- name: UpdateConfigRequest
  property_count: 2
  slug: unity-update-config-request
- name: UpdateFleetRequest
  property_count: 3
  slug: unity-update-fleet-request
- name: UpdateLobbyRequest
  property_count: 6
  slug: unity-update-lobby-request
- name: UpdatePlayerRequest
  property_count: 1
  slug: unity-update-player-request
- name: UpdateQueueRequest
  property_count: 3
  slug: unity-update-queue-request
- name: UpdateRuleRequest
  property_count: 8
  slug: unity-update-rule-request
- name: UpdateScriptRequest
  property_count: 2
  slug: unity-update-script-request
- name: UpdateBuildTargetRequest
  property_count: 3
  slug: unity-updatebuildtargetrequest
- name: UpdateConfigRequest
  property_count: 2
  slug: unity-updateconfigrequest
- name: UpdateFleetRequest
  property_count: 3
  slug: unity-updatefleetrequest
- name: UpdateLobbyRequest
  property_count: 6
  slug: unity-updatelobbyrequest
- name: UpdatePlayerRequest
  property_count: 1
  slug: unity-updateplayerrequest
- name: UpdateQueueRequest
  property_count: 3
  slug: unity-updatequeuerequest
- name: UpdateRuleRequest
  property_count: 8
  slug: unity-updaterulerequest
- name: UpdateScriptRequest
  property_count: 2
  slug: unity-updatescriptrequest
- name: UsernamePasswordSignInRequest
  property_count: 2
  slug: unity-username-password-sign-in-request
- name: UsernamePasswordSignUpRequest
  property_count: 2
  slug: unity-username-password-sign-up-request
- name: UsernamePasswordSignInRequest
  property_count: 2
  slug: unity-usernamepasswordsigninrequest
- name: UsernamePasswordSignUpRequest
  property_count: 2
  slug: unity-usernamepasswordsignuprequest
- name: ValidationResult
  property_count: 1
  slug: unity-validation-result
- name: ValidationResult
  property_count: 1
  slug: unity-validationresult
- name: VirtualPurchaseRequest
  property_count: 1
  slug: unity-virtual-purchase-request
- name: VirtualPurchaseResult
  property_count: 3
  slug: unity-virtual-purchase-result
- name: VirtualPurchaseRequest
  property_count: 1
  slug: unity-virtualpurchaserequest
- name: VirtualPurchaseResult
  property_count: 3
  slug: unity-virtualpurchaseresult
json_structures:
- name: Unity Lobby Structure
  property_count: 0
  slug: unity-lobby-structure
- name: Unity Player Structure
  property_count: 0
  slug: unity-player-structure
- name: Unity Structure
  property_count: 0
  slug: unity-structure
jsonld:
- class_count: 8
  name: Unity Context
  property_count: 28
  slug: unity-context
layout: provider
modified: '2026-05-19'
name: Unity
nav: Providers
network: true
overview: 'Unity publishes 12 API contracts, indexed on the [APIs.io](https://apis.io/) network as 33 APIs, including Allocations API, Authentication API, Blocks API, and 30 more. Tagged areas include Game Development, Real-Time 3D, Multiplayer, Game Services, and Cloud Gaming.


  The Unity catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  Unity''s developer surface includes changelog, pricing, authentication, developer portal, signup flow, support, engineering blog, and 81 more developer resources.'
plans:
- name: Unity Plans Pricing
  plan_count: 5
  slug: unity-plans-pricing
- name: Unity Price Estimates
  plan_count: 0
  slug: unity-price-estimates
random_paper: 9
rate_limits:
- limit_count: 2
  name: Unity Rate Limits
  slug: unity-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Unity — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: unity-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Unity API Rules
  rule_count: 72
  severity_counts:
    error: 57
    hint: 0
    info: 4
    warn: 11
  slug: unity-rules
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: Unity API Rules
  rule_count: 23
  severity_counts:
    error: 8
    hint: 1
    info: 2
    warn: 12
  slug: unity-spectral-rules
score:
  band: exemplar
  composite: 76.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.24
      facet: regulatory
      mean: 15.1
      score: 30.0
      weight: 0.15
    - against: peer mean
      contribution: 3.18
      facet: upsert
      mean: 7.06
      score: 38.9
      weight: 0.1
    base: 71.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 76.64
  coverage:
    artifact_dirs: 48
    catalog_earned: 87.0
    catalog_earned_first_party: 20.0
    catalog_gap: 28.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 100.0
    contract_governance: 31.8
    contract_quality: 70.2
    developer_ergonomics: 70.2
    discoverability: 71.4
    operational_transparency: 66.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 76.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 96.8
      derived: 0
      marker_coverage: 0.0
      total: 31
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 38.9
screenshot: https://apis.io/screenshots/unity/unity-2026-08-17T130408.png
security:
- kind: authentication
  name: Unity Authentication
  slug: unity-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: Unity Domain Security
  slug: unity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Unity Trust Center
  slug: unity-trust-center
  summary_line: SOC 2
skill_count: 4
skills:
- name: unity-currency-balance-management
  slug: unity-currency-balance-management
  url: https://artifacts.apis.io/unity/skills/unity-currency-balance-management.md
- name: unity-events-record-and-validate
  slug: unity-events-record-and-validate
  url: https://artifacts.apis.io/unity/skills/unity-events-record-and-validate.md
- name: unity-link-external-identity
  slug: unity-link-external-identity
  url: https://artifacts.apis.io/unity/skills/unity-link-external-identity.md
- name: unity-player-data-manage
  slug: unity-player-data-manage
  url: https://artifacts.apis.io/unity/skills/unity-player-data-manage.md
slug: unity
tags:
- Game Development
- Real-Time 3D
- Multiplayer
- Game Services
- Cloud Gaming
- Unity
website: https://unity.com
---
