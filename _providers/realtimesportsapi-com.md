---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 38.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 12
  human_in_the_loop: 0
  name: realtimesportsapi-com Agentic Access
  operation_count: 100
  slug: realtimesportsapi-com-agentic-access
  summary_line: 100 operations · 12 acting
api_count: 1
apis:
- baseURL: https://www.realtimesportsapi.com/api/v1
  baseurl_source: declared
  description: Athletes, search, game logs and availability history
  name: realtimesportsapi-com Athletes API
  phrasing_intents:
  - id: listAthletes
    intent: List athletes in a league
    question: Which players are on a team roster?
  - id: searchAthletes
    intent: Search athletes by name
    question: How do I find a player by name?
  - id: getAthlete
    intent: Get an athlete's profile and stats
    question: What are a player's career stats?
  - id: getAthleteGameLog
    intent: Get an athlete's game log
    question: How did a player perform in each game of a season?
  - id: getAthleteAvailabilityHistory
    intent: Get an athlete's injury history
    question: Has a player been injured this season?
  phrasing_ops: 5
  slug: realtimesportsapi-com-athletes-api
- baseURL: https://www.realtimesportsapi.com/api/v1
  baseurl_source: declared
  description: 'Games: lists, live games, single game, box score, win probability, game rosters'
  name: realtimesportsapi-com Events API
  phrasing_intents:
  - id: listEvents
    intent: List a league's events
    question: What games are scheduled in a league this week?
  - id: listLiveEvents
    intent: List live events
    question: Which games are in progress right now?
  - id: getEvent
    intent: Get a game's details
    question: What are the details of a specific game?
  - id: getEventBoxScore
    intent: Get a game's box score
    question: How did each team score in a game?
  - id: getEventWinProbability
    intent: Get a game's win probability
    question: What are the win probabilities for a game as it plays out?
  - id: getEventRoster
    intent: Get a game's rosters
    question: Who started and who sat out a game?
  phrasing_ops: 6
  slug: realtimesportsapi-com-events-api
- baseURL: https://www.realtimesportsapi.com/api/v1
  baseurl_source: declared
  description: Injury reports and normalized player availability
  name: realtimesportsapi-com Injuries & Availability API
  phrasing_intents:
  - id: getAthleteAvailabilityHistory
    intent: Get a player's injury and availability history
    question: What has been the injury and availability history of a player over time?
  - id: getInjuries
    intent: Get the current injury report for a league
    question: Which players are currently injured in a league?
  - id: getPlayerAvailability
    intent: Get normalized player availability for a league
    question: Is a player currently available or injured?
  - id: getPlayerAvailabilityHistory
    intent: Get the league-wide availability change feed
    question: Which players changed their availability recently?
  phrasing_ops: 4
  slug: realtimesportsapi-com-injuries-availability-api
- baseURL: https://www.realtimesportsapi.com/api/v1
  baseurl_source: declared
  description: League news and the news archive
  name: realtimesportsapi-com News API
  phrasing_intents:
  - id: getNews
    intent: Get recent news for a league
    question: What's the latest news about the NBA?
  - id: getNewsHistory
    intent: Get archived league news
    question: Where is the archive of a league's past news?
  phrasing_ops: 2
  slug: realtimesportsapi-com-news-api
- baseURL: https://www.realtimesportsapi.com/api/v1
  baseurl_source: declared
  description: Current betting lines and line history (single source book)
  name: realtimesportsapi-com Odds API
  phrasing_intents:
  - id: getEventOdds
    intent: Get current odds for a game
    question: What are the current spread, moneyline and totals for a game?
  - id: getEventOddsHistory
    intent: Get the odds history of a game
    question: How has the point spread changed over time for a game?
  phrasing_ops: 2
  slug: realtimesportsapi-com-odds-api
- baseURL: https://www.realtimesportsapi.com/api/v1
  baseurl_source: declared
  description: Play-by-play and penalties
  name: realtimesportsapi-com Plays API
  phrasing_intents:
  - id: listPlays
    intent: Get a game's play-by-play
    question: How do I get every play in a football game in chronological order?
  - id: listPenalties
    intent: List only penalty plays in a game
    question: Which plays in a game were penalties?
  phrasing_ops: 2
  slug: realtimesportsapi-com-plays-api
