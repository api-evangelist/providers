---
access_model:
  confidence: high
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
  - rate-limits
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 49.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Cito CS2 API Agentic Access
  operation_count: 1436
  slug: citoapi-agentic-access
  summary_line: 1436 operations · 4 acting
api_count: 1
apis:
- description: Cito UFC API provides esports data including UFC match info and statistics.
  name: Cito UFC API
  slug: cito-ufc-api
- baseURL: https://api.citoapi.com/api/v1
  baseurl_source: declared
  description: Cito Golf API provides historical and live golf data, tour information, player headshots, and sportsbook odds.
  name: Cito Golf API
  slug: citoapi-golf-api
- baseURL: https://api.citoapi.com/api/v1
  baseurl_source: declared
  description: 'Bare Knuckle Fighting Championship: every event since 2018, full cards, results, round-by-round punch statistics, fighters, official rankings and live cards.'
  name: Cito CS2 API BKFC API
  phrasing_intents:
  - id: getBkfc
    intent: Get the BKFC overview
    question: Who are the current BKFC champions and what is the next event?
  - id: getBkfcSearch
    intent: Search fighters and events by name
    question: How do I find a fighter or event by name or nickname?
  - id: getBkfcSyncStatus
    intent: Check BKFC data freshness
    question: When was the BKFC data last synced?
  - id: getBkfcEvents
    intent: List BKFC events
    question: What BKFC events have happened since 2018?
  - id: getBkfcEventsUpcoming
    intent: List upcoming BKFC events
    question: What BKFC events are coming up?
  - id: getBkfcEventsRecent
    intent: List recent BKFC results
    question: What has happened in BKFC recently?
  - id: getBkfcEventsBySlug
    intent: Get a BKFC event with its full card
    question: How do I see every bout on a BKFC fight card?
  - id: getBkfcEventsBySlugBouts
    intent: List the bouts on a BKFC event
    question: Which fighters are on a particular BKFC fight card?
  phrasing_ops: 24
  slug: citoapi-bkfc-api
- baseURL: https://api.citoapi.com/api/v1
  baseurl_source: declared
  description: Call of Duty (CDL) matches, live scores, players, organizations, tournaments, standings, transfers, and leaderboards.
  name: Cito CS2 API Call of Duty API
  phrasing_intents:
  - id: searchCod
    intent: Search Call of Duty players, teams and tournaments
    question: How do I find a Call of Duty player by name?
  - id: listCodMatches
    intent: List recently completed Call of Duty matches
    question: What was the score of a team's most recent match?
  - id: getCodLiveMatches
    intent: List currently live Call of Duty matches
    question: Which Call of Duty matches are live right now?
  - id: listCodUpcomingMatches
    intent: List upcoming Call of Duty matches
    question: What Call of Duty matches are scheduled for the next week?
  - id: listCodRecentMatches
    intent: List recently completed Call of Duty matches
    question: Which Call of Duty matches ended in the last week?
  - id: getCodMatch
    intent: Get one Call of Duty match
    question: What were the scores in a particular Call of Duty match?
  - id: getCodMatchMaps
    intent: Break down a Call of Duty match map by map
    question: How did each map score in a Call of Duty match?
  - id: getCodMatchPlayerStats
    intent: Get a Call of Duty match's player stats
    question: What were the K/D and damage stats for players in a match?
  phrasing_ops: 21
  slug: citoapi-call-of-duty-api
- baseURL: https://api.citoapi.com/api/v1
  baseurl_source: declared
  description: 'Counter-Strike 2: live matches, results, maps, rounds, teams, players, events, rankings, stats and skins. **Beta.** CS2 is in beta. If anything looks wrong, email support@citoapi.com with the endpoint'
  name: Cito CS2 API CS2 API
  slug: citoapi-cs2-api
