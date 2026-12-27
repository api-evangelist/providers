---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Major League Baseball Agentic Access
  operation_count: 186
  slug: major-league-baseball-agentic-access
  summary_line: 186 operations · 6 acting
api_count: 1
apis:
- description: The MLB Stats API is the modern statistics and game-data service operated by Major League Baseball. It powers official scoreboards, gameday feeds, and downstream applications with endpoints for schedu
  name: MLB Stats API
  slug: mlb-stats-api
- description: The MLB Data Lookup Service is the legacy public data service exposing player search and details, hitting and pitching statistics, projections, team lists and rosters, game type information, date rang
  name: MLB Data Lookup Service API
  slug: mlb-data-lookup-service
- description: Baseball Savant is MLB's public Statcast platform, surfacing pitch- and tracking-level data captured by Statcast cameras and radar in every MLB ballpark. It exposes leaderboards, search tools, visuali
  name: MLB Statcast (Baseball Savant)
  slug: mlb-statcast-baseball-savant
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  description: Operations pertaining to field tracking and analytics.
  name: Major League Baseball Analytics API
  phrasing_intents:
  - id: contextMetricsWithAverages
    intent: Get Statcast context metrics averages for a play
    question: Can I get the average context metrics for a Statcast play?
  - id: contextMetricsWithAveragesPost
    intent: Post to context metrics averages for a play
    question: Can I POST to the context metrics averages endpoint for a play?
  - id: homeRunBallparks
    intent: Get ballparks where a home run was hit
    question: Which ballparks have a home run from a given play?
  - id: contextMetrics
    intent: Get raw field tracking data for a play
    question: Where can I find the raw coordinate tracking data for a single play?
  - id: parsedJsonFormattedAnalytics
    intent: Get parsed tracking data for a play
    question: Can I get the parsed JSON tracking data for a Statcast play?
  - id: gameGuids
    intent: List play GUIDs for a game
    question: What Statcast GUIDs exist for every play in a game?
  - id: gameLastPitch
    intent: Get the last pitch of several games
    question: What was the final pitch of a list of games?
  - id: gameGuidsFromPostgresRange
    intent: List tracking GUIDs for a date range
    question: Can I get Statcast GUIDs for a date range?
  phrasing_ops: 9
  slug: major-league-baseball-analytics-api
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  description: The attendance endpoints handle game and season attendance and openings numbers by team.
  name: Major League Baseball Attendance API
  phrasing_intents:
  - id: getTeamAttendance
    intent: Get attendance for a team
    question: How many fans attended a particular team's home games?
  - id: getTeamAttendance_1
    intent: Get attendance for a team by POST
    question: Can I send a team attendance request in a POST body?
  phrasing_ops: 2
  slug: major-league-baseball-attendance-api
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  conformant_ops: 0
  description: The awards endpoints allow users to lookup award information and recipients.
  name: Major League Baseball Awards API
  phrasing_intents:
  - id: awardRecipients
    intent: List recipients of an award
    question: Who won the MVP award in a given season?
  - id: awards
    intent: Look up an award
    question: What does a particular award consist of?
  - id: awards_1
    intent: Get one award's details
    question: What does a specific award cover?
  phrasing_ops: 3
  slug: major-league-baseball-awards-api
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  description: Operations pertaining to bat tracking data
  name: Major League Baseball Bat Tracking API
  phrasing_intents:
  - id: batTracking
    intent: Get bat tracking data for a play
    question: How do I get bat tracking data for a specific plate appearance?
  phrasing_ops: 1
  slug: major-league-baseball-bat-tracking-api
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  description: Operations pertaining to biomechanical data
  name: Major League Baseball Biomechanics API
  phrasing_intents:
  - id: biomechanical
    intent: Get a player's biomechanics for a play
    question: How do I pull a pitcher's throwing mechanics for one play?
  phrasing_ops: 1
  slug: major-league-baseball-biomechanics-api
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  description: The broadcast endpoints return information pertaining to broadcasters.
  name: Major League Baseball Broadcast API
  phrasing_intents:
  - id: getBroadcasts
    intent: Get broadcasts for specific broadcasters
    question: Which MLB broadcasts are tied to a particular broadcaster?
  phrasing_ops: 1
  slug: major-league-baseball-broadcast-api
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  conformant_ops: 0
  description: The conference endpoint returns data specific to the PCL (Pacific Coast League) which was historically divided into separate conferences.
  name: Major League Baseball Conference API
  phrasing_intents:
  - id: conferences
    intent: Get conference info
    question: What does the Pacific Coast League conference contain?
  - id: conferences_1
    intent: Get a PCL conference
    question: What are the details of one PCL conference?
  phrasing_ops: 2
  slug: major-league-baseball-conference-api
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  conformant_ops: 0
  description: Config elements
  name: Major League Baseball Config API
  phrasing_intents:
  - id: jobTypes
    intent: List job types
    question: What job types does the Stats API define?
  - id: updateJobTypes
    intent: Update job types
    question: How do I change the job types used for tracking?
  - id: gameStatus
    intent: List game status types
    question: What game statuses can a game be in?
  - id: updateGameStatuses
    intent: Clear all game status types
    question: Can I clear the game status types?
  - id: windDirection
    intent: List wind direction options
    question: What wind direction options can a game record?
  - id: weatherTrajectoryConfidences
    intent: List weather trajectory options
    question: What weather trajectory confidence options exist?
  - id: violationTypes
    intent: List violation types
    question: What violation types are available?
  - id: transactionTypes
    intent: List hit trajectory options
    question: What hit trajectory options exist?
  phrasing_ops: 49
  slug: major-league-baseball-config-api
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  conformant_ops: 0
  description: Operations pertaining to divisions
  name: Major League Baseball Division API
  phrasing_intents:
  - id: divisions
    intent: Look up a major league baseball division
    question: Which divisions are part of a given league?
  - id: divisions_1
    intent: Get one baseball division
    question: What are the details of a single division?
  phrasing_ops: 2
  slug: major-league-baseball-division-api
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  conformant_ops: 0
  description: Operations pertaining to MLB BaseballDraft
  name: Major League Baseball Draft API
  phrasing_intents:
  - id: latestDraftPicks
    intent: See the latest draft picks and next picks
    question: Who was the most recent player drafted and which teams pick next?
  - id: draftProspects
    intent: Browse draft prospects
    question: Which college prospects are still undrafted in the MLB draft?
  - id: draftProspects_1
    intent: Browse draft prospects for a year
    question: Can I get the full list of draft prospects for a given year?
  - id: draftPicks
    intent: View drafted players
    question: Which players were drafted in a given year?
  - id: draftPicks_1
    intent: List drafted baseball players
    question: Which players were drafted by a team in a given year?
  phrasing_ops: 5
  slug: major-league-baseball-draft-api
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  conformant_ops: 0
  description: Operations pertaining to games
  name: Major League Baseball Game API
  phrasing_intents:
  - id: playByPlay
    intent: Get the play-by-play of a game
    question: How do I get every pitch and play in a baseball game?
  - id: linescore
    intent: Get the game linescore
    question: What is the current score and inning of a game?
  - id: colorFeed
    intent: Get the full color feed of a game
    question: Can I get the complete color feed of a game for replay?
  - id: colorTimestamps
    intent: List timestamps for a game's color feed
    question: Which timestamps can I use to replay a game's color feed?
  - id: content
    intent: Get a game's highlights and media
    question: Where can I find the highlights and media for a game?
  - id: boxscore
    intent: Get a game's boxscore
    question: What are the final boxscore stats for a game?
  - id: getGameWithMetrics
    intent: Get a game with its metrics
    question: Can I get a game's metrics along with its basic info?
  - id: getWinProbability
    intent: Get a game's win probability
    question: What is the win probability for a team at a given moment?
  phrasing_ops: 13
  slug: major-league-baseball-game-api
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  conformant_ops: 0
  description: The Game Pace API from Major League Baseball — 1 operation(s) for game pace.
  name: Major League Baseball Game Pace API
  phrasing_intents:
  - id: gamePace
    intent: Get game pace statistics
    question: How long do games take to play on average?
  phrasing_ops: 1
  slug: major-league-baseball-game-pace-api
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  conformant_ops: 0
  description: Operations pertaining to high/low stats
  name: Major League Baseball High/Low API
  phrasing_intents:
  - id: highLow
    intent: Get player or team high/low stats
    question: Who holds the single-game record for most home runs in a game?
  - id: highLowStats_1
    intent: List high/low stat types
    question: What kinds of high and low stats can I request?
  phrasing_ops: 2
  slug: major-league-baseball-high-low-api
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  description: Operations pertaining to home run derby
  name: Major League Baseball Homerun Derby API
  phrasing_intents:
  - id: homeRunDerbyPool
    intent: Get a home run derby pool
    question: What does the home run derby pool look like for a game?
  - id: homeRunDerbyPool_1
    intent: Get the home run derby pool for a game
    question: How do I pull the home run derby pool for a specific game?
  - id: homeRunDerbyBracket
    intent: Get a home run derby bracket
    question: What are the matchups in a home run derby bracket?
  - id: homeRunDerbyBracket_1
    intent: View home run derby info via the base derby endpoint
    question: Where do I get the basic home run derby object for a game ID?
  - id: homeRunDerbyBracket_2
    intent: Get a game's home run derby bracket by game ID
    question: What does the bracket look like for home run derby game 511101?
  - id: homeRunDerbyBracket_3
    intent: View a home run derby bracket via the generic path
    question: Which endpoint returns a derby bracket without the game ID in the URL path?
  phrasing_ops: 6
  slug: major-league-baseball-homerun-derby-api
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  conformant_ops: 0
  description: Operations pertaining to jobs
  name: Major League Baseball Job API
  phrasing_intents:
  - id: getJobsByType
    intent: List jobs by type
    question: Which umpires are assigned to games on a given date?
  - id: umpires
    intent: List umpires assigned to games
    question: Who are the umpires scheduled for a game on a particular date?
  - id: umpireSchedule
    intent: Get an umpire's game schedule
    question: Which game is a specific umpire scheduled for in a given season?
  - id: officialScorers
    intent: List official scorers
    question: Which official scorers are assigned to games on a given date?
  - id: datacasters
    intent: Get jobs by type
    question: Which jobs run for a given sport?
  phrasing_ops: 5
  slug: major-league-baseball-job-api
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  conformant_ops: 10
  description: Operations pertaining to leagues
  name: Major League Baseball League API
  phrasing_intents:
  - id: league
    intent: Get a league's info by ID
    question: How do I look up one baseball league's details by its ID?
  - id: leagueIdsUpdate
    intent: Update the league cache
    question: How do I refresh the cached league data for a sport?
  - id: league_2
    intent: Get league info by ID (plural path)
    question: Is there a plural-leagues path for looking up one league by ID?
  - id: leagueIdsUpdate_1
    intent: Update the league cache (plural path)
    question: Can I update the league cache through the plural-leagues path?
  - id: allStarWriteIns
    intent: Get All-Star write-ins for a league
    question: How do I see fan-written-in All-Star players for a league?
  - id: allStarWriteIns_1
    intent: Get All-Star write-ins for a league (plural path)
    question: Is there a plural-leagues path for All-Star write-ins?
  - id: allStarFinalVote
    intent: Get the All-Star final vote for a league
    question: How do I see the final All-Star vote results for a league?
  - id: allStarFinalVote_1
    intent: Get the All-Star final vote for a league (plural path)
    question: Is there a plural-leagues path for the All-Star final vote?
  phrasing_ops: 14
  slug: major-league-baseball-league-api
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  conformant_ops: 0
  description: Operations pertaining to milestones
  name: Major League Baseball Milestones API
  phrasing_intents:
  - id: milestones
    intent: List pending and achieved milestones
    question: Which player milestones are still pending for a given season?
  - id: milestoneLookups
    intent: List available milestone types
    question: What milestone types can I look up?
  phrasing_ops: 2
  slug: major-league-baseball-milestones-api
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  conformant_ops: 0
  description: Operations pertaining to players
  name: Major League Baseball Person API
  phrasing_intents:
  - id: stats_3
    intent: Get a player's stats for a season
    question: How do I get a player's stats for a single season?
  - id: statsMetrics
    intent: Get a player's metric log stats
    question: How do I see a player's metric log stats for a game type?
  - id: currentGameStats
    intent: Get a player's stats for a specific game
    question: How do I see a player's stats in a particular game?
  - id: currentGameStats_1
    intent: Get a player's stats in the current game
    question: How do I see a player's stats in the game that is currently in progress?
  - id: award
    intent: Get a player's awards
    question: Which awards has a player won?
  - id: person
    intent: Get a player's biographical information
    question: How do I get a player's biographical information by ID?
  - id: person_1
    intent: Get a player, coach or umpire's bio
    question: How do I look up the bio and stats for a player by ID?
  - id: search
    intent: Search players by name
    question: How do I find a player by name?
  phrasing_ops: 10
  slug: major-league-baseball-person-api
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  description: The Predictions API from Major League Baseball — 2 operation(s) for predictions.
  name: Major League Baseball Predictions API
  phrasing_intents:
  - id: getProps
    intent: Get play-level predictions for a batter and pitcher
    question: What is the predicted run expectancy for a righty batter versus a lefty pitcher at a specific ballpark?
  - id: getPropsAdjust
    intent: Adjust play-level prop predictions
    question: Can I adjust a play-level prop prediction for a specific count?
  phrasing_ops: 2
  slug: major-league-baseball-predictions-api
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  description: The Reviews API from Major League Baseball — 1 operation(s) for reviews.
  name: Major League Baseball Reviews API
  phrasing_intents:
  - id: getReviewInfo
    intent: Get review info for a game
    question: Can I pull review info for a game in a specific season?
  phrasing_ops: 1
  slug: major-league-baseball-reviews-api
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  conformant_ops: 0
  description: Operations pertaining to schedules
  name: Major League Baseball Schedule API
  phrasing_intents:
  - id: postseasonSchedule_1
    intent: Get the postseason schedule (legacy)
    question: Is there an older legacy endpoint for the postseason schedule?
  - id: postseasonSchedule
    intent: Get the postseason schedule for a season
    question: What games are scheduled in the current postseason?
  - id: trackingEventsSchedule
    intent: Get tracking events schedules
    question: Can I pull schedules for tracking events like player movements?
  - id: schedulePrivate
    intent: Get private schedules
    question: Can I pull private schedules with authentication and no cache?
  - id: schedulePrivate_1
    intent: Get a private schedule type for a team
    question: How do I pull a team's private schedule with authentication?
  - id: tuneIn
    intent: Get postseason tune-in schedules
    question: Where can I get the postseason tune-in schedule?
  - id: postseasonScheduleSeries
    intent: Get postseason series schedules
    question: Can I get the schedule for a specific postseason series?
  - id: tieGames
    intent: Get tie game schedules
    question: Which games ended in a tie for a season?
  phrasing_ops: 10
  slug: major-league-baseball-schedule-api
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  conformant_ops: 0
  description: Operations pertaining to seasons
  name: Major League Baseball Season API
  phrasing_intents:
  - id: allSeasons
    intent: List all seasons for a division, league or sport
    question: What seasons have been played in a given division?
  - id: seasons
    intent: Get season information for a sport
    question: What does a season consist of for a given sport?
  - id: seasons_1
    intent: Get a season's info by season id
    question: How do I look up a season by its season id?
  phrasing_ops: 3
  slug: major-league-baseball-season-api
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  description: Operations pertaining to skeletal data
  name: Major League Baseball Skeletal API
  phrasing_intents:
  - id: skeletalDataFileNames
    intent: List chunked skeletal data files for a play
    question: Which chunked skeletal data files exist for a play in a game?
  - id: skeletalChunked
    intent: Download a chunked skeletal data file for a play
    question: How do I download the actual skeletal tracking data for a play?
  phrasing_ops: 2
  slug: major-league-baseball-skeletal-api
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  conformant_ops: 0
  description: Operations pertaining to sports
  name: Major League Baseball Sports API
  phrasing_intents:
  - id: sportPlayers
    intent: List players in a sport
    question: Which players are on the roster for a given sport?
  - id: allSportBallot
    intent: Get the MLB ballot for a sport
    question: Where do I get the full MLB ballot for a sport?
  - id: sports
    intent: Look up a sport
    question: What sports can I look up?
  - id: sports_1
    intent: Look up a sport's top-level organization
    question: What top-level information does MLB return for a given sport ID?
  phrasing_ops: 4
  slug: major-league-baseball-sports-api
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  conformant_ops: 0
  description: Operations pertaining to teams
  name: Major League Baseball Standings API
  phrasing_intents:
  - id: standings
    intent: Get standings for a league
    question: Where do my favorite team's standings rank in a given league?
  - id: standings_1
    intent: Show standings for a league
    question: What are the standings for a league in a given season?
  phrasing_ops: 2
  slug: major-league-baseball-standings-api
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  conformant_ops: 0
  description: Operations pertaining to stats
  name: Major League Baseball Stats API
  phrasing_intents:
  - id: stats_2
    intent: Get player and team stats
    question: How do I get a player's batting average for a season?
  - id: beastStats
    intent: Search plays by event or pitch
    question: Can I find every home run hit by a right-handed batter?
  - id: metricStats
    intent: Get a player's metric stats
    question: What is a player's exit velocity and launch angle for a season?
  - id: leaders_2
    intent: Get leaders for a stat
    question: Who leads the league in home runs this season?
  - id: groupedStats
    intent: Get grouped baseball stats
    question: How do I get a player's batting average against a certain pitcher?
  - id: getStolenBaseProbability
    intent: Get stolen base probability for a play
    question: What is the probability a runner stole a base in a given play?
  - id: getSprayChart
    intent: Get a batter's spray chart
    question: Where does a batter hit the ball most often?
  - id: getOutsAboveAverage
    intent: Get outs above average for a play
    question: How many outs above average did a batter produce in a game?
  phrasing_ops: 9
  slug: major-league-baseball-stats-api
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  conformant_ops: 0
  description: Endpoints for stats streaks
  name: Major League Baseball Streaks API
  phrasing_intents:
  - id: getStreaks
    intent: List player streaks
    question: What is the longest hitting streak in a season?
  - id: highLowStats
    intent: List valid streak parameters
    question: What streak types and thresholds can I request?
  phrasing_ops: 2
  slug: major-league-baseball-streaks-api
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  conformant_ops: 2
  description: Operations pertaining to teams
  name: Major League Baseball Teams API
  phrasing_intents:
  - id: alumni
    intent: List a team's alumni
    question: Who played for a team in a given season?
  - id: updateAlumni
    intent: Update a team's alumni roster
    question: How do I add or remove players from a team's alumni list?
  - id: stats
    intent: Get a team's stats for a season
    question: What are a team's batting and pitching stats for a season?
  - id: roster
    intent: View a team's roster for a date
    question: Who was on a team's roster on a particular game date?
  - id: roster_1
    intent: View a team's roster by roster type
    question: Can I pull a team's roster for a single roster type?
  - id: personnel
    intent: List a team's coaches
    question: Who are the coaches on a team?
  - id: leaders
    intent: Get a team's stat leaders
    question: Who are a team's top hitters and pitchers this season?
  - id: allTeams
    intent: Get historical records for a team
    question: What are a team's historical records over several seasons?
  phrasing_ops: 16
  slug: major-league-baseball-teams-api
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  description: Operations pertaining to transactions
  name: Major League Baseball Transactions API
  phrasing_intents:
  - id: transactions
    intent: List player transactions
    question: How do I see a player's transactions for a date?
  phrasing_ops: 1
  slug: major-league-baseball-transactions-api
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  conformant_ops: 0
  description: Operations pertaining to venues
  name: Major League Baseball Venues API
  phrasing_intents:
  - id: venues
    intent: Get MLB venue details
    question: Which MLB team plays at a specific ballpark?
  - id: venues_1
    intent: Get a ballpark's details
    question: What are the details of one specific ballpark?
  phrasing_ops: 2
  slug: major-league-baseball-venues-api
