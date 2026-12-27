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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
api_count: 15
apis:
- baseURL: https://api.isportsapi.com/
  baseurl_source: declared
  conformant_ops: 5
  description: The Basketball Common API API from iSports API — 5 operation(s) for basketball common api.
  name: iSports API Basketball Common API
  phrasing_intents:
  - id: getBasketballScheduleModify
    intent: Get basketball schedule changes from the last 24 hours
    question: Which basketball matches had their time changed or were deleted in the last day?
  - id: getBasketballScheduleBasic
    intent: Get the basketball schedule and results
    question: What are the basketball matches scheduled for today?
  - id: getBasketballLeagueBasic
    intent: Get a basketball league or cup profile
    question: What are the basic details of a basketball league?
  - id: getBasketballCountry
    intent: List countries covered by the basketball API
    question: Which countries does the basketball API cover?
  - id: getBasketballBookmaker
    intent: List bookmakers supported by the basketball API
    question: Which bookmakers does the basketball API support?
  phrasing_ops: 5
  slug: isports-api-basketball-common-api-api
- baseURL: https://api.isportsapi.com/
  baseurl_source: declared
  conformant_ops: 1
  description: The Basketball Live animation API from iSports API — 1 operation(s) for basketball live animation.
  name: iSports API Basketball Live animation API
  phrasing_intents:
  - id: getBasketballLiveanimationSchedule
    intent: Get live basketball animation results
    question: What were the results of live basketball animation matches in the last few hours?
  phrasing_ops: 1
  slug: isports-api-basketball-live-animation-api
- baseURL: https://api.isportsapi.com/
  baseurl_source: declared
  conformant_ops: 7
  description: The Basketball Live Data API from iSports API — 7 operation(s) for basketball live data.
  name: iSports API Basketball Live Data API
  phrasing_intents:
  - id: getBasketballLivescoresChanges
    intent: Get basketball livescore changes
    question: Which basketball scores changed in the last 15 seconds?
  - id: getBasketballLivescores
    intent: Get today's basketball livescores
    question: What are the current livescores for today's basketball matches?
  - id: getBasketballSchedule
    intent: Get basketball schedule and results
    question: What are the scheduled basketball matches for a given date?
  - id: getBasketballLineups
    intent: Get basketball match lineups
    question: What are the confirmed starting lineups for a basketball match?
  - id: getBasketballTransfer
    intent: Get NBA player transfers
    question: Which NBA players have transferred in the last month?
  - id: getBasketballLivetextList
    intent: List matches with live text
    question: Which basketball matches have live text coverage today?
  - id: getBasketballLivetext
    intent: Get live text for a basketball match
    question: What is happening in a live basketball game as it plays, in text?
  phrasing_ops: 7
  slug: isports-api-basketball-live-data-api
- baseURL: https://api.isportsapi.com/
  baseurl_source: declared
  conformant_ops: 6
  description: The Basketball Odds API from iSports API — 7 operation(s) for basketball odds.
  name: iSports API Basketball Odds API
  phrasing_intents:
  - id: getBasketballOddsFulltime
    intent: Get full-time pre-match and in-play odds
    question: Where can I get full-time spread, money line and total odds for basketball?
  - id: getBasketballOddsFulltimeChanges
    intent: Track full-time odds changes
    question: What has changed in full-time basketball odds over the last 30 seconds?
  - id: getBasketballOddsHalf
    intent: Get pre-match halftime odds
    question: What are the pre-match halftime spread and total odds for basketball?
  - id: getBasketballOddsQuarter
    intent: Get pre-match quarter odds
    question: What are the pre-match odds for each basketball quarter?
  - id: getBasketballOddsHistory
    intent: Get historical basketball odds
    question: What were the basketball odds for a past date?
  - id: getBasketballOddsEuropeanAll
    intent: Get Money Line odds from many bookmakers
    question: Which bookmakers offer Money Line odds for basketball?
  - id: getBasketballOddsInplay
    intent: Get in-play basketball odds
    question: What are the live in-play odds for a basketball game?
  phrasing_ops: 7
  slug: isports-api-basketball-odds-api