- baseURL: https://www.realtimesportsapi.com/api/v1
  baseurl_source: declared
  description: Seasons, season types, groups, weeks, schedules and tournaments
  name: realtimesportsapi-com Seasons API
  phrasing_intents:
  - id: getCurrentSeason
    intent: Get the active season for a league
    question: Which season is currently active for the NFL?
  - id: listSeasons
    intent: List seasons for a league
    question: What seasons are available for a league?
  - id: getSeason
    intent: Get one season for a league
    question: How do I look up a single season for a league?
  - id: getSeasonSchedule
    intent: Get a season's schedule
    question: What games are scheduled in a season?
  - id: listSeasonWeeks
    intent: List the weeks in a season
    question: Which weeks make up a season?
  - id: listSeasonTypes
    intent: List a season's types
    question: What types does a season have, like regular season and playoffs?
  - id: getSeasonType
    intent: Look up one season type of a league
    question: What does a specific regular season type mean for one league?
  - id: listGroups
    intent: List conferences or divisions in a season type
    question: Which conferences or divisions are in a season type?
  phrasing_ops: 12
  slug: realtimesportsapi-com-seasons-api
- baseURL: https://www.realtimesportsapi.com/api/v1
  baseurl_source: declared
  description: Sports and leagues
  name: realtimesportsapi-com Sports API
  phrasing_intents:
  - id: listSports
    intent: List sports
    question: Which sports does the sports API cover?
  - id: listLeagues
    intent: List leagues for a sport
    question: What leagues exist in a given sport?
  - id: getLeague
    intent: Get league details
    question: What season is a league currently in?
  phrasing_ops: 3
  slug: realtimesportsapi-com-sports-api
- baseURL: https://www.realtimesportsapi.com/api/v1
  baseurl_source: declared
  description: Teams, rosters and depth charts
  name: realtimesportsapi-com Teams API
  phrasing_intents:
  - id: listTeams
    intent: List a league's teams
    question: Which teams play in a given league?
  - id: getTeam
    intent: Get a team
    question: What are the details of one team?
  - id: getTeamRoster
    intent: Get a team's roster
    question: Who are the current players on a team?
  - id: getTeamDepthChart
    intent: Get a team's depth chart
    question: What is a team's depth chart for a season?
  - id: listGroupTeams
    intent: List teams in a conference or division
    question: Which teams are in a conference or division?
  - id: listTeamSeasonEvents
    intent: List a team's events in a season
    question: What games did a team play in a season?
  phrasing_ops: 6
  slug: realtimesportsapi-com-teams-api
- baseURL: https://www.realtimesportsapi.com/api/v1
  baseurl_source: declared
  description: Roster transactions
  name: realtimesportsapi-com Transactions API
  phrasing_intents:
  - id: getTransactions
    intent: Get recent player transactions
    question: What recent signings, trades and call-ups have happened in a league?
  phrasing_ops: 1
  slug: realtimesportsapi-com-transactions-api
- baseURL: https://www.realtimesportsapi.com/api/v1
  baseurl_source: declared
  description: Manage webhook subscriptions (paid plans). These management calls do not count toward your quota; deliveries do.
  name: realtimesportsapi-com Webhooks API
  phrasing_intents:
  - id: listWebhooks
    intent: List my webhooks
    question: Which webhooks have I set up to receive play-by-play events?
  - id: createWebhook
    intent: Create a webhook
    question: How do I get play-by-play events delivered to my server as they happen?
  - id: getWebhook
    intent: Get a webhook
    question: What URL and events does a specific webhook deliver to?
  - id: updateWebhook
    intent: Update a webhook
    question: Can I change the URL a webhook delivers to?
  - id: deleteWebhook
    intent: Delete a webhook
    question: How do I stop a webhook from receiving events?
  - id: getWebhookSecret
    intent: Get a webhook's signing secret
    question: Where is the signing secret for a webhook I already created?
  - id: rotateWebhookSecret
    intent: Rotate a webhook's signing secret
    question: How do I rotate the signing secret on a webhook?
  - id: testWebhook
    intent: Send a test delivery to a webhook
    question: Can I send a sample event to a webhook to check it works?
  phrasing_ops: 9
  slug: realtimesportsapi-com-webhooks-api