- baseURL: https://statsapi.mlb.com
  baseurl_source: spec
  description: The Weather API from Major League Baseball — 4 operation(s) for weather.
  name: Major League Baseball Weather API
  phrasing_intents:
  - id: weatherFull
    intent: Get full weather for a venue
    question: What is the full weather forecast for a ballpark?
  - id: weatherBasic
    intent: Get basic weather for a venue
    question: What is the current weather at a ballpark?
  - id: weatherDataBasedOnPlay
    intent: Get weather for a play in a game
    question: What were the weather conditions during a specific play?
  - id: weatherForecast
    intent: Get a game's weather forecast
    question: What is the forecasted weather for a game?
  phrasing_ops: 4
  slug: major-league-baseball-weather-api
artifact_total: 125
collections:
- collection_type: open
  name: Stats API Documentation Analytics API
  slug: open-major-league-baseball-analytics-api
- collection_type: open
  name: Stats API Documentation Analytics Attendance API
  slug: open-major-league-baseball-attendance-api
- collection_type: open
  name: Stats API Documentation Analytics Awards API
  slug: open-major-league-baseball-awards-api
- collection_type: open
  name: Stats API Documentation Analytics Bat Tracking API
  slug: open-major-league-baseball-bat-tracking-api
- collection_type: open
  name: Stats API Documentation Analytics Biomechanics API
  slug: open-major-league-baseball-biomechanics-api