- baseURL: https://api.isportsapi.com/
  baseurl_source: declared
  conformant_ops: 4
  description: The Basketball Profile API from iSports API — 7 operation(s) for basketball profile.
  name: iSports API Basketball Profile API
  phrasing_intents:
  - id: getBasketballTeam
    intent: Get a basketball team profile
    question: What is the city, venue and coach of a basketball team?
  - id: getBasketballPlayer
    intent: Get basketball player profiles
    question: Where can I get profile details for every basketball player?
  - id: getBasketballCupqualify
    intent: Get basketball cup stage types
    question: What stage types exist for a basketball cup?
  - id: getBasketballPlayoffs
    intent: Get basketball playoffs stage types
    question: What stage types exist for a basketball league's playoffs?
  - id: getBasketballLeague
    intent: Get a basketball league or cup profile
    question: What are the rules and ranking format of a basketball league?
  - id: getBasketballTeamSearch
    intent: Search basketball teams by name
    question: How do I find a basketball team by its name?
  - id: getBasketballPlayerSearch
    intent: Search basketball players by name
    question: How do I find a basketball player by their name?
  phrasing_ops: 7
  slug: isports-api-basketball-profile-api
- baseURL: https://api.isportsapi.com/
  baseurl_source: declared
  conformant_ops: 1
  description: The Basketball Stats API from iSports API — 4 operation(s) for basketball stats.
  name: iSports API Basketball Stats API
  phrasing_intents:
  - id: getBasketballStandingLeague
    intent: Get league standings
    question: Where can I see the current standings for a basketball league?
  - id: getBasketballStandingCup
    intent: Get cup standings
    question: What are the standings in a cup competition like the Champions Cup?
  - id: getBasketballStats
    intent: Get match statistics
    question: What are the technical statistics for a basketball match?
  - id: getBasketballAnalysis
    intent: Get match analysis
    question: How are the teams in a match performing against each other historically?
  phrasing_ops: 4
  slug: isports-api-basketball-stats-api
- baseURL: https://api.isportsapi.com/
  baseurl_source: declared
  conformant_ops: 8
  description: The Football Common API API from iSports API — 8 operation(s) for football common api.
  name: iSports API Football Common API
  phrasing_intents:
  - id: getFootballScheduleModify
    intent: Get match deletion and kick-off time changes
    question: Which football matches were deleted or had their kick-off time changed in the last 12 hours?
  - id: getFootballScheduleBasic
    intent: Get basic football match schedules and results
    question: What are the basic details of a football match on a given date?
  - id: getFootballLeagueBasic
    intent: Get basic football league and cup profiles
    question: What basic information is available for a football league or cup?
  - id: getFootballCountry
    intent: List football countries and IDs
    question: Which countries are supported for football data?
  - id: getFootballBookmaker
    intent: List bookmakers for European odds
    question: Which bookmakers provide European market odds?
  - id: getFootballOddsBooks
    intent: List bookmakers for Asian odds
    question: Which bookmakers cover Asian handicap and over/under odds?
  - id: getFootballTeamModify
    intent: Get football team ID merge and deletion records
    question: Which football teams were merged or deleted in the last 7 days?
  - id: getFootballPlayerModify
    intent: Get football player ID merge and deletion records
    question: Which football players were merged or deleted in the last 7 days?
  phrasing_ops: 8
  slug: isports-api-football-common-api-api
- baseURL: https://api.isportsapi.com/
  baseurl_source: declared
  conformant_ops: 1
  description: The Football European Odds (200+ Agencies) API from iSports API — 1 operation(s) for football european odds (200+ agencies).
  name: iSports API Football European Odds (200+ Agencies) API
  phrasing_intents:
  - id: getFootballOddsEuropeanAll
    intent: Get European 1X2 odds from 200+ bookmakers
    question: What are the 1X2 odds for every match across 200+ European bookmakers?
  phrasing_ops: 1
  slug: isports-api-football-european-odds-200-agencies-api
- baseURL: https://api.isportsapi.com/
  baseurl_source: declared
  conformant_ops: 1
  description: The Football Live animation API from iSports API — 1 operation(s) for football live animation.
  name: iSports API Football Live animation API
  phrasing_intents:
  - id: getFootballLiveanimationSchedule
    intent: Get football match schedule and results for live animation
    question: How do I get the football match schedule and results for live animation?
  phrasing_ops: 1
  slug: isports-api-football-live-animation-api
