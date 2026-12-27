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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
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
    mcp_server: verified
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
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 52.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Live Tennis API Agentic Access
  operation_count: 49
  slug: livetennisapi-com-agentic-access
  summary_line: 49 operations · 2 acting
api_count: 1
apis:
- description: Real-time tennis scores, player data, match statistics, rankings and betting odds.
  name: Live Tennis API
  slug: live-tennis-api
- baseURL: https://api.livetennisapi.com/api/public/v1
  baseurl_source: declared
  description: The Broadcast API from Live Tennis API — 2 operation(s) for broadcast.
  name: Live Tennis API Broadcast API
  phrasing_intents:
  - id: getBroadcastMatch
    intent: Get one match for on-air graphics
    question: Can I get a single match's score in a flat object for graphics templates?
  - id: getBroadcastLive
    intent: Get broadcast objects for all live matches
    question: How do I feed a ticker with every live match in one call?
  phrasing_ops: 2
  slug: livetennisapi-com-broadcast-api
- baseURL: https://api.livetennisapi.com/api/public/v1
  baseurl_source: declared
  description: The Charting API from Live Tennis API — 2 operation(s) for charting.
  name: Live Tennis API Charting API
  phrasing_intents:
  - id: getChartingPlayer
    intent: Chart a player's shot-level stats
    question: How do I get a player's serve and return placement profile?
  - id: getChartingMatch
    intent: Chart a match's per-set stats
    question: What were both players' stats set by set in a charted match?
  phrasing_ops: 2
  slug: livetennisapi-com-charting-api
- baseURL: https://api.livetennisapi.com/api/public/v1
  baseurl_source: declared
  description: The Events API from Live Tennis API — 1 operation(s) for events.
  name: Live Tennis API Events API
  phrasing_intents:
  - id: listSlateEvents
    intent: Poll every live match event at once
    question: How do I get every live event across the whole tennis slate in one request?
  phrasing_ops: 1
  slug: livetennisapi-com-events-api
- baseURL: https://api.livetennisapi.com/api/public/v1
  baseurl_source: declared
  description: The Fixtures API from Live Tennis API — 1 operation(s) for fixtures.
  name: Live Tennis API Fixtures API
  phrasing_intents:
  - id: listFixtures
    intent: List upcoming tennis fixtures
    question: What matches are scheduled on the ATP tour?
  phrasing_ops: 1
  slug: livetennisapi-com-fixtures-api
- baseURL: https://api.livetennisapi.com/api/public/v1
  baseurl_source: declared
  description: The H2h API from Live Tennis API — 1 operation(s) for h2h.
  name: Live Tennis API H2h API
  phrasing_intents:
  - id: getHeadToHead
    intent: Compare two players' head-to-head record
    question: How has Carlos Alcaraz fared against Novak Djokovic in their matches?
  phrasing_ops: 1
  slug: livetennisapi-com-h2h-api
- baseURL: https://api.livetennisapi.com/api/public/v1
  baseurl_source: declared
  conformant_ops: 1
  description: The Health API from Live Tennis API — 1 operation(s) for health.
  name: Live Tennis API Health API
  phrasing_intents:
  - id: healthCheck
    intent: Check the API is up
    question: Is the live tennis API up right now?
  phrasing_ops: 1
  slug: livetennisapi-com-health-api
- baseURL: https://api.livetennisapi.com/api/public/v1
  baseurl_source: declared
  description: The History API from Live Tennis API — 14 operation(s) for history.
  name: Live Tennis API History API
  phrasing_intents:
  - id: listHistoryMatchPrices
    intent: Get per-point match-winner prices
    question: How did the match-winner price move point by point?
  - id: listCompletedMatches
    intent: List completed matches
    question: Which matches have been completed this week?
  - id: getHistoryCoverage
    intent: Check per-tour tape coverage
    question: What completeness coverage does each tour have?
  - id: getMatchTape
    intent: Get a match's point-by-point tape
    question: What was the point-by-point score of a completed match?
  - id: listHistoryIncidents
    intent: List data-quality incidents
    question: What data-quality incidents have been published?
  - id: listIncidentMatches
    intent: List matches affected by an incident
    question: Which matches were affected by a particular data-quality incident?
  - id: listArchiveMatches
    intent: Search the results archive
    question: Who won a particular Grand Slam final?
  - id: getArchiveMatch
    intent: Get one archive match result
    question: What was the final score of a historical match?
  phrasing_ops: 14
  slug: livetennisapi-com-history-api
