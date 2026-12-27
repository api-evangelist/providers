---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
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
  score: 22.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: owlsinsight-com Agentic Access
  operation_count: 63
  slug: owlsinsight-com-agentic-access
  summary_line: 63 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.owlsinsight.com
  baseurl_source: declared
  description: The Betting splits API from owlsinsight-com — 1 operation(s) for betting splits.
  name: owlsinsight-com Betting splits API
  phrasing_intents:
  - id: getSplits
    intent: Get betting splits for a sport
    question: What handle and ticket splits do bookmakers give for a sport?
  phrasing_ops: 1
  slug: owlsinsight-com-betting-splits-api
- baseURL: https://api.owlsinsight.com
  baseurl_source: declared
  description: The EV / value bets API from owlsinsight-com — 1 operation(s) for ev / value bets.
  name: owlsinsight-com EV / value bets API
  phrasing_intents:
  - id: getEV
    intent: Find positive expected value bets
    question: Which sportsbooks offer moneyline prices that beat the fair price?
  phrasing_ops: 1
  slug: owlsinsight-com-ev-value-bets-api
- baseURL: https://api.owlsinsight.com
  baseurl_source: declared
  description: The Hard Rock Bet (v2) API from owlsinsight-com — 3 operation(s) for hard rock bet (v2).
  name: owlsinsight-com Hard Rock Bet (v2) API
  phrasing_intents:
  - id: getHardRockLadder
    intent: Get the root index to American odds ladder
    question: What American odds price does each root index map to?
  - id: getHardRockEvents
    intent: Get Hard Rock Bet events for a sport and state
    question: What events and markets does Hard Rock Bet offer in a state?
  - id: getHardRockLeagues
    intent: List leagues for a Hard Rock sport in a state
    question: Which leagues can I pass to the Hard Rock events endpoint?
  phrasing_ops: 3
  slug: owlsinsight-com-hard-rock-bet-v2-api
- baseURL: https://api.owlsinsight.com
  baseurl_source: declared
  description: The Historical data API from owlsinsight-com — 14 operation(s) for historical data.
  name: owlsinsight-com Historical data API
  phrasing_intents:
  - id: getClosingOdds
    intent: Get closing odds for archived games
    question: What were the final moneyline, spread and total lines for an archived game?
  - id: getHistoryCoverage
    intent: See how far back historical data goes
    question: How far back does the historical archive go for each sport?
  - id: getCS2Matches
    intent: List archived CS2 esports matches
    question: What were the results of past CS2 esports matches?
  - id: getCS2Match
    intent: Get one archived CS2 match
    question: What maps were played in a specific CS2 match and what were the per-player stats?
  - id: getCS2Players
    intent: Search archived CS2 player performances
    question: Which CS2 players performed best on a given map?
  - id: getGameStatsDetail
    intent: Get archived stats detail for a game
    question: What were the team stats, lineups and incidents for a completed game?
  - id: getHistoryGames
    intent: List archived games with scores
    question: Which completed games are in the archive and what were their scores?
  - id: getHistoryOdds
    intent: Get odds snapshots for an archived game
    question: What were the odds snapshots recorded for an archived game?
  phrasing_ops: 14
  slug: owlsinsight-com-historical-data-api
- baseURL: https://api.owlsinsight.com
  baseurl_source: declared
  description: The Live scores API from owlsinsight-com — 2 operation(s) for live scores.
  name: owlsinsight-com Live scores API
  phrasing_intents:
  - id: getScores
    intent: Get live scores across all sports
    question: What is the current score of every game across every sport right now?
  - id: getSportScores
    intent: Get live scores for a sport
    question: What is the current score and period for live games in a sport?
  phrasing_ops: 2
  slug: owlsinsight-com-live-scores-api