- baseURL: https://api.isportsapi.com/
  baseurl_source: declared
  conformant_ops: 6
  description: The Football Live Data API from iSports API — 13 operation(s) for football live data.
  name: iSports API Football Live Data API
  phrasing_intents:
  - id: getFootballLivescoresChanges
    intent: Get livescore changes from the last 20 seconds
    question: Which football matches had livescore updates in the last 20 seconds?
  - id: getFootballEvents
    intent: Get football match events
    question: How do I get goals, cards and substitutions for today's football matches?
  - id: getFootballStats
    intent: Get real-time football team stats
    question: What are the current team stats for a football match?
  - id: getFootballLineups
    intent: Get football match lineups
    question: Who is starting in a football match and who is on the bench?
  - id: getFootballLivescores
    intent: Get livescores for today's football matches
    question: What are the current livescores for all football matches today?
  - id: getFootballSchedule
    intent: Get football match schedule and results
    question: What is the football schedule for a given date?
  - id: getFootballEventsCorner
    intent: Get football corner kick events
    question: How many corners have been taken in a football match so far?
  - id: getFootballInjury
    intent: Get player injuries and suspensions
    question: Which football players are injured or suspended for upcoming matches?
  phrasing_ops: 13
  slug: isports-api-football-live-data-api
- baseURL: https://api.isportsapi.com/
  baseurl_source: declared
  description: The Football Multiple languages API from iSports API — 6 operation(s) for football multiple languages.
  name: iSports API Football Multiple languages API
  slug: isports-api-football-multiple-languages-api
- baseURL: https://api.isportsapi.com/
  baseurl_source: declared
  description: The Football Odds (18 Agencies) API from iSports API — 12 operation(s) for football odds (18 agencies).
  name: iSports API Football Odds (18 Agencies) API
  phrasing_intents:
  - id: getFootballOddsMain
    intent: Get pre-match and in-play football odds
    question: Can I pull pre-match and in-play Asian Handicap, 1X2 and over/under odds for matches over the next 14 days?
  - id: getFootballOddsMainChanges
    intent: Get live odds changes for main markets
    question: How do I sync a real-time local odds database with live changes to main markets?
  - id: getFootballOddsMainHistory
    intent: Get pre-match opening and closing odds
    question: What were the opening and closing odds for the main football markets today?
  - id: getFootballOddsMainFuture
    intent: Get future pre-match odds for main markets
    question: What pre-match odds are available for matches starting more than 10 days away on main markets?
  - id: getFootballOddsAllHistory
    intent: Get historical odds for all handicap lines
    question: Can I see every handicap and goal line a bookmaker offered on a finished match?
  - id: getFootballOddsEuropeanHalf
    intent: Get half-time 1X2 odds
    question: What half-time 1X2 odds are available for a match?
  - id: getFootballOddsAll
    intent: Get pre-match and in-play odds across all lines
    question: Can I pull all handicap, 1X2 and over/under lines for matches over the next 14 days?
  - id: getFootballOddsAllChanges
    intent: Get live odds changes across all lines
    question: How do I get incremental updates for every market line?
  phrasing_ops: 12
  slug: isports-api-football-odds-18-agencies-api
- baseURL: https://api.isportsapi.com/
  baseurl_source: declared
  description: The Football Other Odds API from iSports API — 23 operation(s) for football other odds.
  name: iSports API Football Other Odds API
  phrasing_intents:
  - id: getFootballOddsTeamtoscorePrematch
    intent: Get pre-match first/last team to score odds
    question: Which team is most likely to score first or last in a match before it starts?
  - id: getFootballOddsOddevenPrematch
    intent: Get pre-match odd/even goals odds
    question: Is the total number of goals in a match expected to be odd or even before kickoff?
  - id: getFootballOddsTotalgoalsPrematch
    intent: Get pre-match total goals odds
    question: What are the pre-match over/under odds for the total number of goals in a match?
  - id: getFootballOddsHalffullPrematch
    intent: Get pre-match half-time/full-time odds
    question: What are the pre-match half-time/full-time odds for a match?
  - id: getFootballOddsScorePrematch
    intent: Get pre-match correct score odds
    question: What are the pre-match odds for each possible final scoreline?
  - id: getFootballOddsScoreHalfPrematch
    intent: Get pre-match half-time correct score odds
    question: What are the pre-match odds for the half-time scoreline?
  - id: getFootballOddsCornershandicapPrematch
    intent: Get pre-match handicap corners odds
    question: What are the pre-match Asian handicap odds for corners?
  - id: getFootballOddsCornerstotalPrematch
    intent: Get pre-match total corners odds
    question: What are the pre-match over/under odds for total corners?
  phrasing_ops: 23
  slug: isports-api-football-other-odds-api