- baseURL: https://api.livetennisapi.com/api/public/v1
  baseurl_source: declared
  description: The Markets API from Live Tennis API — 2 operation(s) for markets.
  name: Live Tennis API Markets API
  phrasing_intents:
  - id: listMarkets
    intent: Get the match-winner market for a match
    question: What are the match-winner odds for a tennis match?
  - id: getMarketPrices
    intent: Get recent price ticks for a match-winner market
    question: How have the match-winner odds moved recently?
  phrasing_ops: 2
  slug: livetennisapi-com-markets-api
- baseURL: https://api.livetennisapi.com/api/public/v1
  baseurl_source: declared
  description: The Matches API from Live Tennis API — 10 operation(s) for matches.
  name: Live Tennis API Matches API
  phrasing_intents:
  - id: listMatches
    intent: List live, upcoming and completed tennis matches
    question: Which tennis matches are live or coming up right now?
  - id: getMatch
    intent: Get full details of one tennis match
    question: What are the full details of a single tennis match?
  - id: getMatchScore
    intent: Get the current point-in-time score of a match
    question: What is the current score of a live tennis match right now?
  - id: listMatchEvents
    intent: List events that happened in a match
    question: What events have happened in a tennis match so far?
  - id: getMatchStatusHistory
    intent: Get the status history of a match
    question: How has the status of a tennis match changed over time?
  - id: getMatchWithdrawals
    intent: Get the record of withdrawn score states for a match
    question: Which score states were withdrawn on a tennis match?
  - id: getMatchAnalysis
    intent: Get the model analysis of a tennis match
    question: What does the model analysis say about a tennis match?
  - id: getMatchStatistics
    intent: Get in-play statistics for a tennis match
    question: How many aces and double faults has each player hit in a live match?
  phrasing_ops: 10
  slug: livetennisapi-com-matches-api
- baseURL: https://api.livetennisapi.com/api/public/v1
  baseurl_source: declared
  description: The Players API from Live Tennis API — 5 operation(s) for players.
  name: Live Tennis API Players API
  phrasing_intents:
  - id: listPlayerStoppages
    intent: List a player's in-match stoppages
    question: How many times has a player been injured or walked off during a match?
  - id: listPlayerInjuries
    intent: List a player's injuries and did-not-finish outcomes
    question: Which matches did a player retire from or walk over?
  - id: searchPlayers
    intent: Search players by name
    question: How do I find a tennis player by name?
  - id: getPlayer
    intent: Get one player's bio and ranking
    question: What is a player's bio and current ranking?
  - id: getPlayerStats
    intent: Get a player's singles match record
    question: What is a player's win-loss record over completed singles matches?
  phrasing_ops: 5
  slug: livetennisapi-com-players-api
- baseURL: https://api.livetennisapi.com/api/public/v1
  baseurl_source: declared
  description: The Rally API from Live Tennis API — 2 operation(s) for rally.
  name: Live Tennis API Rally API
  phrasing_intents:
  - id: listRallyMatches
    intent: List charted matches with rally construction
    question: Which matches have rally construction data available?
  - id: getRallyMatch
    intent: Get rally construction for one charted match
    question: How do I see every point played in a charted match?
  phrasing_ops: 2
  slug: livetennisapi-com-rally-api
- baseURL: https://api.livetennisapi.com/api/public/v1
  baseurl_source: declared
  description: The Rankings API from Live Tennis API — 1 operation(s) for rankings.
  name: Live Tennis API Rankings API
  phrasing_intents:
  - id: listRankings
    intent: Get player rankings and Elo ratings
    question: What is the current ATP and WTA Elo ranking?
  phrasing_ops: 1
  slug: livetennisapi-com-rankings-api