- baseURL: https://api.citoapi.com/api/v1
  baseurl_source: declared
  description: Dota 2 esports matches, teams, players, tournaments, player stats, and radar snapshots.
  name: Cito CS2 API Dota 2 API
  phrasing_intents:
  - id: getDota2Overview
    intent: Get Dota 2 coverage counts and sync status
    question: How many Dota 2 matches and tournaments does Cito cover?
  - id: searchDota2
    intent: Search Dota 2 teams, players, tournaments and matches
    question: Can I search for a Dota 2 player by name?
  - id: getDota2LiveMatches
    intent: List live Dota 2 matches
    question: Which Dota 2 matches are live right now?
  - id: getDota2MatchLive
    intent: Get a live snapshot of a Dota 2 match
    question: What is the current clock and gold lead in a live match?
  - id: getDota2UpcomingMatches
    intent: List upcoming Dota 2 matches
    question: What Dota 2 matches are scheduled for tomorrow?
  - id: getDota2RecentMatches
    intent: List recent Dota 2 results
    question: Who won the most recent Dota 2 match?
  - id: getDota2Match
    intent: Get details of a Dota 2 match
    question: Which teams played in a given match?
  - id: getDota2MatchPlayerStats
    intent: Get per-game player stats for a match
    question: How did each player perform in a match?
  phrasing_ops: 13
  slug: citoapi-dota-2-api
- baseURL: https://api.citoapi.com/api/v1
  baseurl_source: declared
  description: Fortnite competitive matches, tournaments/events, live leaderboards, players, orgs, pro rankings, transfers, and earnings leaderboards.
  name: Cito CS2 API Fortnite API
  phrasing_intents:
  - id: searchFortnite
    intent: Search Fortnite players, orgs and tournaments
    question: How do I find a Fortnite player by name?
  - id: listFortniteMatches
    intent: List competitive Fortnite matches
    question: What individual matches were played in a tournament window?
  - id: getFortniteMatch
    intent: Get a Fortnite competitive match
    question: What session metadata is stored for one Fortnite match?
  - id: getFortniteMatchStats
    intent: Get player stats for a Fortnite match
    question: How do I see each player's kills and damage in a Fortnite match?
  - id: getFortniteMatchKillFeed
    intent: Get the elimination feed of a Fortnite match
    question: Who eliminated whom in a Fortnite match replay?
  - id: listFortniteTournaments
    intent: List Fortnite tournaments
    question: Which Fortnite tournaments are running in a given region?
  - id: getFortniteLiveTournaments
    intent: List currently live Fortnite tournaments
    question: What Fortnite tournaments are live right now?
  - id: getFortniteUpcomingTournaments
    intent: List upcoming Fortnite tournaments
    question: Which Fortnite tournaments are coming up next?
  phrasing_ops: 21
  slug: citoapi-fortnite-api
- baseURL: https://api.citoapi.com/api/v1
  baseurl_source: declared
  description: Generate QR codes with optional logo overlay.
  name: Cito CS2 API QR Code API
  phrasing_intents:
  - id: generateQrGet
    intent: Generate a simple QR code from a URL
    question: How do I turn a URL into a QR code with a simple GET request?
  - id: generateQrPost
    intent: Generate a QR code with a logo overlay
    question: Can I put a logo in the middle of a generated QR code?
  phrasing_ops: 2
  slug: citoapi-qr-code-api
- baseURL: https://api.citoapi.com/api/v1
  baseurl_source: declared
  description: 'Real American Freestyle professional wrestling: events, cards, results with per-period scores and takedowns, athletes, champions and live results.'
  name: Cito CS2 API RAF Wrestling API
  phrasing_intents:
  - id: getRaf
    intent: Get the RAF wrestling league overview
    question: Who are the current champions and next event in RAF wrestling?
  - id: getRafSearch
    intent: Search RAF athletes and events by name
    question: How do I find the athlete slug for a wrestler before looking up their record?
  - id: getRafSyncStatus
    intent: Check RAF data freshness
    question: When was RAF wrestling data last synced?
  - id: getRafCoverage
    intent: See field coverage for an RAF event
    question: What percentage of bouts in an RAF event have period scores and takedowns?
  - id: getRafRules
    intent: Get the RAF ruleset
    question: How many periods does RAF wrestling use and what are the scoring values?
  - id: getRafEvents
    intent: List RAF wrestling events
    question: What RAF events are scheduled or live right now?
  - id: getRafEventsUpcoming
    intent: List upcoming RAF events
    question: What RAF events are coming up next?
  - id: getRafEventsRecent
    intent: List recent RAF results
    question: What were the results of the most recent RAF events?
  phrasing_ops: 30
  slug: citoapi-raf-wrestling-api