- collection_type: open
  name: Stats API Documentation Analytics Broadcast API
  slug: open-major-league-baseball-broadcast-api
- collection_type: open
  name: Stats API Documentation Analytics Conference API
  slug: open-major-league-baseball-conference-api
- collection_type: open
  name: Stats API Documentation Analytics Config API
  slug: open-major-league-baseball-config-api
- collection_type: open
  name: Stats API Documentation Analytics Division API
  slug: open-major-league-baseball-division-api
- collection_type: open
  name: Stats API Documentation Analytics Draft API
  slug: open-major-league-baseball-draft-api
- collection_type: open
  name: Stats API Documentation Analytics Game API
  slug: open-major-league-baseball-game-api
- collection_type: open
  name: Stats API Documentation Analytics Game Pace API
  slug: open-major-league-baseball-game-pace-api
- collection_type: open
  name: Stats API Documentation Analytics High/Low API
  slug: open-major-league-baseball-high-low-api
- collection_type: open
  name: Stats API Documentation Analytics Homerun Derby API
  slug: open-major-league-baseball-homerun-derby-api
- collection_type: open
  name: Stats API Documentation Analytics Job API
  slug: open-major-league-baseball-job-api
- collection_type: open
  name: Stats API Documentation Analytics League API
  slug: open-major-league-baseball-league-api