- baseURL: https://api.livetennisapi.com/api/public/v1
  baseurl_source: declared
  description: The Tournaments API from Live Tennis API — 2 operation(s) for tournaments.
  name: Live Tennis API Tournaments API
  phrasing_intents:
  - id: listTournaments
    intent: List tennis tournaments
    question: Which tournaments are on the ATP or WTA tours?
  - id: getTournament
    intent: Get a tennis tournament
    question: What are the details of one tournament?
  phrasing_ops: 2
  slug: livetennisapi-com-tournaments-api
- baseURL: https://api.livetennisapi.com/api/public/v1
  baseurl_source: declared
  description: The Usage API from Live Tennis API — 1 operation(s) for usage.
  name: Live Tennis API Usage API
  phrasing_intents:
  - id: getUsage
    intent: Check my API usage vs quota
    question: How many API calls have I used against my quota today?
  phrasing_ops: 1
  slug: livetennisapi-com-usage-api
- baseURL: https://api.livetennisapi.com/api/public/v1
  baseurl_source: declared
  description: The Webhooks API from Live Tennis API — 2 operation(s) for webhooks.
  name: Live Tennis API Webhooks API
  phrasing_intents:
  - id: createWebhook
    intent: Register an outbound webhook
    question: How do I get live tennis scores pushed to my server as they happen?
  - id: listWebhooks
    intent: List my registered webhooks
    question: Which webhooks have I registered for live tennis scores?
  - id: deleteWebhook
    intent: Remove one of my webhooks
    question: How do I stop a webhook from sending live scores?
  phrasing_ops: 3
  slug: livetennisapi-com-webhooks-api
- baseURL: https://api.livetennisapi.com/api/public/v1
  baseurl_source: declared
  description: The Ws Token API from Live Tennis API — 1 operation(s) for ws token.
  name: Live Tennis API Ws Token API
  phrasing_intents:
  - id: createWsToken
    intent: Get a token for the live push feed
    question: How do I connect to the live tennis push feed?
  phrasing_ops: 1
  slug: livetennisapi-com-ws-token-api
artifact_total: 58
asyncapis:
- description: ''
  name: Livetennisapi Com Webhooks
  slug: livetennisapi-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/livetennisapi-com/mcp/livetennisapi-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/livetennisapi-com-hosted-mcp.yml
- group: operate
  href: https://artifacts.apis.io/livetennisapi-com/rate-limits/livetennisapi-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/livetennisapi-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/livetennisapi-com/conventions/livetennisapi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/livetennisapi-com-conventions.yml
- group: other
  href: https://artifacts.apis.io/livetennisapi-com/overlays/livetennisapi-com-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/livetennisapi-com-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/livetennisapi-com/packages/livetennisapi-com-packages.yml
  title: ''
  type: SDKs
  url: packages/livetennisapi-com-packages.yml
- group: build
  href: https://artifacts.apis.io/livetennisapi-com/packages/livetennisapi-com-packages.yml
  title: ''
  type: Packages
  url: packages/livetennisapi-com-packages.yml
- group: other
  href: https://artifacts.apis.io/livetennisapi-com/capabilities/livetennisapi-com-capability-edges.yml
  title: Live Tennis API Business Capability Map
  type: CapabilityMap
  url: capabilities/livetennisapi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/livetennisapi-com/agentic-access/livetennisapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/livetennisapi-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/livetennisapi-com/plans/livetennisapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/livetennisapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/livetennisapi-com/rules/livetennisapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/livetennisapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/livetennisapi-com/json-ld/livetennisapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/livetennisapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/livetennisapi-com/vocabulary/livetennisapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/livetennisapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/livetennisapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/livetennisapi-com/asyncapi/livetennisapi-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/livetennisapi-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/livetennisapi-com/data-model/livetennisapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/livetennisapi-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/livetennisapi-com/changelog/livetennisapi-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/livetennisapi-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/livetennisapi-com/security/livetennisapi-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/livetennisapi-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/livetennisapi-com/authentication/livetennisapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/livetennisapi-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/livetennisapi-com/lifecycle/livetennisapi-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/livetennisapi-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/livetennisapi-com/lifecycle/livetennisapi-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/livetennisapi-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/livetennisapi-com/errors/livetennisapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/livetennisapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/livetennisapi-com/conformance/livetennisapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/livetennisapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/livetennisapi-com/llms/livetennisapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/livetennisapi-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/livetennisapi-com/well-known/livetennisapi-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/livetennisapi-com-security.txt