- baseURL: https://api.isportsapi.com/
  baseurl_source: declared
  description: The Football Profile API from iSports API — 8 operation(s) for football profile.
  name: iSports API Football Profile API
  phrasing_intents:
  - id: getFootballTeam
    intent: Get a football team's profile
    question: What are the founding date, home venue and coaching staff of a football team?
  - id: getFootballPlayer
    intent: Get a football player's profile
    question: How do I get a player's club and national team records?
  - id: getFootballLeague
    intent: Get a league or cup profile
    question: What is the current season and competition structure of a league?
  - id: getFootballLeagueSub
    intent: Get a league's sub-league structure
    question: How many rounds and seasons does each division of a league cover?
  - id: getFootballReferee
    intent: Get a referee's profile and stats
    question: What are a referee's card-issuing averages and win percentages?
  - id: getFootballLeagueStage
    intent: Get a cup's stage structure
    question: How are the qualifying rounds and knockout phases of a cup configured?
  - id: getFootballTeamSearch
    intent: Search football teams by name
    question: How do I find a football team's ID from its name?
  - id: getFootballPlayerSearch
    intent: Search football players by name
    question: How do I find a player's ID when I only know their name?
  phrasing_ops: 8
  slug: isports-api-football-profile-api
- baseURL: https://api.isportsapi.com/
  baseurl_source: declared
  description: The Football Stats API from iSports API — 10 operation(s) for football stats.
  name: iSports API Football Stats API
  phrasing_intents:
  - id: getFootballPlayerstatsMatchList
    intent: List matches with player stats
    question: Which matches in the last 24 hours have player technical stats?
  - id: getFootballStandingLeagueGetsub
    intent: List sub-leagues and stages of a league
    question: What sub-leagues and stages make up a league?
  - id: getFootballTopscorer
    intent: Get the top scorer of a league or cup
    question: Who is the top scorer in a league this season?
  - id: getFootballPlayerstatsMatch
    intent: Get player stats for a match
    question: How do I get technical player stats for a single match?
  - id: getFootballStandingLeague
    intent: Get league standings
    question: What are the league standings for a division or stage?
  - id: getFootballStandingCup
    intent: Get cup group stage standings
    question: What are the group stage standings of a cup competition?
  - id: getFootballFifaranking
    intent: Get FIFA national and club rankings
    question: What are the current FIFA rankings for national teams?
  - id: getFootballPlayerstatsLeagueList
    intent: List leagues with seasonal player stats
    question: Which leagues have seasonal player stats available?
  phrasing_ops: 10
  slug: isports-api-football-stats-api
artifact_total: 152
collections:
- collection_type: open
  name: iSports Basketball Common API API
  slug: open-isports-api-basketball-common-api-api
- collection_type: open
  name: iSports Basketball Live animation API
  slug: open-isports-api-basketball-live-animation-api
- collection_type: open
  name: iSports Basketball Live Data API
  slug: open-isports-api-basketball-live-data-api
- collection_type: open
  name: iSports Basketball Odds API
  slug: open-isports-api-basketball-odds-api
- collection_type: open
  name: iSports Basketball Profile API
  slug: open-isports-api-basketball-profile-api
- collection_type: open
  name: iSports Basketball Stats API
  slug: open-isports-api-basketball-stats-api
- collection_type: open
  name: iSports Football Common API API
  slug: open-isports-api-football-common-api-api
- collection_type: open
  name: iSports Football European Odds (200+ Agencies) Football European Odds (200+ Agencies) API
  slug: open-isports-api-football-european-odds-200-agencies-api
- collection_type: open
  name: iSports Football Live animation API
  slug: open-isports-api-football-live-animation-api
- collection_type: open
  name: iSports Football Live Data API
  slug: open-isports-api-football-live-data-api
- collection_type: open
  name: iSports Football Multiple languages API
  slug: open-isports-api-football-multiple-languages-api
- collection_type: open
  name: iSports Football Odds (18 Agencies) Football Odds (18 Agencies) API
  slug: open-isports-api-football-odds-18-agencies-api
- collection_type: open
  name: iSports Football Other Odds API
  slug: open-isports-api-football-other-odds-api
- collection_type: open
  name: iSports Football Profile API
  slug: open-isports-api-football-profile-api
- collection_type: open
  name: iSports Football Stats API
  slug: open-isports-api-football-stats-api
common:
- group: company
  title: ''
  type: Website
  url: https://www.isportsapi.com/