- baseURL: https://www.realtimesportsapi.com/api/v1
  baseurl_source: declared
  description: Get a short-lived token for the WebSocket push stream
  name: realtimesportsapi-com WebSocket API
  phrasing_intents:
  - id: createWebSocketToken
    intent: Get a WebSocket token
    question: How do I connect to the real-time sports WebSocket?
  phrasing_ops: 1
  slug: realtimesportsapi-com-websocket-api
artifact_total: 39
asyncapis:
- description: ''
  name: Realtimesportsapi Com Webhooks
  slug: realtimesportsapi-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/realtimesportsapi-com/capabilities/realtimesportsapi-com-capability-edges.yml
  title: realtimesportsapi-com Business Capability Map
  type: CapabilityMap
  url: capabilities/realtimesportsapi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/realtimesportsapi-com/agentic-access/realtimesportsapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/realtimesportsapi-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/realtimesportsapi-com/plans/realtimesportsapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/realtimesportsapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/realtimesportsapi-com/rules/realtimesportsapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/realtimesportsapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/realtimesportsapi-com/json-ld/realtimesportsapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/realtimesportsapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/realtimesportsapi-com/vocabulary/realtimesportsapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/realtimesportsapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/realtimesportsapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/realtimesportsapi-com/asyncapi/realtimesportsapi-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/realtimesportsapi-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/realtimesportsapi-com/data-model/realtimesportsapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/realtimesportsapi-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/realtimesportsapi-com/changelog/realtimesportsapi-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/realtimesportsapi-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/realtimesportsapi-com/errors/realtimesportsapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/realtimesportsapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/realtimesportsapi-com/conformance/realtimesportsapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/realtimesportsapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/realtimesportsapi-com/llms/realtimesportsapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/realtimesportsapi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/realtimesportsapi-com/hosts/realtimesportsapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/realtimesportsapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/realtimesportsapi-com/vendors/realtimesportsapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/realtimesportsapi-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/realtimesportsapi-com/packages/realtimesportsapi-com-packages.yml
  title: ''
  type: SDKs
  url: packages/realtimesportsapi-com-packages.yml
- group: build
  href: https://artifacts.apis.io/realtimesportsapi-com/packages/realtimesportsapi-com-packages.yml
  title: ''
  type: Packages
  url: packages/realtimesportsapi-com-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.realtimesportsapi.com/apis/endpoints/webhooks
- group: operate
  title: ''
  type: StatusPage
  url: https://www.realtimesportsapi.com/status
- group: company
  title: ''
  type: Newsroom
  url: https://www.realtimesportsapi.com/apis/endpoints/news
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.realtimesportsapi.com/changelog
- group: auth
  href: https://artifacts.apis.io/realtimesportsapi-com/authentication/realtimesportsapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/realtimesportsapi-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/realtimesportsapi-com/security/realtimesportsapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/realtimesportsapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.realtimesportsapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.realtimesportsapi.com/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.realtimesportsapi.com/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.realtimesportsapi.com/signup
- group: company
  title: ''
  type: Blog
  url: https://www.realtimesportsapi.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.realtimesportsapi.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.realtimesportsapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.realtimesportsapi.com/privacy
- group: commercial
  href: https://artifacts.apis.io/realtimesportsapi-com/terms/realtimesportsapi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/realtimesportsapi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/realtimesportsapi-com/privacy/realtimesportsapi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/realtimesportsapi-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/realtimesportsapi-com/eligibility/realtimesportsapi-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/realtimesportsapi-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/realtimesportsapi-com/ai-preferences/realtimesportsapi-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/realtimesportsapi-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/realtimesportsapi-com/data-license/realtimesportsapi-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/realtimesportsapi-com-data-license.yml