- baseURL: https://api.citoapi.com/api/v1
  baseurl_source: declared
  description: The Tennis API from Cito CS2 API — 54 operation(s) for tennis.
  name: Cito CS2 API Tennis API
  phrasing_intents:
  - id: tennisLiveWebsocket
    intent: Connect to live tennis point-by-point
    question: How do I get point-by-point tennis scores over WebSocket?
  - id: tennis_health_check_health_get
    intent: Check tennis service health
    question: Is the tennis data service up?
  - id: tennis_health_sync_health_sync_get
    intent: Check tennis background sync jobs
    question: Are the tennis background sync jobs running?
  - id: tennis_list_live_matches_matches_live_get
    intent: List active live tennis matches
    question: Which tennis matches are in progress right now?
  - id: tennis_list_upcoming_matches_matches_upcoming_get
    intent: List upcoming tennis fixtures
    question: What tennis matches are scheduled for the next few days?
  - id: tennis_get_live_match_matches_live__match_id__get
    intent: Get live tennis match state
    question: What is the real-time score of a live tennis match?
  - id: tennis_list_players_players_get
    intent: List tennis players
    question: Who are the ATP and WTA tennis players?
  - id: tennis_search_players_players_search_get
    intent: Autocomplete tennis player names
    question: How do I build a tennis player autocomplete dropdown?
  phrasing_ops: 54
  slug: citoapi-tennis-api
- baseURL: https://api.citoapi.com/api/v1
  baseurl_source: declared
  description: UFC rankings, fighters, fighter profile stats, events, fight cards, bouts, and results.
  name: Cito CS2 API UFC API
  phrasing_intents:
  - id: getUfcOverview
    intent: Get UFC coverage counts and endpoints
    question: How many UFC coverage counts does the API return?
  - id: getUfcRankings
    intent: Get compatibility UFC rankings
    question: Can I get the compatibility rankings feed for a division?
  - id: getUfcMediaRankings
    intent: Get the canonical UFC Media Panel rankings
    question: Where do I get the official UFC.com Media Panel rankings feed?
  - id: getUfcMediaRankingsByDivision
    intent: Get Media Panel rankings for one division
    question: What are the official lightweight rankings on the Media Panel?
  - id: listUfcFighters
    intent: List UFC fighters
    question: Who are the active UFC fighters in a division?
  - id: getUfcFighter
    intent: Get a UFC fighter profile
    question: What is a specific fighter's record and ranking links?
  - id: getUfcFighterStats
    intent: Get a UFC fighter's stats
    question: How accurate is a fighter's striking and takedown defense?
  - id: listUfcEvents
    intent: List UFC events
    question: Which UFC events have fight-level stats?
  phrasing_ops: 29
  slug: citoapi-ufc-api
- baseURL: https://api.citoapi.com/api/v1
  baseurl_source: declared
  description: Health and status endpoints.
  name: Cito CS2 API Utility API
  phrasing_intents:
  - id: getHealth
    intent: Check the server health
    question: Is the server up and running?
  phrasing_ops: 1
  slug: citoapi-utility-api
- baseURL: https://api.citoapi.com
  baseurl_source: declared
  description: 'Affliction: Banned and Day of Reckoning, 2008-2009: cards, results, fighters and official round-by-round stats in /ufc''s shape. Fighters with a UFC record share their UFC slug.'
  name: Cito CS2 API Affliction API
  slug: citoapi-affliction-api
