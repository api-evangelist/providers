---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    openapi_examples: verified
    operation_distinctiveness: distinct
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
  score: 38.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 83
  human_in_the_loop: 4
  name: Lichess Agentic Access
  operation_count: 188
  slug: lichess-agentic-access
  summary_line: 188 operations · 83 acting · 4 human-in-the-loop
api_count: 2
apis:
- baseURL: https://lichess.org
  baseurl_source: declared
  description: Read and write account information and preferences. <https://lichess.org/account/preferences/game-display>
  name: Lichess Account API
  phrasing_intents:
  - id: accountMe
    intent: Get my profile
    question: What public information is stored about my Lichess account?
  - id: accountEmail
    intent: Get my email address
    question: What email address is on my account?
  - id: account
    intent: Get my account preferences
    question: What preferences are set on my account?
  - id: accountKid
    intent: Check my kid mode status
    question: Is kid mode on my account?
  - id: accountKidPost
    intent: Turn kid mode on or off
    question: How do I turn kid mode on or off?
  - id: timeline
    intent: Get my account timeline
    question: What has happened on my account recently?
  phrasing_ops: 6
  slug: lichess-account-api
- baseURL: https://lichess.org
  baseurl_source: declared
  conformant_ops: 1
  description: Access Lichess cloud evaluations database. <https://lichess.org/analysis>
  name: Lichess Analysis API
  phrasing_intents:
  - id: apiCloudEval
    intent: Get a cloud evaluation of a chess position
    question: What is the evaluation of a chess position from the Lichess cloud engine?
  phrasing_ops: 1
  slug: lichess-analysis-api
- baseURL: https://lichess.org
  baseurl_source: declared
  description: 'Play on Lichess with physical boards and third-party clients. Works with normal Lichess accounts. Engine play or assistance is [forbidden](https://lichess.org/page/fair-play). ### Features - [Stream i'
  name: Lichess Board API
  phrasing_intents:
  - id: apiStreamEvent
    intent: Stream my incoming events in real time
    question: How do I see every game start, finish and challenge in real time?
  - id: apiBoardSeek
    intent: Create a seek for a random opponent
    question: How do I create a seek for a random opponent in a rated game?
  - id: boardGameStream
    intent: Stream a game's board state in real time
    question: How do I get real-time updates of a game I'm playing with the Board API?
  - id: boardGameMove
    intent: Make a move in a Board game
    question: How do I make a move in a game played with the Board API?
  - id: boardGameChatPost
    intent: Send a chat message in a game
    question: How do I send a message to my opponent in a game?
  - id: boardGameChatGet
    intent: Read a game's player chat
    question: How do I read the private chat between the two players of a game?
  - id: boardGameAbort
    intent: Abort a game
    question: How do I give up on a game I'm playing?
  - id: boardGameResign
    intent: Resign a game
    question: How do I resign from a game I'm losing?
  phrasing_ops: 13
  slug: lichess-board-api