- collection_type: open
  name: Stats API Documentation Analytics Milestones API
  slug: open-major-league-baseball-milestones-api
- collection_type: open
  name: Stats API Documentation Analytics Person API
  slug: open-major-league-baseball-person-api
- collection_type: open
  name: Stats API Documentation Analytics Predictions API
  slug: open-major-league-baseball-predictions-api
- collection_type: open
  name: Stats API Documentation Analytics Schedule API
  slug: open-major-league-baseball-schedule-api
- collection_type: open
  name: Stats API Documentation Analytics Season API
  slug: open-major-league-baseball-season-api
- collection_type: open
  name: Stats API Documentation Analytics Skeletal API
  slug: open-major-league-baseball-skeletal-api
- collection_type: open
  name: Stats API Documentation Analytics Sports API
  slug: open-major-league-baseball-sports-api
- collection_type: open
  name: Stats API Documentation Analytics Standings API
  slug: open-major-league-baseball-standings-api
- collection_type: open
  name: API Documentation Analytics Stats API
  slug: open-major-league-baseball-stats-api
- collection_type: open
  name: Stats API Documentation Analytics Streaks API
  slug: open-major-league-baseball-streaks-api
- collection_type: open
  name: Stats API Documentation Analytics Teams API
  slug: open-major-league-baseball-teams-api