- baseURL: https://api.citoapi.com
  baseurl_source: declared
  description: Bellator fight cards and results from 2009 through 2024, with official round stats for selected bouts on Bellator 131 through 147 and Bellator 172. Fighters with a UFC record share their UFC slug.
  name: Cito CS2 API Bellator API
  slug: citoapi-bellator-api
- baseURL: https://api.citoapi.com
  baseurl_source: declared
  description: 'BRAVE Combat Federation (BRAVE CF), every card since BRAVE CF 1 (September 2016) plus upcoming cards: card order, results (winner, method, round, time), weight classes, title fights, fighter profiles,'
  name: Cito CS2 API BRAVE CF API
  slug: citoapi-brave-cf-api
- baseURL: https://api.citoapi.com
  baseurl_source: declared
  description: 'Cage Warriors since 2002: cards, results, champions, odds, scorecards, referees, and fighter profiles.'
  name: Cito CS2 API Cage Warriors API
  slug: citoapi-cage-warriors-api
- baseURL: https://api.citoapi.com
  baseurl_source: declared
  description: The Coverage API from Cito CS2 API, for coverage.
  name: Cito CS2 API Coverage API
  slug: citoapi-coverage-api
- baseURL: https://api.citoapi.com
  baseurl_source: declared
  description: The Dota2 API from Cito CS2 API, for dota2.
  name: Cito CS2 API Dota2 API
  slug: citoapi-dota2-api
- baseURL: https://api.citoapi.com
  baseurl_source: declared
  description: 'DREAM, 2008-2012: cards, results, fighters and official round-by-round stats in /ufc''s shape. Fighters with a UFC record share their UFC slug.'
  name: Cito CS2 API DREAM API
  slug: citoapi-dream-api
- baseURL: https://api.citoapi.com
  baseurl_source: declared
  description: 'EliteXC, 2007-2008: cards, results, fighters and official round-by-round stats in /ufc''s shape. Fighters with a UFC record share their UFC slug.'
  name: Cito CS2 API Elite XC API
  slug: citoapi-elitexc-api
- baseURL: https://api.citoapi.com
  baseurl_source: declared
  description: 'Fight Nation Championship (FNC), every card since FNC 1 (October 2019) plus upcoming cards: card order, results, weight classes, discipline tagging (MMA, boxing, bare-knuckle), title fights, fighter p'
  name: Cito CS2 API FNC API
  slug: citoapi-fnc-api
- baseURL: https://api.citoapi.com
  baseurl_source: declared
  description: Golf covers the PGA Tour, LIV Golf, DP World Tour, LPGA, Korn Ferry, PGA Tour Champions and majors. Use /golf/tours for tour codes and /golf/coverage for availability. Live leaderboards and odds delta
  name: Cito CS2 API Golf API
  slug: citoapi-golf-api
- baseURL: https://api.citoapi.com
  baseurl_source: declared
  description: 'KSW since 2004: cards, results, divisional rankings, champions, odds, scorecards, referees, and fighter profiles.'
  name: Cito CS2 API KSW API
  slug: citoapi-ksw-api
- baseURL: https://api.citoapi.com
  baseurl_source: declared
  description: 'LoL esports: schedule, live games, matches, games, teams, players, leagues, tournaments.'
  name: Cito CS2 API League of Legends API
  slug: citoapi-league-of-legends-api
- baseURL: https://api.citoapi.com
  baseurl_source: declared
  description: 'Legacy Fighting Alliance (LFA) since 2017: cards, results, odds, referees, and fighter profiles.'
  name: Cito CS2 API LFA API
  slug: citoapi-lfa-api
- baseURL: https://api.citoapi.com
  baseurl_source: declared
  description: The Lol API from Cito CS2 API, for lol.
  name: Cito CS2 API Lol API
  slug: citoapi-lol-api
- baseURL: https://api.citoapi.com
  baseurl_source: declared
  description: 'Every non-UFC promotion above at once: a fighter''s whole non-UFC career, cross-promotion search and bout queries: cards, results, fighters and official round-by-round stats in /ufc''s shape. Fighters w'
  name: Cito CS2 API MMA (all promotions) API
  slug: citoapi-mma-all-promotions-api