- group: other
  href: https://artifacts.apis.io/isports-api/overlays/isports-api-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/isports-api-openapi-overlay.yaml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.isportsapi.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://www.isportsapi.com/en/docs.html
- group: docs
  title: ''
  type: APIReference
  url: https://www.isportsapi.com/en/docs.html
- group: start
  title: ''
  type: GettingStarted
  url: https://www.isportsapi.com/en/docs.html?id=news_0
- group: operate
  title: ''
  type: Support
  url: https://www.isportsapi.com/en/faq/support-26.html
- group: company
  title: ''
  type: Blog
  url: https://www.isportsapi.com/en/blog-list/all.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/isportsapiofficial
- group: commercial
  title: ''
  type: Pricing
  url: https://www.isportsapi.com/en/products/football.html
- group: start
  title: ''
  type: SignUp
  url: https://www.isportsapi.com/en/auth/register
- group: start
  title: ''
  type: Login
  url: https://www.isportsapi.com/en/auth/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.isportsapi.com/en/home/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.isportsapi.com/en/home/privacy.html
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/isportsapi-1841883/isports-api/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.isportsapi.com/en/docs.html?id=log_1
- group: operate
  href: https://artifacts.apis.io/isports-api/changelog/isports-api-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/isports-api-changelog.yml
- group: auth
  href: https://artifacts.apis.io/isports-api/authentication/isports-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/isports-api-authentication.yml
- group: design
  href: https://artifacts.apis.io/isports-api/conventions/isports-api-conventions.yml
  title: ''
  type: Conventions
  url: conventions/isports-api-conventions.yml
- group: design
  href: https://artifacts.apis.io/isports-api/lifecycle/isports-api-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/isports-api-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/isports-api/conformance/isports-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/isports-api-conformance.yml
- group: build
  href: https://artifacts.apis.io/isports-api/packages/isports-api-packages.yml
  title: ''
  type: Packages
  url: packages/isports-api-packages.yml
- group: build
  href: https://artifacts.apis.io/isports-api/packages/isports-api-packages.yml
  title: ''
  type: SDKs
  url: packages/isports-api-packages.yml
- group: design
  href: https://artifacts.apis.io/isports-api/components/isports-api-components.yml
  title: ''
  type: Components
  url: components/isports-api-components.yml
- group: start
  href: https://artifacts.apis.io/isports-api/sandbox/isports-api-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/isports-api-sandbox.yml
- group: commercial
  href: https://artifacts.apis.io/isports-api/plans/isports-api-plans.yml
  title: ''
  type: Plans
  url: plans/isports-api-plans.yml
- group: operate
  href: https://artifacts.apis.io/isports-api/rate-limits/isports-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/isports-api-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/isports-api/security/isports-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/isports-api-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/isports-api/llms/isports-api-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/isports-api-llms.txt
- group: agent
  href: https://artifacts.apis.io/isports-api/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/isports-api/terms/isports-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/isports-api-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/isports-api/privacy/isports-api-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/isports-api-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/isports-api/eligibility/isports-api-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/isports-api-eligibility.yml
created: '2026-07-28'
description: 'iSports API is a sports-data provider selling key-authenticated REST/HTTP feeds for football (soccer) and basketball to sportsbooks, media sites and app developers. The catalogue covers 2,000+ football leagues and cups and 800+ basketball leagues and cups across 113 documented GET endpoints: livescores and delta feeds, schedules and results, match events and shooting data, lineups, live text commentary, team, player and referee profiles, transfers, league and cup standings, player and match statistics, FIFA rankings, multi-language name packs, and pre-match, in-play, future and historical odds from 200+ bookmakers. It also ships iframe-embeddable live-animation and livescore widgets. Every response uses the same {code, message, data} envelope returned over HTTP 200, authenticated with an api_key query parameter, and is sold as per-product monthly, quarterly or yearly subscriptions with a 15-day free trial.'
examples:
- key_count: 3
  name: Getbasketballanalysis
  slug: getBasketballAnalysis
- key_count: 3
  name: Getbasketballbookmaker
  slug: getBasketballBookmaker
- key_count: 3
  name: Getbasketballcountry
  slug: getBasketballCountry
- key_count: 3
  name: Getbasketballcupqualify
  slug: getBasketballCupqualify
- key_count: 3
  name: Getbasketballleague
  slug: getBasketballLeague
- key_count: 3
  name: Getbasketballleaguebasic
  slug: getBasketballLeagueBasic