- baseURL: https://api.owlsinsight.com
  baseurl_source: declared
  description: The Odds API from owlsinsight-com — 7 operation(s) for odds.
  name: owlsinsight-com Odds API
  phrasing_intents:
  - id: getOddsHistory
    intent: Get line movement history for a market
    question: How has the point spread moved for a particular game since opening?
  - id: getOneXBetSoccer
    intent: Get the 1xBet soccer board
    question: Where can I get the 1xBet soccer board separately from the main feed?
  - id: listEvents
    intent: List events without prices
    question: Which events are scheduled in a sport without their prices?
  - id: getMoneyline
    intent: Get the moneyline board for a sport
    question: What are the moneyline odds for a sport across all books?
  - id: getOdds
    intent: Get the merged odds board for a sport
    question: What are the moneyline, spread and total odds for a sport in one board?
  - id: getSpreads
    intent: Get the point spread board for a sport
    question: What are the point spread lines for a sport across all books?
  - id: getTotals
    intent: Get the over/under totals board for a sport
    question: What are the over/under totals for a sport across all books?
  phrasing_ops: 7
  slug: owlsinsight-com-odds-api
- baseURL: https://api.owlsinsight.com
  baseurl_source: declared
  description: The Owls Insight API API from owlsinsight-com — 0 operation(s) for owls insight api.
  name: owlsinsight-com Owls Insight API
  slug: owlsinsight-com-owls-insight-api-api
- baseURL: https://api.owlsinsight.com
  baseurl_source: declared
  description: The Player props API from owlsinsight-com — 10 operation(s) for player props.
  name: owlsinsight-com Player props API
  phrasing_intents:
  - id: getPropsStats
    intent: Summarize the merged player props feed
    question: What is the latest refresh time of the merged player props feed?
  - id: getBookPropsStats
    intent: Summarize one sportsbook's player props feed
    question: How fresh is the player props feed from one sportsbook?
  - id: getInjuries
    intent: Get player injury designations for a sport
    question: Which players are out, questionable or doubtful for a sport?
  - id: getProps
    intent: Get the merged player props board for a sport
    question: What player props are available across all sportsbooks for a sport?
  - id: getBookPropsBetmgm
    intent: Get BetMGM's player props for a sport
    question: What player props does BetMGM offer for a sport?
  - id: getPropsHistory
    intent: Track a player prop's line movement
    question: How has a player prop line changed over time?
  - id: getPropResults
    intent: Get graded player props for a completed game
    question: Did a player hit their prop line in a completed game?
  - id: getPropTrends
    intent: Show a player's recent form for a prop
    question: How has a player performed recently in a prop category?
  phrasing_ops: 10
  slug: owlsinsight-com-player-props-api
- baseURL: https://api.owlsinsight.com
  baseurl_source: declared
  description: The Player stats API from owlsinsight-com — 4 operation(s) for player stats.
  name: owlsinsight-com Player stats API
  phrasing_intents:
  - id: getStats
    intent: Get team stats for every game on a date
    question: How do I see the scores and team stats for every game in a sport today?
  - id: getPlayerAverages
    intent: Get a player's rolling averages
    question: What are a player's scoring averages over their last 20 games?
  - id: getH2H
    intent: Get head-to-head history and form
    question: What is the head-to-head record between two teams?
  - id: getMatchStats
    intent: Get full detail for one event
    question: What are the full stats, lineups and incidents for a single game?
  phrasing_ops: 4
  slug: owlsinsight-com-player-stats-api
- baseURL: https://api.owlsinsight.com
  baseurl_source: declared
  description: The ProphetX API from owlsinsight-com — 1 operation(s) for prophetx.
  name: owlsinsight-com Prophet X API
  phrasing_intents:
  - id: getProphetxOdds
    intent: Get ProphetX exchange markets
    question: Where can I get live exchange markets for a sport?
  phrasing_ops: 1
  slug: owlsinsight-com-prophetx-api
- baseURL: https://api.owlsinsight.com
  baseurl_source: declared
  description: The Real-time odds API from owlsinsight-com — 2 operation(s) for real-time odds.
  name: owlsinsight-com Real-time odds API
  phrasing_intents:
  - id: getPS3838Realtime
    intent: Get real-time PS3838 odds for a sport
    question: What are the live PS3838 lines for a league?
  - id: getRealtime
    intent: Get real-time Pinnacle odds for a sport
    question: What are the live Pinnacle lines for a sport?
  phrasing_ops: 2
  slug: owlsinsight-com-real-time-odds-api