- baseURL: https://api.citoapi.com
  baseurl_source: declared
  description: The Odds API from Cito CS2 API, for odds.
  name: Cito CS2 API Odds API
  slug: citoapi-odds-api
- baseURL: https://api.citoapi.com
  baseurl_source: declared
  description: 'OKTAGON MMA, every card since Oktagon 1 (2016) plus the upcoming schedule, with live fight status during a card. Round-by-round stats from Oktagon''s own strike log on most bouts since Oktagon 1: signi'
  name: Cito CS2 API OKTAGON API
  slug: citoapi-oktagon-api
- baseURL: https://api.citoapi.com
  baseurl_source: declared
  description: 'ONE Championship since 2011: cards, results, rankings, champions, odds, fighter profiles, and multi-discipline bouts (MMA, Muay Thai, kickboxing, submission grappling).'
  name: Cito CS2 API ONE Championship API
  slug: citoapi-one-championship-api
- baseURL: https://api.citoapi.com
  baseurl_source: declared
  description: 'Professional Fighters League, every card since 2018 plus the upcoming schedule, with live fight status during a card. Results only (winner, method, round, time): PFL publishes no official strike stats'
  name: Cito CS2 API PFL API
  slug: citoapi-pfl-api
- baseURL: https://api.citoapi.com
  baseurl_source: declared
  description: 'PRIDE 1 (1997) to PRIDE 34 (2007), Bushido and the Grand Prix shows. PRIDE rounds: 10 minutes, then 5: cards, results, fighters and official round-by-round stats in /ufc''s shape. Fighters with a UFC r'
  name: Cito CS2 API PRIDE API
  slug: citoapi-pride-api
- baseURL: https://api.citoapi.com
  baseurl_source: declared
  description: 'RIZIN Fighting Federation since 2015: cards, results, champions, odds, scorecards, referees, and fighter profiles.'
  name: Cito CS2 API RIZIN API
  slug: citoapi-rizin-api
- baseURL: https://api.citoapi.com
  baseurl_source: declared
  description: 'Strikeforce and Strikeforce Challengers, 2006-2013: cards, results, fighters and official round-by-round stats in /ufc''s shape. Fighters with a UFC record share their UFC slug.'
  name: Cito CS2 API Strikeforce API
  slug: citoapi-strikeforce-api
- baseURL: https://api.citoapi.com
  baseurl_source: declared
  description: The Valorant API from Cito CS2 API, for valorant.
  name: Cito CS2 API Valorant API
  slug: citoapi-valorant-api
- baseURL: https://api.citoapi.com
  baseurl_source: declared
  description: 'World Extreme Cagefighting, 2001 until it merged into the UFC in 2010: cards, results, fighters and official round-by-round stats in /ufc''s shape. Fighters with a UFC record share their UFC slug.'
  name: Cito CS2 API WEC API
  slug: citoapi-wec-api
- baseURL: https://api.citoapi.com/api/v1/golf
  baseurl_source: declared
  description: Cito Golf API provides historical golf data, strokes‑gained metrics, OWGR/WAGR rankings, course layouts, and sportsbook odds (no‑vig consensus and CLV). Access requires an API key (401 when missing).
  name: Cito Golf API
  slug: citoapi-golf-api
- baseURL: https://api.citoapi.com/api/v1
  baseurl_source: declared
  description: Cito Golf API provides historical and live golf data, tour information, player headshots, and sportsbook odds.
  name: Cito Golf API
  slug: citoapi-golf-api
artifact_total: 71
asyncapis:
- description: ''
  name: Citoapi Webhooks
  slug: citoapi-webhooks
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.citoapi.com<!--
- group: agent
  href: https://artifacts.apis.io/citoapi/agentic-access/citoapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/citoapi-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/citoapi/finops/citoapi-finops.yml
  title: ''
  type: FinOps
  url: finops/citoapi-finops.yml