- key_count: 3
  name: Getbasketballlineups
  slug: getBasketballLineups
- key_count: 3
  name: Getbasketballliveanimationschedule
  slug: getBasketballLiveanimationSchedule
- key_count: 3
  name: Getbasketballlivescores
  slug: getBasketballLivescores
- key_count: 3
  name: Getbasketballlivescoreschanges
  slug: getBasketballLivescoresChanges
- key_count: 3
  name: Getbasketballlivetext
  slug: getBasketballLivetext
- key_count: 3
  name: Getbasketballlivetextlist
  slug: getBasketballLivetextList
- key_count: 3
  name: Getbasketballoddseuropeanall
  slug: getBasketballOddsEuropeanAll
- key_count: 3
  name: Getbasketballoddsfulltime
  slug: getBasketballOddsFulltime
- key_count: 3
  name: Getbasketballoddsfulltimechanges
  slug: getBasketballOddsFulltimeChanges
- key_count: 3
  name: Getbasketballoddshalf
  slug: getBasketballOddsHalf
- key_count: 3
  name: Getbasketballoddshistory
  slug: getBasketballOddsHistory
- key_count: 3
  name: Getbasketballoddsinplay
  slug: getBasketballOddsInplay
- key_count: 3
  name: Getbasketballoddsquarter
  slug: getBasketballOddsQuarter
- key_count: 3
  name: Getbasketballplayer
  slug: getBasketballPlayer
- key_count: 3
  name: Getbasketballplayersearch
  slug: getBasketballPlayerSearch
- key_count: 3
  name: Getbasketballplayoffs
  slug: getBasketballPlayoffs
- key_count: 3
  name: Getbasketballschedule
  slug: getBasketballSchedule
- key_count: 3
  name: Getbasketballschedulebasic
  slug: getBasketballScheduleBasic
- key_count: 3
  name: Getbasketballschedulemodify
  slug: getBasketballScheduleModify
- key_count: 3
  name: Getbasketballstandingcup
  slug: getBasketballStandingCup
- key_count: 3
  name: Getbasketballstandingleague
  slug: getBasketballStandingLeague
- key_count: 3
  name: Getbasketballstats
  slug: getBasketballStats
- key_count: 3
  name: Getbasketballteam
  slug: getBasketballTeam
- key_count: 3
  name: Getbasketballteamsearch
  slug: getBasketballTeamSearch
- key_count: 3
  name: Getbasketballtransfer
  slug: getBasketballTransfer
- key_count: 3
  name: Getfootballanalysis
  slug: getFootballAnalysis
- key_count: 3
  name: Getfootballbookmaker
  slug: getFootballBookmaker
- key_count: 3
  name: Getfootballcountry
  slug: getFootballCountry
- key_count: 3
  name: Getfootballfifaranking
  slug: getFootballFifaranking
- key_count: 3
  name: Getfootballinjury
  slug: getFootballInjury
- key_count: 3
  name: Getfootballleague
  slug: getFootballLeague
- key_count: 3
  name: Getfootballleaguebasic
  slug: getFootballLeagueBasic
- key_count: 3
  name: Getfootballleaguestage
  slug: getFootballLeagueStage
- key_count: 3
  name: Getfootballleaguesub
  slug: getFootballLeagueSub
- key_count: 3
  name: Getfootballlineups
  slug: getFootballLineups
- key_count: 3
  name: Getfootballliveanimationschedule
  slug: getFootballLiveanimationSchedule
- key_count: 3
  name: Getfootballlivescores
  slug: getFootballLivescores
- key_count: 3
  name: Getfootballlivescoreschanges
  slug: getFootballLivescoresChanges
- key_count: 3
  name: Getfootballlivetext
  slug: getFootballLivetext
- key_count: 3
  name: Getfootballlivetextlist
  slug: getFootballLivetextList
- key_count: 3
  name: Getfootballoddsall
  slug: getFootballOddsAll
- key_count: 3
  name: Getfootballoddsallchanges
  slug: getFootballOddsAllChanges
- key_count: 3
  name: Getfootballoddsallfuture
  slug: getFootballOddsAllFuture
- key_count: 3
  name: Getfootballoddsallhistory
  slug: getFootballOddsAllHistory
- key_count: 3
  name: Getfootballoddsbooks
  slug: getFootballOddsBooks
- key_count: 3
  name: Getfootballoddsbothscore
  slug: getFootballOddsBothScore