created: '2026-10-31'
description: Realtime Sports API provides live sports data across major leagues including NBA, NFL, MLB, NHL, and soccer. It offers REST endpoints, WebSocket streams, and webhooks delivering scores, play‑by‑play, odds, and betting intel in near‑real‑time. Developers can access a free tier with 1,000 calls per month, no credit card required, and upgrade to paid plans for higher limits and advanced features. The service targets betting apps, fantasy platforms, and live scoreboards, emphasizing reliability, low latency, and comprehensive coverage of 29 leagues.
finops:
- has_sources: true
  method: derived
  name: realtimesportsapi-com Finops
  primary_unit: subscription
  service_category: ''
  slug: realtimesportsapi-com-finops
  template: false
image: https://www.realtimesportsapi.com/og-image.png
json_schemas:
- name: Athlete
  property_count: 12
  slug: realtimesportsapi-com-athlete
- name: AvailabilityState
  property_count: 18
  slug: realtimesportsapi-com-availability-state
- name: Event
  property_count: 15
  slug: realtimesportsapi-com-event
- name: GameRoster
  property_count: 2
  slug: realtimesportsapi-com-game-roster
- name: LeagueDetail
  property_count: 8
  slug: realtimesportsapi-com-league-detail
- name: League
  property_count: 7
  slug: realtimesportsapi-com-league
- name: NewsArticle
  property_count: 12
  slug: realtimesportsapi-com-news-article
- name: OddsHistoryEntry
  property_count: 3
  slug: realtimesportsapi-com-odds-history-entry
- name: Odds
  property_count: 5
  slug: realtimesportsapi-com-odds
- name: Play
  property_count: 21
  slug: realtimesportsapi-com-play
- name: RateLimit
  property_count: 3
  slug: realtimesportsapi-com-rate-limit
- name: Sport
  property_count: 4
  slug: realtimesportsapi-com-sport
- name: Team
  property_count: 18
  slug: realtimesportsapi-com-team
- name: Transactions
  property_count: 6
  slug: realtimesportsapi-com-transactions
- name: WebhookDelivery
  property_count: 9
  slug: realtimesportsapi-com-webhook-delivery
- name: WebhookEventType
  property_count: 0
  slug: realtimesportsapi-com-webhook-event-type
- name: WebhookInput
  property_count: 5
  slug: realtimesportsapi-com-webhook-input
- name: Webhook
  property_count: 11
  slug: realtimesportsapi-com-webhook
jsonld:
- class_count: 42
  name: Realtimesportsapi Com Context
  property_count: 170
  slug: realtimesportsapi-com-context
layout: provider
modified: '2026-10-31'
name: realtimesportsapi-com
nav: Providers
network: true
overview: 'realtimesportsapi-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Athletes API, Events API, Injuries & Availability API, and 9 more. Tagged areas include Company, Sports, Real-Time, and Betting.


  The realtimesportsapi-com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  realtimesportsapi-com''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 29 more developer resources.'
plans:
- name: realtimesportsapi-com Plans Pricing
  plan_count: 5
  slug: realtimesportsapi-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: realtimesportsapi-com API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: realtimesportsapi-com-rules
score:
  band: strong
  composite: 57.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.76
  coverage:
    artifact_dirs: 43
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 76.5
    developer_ergonomics: 50.6
    discoverability: 66.1
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 57.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/realtimesportsapi-com/realtimesportsapi-com-2026-11-03T142022.png
security:
- kind: authentication
  name: realtimesportsapi-com Authentication
  slug: realtimesportsapi-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: realtimesportsapi-com Domain Security
  slug: realtimesportsapi-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: realtimesportsapi-com-create-and-test-webhook
  slug: realtimesportsapi-com-create-and-test-webhook
  url: https://artifacts.apis.io/realtimesportsapi-com/skills/realtimesportsapi-com-create-and-test-webhook.md
slug: realtimesportsapi-com
tags:
- Company
- Sports
- Real-Time
- Betting
website: https://www.realtimesportsapi.com/
---