- collection_type: open
  name: Stats API Documentation Analytics Transactions API
  slug: open-major-league-baseball-transactions-api
- collection_type: open
  name: Stats API Documentation Analytics Venues API
  slug: open-major-league-baseball-venues-api
- collection_type: open
  name: Stats API Documentation Analytics Weather API
  slug: open-major-league-baseball-weather-api
- collection_type: open
  name: Stats API Documentation
  slug: open-major-league-baseball
common:
- group: design
  href: https://artifacts.apis.io/major-league-baseball/rules/major-league-baseball-rules.yml
  title: ''
  type: Spectral
  url: rules/major-league-baseball-rules.yml
- group: design
  href: https://artifacts.apis.io/major-league-baseball/json-ld/major-league-baseball-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/major-league-baseball-context.jsonld
- group: design
  href: https://artifacts.apis.io/major-league-baseball/vocabulary/major-league-baseball-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/major-league-baseball-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/major-league-baseball/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/major-league-baseball/data-model/major-league-baseball-data-model.yml
  title: ''
  type: DataModel
  url: data-model/major-league-baseball-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://www.mlb.com/official-information/terms-of-use
- group: design
  href: https://artifacts.apis.io/major-league-baseball/conformance/major-league-baseball-conformance.yml
  title: ''
  type: Conformance
  url: conformance/major-league-baseball-conformance.yml