- group: auth
  href: https://artifacts.apis.io/livetennisapi-com/well-known/livetennisapi-com-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/livetennisapi-com-docs-security.txt
- group: auth
  href: https://artifacts.apis.io/livetennisapi-com/well-known/livetennisapi-com-blog-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/livetennisapi-com-blog-security.txt
- group: auth
  href: https://artifacts.apis.io/livetennisapi-com/well-known/livetennisapi-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/livetennisapi-com-api-security.txt
- group: auth
  href: https://artifacts.apis.io/livetennisapi-com/well-known/livetennisapi-com-affiliates-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/livetennisapi-com-affiliates-security.txt
- group: agent
  href: https://artifacts.apis.io/livetennisapi-com/well-known/livetennisapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/livetennisapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/livetennisapi-com/hosts/livetennisapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/livetennisapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/livetennisapi-com/vendors/livetennisapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/livetennisapi-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://livetennisapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://livetennisapi.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/livetennisapi
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.livetennisapi.com\
- group: auth
  href: https://artifacts.apis.io/livetennisapi-com/security/livetennisapi-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/livetennisapi-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/livetennisapi-com/security/livetennisapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/livetennisapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://livetennisapi.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.livetennisapi.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.livetennisapi.com/reference.html
- group: start
  title: ''
  type: GettingStarted
  url: https://livetennisapi.com/subscribe/free
- group: operate
  title: ''
  type: Support
  url: https://livetennisapi.com/contact
- group: company
  title: ''
  type: Blog
  url: https://blog.livetennisapi.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://livetennisapi.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://livetennisapi.com/subscribe/free
- group: commercial
  href: https://artifacts.apis.io/livetennisapi-com/terms/livetennisapi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/livetennisapi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/livetennisapi-com/privacy/livetennisapi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/livetennisapi-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/livetennisapi-com/eligibility/livetennisapi-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/livetennisapi-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/livetennisapi-com/ai-preferences/livetennisapi-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/livetennisapi-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/livetennisapi-com/data-license/livetennisapi-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/livetennisapi-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/livetennisapi/simmer-tennis-live-gate
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/livetennisapi/polymarket-tennis
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/livetennisapi/livetennisapi-mcp
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/livetennisapi/vibe-trading-livetennis
created: '2026-10-28'
description: Live Tennis API provides real-time tennis scores, match statistics, player rankings, and betting odds through a REST and WebSocket API. It covers ATP, WTA, Challenger and ITF events, offering point‑by‑point data, win‑probability models, and market price ticks for developers building dashboards, analytics, or broadcast graphics. Free tier includes 100 requests per day, with paid plans for higher volume and additional data such as historical results and live odds.
finops:
- has_sources: true
  method: derived
  name: Live Tennis API Finops
  primary_unit: subscription
  service_category: ''
  slug: livetennisapi-com-finops
  template: false
image: https://livetennisapi.com/og.jpg?v=2
json_schemas:
- name: Analysis
  property_count: 2
  slug: livetennisapi-com-analysis
- name: ArchiveTape
  property_count: 5
  slug: livetennisapi-com-archive-tape
- name: BroadcastObject
  property_count: 54
  slug: livetennisapi-com-broadcast-object
- name: Event
  property_count: 10
  slug: livetennisapi-com-event
- name: Fixture
  property_count: 13
  slug: livetennisapi-com-fixture
- name: HeadToHead
  property_count: 5
  slug: livetennisapi-com-head-to-head
- name: HistoryMatch
  property_count: 29
  slug: livetennisapi-com-history-match