- baseURL: https://api.owlsinsight.com
  baseurl_source: declared
  description: The Same Game Parlay API from owlsinsight-com — 2 operation(s) for same game parlay.
  name: owlsinsight-com Same Game Parlay API
  phrasing_intents:
  - id: buildSgp
    intent: Price a same game parlay
    question: How do I get a same game parlay price from FanDuel or DraftKings?
  - id: getSgpEvents
    intent: List games for same game parlays
    question: Which games can I build a same game parlay on?
  phrasing_ops: 2
  slug: owlsinsight-com-same-game-parlay-api
- baseURL: https://api.owlsinsight.com
  baseurl_source: declared
  description: The Schedule and results API from owlsinsight-com — 3 operation(s) for schedule and results.
  name: owlsinsight-com Schedule and results API
  phrasing_intents:
  - id: getDaySchedule
    intent: Get the schedule for a calendar day
    question: What are all the games scheduled for today across every sport?
  - id: getResults
    intent: Get final scores for a completed sport
    question: What were the final scores for the completed games in a sport?
  - id: getSchedule
    intent: Get the upcoming schedule for a sport
    question: What matchups and start times are coming up in a sport?
  phrasing_ops: 3
  slug: owlsinsight-com-schedule-and-results-api
- baseURL: https://api.owlsinsight.com
  baseurl_source: declared
  description: The Source API (v2) API from owlsinsight-com — 2 operation(s) for source api (v2).
  name: owlsinsight-com Source API (v2) API
  phrasing_intents:
  - id: getV2
    intent: Get a book's native markets for a sport
    question: What does a sportsbook return for a sport before any normalization?
  - id: getV2Leagues
    intent: List a book's leagues for a sport
    question: Which leagues exist for a sport at one book?
  phrasing_ops: 2
  slug: owlsinsight-com-source-api-v2-api
- baseURL: https://api.owlsinsight.com
  baseurl_source: declared
  description: The Stake (v2) API from owlsinsight-com — 1 operation(s) for stake (v2).
  name: owlsinsight-com Stake (v2) API
  phrasing_intents:
  - id: getStakeBets
    intent: Sample recent sportsbook bets
    question: What are the latest sportsbook bets on Stake?
  phrasing_ops: 1
  slug: owlsinsight-com-stake-v2-api
- baseURL: https://api.owlsinsight.com
  baseurl_source: declared
  description: The Team normalization API from owlsinsight-com — 2 operation(s) for team normalization.
  name: owlsinsight-com Team normalization API
  phrasing_intents:
  - id: normalize
    intent: Find the canonical team name for a raw name
    question: How do I map a sportsbook's team name to the canonical one for a sport?
  - id: normalizeBatch
    intent: Normalize several team names at once
    question: Can I normalize up to 25 team names in a single request?
  phrasing_ops: 2
  slug: owlsinsight-com-team-normalization-api
- baseURL: https://api.owlsinsight.com
  baseurl_source: declared
  description: The Webhooks API from owlsinsight-com — 5 operation(s) for webhooks.
  name: owlsinsight-com Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List webhook endpoints
    question: Which webhook endpoints have I registered?
  - id: createWebhook
    intent: Register a webhook endpoint
    question: How do I start receiving signed event notifications at my own HTTPS endpoint?
  - id: deleteWebhook
    intent: Delete a webhook endpoint
    question: How do I stop all event deliveries to an endpoint?
  - id: getWebhook
    intent: Get a webhook endpoint
    question: What URL and event types does a particular webhook use?
  - id: updateWebhook
    intent: Update a webhook endpoint
    question: Can I change the URL of an existing webhook?
  - id: listWebhookDeliveries
    intent: List deliveries to a webhook
    question: Which events has a webhook endpoint received?
  - id: rotateWebhookSecret
    intent: Rotate a webhook's signing secret
    question: How do I rotate the signing secret on a webhook?
  - id: testWebhook
    intent: Send a test event to a webhook
    question: How do I check that my receiver can handle signed webhook events?
  phrasing_ops: 8
  slug: owlsinsight-com-webhooks-api
artifact_total: 63
asyncapis:
- description: ''
  name: Owlsinsight Com Webhooks
  slug: owlsinsight-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/owlsinsight-com/capabilities/owlsinsight-com-capability-edges.yml
  title: owlsinsight-com Business Capability Map
  type: CapabilityMap
  url: capabilities/owlsinsight-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/owlsinsight-com/agentic-access/owlsinsight-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/owlsinsight-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/owlsinsight-com/plans/owlsinsight-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/owlsinsight-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/owlsinsight-com/rules/owlsinsight-com-rules.yml
  title: ''
  type: Spectral
  url: rules/owlsinsight-com-rules.yml