- key_count: 3
  name: Getfootballoddscard
  slug: getFootballOddsCard
- key_count: 3
  name: Getfootballoddscorners1X2Prematch
  slug: getFootballOddsCorners1x2Prematch
- key_count: 3
  name: Getfootballoddscornershandicapinplay
  slug: getFootballOddsCornershandicapInplay
- key_count: 3
  name: Getfootballoddscornershandicapprematch
  slug: getFootballOddsCornershandicapPrematch
- key_count: 3
  name: Getfootballoddscornerstotalinplay
  slug: getFootballOddsCornerstotalInplay
- key_count: 3
  name: Getfootballoddscornerstotalprematch
  slug: getFootballOddsCornerstotalPrematch
- key_count: 3
  name: Getfootballoddsdoublechanceprematch
  slug: getFootballOddsDoublechancePrematch
- key_count: 3
  name: Getfootballoddseurohandicapprematch
  slug: getFootballOddsEurohandicapPrematch
- key_count: 3
  name: Getfootballoddseuropeanall
  slug: getFootballOddsEuropeanAll
- key_count: 3
  name: Getfootballoddseuropeanhalf
  slug: getFootballOddsEuropeanHalf
- key_count: 3
  name: Getfootballoddshalffullinplay
  slug: getFootballOddsHalffullInplay
- key_count: 3
  name: Getfootballoddshalffullprematch
  slug: getFootballOddsHalffullPrematch
- key_count: 3
  name: Getfootballoddsinplay
  slug: getFootballOddsInplay
- key_count: 3
  name: Getfootballoddsinplayhalf
  slug: getFootballOddsInplayHalf
- key_count: 3
  name: Getfootballoddsmain
  slug: getFootballOddsMain
- key_count: 3
  name: Getfootballoddsmainchanges
  slug: getFootballOddsMainChanges
- key_count: 3
  name: Getfootballoddsmainfuture
  slug: getFootballOddsMainFuture
- key_count: 3
  name: Getfootballoddsmainhistory
  slug: getFootballOddsMainHistory
- key_count: 3
  name: Getfootballoddsoddeveninplay
  slug: getFootballOddsOddevenInplay
- key_count: 3
  name: Getfootballoddsoddevenprematch
  slug: getFootballOddsOddevenPrematch
- key_count: 3
  name: Getfootballoddsoddsbyid
  slug: getFootballOddsOddsbyid
- key_count: 3
  name: Getfootballoddsoutrights
  slug: getFootballOddsOutrights
- key_count: 1
  name: Getfootballoddsovertime
  slug: getFootballOddsOvertime
- key_count: 3
  name: Getfootballoddsscorehalfinplay
  slug: getFootballOddsScoreHalfInplay
- key_count: 3
  name: Getfootballoddsscorehalfprematch
  slug: getFootballOddsScoreHalfPrematch
- key_count: 3
  name: Getfootballoddsscoreinplay
  slug: getFootballOddsScoreInplay
- key_count: 3
  name: Getfootballoddsscoreprematch
  slug: getFootballOddsScorePrematch
- key_count: 3
  name: Getfootballoddsteamgoals
  slug: getFootballOddsTeamGoals
- key_count: 3
  name: Getfootballoddsteamtoscoreprematch
  slug: getFootballOddsTeamtoscorePrematch
- key_count: 3
  name: Getfootballoddstotalgoalsinplay
  slug: getFootballOddsTotalgoalsInplay
- key_count: 3
  name: Getfootballoddstotalgoalsprematch
  slug: getFootballOddsTotalgoalsPrematch
- key_count: 3
  name: Getfootballplayer
  slug: getFootballPlayer
- key_count: 3
  name: Getfootballplayermodify
  slug: getFootballPlayerModify
- key_count: 3
  name: Getfootballplayersearch
  slug: getFootballPlayerSearch
- key_count: 3
  name: Getfootballplayerstatsleague
  slug: getFootballPlayerstatsLeague
- key_count: 3
  name: Getfootballplayerstatsleaguelist
  slug: getFootballPlayerstatsLeagueList
- key_count: 3
  name: Getfootballplayerstatsmatch
  slug: getFootballPlayerstatsMatch
- key_count: 3
  name: Getfootballplayerstatsmatchlist
  slug: getFootballPlayerstatsMatchList
- key_count: 3
  name: Getfootballreferee
  slug: getFootballReferee