- group: other
  href: https://artifacts.apis.io/major-league-baseball/overlays/major-league-baseball-analytics-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/major-league-baseball-analytics-api-certification-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/major-league-baseball/well-known/major-league-baseball-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/major-league-baseball-security.txt
- group: agent
  href: https://artifacts.apis.io/major-league-baseball/well-known/major-league-baseball-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/major-league-baseball-well-known.yml
- group: other
  href: https://artifacts.apis.io/major-league-baseball/hosts/major-league-baseball-hosts.yml
  title: ''
  type: Hosts
  url: hosts/major-league-baseball-hosts.yml
- group: other
  href: https://artifacts.apis.io/major-league-baseball/vendors/major-league-baseball-vendors.yml
  title: ''
  type: Vendors
  url: vendors/major-league-baseball-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mlb.com/official-information/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://support.mlb.com/s/?&affiliateID=mlbMENU
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mlb.com/official-information/privacy-policy
- group: other
  href: https://artifacts.apis.io/major-league-baseball/capabilities/major-league-baseball-capability-edges.yml
  title: Major League Baseball Business Capability Map
  type: CapabilityMap
  url: capabilities/major-league-baseball-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/major-league-baseball/agentic-access/major-league-baseball-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/major-league-baseball-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/major-league-baseball/security/major-league-baseball-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/major-league-baseball-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/major-league-baseball/security/major-league-baseball-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/major-league-baseball-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/major-league-baseball
- group: company
  title: ''
  type: Website
  url: https://www.mlb.com/
- group: company
  title: ''
  type: News
  url: https://www.mlb.com/news
- group: other
  title: ''
  type: Stats
  url: https://www.mlb.com/stats
- group: other
  title: ''
  type: Standings
  url: https://www.mlb.com/standings
- group: other
  title: ''
  type: Schedule
  url: https://www.mlb.com/schedule