- name: HistoryPackage
  property_count: 8
  slug: livetennisapi-com-history-package
- name: HistoryTape
  property_count: 5
  slug: livetennisapi-com-history-tape
- name: ListMeta
  property_count: 7
  slug: livetennisapi-com-list-meta
- name: Market
  property_count: 7
  slug: livetennisapi-com-market
- name: MatchPoints
  property_count: 12
  slug: livetennisapi-com-match-points
- name: Match
  property_count: 28
  slug: livetennisapi-com-match
- name: Player
  property_count: 22
  slug: livetennisapi-com-player
- name: PlayerStats
  property_count: 6
  slug: livetennisapi-com-player-stats
- name: PlayerStoppage
  property_count: 11
  slug: livetennisapi-com-player-stoppage
- name: PlayerStoppagesMeta
  property_count: 12
  slug: livetennisapi-com-player-stoppages-meta
- name: PointPrice
  property_count: 9
  slug: livetennisapi-com-point-price
- name: RallyMatch
  property_count: 12
  slug: livetennisapi-com-rally-match
- name: RallyPoint
  property_count: 23
  slug: livetennisapi-com-rally-point
- name: RankingListMeta
  property_count: 8
  slug: livetennisapi-com-ranking-list-meta
- name: RankingRecord
  property_count: 13
  slug: livetennisapi-com-ranking-record
- name: Score
  property_count: 21
  slug: livetennisapi-com-score
- name: SlateEvent
  property_count: 12
  slug: livetennisapi-com-slate-event
- name: StatusChange
  property_count: 6
  slug: livetennisapi-com-status-change
- name: Tournament
  property_count: 10
  slug: livetennisapi-com-tournament
- name: Usage
  property_count: 9
  slug: livetennisapi-com-usage
- name: Webhook
  property_count: 10
  slug: livetennisapi-com-webhook
jsonld:
- class_count: 62
  name: Livetennisapi Com Context
  property_count: 410
  slug: livetennisapi-com-context
layout: provider
modified: '2026-10-28'
name: Live Tennis API
nav: Providers
network: true
overview: 'Live Tennis API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 17 APIs, including Broadcast API, Charting API, Events API, and 14 more. Tagged areas include Company, Sports, Data, Real-Time, and Tennis.


  The Live Tennis API catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Live Tennis API''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 47 more developer resources.'
plans:
- name: Live Tennis API Plans Pricing
  plan_count: 4
  slug: livetennisapi-com-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 2
  name: Live Tennis API Rate Limits
  slug: livetennisapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Live Tennis API API Rules
  rule_count: 67
  severity_counts:
    error: 49
    hint: 0
    info: 4
    warn: 14
  slug: livetennisapi-com-rules
score:
  band: strong
  composite: 65.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 64.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 65.93
  coverage:
    artifact_dirs: 47
    catalog_earned: 85.8
    catalog_earned_first_party: 20.0
    catalog_gap: 29.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 22.0
    contract_quality: 69.1
    developer_ergonomics: 55.2
    discoverability: 85.0
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 65.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 6.3
      total: 16
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/livetennisapi-com/livetennisapi-com-2026-11-03T134941.png
security:
- kind: authentication
  name: Live Tennis API Authentication
  slug: livetennisapi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Live Tennis API Domain Security
  slug: livetennisapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Live Tennis API Vulnerability Disclosure
  slug: livetennisapi-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: livetennisapi-com-list-matches-get-score
  slug: livetennisapi-com-list-matches-get-score
  url: https://artifacts.apis.io/livetennisapi-com/skills/livetennisapi-com-list-matches-get-score.md
- name: match-data
  slug: livetennisapi-com-match-data
  url: https://artifacts.apis.io/livetennisapi-com/skills/livetennisapi-com-match-data.md
- name: player-search
  slug: livetennisapi-com-player-search
  url: https://artifacts.apis.io/livetennisapi-com/skills/livetennisapi-com-player-search.md
slug: livetennisapi-com
tags:
- Company
- Sports
- Data
- Real-Time
- Tennis
website: https://livetennisapi.com
---