- baseURL: https://lichess.org
  baseurl_source: declared
  description: Play on Lichess as a bot. Allows engine play. Read the [blog post announcement of lichess bots](https://lichess.org/blog/WvDNticAAMu_mHKP/welcome-lichess-bots). Only works with [Bot accounts](#tag/bot
  name: Lichess Bot API
  phrasing_intents:
  - id: apiStreamEvent
    intent: Stream real-time events for my account
    question: How do I see every game start and finish for my account in real time?
  - id: apiBotOnline
    intent: List online bot users
    question: Which bot accounts are currently online?
  - id: botAccountUpgrade
    intent: Upgrade an account to a Bot account
    question: How do I turn my account into a Bot account so I can use the Bot API?
  - id: botGameStream
    intent: Stream a Bot game's state
    question: How do I get real-time updates about a game I'm playing as a bot?
  - id: botGameMove
    intent: Make a move in a Bot game
    question: How do I make a move in a game played with the Bot API?
  - id: botGameChat
    intent: Send a chat message in a Bot game
    question: How do I post a message in the player or spectator chat of a Bot game?
  - id: botGameChatGet
    intent: Read a Bot game's chat
    question: What has been said in the chat of a Bot game?
  - id: botGameAbort
    intent: Abort a Bot game
    question: How do I give up on a Bot game I'm playing?
  phrasing_ops: 13
  slug: lichess-bot-api
- baseURL: https://lichess.org
  baseurl_source: declared
  conformant_ops: 0
  description: 'Relay chess events on Lichess. [Official broadcasts](https://lichess.org/broadcast) are maintained by Lichess, but you can [create your own broadcasts](https://lichess.org/broadcast/new) to cover any '
  name: Lichess Broadcasts API
  phrasing_intents:
  - id: broadcastsOfficial
    intent: List official chess broadcasts
    question: Which official chess tournaments are currently being broadcast?
  - id: broadcastsTop
    intent: List top chess broadcasts
    question: What are the top chess broadcasts right now?
  - id: broadcastsByUser
    intent: List broadcasts by a user
    question: Which broadcasts has a particular player created?
  - id: broadcastsSearch
    intent: Search official broadcasts
    question: How do I find official tournaments or broadcasts on Lichess?
  - id: broadcastTourCreate
    intent: Create a broadcast tournament
    question: How do I create a broadcast for a chess tournament?
  - id: broadcastTourGet
    intent: Get a broadcast tournament
    question: What are the details of a broadcast tournament?
  - id: broadcastPlayersGet
    intent: List players of a broadcast
    question: Who are the players in a broadcast tournament?
  - id: broadcastPlayerGet
    intent: Get a player in a broadcast
    question: What are the results of a specific player in a broadcast?
  phrasing_ops: 19
  slug: lichess-broadcasts-api
- baseURL: https://lichess.org
  baseurl_source: declared
  description: Create many games for other players. These endpoints are intended for tournament organisers.
  name: Lichess Bulk pairings API
  phrasing_intents:
  - id: bulkPairingList
    intent: List my bulk pairings
    question: Which bulk pairings have I scheduled?
  - id: bulkPairingCreate
    intent: Schedule many games at once
    question: How do I schedule a batch of games for my players?
  - id: bulkPairingStartClocks
    intent: Start clocks on a bulk pairing
    question: How do I start the clocks on a bulk pairing early?
  - id: bulkPairingGet
    intent: Show a bulk pairing
    question: What are the details of one bulk pairing?
  - id: bulkPairingDelete
    intent: Cancel a bulk pairing
    question: How do I cancel a bulk pairing I scheduled?
  - id: bulkPairingIdGamesGet
    intent: Export games from a bulk pairing
    question: Can I download the PGN of the games in a bulk pairing?
  phrasing_ops: 6
  slug: lichess-bulk-pairings-api
- baseURL: https://lichess.org
  baseurl_source: declared
  description: Send and receive challenges to play. To create a lot of challenges, consider [bulk pairing](#tag/bulk-pairings/POST/api/bulk-pairing) instead.
  name: Lichess Challenges API
  phrasing_intents:
  - id: challengeList
    intent: List my challenges
    question: Which challenges have I sent or received?
  - id: challengeCreate
    intent: Challenge a player
    question: How do I challenge a friend to a game?
  - id: challengeShow
    intent: Get a challenge's details
    question: What are the details of a challenge I sent or received?
  - id: challengeAccept
    intent: Accept an incoming challenge
    question: How do I accept an incoming challenge?
  - id: challengeDecline
    intent: Decline an incoming challenge
    question: How do I decline an incoming challenge?
  - id: challengeCancel
    intent: Cancel a challenge
    question: How do I cancel a challenge I sent?
  - id: challengeAi
    intent: Start a game against the Lichess AI
    question: How do I play a game against the Lichess computer opponent?
  - id: challengeOpen
    intent: Open a challenge to any players
    question: How do I create a challenge anyone can join?
  phrasing_ops: 11
  slug: lichess-challenges-api
- baseURL: https://lichess.org
  baseurl_source: declared
  description: '**This API is in alpha and subject to change.** Use or provide external engine analysis. External engines can provide analysis on pages like the [analysis board](https://lichess.org/analysis), running'
  name: Lichess External engine API
  phrasing_intents:
  - id: apiExternalEngineList
    intent: List my registered external engines
    question: Which external chess engines have I registered?
  - id: apiExternalEngineCreate
    intent: Register an external chess engine
    question: How do I register my own chess engine so it can analyse games on Lichess?
  - id: apiExternalEngineGet
    intent: Get an external engine's details
    question: What credentials does one of my registered engines have?
  - id: apiExternalEnginePut
    intent: Update an external engine
    question: Can I change the max threads or hash size of an engine I already registered?
  - id: apiExternalEngineDelete
    intent: Unregister an external engine
    question: How do I unregister a chess engine I no longer use?
  - id: apiExternalEngineAnalyse
    intent: Request analysis from an external engine
    question: How do I ask my registered engine to analyse a position?
  - id: apiExternalEngineAcquire
    intent: Wait for an analysis request
    question: How does my engine provider wait for analysis requests?
  - id: apiExternalEngineSubmit
    intent: Submit analysis results
    question: How do I stream UCI analysis output back to Lichess?
  phrasing_ops: 8
  slug: lichess-external-engine-api
- baseURL: https://lichess.org
  baseurl_source: declared
  conformant_ops: 0
  description: FIDE players and federations from [their public download](https://ratings.fide.com/download_lists.phtml). <https://lichess.org/fide>
  name: Lichess FIDE API
  phrasing_intents:
  - id: fidePlayerGet
    intent: Get a FIDE player's details
    question: What is the FIDE rating of a specific player?
  - id: fidePlayerRatings
    intent: Get a FIDE player's rating history
    question: How has a FIDE player's standard, rapid and blitz ratings changed over time?
  - id: fidePlayerSearch
    intent: Search FIDE players
    question: Which FIDE players match a name or title?
  phrasing_ops: 3
  slug: lichess-fide-api
- baseURL: https://lichess.org
  baseurl_source: declared
  description: Access games played on Lichess. <https://lichess.org/games>
  name: Lichess Games API
  phrasing_intents:
  - id: gamePgn
    intent: Export one game as PGN or JSON
    question: How do I download a single game's PGN or JSON?
  - id: gameChatGet
    intent: Read the spectator chat of a game
    question: Can I read the public spectator chat of a game?
  - id: apiUserCurrentGame
    intent: Get a user's current or last game
    question: How do I see the current game of a player?
  - id: apiGamesUser
    intent: Download all of a user's games
    question: How do I download every game a player has played?
  - id: gamesExportIds
    intent: Download games by ID
    question: How do I download PGN files of games I list by their IDs?
  - id: gamesByUsers
    intent: Stream games played between users
    question: How do I see every game played between a set of chess players?
  - id: gamesByIds
    intent: Stream specific games by ID
    question: How do I get a continuous stream of a few specific games?
  - id: gamesByIdsAdd
    intent: Add games to an existing stream
    question: How do I add more games to a stream I already created?
  phrasing_ops: 13
  slug: lichess-games-api
- baseURL: https://lichess.org
  baseurl_source: declared
  description: Private messages with other players. <https://lichess.org/inbox>
  name: Lichess Messaging API
  phrasing_intents:
  - id: inboxUsername
    intent: Send a private message to a player
    question: How do I send a private message to another player?
  phrasing_ops: 1
  slug: lichess-messaging-api
- baseURL: https://lichess.org
  baseurl_source: declared
  conformant_ops: 0
  description: Lookup positions from the [Lichess opening explorer](https://lichess.org/analysis#explorer). Runs <https://github.com/lichess-org/lila-openingexplorer>. > [!important] > The hostname for these endpoin
  name: Lichess Opening Explorer API
  phrasing_intents:
  - id: openingExplorerMaster
    intent: Explore master games by opening
    question: What do the top grandmaster games look like after a given opening?
  - id: openingExplorerLichess
    intent: Explore all rated games by opening
    question: What does the opening look like in all rated games?
  - id: openingExplorerPlayer
    intent: Explore one player's games by opening
    question: What opening did a specific player play most often?
  - id: openingExplorerMasterGame
    intent: Get a master game's PGN
    question: Can I download the PGN of a specific master game?
  phrasing_ops: 4
  slug: lichess-opening-explorer-api
- baseURL: https://lichess.org
  baseurl_source: declared
  conformant_ops: 2
  description: Fetch and solve [puzzles](https://lichess.org/training), view your puzzle history and dashboard. Our collection of puzzles is in the public domain, you can [download it here](https://database.lichess.
  name: Lichess Puzzles API
  phrasing_intents:
  - id: apiPuzzleDaily
    intent: Get today's daily puzzle
    question: What is the daily chess puzzle of the day?
  - id: apiPuzzleId
    intent: Get a single puzzle by ID
    question: Can I fetch one specific puzzle by its ID?
  - id: apiPuzzleNext
    intent: Get a random puzzle
    question: Can I get a random chess puzzle?
  - id: apiPuzzleBatchSelect
    intent: Get several puzzles on a theme
    question: Can I get a batch of puzzles on a given theme?
  - id: apiPuzzleBatchSolve
    intent: Solve several puzzles at once and update ratings
    question: How do I set many puzzles as solved in one request?
  - id: apiPuzzleActivity
    intent: Download puzzle solve history
    question: What puzzles have I solved recently?
  - id: apiPuzzleReplay
    intent: Get puzzles to replay
    question: Which puzzles do I still need to replay?
  - id: apiPuzzleDashboard
    intent: Get my puzzle dashboard
    question: How am I doing at chess puzzles?
  phrasing_ops: 11
  slug: lichess-puzzles-api
- baseURL: https://lichess.org
  baseurl_source: declared
  description: Access relations between users.
  name: Lichess Relations API
  phrasing_intents:
  - id: apiUserFollowing
    intent: List users I follow
    question: Who am I following on Lichess?
  - id: followUser
    intent: Follow a player
    question: How do I follow a player on Lichess?
  - id: unfollowUser
    intent: Unfollow a player
    question: How do I stop following a player?
  - id: blockUser
    intent: Block a player
    question: How do I block a player?
  - id: unblockUser
    intent: Unblock a player
    question: How do I unblock a player?
  phrasing_ops: 5
  slug: lichess-relations-api
- baseURL: https://lichess.org
  baseurl_source: declared
  conformant_ops: 1
  description: Access simuls played on Lichess. <https://lichess.org/simul>
  name: Lichess Simuls API
  phrasing_intents:
  - id: apiSimul
    intent: List current and recent simultaneous games
    question: Which simultaneous games are currently running?
  phrasing_ops: 1
  slug: lichess-simuls-api
- baseURL: https://lichess.org
  baseurl_source: declared
  description: Access Lichess studies. <https://lichess.org/study>
  name: Lichess Studies API
  phrasing_intents:
  - id: studyChapterPgn
    intent: Export one study chapter as PGN
    question: How do I download a single chapter of a study as PGN?
  - id: studyAllChaptersPgn
    intent: Export all chapters of a study as PGN
    question: Can I download every chapter of a study in one PGN file?
  - id: studyAllChaptersHead
    intent: Get a study's PGN export headers
    question: Can I check when a study's PGN export was last modified without downloading it?
  - id: apiStudyPost
    intent: Create a new study with an empty chapter
    question: How do I create a new study and add an empty chapter to it?
  - id: apiStudyImportPGN
    intent: Import PGN into an existing study
    question: Can I import a PGN file into a study I already own?
  - id: apiStudyChapterTags
    intent: Update a chapter's PGN tags
    question: How do I add or change the PGN tags on a study chapter?
  - id: apiStudyChapterMoves
    intent: Replace a chapter's moves tree
    question: Can I overwrite the entire move tree of a study chapter?
  - id: studyExportAllPgn
    intent: Export all chapters of a user's studies
    question: How do I download every chapter of all my studies as PGN?
  phrasing_ops: 10
  slug: lichess-studies-api
- baseURL: https://lichess.org
  baseurl_source: declared
  description: Lookup positions from the [Lichess tablebase server](https://lichess.org/blog/W3WeMyQAACQAdfAL/7-piece-syzygy-tablebases-are-complete). > [!important] > The hostname for these endpoints is `tablebase.
  name: Lichess Tablebase API
  phrasing_intents:
  - id: tablebaseStandard
    intent: Look up a standard chess position in the tablebase
    question: Is a given standard chess position a win, loss or draw?
  - id: tablebaseAtomic
    intent: Look up an Atomic chess position in the tablebase
    question: Is an Atomic chess position a win, loss or draw?
  - id: antichessAtomic
    intent: Look up an Antichess position in the tablebase
    question: Is an Antichess position a win, loss or draw?
  phrasing_ops: 3
  slug: lichess-tablebase-api
- baseURL: https://lichess.org
  baseurl_source: declared
  conformant_ops: 2
  description: Access and manage Lichess teams and their members. <https://lichess.org/team>
  name: Lichess Teams API
  phrasing_intents:
  - id: apiTeamSwiss
    intent: List a team's Swiss tournaments
    question: Which Swiss tournaments has my team run?
  - id: teamShow
    intent: Get a team's public info
    question: What is the public info for a team?
  - id: teamAll
    intent: List popular teams
    question: Which teams are most popular?
  - id: teamOfUsername
    intent: List teams a player belongs to
    question: Which teams is a player a member of?
  - id: teamSearch
    intent: Search teams by keyword
    question: How do I find a team by name?
  - id: teamIdUsers
    intent: List a team's members
    question: Who are the members of a team?
  - id: apiTeamArena
    intent: List a team's Arena tournaments
    question: Which Arena tournaments has my team run?
  - id: teamIdJoin
    intent: Join a team
    question: How do I join a team?
  phrasing_ops: 14
  slug: lichess-teams-api
- baseURL: https://lichess.org
  baseurl_source: declared
  conformant_ops: 1
  description: Access Arena tournaments played on Lichess. [Official Arena tournaments](https://lichess.org/tournament) are maintained by Lichess, but you can [create your own Arena tournaments](https://lichess.org/
  name: Lichess Tournaments (Arena) API
  phrasing_intents:
  - id: apiTournament
    intent: List current and finished tournaments
    question: What tournaments are running or finished right now?
  - id: apiTournamentPost
    intent: Create an Arena tournament
    question: How do I create a 3+2 Arena tournament for a team battle?
  - id: tournament
    intent: Get an Arena tournament's details
    question: What are the duels and standings of an Arena tournament?
  - id: apiTournamentUpdate
    intent: Update an Arena tournament
    question: Can I change the clock or length of an Arena tournament?
  - id: apiTournamentJoin
    intent: Join an Arena tournament
    question: How do I join an Arena tournament?
  - id: apiTournamentWithdraw
    intent: Pause or leave an Arena tournament
    question: How do I take a break from an Arena tournament?
  - id: apiTournamentTerminate
    intent: Terminate an Arena tournament
    question: How do I end an Arena tournament early?
  - id: apiTournamentTeamBattlePost
    intent: Set teams in a team battle
    question: How do I add teams to a team battle?
  phrasing_ops: 14
  slug: lichess-tournaments-arena-api
- baseURL: https://lichess.org
  baseurl_source: declared
  description: Access Swiss tournaments played on Lichess. [Read more about Swiss tournaments.](https://lichess.org/swiss).
  name: Lichess Tournaments (Swiss) API
  phrasing_intents:
  - id: apiSwissNew
    intent: Create a Swiss team tournament
    question: How do I create a Swiss team tournament on Lichess?
  - id: swiss
    intent: Get a Swiss tournament
    question: What are the details of a Swiss tournament?
  - id: apiSwissUpdate
    intent: Edit a Swiss tournament
    question: Can I change the clock or rounds of an ongoing Swiss tournament?
  - id: apiSwissScheduleNextRound
    intent: Schedule the next round of a Swiss tournament
    question: How do I manually schedule the next round of a Swiss tournament?
  - id: apiSwissJoin
    intent: Join a Swiss tournament
    question: How do I join a Swiss tournament with a password?
  - id: apiSwissWithdraw
    intent: Pause or leave a Swiss tournament
    question: Can I take a break from a Swiss tournament and come back later?
  - id: apiSwissTerminate
    intent: Terminate a Swiss tournament
    question: How do I end a Swiss tournament early?
  - id: swissTrf
    intent: Export a Swiss tournament as TRF
    question: Can I download a Swiss tournament in FIDE TRF format?
  phrasing_ops: 11
  slug: lichess-tournaments-swiss-api
- baseURL: https://lichess.org
  baseurl_source: declared
  conformant_ops: 1
  description: Access Lichess TV channels and games. <https://lichess.org/tv> & <https://lichess.org/games>
  name: Lichess TV API
  phrasing_intents:
  - id: tvChannels
    intent: List the TV channels
    question: Which TV channels are currently showing games?
  - id: tvFeed
    intent: Stream the current TV game
    question: How do I stream the current game on the TV feed?
  - id: tvChannelFeed
    intent: Stream a TV channel's game
    question: How do I stream the game on a specific TV channel?
  - id: tvChannelGames
    intent: List ongoing games on a TV channel
    question: What games are currently on a TV channel?
  phrasing_ops: 4
  slug: lichess-tv-api
- baseURL: https://lichess.org
  baseurl_source: declared
  conformant_ops: 3
  description: 'Access registered users on Lichess. <https://lichess.org/player> - Each user blog exposes an atom (RSS) feed, like <https://lichess.org/@/thibault/blog.atom> - User blogs mashup feed: https://lichess.'
  name: Lichess Users API
  phrasing_intents:
  - id: apiUsersStatus
    intent: Check several players' online status
    question: Is a list of players online right now?
  - id: player
    intent: Get the top 10 players
    question: Who are the top 10 players on Lichess?
  - id: playerTopNbPerfType
    intent: Get a leaderboard for one speed or variant
    question: What is the leaderboard for blitz players?
  - id: apiUser
    intent: Get a player's public profile
    question: What is a player's rating and title?
  - id: apiUserRatingHistory
    intent: Get a player's rating history
    question: How has a player's rating changed over time?
  - id: apiUserPerf
    intent: Get a player's performance stats
    question: What are a player's performance statistics for one speed?
  - id: apiUserActivity
    intent: Get a player's activity feed
    question: What has a player been doing recently?
  - id: apiUsers
    intent: Get up to 300 users by ID
    question: Can I fetch several users' profiles in one request?
  phrasing_ops: 13
  slug: lichess-users-api
- baseURL: https://lichess.org
  baseurl_source: declared
  description: Obtaining and revoking OAuth tokens. [Read about the Lichess API authentication methods and code examples](https://github.com/lichess-org/api/blob/master/example/README.md).
  name: Lichess O Auth API
  phrasing_intents:
  - id: oauth
    intent: Start the OAuth2 authorization code flow
    question: How do I get an authorization code for my Lichess app?
  - id: apiToken
    intent: Exchange an authorization code for an access token
    question: How do I turn an authorization code into an access token?
  - id: apiTokenDelete
    intent: Revoke an access token
    question: How do I revoke the access token I'm currently using?
  - id: tokenTest
    intent: Test up to 1000 OAuth tokens
    question: Can I check whether a batch of OAuth tokens are still valid?
  phrasing_ops: 4
  slug: lichess-oauth-api
artifact_total: 113
asyncapis:
- description: AsyncAPI description of Lichess's streaming surface. Lichess does NOT expose its public real-time API over WebSocket; instead, streams are delivered over plain HTTPS using chunked transfer encoding, w
  name: Lichess Streaming API
  slug: lichess-asyncapi
collections:
- collection_type: postman
  name: Lichess.org API reference Account API
  slug: postman-lichess-account-api
- collection_type: postman
  name: Lichess.org API reference Account Analysis API
  slug: postman-lichess-analysis-api
- collection_type: postman
  name: Lichess.org API reference Account Board API
  slug: postman-lichess-board-api
- collection_type: postman
  name: Lichess.org API reference Account Bot API
  slug: postman-lichess-bot-api
- collection_type: postman
  name: Lichess.org API reference Account Broadcasts API
  slug: postman-lichess-broadcasts-api
- collection_type: postman
  name: Lichess.org API reference Account Bulk pairings API
  slug: postman-lichess-bulk-pairings-api
- collection_type: postman
  name: Lichess.org API reference Account Challenges API
  slug: postman-lichess-challenges-api
- collection_type: postman
  name: Lichess.org API reference Account External engine API
  slug: postman-lichess-external-engine-api
- collection_type: postman
  name: Lichess.org API reference Account FIDE API
  slug: postman-lichess-fide-api
- collection_type: postman
  name: Lichess.org API reference Account Games API
  slug: postman-lichess-games-api
- collection_type: postman
  name: Lichess.org API reference Account Messaging API
  slug: postman-lichess-messaging-api
- collection_type: postman
  name: Lichess.org API reference Account OAuth API
  slug: postman-lichess-oauth-api
- collection_type: postman
  name: Lichess.org API reference Account Opening Explorer API
  slug: postman-lichess-opening-explorer-api
- collection_type: postman
  name: Lichess.org API reference Account Puzzles API
  slug: postman-lichess-puzzles-api
- collection_type: postman
  name: Lichess.org API reference Account Relations API
  slug: postman-lichess-relations-api
- collection_type: postman
  name: Lichess.org API reference Account Simuls API
  slug: postman-lichess-simuls-api
- collection_type: postman
  name: Lichess.org API reference Account Studies API
  slug: postman-lichess-studies-api
- collection_type: postman
  name: Lichess.org API reference Account Tablebase API
  slug: postman-lichess-tablebase-api
- collection_type: postman
  name: Lichess.org API reference Account Teams API
  slug: postman-lichess-teams-api
- collection_type: postman
  name: Lichess.org API reference Account Tournaments (Arena) API
  slug: postman-lichess-tournaments-arena-api
- collection_type: postman
  name: Lichess.org API reference Account Tournaments (Swiss) API
  slug: postman-lichess-tournaments-swiss-api
- collection_type: postman
  name: Lichess.org API reference Account TV API
  slug: postman-lichess-tv-api
- collection_type: postman
  name: Lichess.org API reference Account Users API
  slug: postman-lichess-users-api
- collection_type: open
  name: Lichess.org API reference Account API
  slug: open-lichess-account-api
- collection_type: open
  name: Lichess.org API reference Account Analysis API
  slug: open-lichess-analysis-api
- collection_type: open
  name: Lichess.org API reference Account Board API
  slug: open-lichess-board-api
- collection_type: open
  name: Lichess.org API reference Account Bot API
  slug: open-lichess-bot-api
- collection_type: open
  name: Lichess.org API reference Account Broadcasts API
  slug: open-lichess-broadcasts-api
- collection_type: open
  name: Lichess.org API reference Account Bulk pairings API
  slug: open-lichess-bulk-pairings-api
- collection_type: open
  name: Lichess.org API reference Account Challenges API
  slug: open-lichess-challenges-api
- collection_type: open
  name: Lichess.org API reference Account External engine API
  slug: open-lichess-external-engine-api
- collection_type: open
  name: Lichess.org API reference Account FIDE API
  slug: open-lichess-fide-api
- collection_type: open
  name: Lichess.org API reference Account Games API
  slug: open-lichess-games-api
- collection_type: open
  name: Lichess.org API reference Account Messaging API
  slug: open-lichess-messaging-api
- collection_type: open
  name: Lichess.org API reference Account OAuth API
  slug: open-lichess-oauth-api
- collection_type: open
  name: Lichess.org API reference Account Opening Explorer API
  slug: open-lichess-opening-explorer-api
- collection_type: open
  name: Lichess.org API reference Account Puzzles API
  slug: open-lichess-puzzles-api
- collection_type: open
  name: Lichess.org API reference Account Relations API
  slug: open-lichess-relations-api
- collection_type: open
  name: Lichess.org API reference Account Simuls API
  slug: open-lichess-simuls-api
- collection_type: open
  name: Lichess.org API reference Account Studies API
  slug: open-lichess-studies-api
- collection_type: open
  name: Lichess.org API reference Account Tablebase API
  slug: open-lichess-tablebase-api
- collection_type: open
  name: Lichess.org API reference Account Teams API
  slug: open-lichess-teams-api
- collection_type: open
  name: Lichess.org API reference Account Tournaments (Arena) API
  slug: open-lichess-tournaments-arena-api
- collection_type: open
  name: Lichess.org API reference Account Tournaments (Swiss) API
  slug: open-lichess-tournaments-swiss-api
- collection_type: open
  name: Lichess.org API reference Account TV API
  slug: open-lichess-tv-api
- collection_type: open
  name: Lichess.org API reference Account Users API
  slug: open-lichess-users-api
- collection_type: open
  name: Lichess.org API reference
  slug: open-lichess
common:
- group: design
  href: https://artifacts.apis.io/lichess/rules/lichess-rules.yml
  title: ''
  type: Spectral
  url: rules/lichess-rules.yml
- group: design
  href: https://artifacts.apis.io/lichess/rules/lichess-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/lichess-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/lichess/rules/lichess-asyncapi-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/lichess-asyncapi-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/lichess/vocabulary/lichess-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/lichess-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/lichess/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/lichess/data-model/lichess-data-model.yml
  title: ''
  type: DataModel
  url: data-model/lichess-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/lichess-org/lila/security/policy
- group: design
  href: https://artifacts.apis.io/lichess/errors/lichess-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/lichess-problem-types.yml
- group: design
  href: https://artifacts.apis.io/lichess/conformance/lichess-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lichess-conformance.yml
- group: other
  href: https://artifacts.apis.io/lichess/overlays/lichess-puzzles-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/lichess-puzzles-api-certification-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/lichess/well-known/lichess-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lichess-www-security.txt
- group: auth
  href: https://artifacts.apis.io/lichess/well-known/lichess-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/lichess-security.txt
- group: agent
  href: https://artifacts.apis.io/lichess/well-known/lichess-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lichess-well-known.yml
- group: other
  href: https://artifacts.apis.io/lichess/hosts/lichess-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lichess-hosts.yml
- group: build
  href: https://artifacts.apis.io/lichess/integrations/lichess-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/lichess-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/lichess/vendors/lichess-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lichess-vendors.yml
- group: build
  href: https://artifacts.apis.io/lichess/packages/lichess-packages.yml
  title: ''
  type: Packages
  url: packages/lichess-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://lichess.org/help/contribute
- group: start
  title: ''
  type: SignUp
  url: https://lichess.org/signup
- group: other
  title: ''
  type: Leadership
  url: https://lichess.org/team
- group: operate
  title: ''
  type: ChangeLog
  url: https://lichess.org/changelog
- group: company
  title: ''
  type: Website
  url: https://www.lichess.org/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/lichess/overview
- group: agent
  href: https://artifacts.apis.io/lichess/agentic-access/lichess-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lichess-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lichess/security/lichess-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lichess-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lichess/security/lichess-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lichess-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lichess/authentication/lichess-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lichess-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lichess/scopes/lichess-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lichess-scopes.yml
- group: start
  title: Lichess
  type: Portal
  url: https://lichess.org
- group: docs
  title: API Reference
  type: Documentation
  url: https://lichess.org/api
- group: start
  title: API UI
  type: Sandbox
  url: https://lichess.org/api/ui
- group: start
  title: API Demo
  type: Sandbox
  url: https://lichess-org.github.io/api-demo/
- group: build
  title: Lichess on GitHub
  type: GitHubOrganization
  url: https://github.com/lichess-org
- group: build
  title: Lichess API Documentation Repository
  type: SourceCode
  url: https://github.com/lichess-org/api
- group: build
  title: Lila - Lichess Server
  type: SourceCode
  url: https://github.com/lichess-org/lila
- group: build
  title: scalachess Engine Library
  type: SourceCode
  url: https://github.com/lichess-org/scalachess
- group: build
  title: Chessground Board UI
  type: SourceCode
  url: https://github.com/lichess-org/chessground
- group: build
  title: PGN Viewer
  type: SourceCode
  url: https://github.com/lichess-org/pgn-viewer
- group: build
  title: Lichess Mobile (Flutter)
  type: SourceCode
  url: https://github.com/lichess-org/mobile
- group: build
  title: Berserk - Python Client
  type: SDKs
  url: https://github.com/lichess-org/berserk
- group: build
  title: Chariot - Java Client
  type: SDKs
  url: https://github.com/tors42/chariot
- group: build
  title: Equine - JavaScript/TypeScript Client
  type: SDKs
  url: https://github.com/devjiwonchoi/equine
- group: build
  title: LichessNET - C# Client
  type: SDKs
  url: https://github.com/Rabergsel/LichessNET
- group: build
  title: LichessSharp - .NET Client
  type: SDKs
  url: https://github.com/Dblike/LichessSharp
- group: build
  title: uberserk - MicroPython Client
  type: SDKs
  url: https://github.com/mkomon/uberserk
- group: build
  title: async-lichess-sdk
  type: SDKs
  url: https://pypi.org/project/async-lichess-sdk
- group: build
  title: lichess-bot - Python Bot Reference
  type: Tools
  url: https://github.com/lichess-bot-devs/lichess-bot
- group: build
  title: Fishnet - Distributed Stockfish Analysis
  type: Tools
  url: https://github.com/lichess-org/fishnet
- group: build
  title: External Engine
  type: Tools
  url: https://github.com/lichess-org/external-engine
- group: build
  title: Broadcaster
  type: Tools
  url: https://github.com/lichess-org/broadcaster
- group: build
  title: PGN Mule
  type: Tools
  url: https://github.com/lichess-org/pgn-mule
- group: build
  title: API UI Source
  type: Tools
  url: https://github.com/lichess-org/api-ui
- group: build
  title: OAuth and API Examples
  type: CodeExamples
  url: https://github.com/lichess-org/api/tree/master/example
- group: operate
  title: Lichess Discord
  type: Forums
  url: https://discord.gg/lichess
- group: operate
  title: Lichess Forum
  type: Forums
  url: https://lichess.org/forum
- group: other
  title: Lichess Database Exports
  type: BulkDataDownload
  url: https://database.lichess.org/
- group: auth
  title: Personal Access Token
  type: Authentication
  url: https://lichess.org/account/oauth/token
- group: docs
  title: Lichess Widgets
  type: Documentation
  url: https://lichess.org/developers
- group: auth
  title: OAuth App Registration
  type: Authentication
  url: https://lichess.org/account/oauth/app
- group: commercial
  title: Fair Play Policy
  type: TermsOfService
  url: https://lichess.org/page/fair-play
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://lichess.org/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lichess.org/privacy
- group: build
  title: Source Code
  type: SourceCode
  url: https://lichess.org/source
- group: other
  title: Become a Lichess Patron
  type: Donate
  url: https://lichess.org/patron
- group: operate
  title: Lichess Status
  type: StatusPage
  url: https://status.lichess.org/
- group: company
  title: ''
  type: Blog
  url: https://lichess.org/blog
- group: operate
  title: Rate Limiting
  type: RateLimits
  url: https://lichess.org/api#section/Introduction/Rate-limiting
- group: auth
  title: OAuth and PKCE
  type: Authentication
  url: https://lichess.org/api#tag/OAuth
- group: commercial
  title: AGPL-3.0
  type: License
  url: https://www.gnu.org/licenses/agpl-3.0.txt
- group: commercial
  href: https://artifacts.apis.io/lichess/plans/lichess-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lichess-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lichess/rate-limits/lichess-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lichess-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lichess/terms/lichess-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lichess-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lichess/privacy/lichess-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lichess-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lichess/eligibility/lichess-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lichess-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lichess/ai-preferences/lichess-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lichess-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lichess/data-license/lichess-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lichess-data-license.yml
created: '2026-05-25T00:00:00.000Z'
description: Lichess is a free, ad-free, open-source online chess server operated by a French nonprofit and powered entirely by volunteers and donations. It serves millions of games per day with live play, tournaments, puzzles, studies, broadcasts, analysis, and a public API. The server (lila), engine library (scalachess), mobile app, board UI (chessground), and distributed Stockfish analysis network (fishnet) are all open source under AGPL-3.0, MIT, and GPL-3.0 licenses. The Lichess API provides 185 documented operations across 23 functional areas including Account, Users, Games, Puzzles, Teams, Board, Bot, Challenges, Arena and Swiss Tournaments, Simuls, Studies, Broadcasts, Messaging, OAuth, FIDE, Opening Explorer, Tablebase, External Engine, and Cloud Analysis, with comprehensive ND-JSON streaming support.
features:
- Free, ad-free, open-source online chess server operated by a French nonprofit, funded by donations
- Full OpenAPI 3.1 specification with 185 operations across 23 tags published at github.com/lichess-org/api
- Account, users, relations, and messaging endpoints for managing players and social graph
- Games REST and ND-JSON streaming endpoints for current and historical games, including PGN export
- TV channels and current best games for live broadcast and embedding
- Daily puzzle, puzzle by ID, puzzle activity, and puzzle dashboard endpoints
- Teams API for creating, joining, listing, and managing chess teams
- Board API for playing real-time games with physical boards and third-party clients using regular accounts
- Bot API for programmatic play by accounts upgraded to bot status, with streaming game state
- Challenges API for issuing, accepting, declining, and listing challenges including AI and open challenges
- Bulk pairings for programmatically creating many games at once
- Arena and Swiss tournament APIs including create, update, terminate, join, withdraw, and result export
- Simuls endpoint for current and upcoming simultaneous exhibitions
- Studies API for exporting and importing study chapters in PGN
- Broadcasts API for creating tournaments, rounds, and pushing PGN updates for live event coverage
- FIDE endpoints exposing FIDE player and federation data
- Opening Explorer with Masters database, Lichess database, and player database lookups
- Tablebase endpoint for 7-piece Syzygy endgame results
- External Engine API enabling user-hosted engines to power analysis on lichess.org/analysis
- Cloud evaluation lookup for previously evaluated positions
- OAuth 2.0 Authorization Code Flow with PKCE plus personal access tokens, long-lived (one year typical)
- Newline-delimited JSON (ND-JSON) streaming for events, games, and TV feeds
- Distributed Stockfish analysis network (fishnet) and open client-side Stockfish WASM builds
- Public dataset exports of all rated games, puzzles, and computer evaluations at database.lichess.org
- Official community SDKs in Python (berserk), Java (chariot), JavaScript/TypeScript (equine), .NET, and more
- AGPL-3.0 licensed server (lila), with MIT scalachess engine library and GPL-3.0 mobile and tooling code
image: https://lichess1.org/assets/logo/lichess-pad12.svg
json_schemas:
- name: Lichess Game
  property_count: 20
  slug: lichess-game
- name: Lichess User
  property_count: 16
  slug: lichess-user
jsonld:
- class_count: 55
  name: Lichess Context
  property_count: 16
  slug: lichess-context
layout: provider
modified: '2026-05-25'
name: Lichess
nav: Providers
network: true
overview: 'Lichess publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Account API, Analysis API, Board API, and 20 more. Tagged areas include Chess, Games, Open Source, Non-Profit, and Tournaments.


  The Lichess catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 3 Spectral governance rulesets.


  Lichess'' developer surface includes support, signup flow, changelog, authentication, developer portal, documentation, sandbox, and 69 more developer resources.'
plans:
- name: Lichess Plans Pricing
  plan_count: 2
  slug: lichess-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 16
  name: Lichess Rate Limits
  slug: lichess-rate-limits
rules:
- authorship: generated
  effective_rule_count: 36
  extends:
  - spectral:asyncapi
  name: Lichess — asyncapi rules
  rule_count: 9
  severity_counts:
    error: 1
    hint: 0
    info: 1
    warn: 7
  slug: lichess-asyncapi-spectral-rules
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Lichess — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: lichess-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 11
  extends: []
  name: Lichess API Rules
  rule_count: 11
  severity_counts:
    error: 4
    hint: 0
    info: 1
    warn: 6
  slug: lichess-rules
scopes:
- name: Lichess Scopes
  scope_count: 23
  slug: lichess-scopes
  summary_line: 23 scopes · authorizationCode
score:
  band: strong
  composite: 64.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.05
      facet: regulatory
      mean: 15.1
      score: 42.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 64.72
  coverage:
    artifact_dirs: 42
    catalog_earned: 67.8
    catalog_earned_first_party: 0.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.1
  facets:
    access_clarity: 46.8
    contract_governance: 35.6
    contract_quality: 82.8
    developer_ergonomics: 63.4
    discoverability: 78.6
    operational_transparency: 50.0
  previous_composite: 64.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 42.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/lichess/lichess-2026-06-20T184507.png
security:
- kind: authentication
  name: Lichess Authentication
  slug: lichess-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Lichess Domain Security
  slug: lichess-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Lichess Vulnerability Disclosure
  slug: lichess-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: lichess-create-and-join-arena-tournament
  slug: lichess-create-and-join-arena-tournament
  url: https://artifacts.apis.io/lichess/skills/lichess-create-and-join-arena-tournament.md
- name: lichess-create-and-manage-swiss-tournament
  slug: lichess-create-and-manage-swiss-tournament
  url: https://artifacts.apis.io/lichess/skills/lichess-create-and-manage-swiss-tournament.md
- name: lichess-get-user-profile
  slug: lichess-get-user-profile
  url: https://artifacts.apis.io/lichess/skills/lichess-get-user-profile.md
slug: lichess
tags:
- Chess
- Games
- Open Source
- Non-Profit
- Tournaments
- Puzzles
- Bots
- Streaming
- ND-JSON
- OAuth
- Authentication
website: https://www.lichess.org/
---