- group: other
  title: ''
  type: Teams
  url: https://www.mlb.com/team
- group: other
  title: ''
  type: Players
  url: https://www.mlb.com/players
- group: company
  title: ''
  type: Careers
  url: https://www.mlb.com/careers
- group: company
  title: ''
  type: Blog
  url: https://www.mlb.com/feeds/news/rss.xml
created: '2026-05-05'
description: Major League Baseball (MLB) is the professional baseball organization of the United States and Canada, operating the National League and American League with 30 teams. MLB Advanced Media (now part of MLB) provides public stats and game data through the MLB Stats API and the legacy MLB Data (lookup service) API, used by teams, broadcasters, analysts, and a wide community of developers building stats sites, fantasy applications, and analytical tools. MLB also exposes Statcast data through Baseball Savant. There is no general-purpose self-service developer portal with terms or signup; the APIs are widely consumed but are formally intended for partner use.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/major-league-baseball.png
json_schemas:
- name: AnalyticsGameMetadataWrapperRestObject
  property_count: 3
  slug: major-league-baseball-analytics-game-metadata-wrapper-rest-object
- name: AnalyticsPlayMetadataRestObject
  property_count: 42
  slug: major-league-baseball-analytics-play-metadata-rest-object
- name: AnalyticsPlayMetadataWrapperRestObject
  property_count: 3
  slug: major-league-baseball-analytics-play-metadata-wrapper-rest-object
- name: AnalyticsRestObject
  property_count: 17
  slug: major-league-baseball-analytics-rest-object
- name: AttendanceRestObject
  property_count: 3
  slug: major-league-baseball-attendance-rest-object
- name: AwardsRestObject
  property_count: 2
  slug: major-league-baseball-awards-rest-object
- name: BaseballBoxscoreRestObject
  property_count: 5
  slug: major-league-baseball-baseball-boxscore-rest-object
- name: BaseballDraftLatestRestObject
  property_count: 4
  slug: major-league-baseball-baseball-draft-latest-rest-object
- name: BaseballDraftListRestObject
  property_count: 2
  slug: major-league-baseball-baseball-draft-list-rest-object
- name: BaseballGameContextRestObject
  property_count: 9
  slug: major-league-baseball-baseball-game-context-rest-object
- name: BaseballLinescoreRestObject
  property_count: 16
  slug: major-league-baseball-baseball-linescore-rest-object
- name: BaseballPlayRestObject
  property_count: 16
  slug: major-league-baseball-baseball-play-rest-object
- name: BaseballPosition
  property_count: 0
  slug: major-league-baseball-baseball-position
- name: BaseballStatsTypeRestObject
  property_count: 8
  slug: major-league-baseball-baseball-stats-type-rest-object
- name: BatTrackingRestObject
  property_count: 7
  slug: major-league-baseball-bat-tracking-rest-object
- name: BroadcastRestObject
  property_count: 11
  slug: major-league-baseball-broadcast-rest-object
- name: CalculatedMetricRestObject
  property_count: 29
  slug: major-league-baseball-calculated-metric-rest-object
- name: ConferencesRestObject
  property_count: 2
  slug: major-league-baseball-conferences-rest-object
- name: DivisionsRestObject
  property_count: 2
  slug: major-league-baseball-divisions-rest-object
- name: FreeAgentListRestObject
  property_count: 4
  slug: major-league-baseball-free-agent-list-rest-object
- name: GameContentRestObject
  property_count: 7
  slug: major-league-baseball-game-content-rest-object
- name: GamePaceWrapperRestObject
  property_count: 4
  slug: major-league-baseball-game-pace-wrapper-rest-object
- name: GroupByEnum
  property_count: 0
  slug: major-league-baseball-group-by-enum
- name: HighLowWrapperRestObject
  property_count: 2
  slug: major-league-baseball-high-low-wrapper-rest-object
- name: HomeRunDerbyRestObject
  property_count: 5
  slug: major-league-baseball-home-run-derby-rest-object
- name: LeagueLeaderContainerRestObject
  property_count: 2
  slug: major-league-baseball-league-leader-container-rest-object
- name: LeaguesRestObject
  property_count: 2
  slug: major-league-baseball-leagues-rest-object
- name: MilestoneContainerRestObject
  property_count: 2
  slug: major-league-baseball-milestone-container-rest-object
- name: PeopleRestObject
  property_count: 3
  slug: major-league-baseball-people-rest-object
- name: PostseasonScheduleRestObject
  property_count: 7
  slug: major-league-baseball-postseason-schedule-rest-object
- name: ProspectListRestObject
  property_count: 6
  slug: major-league-baseball-prospect-list-rest-object