- group: design
  href: https://artifacts.apis.io/owlsinsight-com/json-ld/owlsinsight-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/owlsinsight-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/owlsinsight-com/vocabulary/owlsinsight-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/owlsinsight-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/owlsinsight-com/asyncapi/owlsinsight-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/owlsinsight-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/owlsinsight-com/data-model/owlsinsight-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/owlsinsight-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/owlsinsight-com/security/owlsinsight-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/owlsinsight-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/owlsinsight-com/errors/owlsinsight-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/owlsinsight-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/owlsinsight-com/conformance/owlsinsight-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/owlsinsight-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/owlsinsight-com/llms/owlsinsight-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/owlsinsight-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/owlsinsight-com/well-known/owlsinsight-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/owlsinsight-com-security.txt
- group: agent
  href: https://artifacts.apis.io/owlsinsight-com/well-known/owlsinsight-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/owlsinsight-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/owlsinsight-com/hosts/owlsinsight-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/owlsinsight-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/owlsinsight-com/vendors/owlsinsight-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/owlsinsight-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://owlsinsight.com/status
- group: auth
  href: https://artifacts.apis.io/owlsinsight-com/authentication/owlsinsight-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/owlsinsight-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/owlsinsight-com/security/owlsinsight-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/owlsinsight-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/owlsinsight-com/security/owlsinsight-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/owlsinsight-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://owlsinsight.com/
- group: docs
  title: ''
  type: Documentation
  url: https://owlsinsight.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://owlsinsight.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://owlsinsight.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://owlsinsight.com/contact
- group: company
  title: ''
  type: Blog
  url: https://owlsinsight.com/updates
- group: commercial
  title: ''
  type: Pricing
  url: https://owlsinsight.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://owlsinsight.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://owlsinsight.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://owlsinsight.com/register
- group: commercial
  href: https://artifacts.apis.io/owlsinsight-com/terms/owlsinsight-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/owlsinsight-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/owlsinsight-com/privacy/owlsinsight-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/owlsinsight-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/owlsinsight-com/eligibility/owlsinsight-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/owlsinsight-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/owlsinsight-com/ai-preferences/owlsinsight-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/owlsinsight-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/owlsinsight-com/data-license/owlsinsight-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/owlsinsight-com-data-license.yml
created: '2026-10-30'
description: Owls Insight provides a comprehensive Sports Betting Data API delivering real-time odds, game information, and advanced analytics across major sports and esports. Their platform offers developers access to up-to-date betting lines, EV calculators, and historical datasets, supporting integration for sportsbooks, fantasy platforms, and data-driven applications. With flexible pricing tiers and extensive documentation, Owls Insight aims to empower businesses to build innovative betting experiences and data products.
finops:
- has_sources: true
  method: derived
  name: owlsinsight-com Finops
  primary_unit: seat
  service_category: ''
  slug: owlsinsight-com-finops
  template: false
image: https://owlsinsight.com/opengraph-image
json_schemas:
- name: ClosingOddsResponse
  property_count: 2
  slug: owlsinsight-com-closing-odds-response
- name: CreateWebhookParams
  property_count: 4
  slug: owlsinsight-com-create-webhook-params
- name: CS2MatchesResponse
  property_count: 2
  slug: owlsinsight-com-cs2-matches-response
- name: DayScheduleResponse
  property_count: 8
  slug: owlsinsight-com-day-schedule-response
- name: EventsResponse
  property_count: 3
  slug: owlsinsight-com-events-response
- name: EVResponse
  property_count: 3
  slug: owlsinsight-com-evresponse
- name: HardRockEventsResponse
  property_count: 12
  slug: owlsinsight-com-hard-rock-events-response
- name: HardRockLadderResponse
  property_count: 3
  slug: owlsinsight-com-hard-rock-ladder-response
- name: HardRockLeaguesResponse
  property_count: 5
  slug: owlsinsight-com-hard-rock-leagues-response