- key_count: 3
  name: Getfootballschedule
  slug: getFootballSchedule
- key_count: 3
  name: Getfootballschedulebasic
  slug: getFootballScheduleBasic
- key_count: 3
  name: Getfootballschedulechange
  slug: getFootballScheduleChange
- key_count: 3
  name: Getfootballschedulemodify
  slug: getFootballScheduleModify
- key_count: 3
  name: Getfootballstandingcup
  slug: getFootballStandingCup
- key_count: 3
  name: Getfootballstandingleague
  slug: getFootballStandingLeague
- key_count: 3
  name: Getfootballstandingleaguegetsub
  slug: getFootballStandingLeagueGetsub
- key_count: 3
  name: Getfootballstats
  slug: getFootballStats
- key_count: 3
  name: Getfootballsummary
  slug: getFootballSummary
- key_count: 3
  name: Getfootballteam
  slug: getFootballTeam
- key_count: 3
  name: Getfootballteammodify
  slug: getFootballTeamModify
- key_count: 3
  name: Getfootballteamsearch
  slug: getFootballTeamSearch
- key_count: 3
  name: Getfootballtopscorer
  slug: getFootballTopscorer
- key_count: 3
  name: Getfootballtransfer
  slug: getFootballTransfer
- key_count: 3
  name: Getlanguagebra
  slug: getLanguagebra
- key_count: 3
  name: Getlanguageidn
  slug: getLanguageidn
- key_count: 3
  name: Getlanguagekr
  slug: getLanguagekr
- key_count: 3
  name: Getlanguagetc
  slug: getLanguagetc
- key_count: 3
  name: Getlanguageth
  slug: getLanguageth
- key_count: 3
  name: Getlanguagevn
  slug: getLanguagevn
finops:
- has_sources: true
  method: derived
  name: iSports API Finops
  primary_unit: quarter
  service_category: ''
  slug: isports-api-finops
  template: false
image: https://globalcdn.feijing88.com/webpc/img/silk/isports_api_og.png
layout: provider
modified: '2026-09-16'
name: iSports API
nav: Providers
network: true
overview: 'iSports API is listed with 15 APIs on the [APIs.io](https://apis.io/) network, including Basketball Common API, Basketball Live animation API, Basketball Live Data API, and 12 more. Tagged areas include Sports API, Sports Data, Football, Basketball, and Odds.


  The iSports API catalog on APIs.io includes 1 Spectral governance ruleset.


  iSports API''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 26 more developer resources.'
plans:
- name: iSports API Plans
  plan_count: 16
  slug: isports-api-plans
- name: iSports API Price Estimates
  plan_count: 0
  slug: isports-api-price-estimates
random_paper: 27
rate_limits:
- limit_count: 0
  name: iSports API Rate Limits
  slug: isports-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: iSports API API Rules
  rule_count: 59
  severity_counts:
    error: 55
    hint: 0
    info: 1
    warn: 3
  slug: isports-api-rules
score:
  band: developing
  composite: 48.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 47.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.28
  coverage:
    artifact_dirs: 35
    catalog_earned: 59.5
    catalog_earned_first_party: 12.0
    catalog_gap: 55.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 18.2
    contract_quality: 18.9
    developer_ergonomics: 73.8
    discoverability: 78.6
    operational_transparency: 19.0
  previous_composite: 48.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 16
      marker_coverage: 100.0
      total: 16
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/isports-api/isports-api-2026-08-17T081004.png
security:
- kind: authentication
  name: iSports API Authentication
  slug: isports-api-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: iSports API Domain Security
  slug: isports-api-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: Poll basketball livescores and standings
  slug: isports-api-basketball-livescores
  url: https://artifacts.apis.io/isports-api/skills/isports-api-basketball-livescores.md
- name: Poll football livescores efficiently
  slug: isports-api-football-livescores
  url: https://artifacts.apis.io/isports-api/skills/isports-api-football-livescores.md
- name: Read football odds and track line movement
  slug: isports-api-football-odds
  url: https://artifacts.apis.io/isports-api/skills/isports-api-football-odds.md
- name: Load and cache iSports reference data
  slug: isports-api-reference-data
  url: https://artifacts.apis.io/isports-api/skills/isports-api-reference-data.md
slug: isports-api
tags:
- Sports API
- Sports Data
- Football
- Basketball
- Odds
- Live Data
- Sports Statistics
- Live Scores
- Widgets
- REST API
website: https://www.isportsapi.com/
---