- name: RosterRestObject
  property_count: 6
  slug: major-league-baseball-roster-rest-object
- name: RuleSettingsRestObject
  property_count: 18
  slug: major-league-baseball-rule-settings-rest-object
- name: RunnerDetailType
  property_count: 0
  slug: major-league-baseball-runner-detail-type
- name: ScheduleRestObject
  property_count: 8
  slug: major-league-baseball-schedule-rest-object
- name: SeasonsRestObject
  property_count: 2
  slug: major-league-baseball-seasons-rest-object
- name: SkeletalDataWrapperRestObject
  property_count: 2
  slug: major-league-baseball-skeletal-data-wrapper-rest-object
- name: SkeletalFileData
  property_count: 2
  slug: major-league-baseball-skeletal-file-data
- name: SportsRestObject
  property_count: 2
  slug: major-league-baseball-sports-rest-object
- name: StandingsRestObject
  property_count: 3
  slug: major-league-baseball-standings-rest-object
- name: StatContainerRestObject
  property_count: 17
  slug: major-league-baseball-stat-container-rest-object
- name: StatSearchConfigRestObject
  property_count: 8
  slug: major-league-baseball-stat-search-config-rest-object
- name: StatType
  property_count: 0
  slug: major-league-baseball-stat-type
- name: StatsRestObject
  property_count: 2
  slug: major-league-baseball-stats-rest-object
- name: StreaksWrapperRestObject
  property_count: 2
  slug: major-league-baseball-streaks-wrapper-rest-object
- name: TeamLeaderContainerRestObject
  property_count: 2
  slug: major-league-baseball-team-leader-container-rest-object
- name: TeamsRestObject
  property_count: 2
  slug: major-league-baseball-teams-rest-object
- name: TransactionsRestObject
  property_count: 2
  slug: major-league-baseball-transactions-rest-object
- name: VenuesRestObject
  property_count: 2
  slug: major-league-baseball-venues-rest-object
- name: WeatherWrapperRestObject
  property_count: 3
  slug: major-league-baseball-weather-wrapper-rest-object
jsonld:
- class_count: 120
  name: Major League Baseball Context
  property_count: 936
  slug: major-league-baseball-context
layout: provider
modified: '2026-05-16'
name: Major League Baseball
nav: Providers
network: true
overview: 'Major League Baseball publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 34 APIs, including Analytics API, Attendance API, Awards API, and 31 more. Tagged areas include Analytics, Baseball, Entertainment, Media, and Sports.


  The Major League Baseball catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Major League Baseball''s developer surface includes support, product news, engineering blog, and 26 more developer resources.'
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Major League Baseball API Rules
  rule_count: 45
  severity_counts:
    error: 32
    hint: 0
    info: 5
    warn: 8
  slug: major-league-baseball-rules
score:
  band: thin
  composite: 36.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.67
      facet: regulatory
      mean: 15.1
      score: 32.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.67
  coverage:
    artifact_dirs: 25
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.2
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 61.9
    developer_ergonomics: 25.0
    discoverability: 69.6
    operational_transparency: 9.5
  previous_composite: 36.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 31
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/major-league-baseball/major-league-baseball-2026-10-11T190820.png
security:
- kind: domain-security
  name: Major League Baseball Domain Security
  slug: major-league-baseball-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Major League Baseball Vulnerability Disclosure
  slug: major-league-baseball-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: major-league-baseball-fetch-game-analytics
  slug: major-league-baseball-fetch-game-analytics
  url: https://artifacts.apis.io/major-league-baseball/skills/major-league-baseball-fetch-game-analytics.md
- name: major-league-baseball-get-league-info
  slug: major-league-baseball-get-league-info
  url: https://artifacts.apis.io/major-league-baseball/skills/major-league-baseball-get-league-info.md
- name: major-league-baseball-get-schedule
  slug: major-league-baseball-get-schedule
  url: https://artifacts.apis.io/major-league-baseball/skills/major-league-baseball-get-schedule.md
- name: major-league-baseball-get-team-attendance
  slug: major-league-baseball-get-team-attendance
  url: https://artifacts.apis.io/major-league-baseball/skills/major-league-baseball-get-team-attendance.md
- name: major-league-baseball-get-team-roster-and-stats
  slug: major-league-baseball-get-team-roster-and-stats
  url: https://artifacts.apis.io/major-league-baseball/skills/major-league-baseball-get-team-roster-and-stats.md
slug: major-league-baseball
tags:
- Analytics
- Baseball
- Entertainment
- Media
- Sports
- Sports Data
- Statistics
website: https://www.mlb.com/
---