- name: HistoryCoverageResponse
  property_count: 3
  slug: owlsinsight-com-history-coverage-response
- name: HistoryOddsResponse
  property_count: 3
  slug: owlsinsight-com-history-odds-response
- name: HistoryPropsResponse
  property_count: 2
  slug: owlsinsight-com-history-props-response
- name: HistorySplitsResponse
  property_count: 2
  slug: owlsinsight-com-history-splits-response
- name: InjuriesResponse
  property_count: 5
  slug: owlsinsight-com-injuries-response
- name: NormalizeBatchResponse
  property_count: 2
  slug: owlsinsight-com-normalize-batch-response
- name: NormalizeResponse
  property_count: 4
  slug: owlsinsight-com-normalize-response
- name: OddsHistoryResponse
  property_count: 2
  slug: owlsinsight-com-odds-history-response
- name: OddsResponse
  property_count: 3
  slug: owlsinsight-com-odds-response
- name: OneXBetSoccerResponse
  property_count: 6
  slug: owlsinsight-com-one-xbet-soccer-response
- name: PlayerAveragesResponse
  property_count: 2
  slug: owlsinsight-com-player-averages-response
- name: PropTrendsResponse
  property_count: 3
  slug: owlsinsight-com-prop-trends-response
- name: ProphetXOddsResponse
  property_count: 3
  slug: owlsinsight-com-prophet-xodds-response
- name: RealtimeResponse
  property_count: 3
  slug: owlsinsight-com-realtime-response
- name: ResultsResponse
  property_count: 5
  slug: owlsinsight-com-results-response
- name: RotateWebhookSecretParams
  property_count: 1
  slug: owlsinsight-com-rotate-webhook-secret-params
- name: ScheduleResponse
  property_count: 5
  slug: owlsinsight-com-schedule-response
- name: ScoresResponse
  property_count: 3
  slug: owlsinsight-com-scores-response
- name: SgpBuildResponse
  property_count: 12
  slug: owlsinsight-com-sgp-build-response
- name: SplitsResponse
  property_count: 3
  slug: owlsinsight-com-splits-response
- name: SportScoresResponse
  property_count: 6
  slug: owlsinsight-com-sport-scores-response
- name: StakeBetsResponse
  property_count: 4
  slug: owlsinsight-com-stake-bets-response
- name: UpdateWebhookParams
  property_count: 5
  slug: owlsinsight-com-update-webhook-params
- name: V2BookResponse
  property_count: 8
  slug: owlsinsight-com-v2-book-response
- name: V2LeaguesResponse
  property_count: 5
  slug: owlsinsight-com-v2-leagues-response
- name: WebhookCreateResponse
  property_count: 2
  slug: owlsinsight-com-webhook-create-response
- name: WebhookDeliveriesResponse
  property_count: 3
  slug: owlsinsight-com-webhook-deliveries-response
- name: WebhookListResponse
  property_count: 3
  slug: owlsinsight-com-webhook-list-response
jsonld:
- class_count: 120
  name: Owlsinsight Com Context
  property_count: 448
  slug: owlsinsight-com-context
layout: provider
modified: '2026-10-30'
name: owlsinsight-com
nav: Providers
network: true
overview: 'owlsinsight-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Betting splits API, EV / value bets API, Hard Rock Bet (v2) API, and 14 more. Tagged areas include Company, Sports, Betting, and Data.


  The owlsinsight-com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  owlsinsight-com''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 28 more developer resources.'
plans:
- name: owlsinsight-com Plans Pricing
  plan_count: 4
  slug: owlsinsight-com-plans-pricing
random_paper: 15
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: owlsinsight-com API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: owlsinsight-com-rules
score:
  band: strong
  composite: 61.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.08
  coverage:
    artifact_dirs: 35
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 77.4
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 17
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/owlsinsight-com/owlsinsight-com-2026-11-03T140826.png
security:
- kind: authentication
  name: owlsinsight-com Authentication
  slug: owlsinsight-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: owlsinsight-com Domain Security
  slug: owlsinsight-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: owlsinsight-com Vulnerability Disclosure
  slug: owlsinsight-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: owlsinsight-com
tags:
- Company
- Sports
- Betting
- Data
website: https://owlsinsight.com/
---