- group: agent
  href: https://artifacts.apis.io/citoapi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/citoapi/overlays/citoapi-bkfc-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/citoapi-bkfc-api-phrasing-overlay.yaml
- group: build
  href: https://artifacts.apis.io/citoapi/packages/citoapi-packages.yml
  title: ''
  type: SDKs
  url: packages/citoapi-packages.yml
- group: build
  href: https://artifacts.apis.io/citoapi/packages/citoapi-packages.yml
  title: ''
  type: Packages
  url: packages/citoapi-packages.yml
- group: other
  href: https://artifacts.apis.io/citoapi/capabilities/citoapi-capability-edges.yml
  title: Cito CS2 API Business Capability Map
  type: X-CapabilityMap
  url: capabilities/citoapi-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/citoapi/rules/citoapi-rules.yml
  title: ''
  type: Spectral
  url: rules/citoapi-rules.yml
- group: design
  href: https://artifacts.apis.io/citoapi/json-ld/citoapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/citoapi-context.jsonld
- group: design
  href: https://artifacts.apis.io/citoapi/vocabulary/citoapi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/citoapi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/citoapi/conformance/citoapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/citoapi-conformance.yml
- group: operate
  href: https://artifacts.apis.io/citoapi/rate-limits/citoapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/citoapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/citoapi/plans/citoapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/citoapi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/citoapi/asyncapi/citoapi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/citoapi-webhooks.yml
- group: design
  href: https://artifacts.apis.io/citoapi/data-model/citoapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/citoapi-data-model.yml
- group: operate
  href: https://artifacts.apis.io/citoapi/changelog/citoapi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/citoapi-changelog.yml
- group: auth
  href: https://artifacts.apis.io/citoapi/authentication/citoapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/citoapi-authentication.yml
- group: design
  href: https://artifacts.apis.io/citoapi/errors/citoapi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/citoapi-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/citoapi/llms/citoapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/citoapi-llms.txt
- group: agent
  href: https://artifacts.apis.io/citoapi/well-known/citoapi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/citoapi-well-known.yml
- group: other
  href: https://artifacts.apis.io/citoapi/hosts/citoapi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/citoapi-hosts.yml
- group: other
  href: https://artifacts.apis.io/citoapi/vendors/citoapi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/citoapi-vendors.yml
- group: design
  title: ''
  type: Webhooks
  url: https://citoapi.com/webhooks/
- group: operate
  title: ''
  type: StatusPage
  url: https://citoapi.com/status/
- group: start
  title: ''
  type: Sandbox
  url: https://citoapi.com/playground/
- group: operate
  title: ''
  type: ChangeLog
  url: https://citoapi.com/docs/changelog/
- group: auth
  href: https://artifacts.apis.io/citoapi/security/citoapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/citoapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://citoapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://citoapi.com/docs/api/cs2
- group: docs
  title: ''
  type: APIReference
  url: https://citoapi.com/docs/api/cs2
- group: start
  title: ''
  type: GettingStarted
  url: https://citoapi.com/signup/
- group: operate
  title: ''
  type: Support
  url: https://citoapi.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://citoapi.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://citoapi.com/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://citoapi.com/signup/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://citoapi.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://citoapi.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/citoapi/terms/citoapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/citoapi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/citoapi/privacy/citoapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/citoapi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/citoapi/eligibility/citoapi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/citoapi-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/citoapi/ai-preferences/citoapi-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/citoapi-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/citoapi/data-license/citoapi-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/citoapi-data-license.yml
created: '2026-10-08'
description: Cito CS2 API provides live data for Counter-Strike 2, League of Legends, Dota 2, Call of Duty, Apex Legends, and UFC. It aggregates match scores, player statistics, team rosters, rankings, and skin/item prices across dozens of marketplaces, delivering clean JSON via a single API key. The service includes an MCP server for agent integration and SDKs for JavaScript and Python, targeting developers building esports analytics, betting, or game‑related applications.
finops:
- has_sources: true
  method: derived
  name: Cito CS2 API Finops
  primary_unit: ''
  service_category: ''
  slug: citoapi-finops
  template: true
image: https://citoapi.com/images/og-image.png
json_schemas:
- name: BkfcBout
  property_count: 17
  slug: citoapi-bkfc-bout
- name: DotaFrame
  property_count: 20
  slug: citoapi-dota-frame
- name: DotaLeader
  property_count: 31
  slug: citoapi-dota-leader
- name: DotaLive
  property_count: 37
  slug: citoapi-dota-live
- name: DotaMatch
  property_count: 24
  slug: citoapi-dota-match
- name: DotaProps
  property_count: 5
  slug: citoapi-dota-props
- name: DotaStat
  property_count: 30
  slug: citoapi-dota-stat
- name: GolfCourseFit
  property_count: 20
  slug: citoapi-golf-course-fit
- name: GolfCourseIntelligence
  property_count: 38
  slug: citoapi-golf-course-intelligence
- name: GolfCourseProfile
  property_count: 34
  slug: citoapi-golf-course-profile
- name: GolfCourseRanking
  property_count: 14
  slug: citoapi-golf-course-ranking
- name: GolfCourse
  property_count: 24
  slug: citoapi-golf-course
- name: GolfQuote
  property_count: 43
  slug: citoapi-golf-quote
- name: MmaBout
  property_count: 30
  slug: citoapi-mma-bout
- name: MmaEvent
  property_count: 18
  slug: citoapi-mma-event
- name: MmaFighter
  property_count: 22
  slug: citoapi-mma-fighter
- name: MmaStatRow
  property_count: 21
  slug: citoapi-mma-stat-row
- name: QrGenerateBody
  property_count: 8
  slug: citoapi-qr-generate-body
- name: RafBout
  property_count: 13
  slug: citoapi-raf-bout
- name: LiveMatchDetail
  property_count: 22
  slug: citoapi-tennis-live-match-detail
- name: MatchDetailResponse
  property_count: 26
  slug: citoapi-tennis-match-detail-response
- name: PlayerProfile
  property_count: 28
  slug: citoapi-tennis-player-profile
- name: TournamentDetailResponse
  property_count: 15
  slug: citoapi-tennis-tournament-detail-response
jsonld:
- class_count: 73
  name: Citoapi Context
  property_count: 292
  slug: citoapi-context
layout: provider
modified: '2026-10-08'
name: Cito CS2 API
nav: Providers
network: true
overview: 'Cito CS2 API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 38 APIs, including Cito Golf API, BKFC API, Call of Duty API, and 35 more. Tagged areas include Company, Esports, Gaming, Data, and Sports Data.


  The Cito CS2 API catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Cito CS2 API''s developer surface includes changelog, authentication, sandbox, documentation, API reference, getting-started guide, support, and 36 more developer resources.'
plans:
- name: Cito CS2 API Plans Pricing
  plan_count: 4
  slug: citoapi-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 7
  name: Cito CS2 API Rate Limits
  slug: citoapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Cito CS2 API API Rules
  rule_count: 66
  severity_counts:
    error: 44
    hint: 0
    info: 5
    warn: 17
  slug: citoapi-rules
score:
  band: strong
  composite: 66.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 65.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.99
  coverage:
    artifact_dirs: 41
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 4.6
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 72.2
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 64.3
  previous_composite: 61.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 34
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/citoapi/citoapi-2026-11-03T124225.png
security:
- kind: authentication
  name: Cito CS2 API Authentication
  slug: citoapi-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Cito CS2 API Domain Security
  slug: citoapi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: citoapi-generate-qr-code
  slug: citoapi-generate-qr-code
  url: https://artifacts.apis.io/citoapi/skills/citoapi-generate-qr-code.md
slug: citoapi
tags:
- Company
- Esports
- Gaming
- Data
- Sports Data
- Live Scores
- Player Stats
- Odds
- Developer Tools
website: https://citoapi.com/
---
