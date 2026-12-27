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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: half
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
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 55.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: The Rundown Agentic Access
  operation_count: 60
  slug: therundown-agentic-access
  summary_line: 60 operations
api_count: 1
apis:
- baseURL: https://therundown.io/api/v2
  baseurl_source: declared
  description: Delta/change feeds (V1 legacy)
  name: The Rundown V1 Delta API
  slug: therundown-v1-delta-api
- baseURL: https://therundown.io/api/v2
  baseurl_source: declared
  description: Events with line-based odds (V1 legacy)
  name: The Rundown V1 Events API
  slug: therundown-v1-events-api
- baseURL: https://therundown.io/api/v2
  baseurl_source: declared
  description: Moneyline, spread, total, best-line endpoints (V1 legacy)
  name: The Rundown V1 Lines API
  slug: therundown-v1-lines-api
- baseURL: https://therundown.io/api/v2
  baseurl_source: declared
  conformant_ops: 2
  description: Reference data (V1 legacy)
  name: The Rundown V1 Reference API
  slug: therundown-v1-reference-api
- baseURL: https://therundown.io/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Sport listings, dates, events, schedules (V1 legacy)
  name: The Rundown V1 Sports API
  slug: therundown-v1-sports-api
- baseURL: https://therundown.io/api/v2
  baseurl_source: declared
  description: Real-time streaming via WebSocket (V1 legacy)
  name: The Rundown V1 WebSocket API
  slug: therundown-v1-websocket-api
- baseURL: https://therundown.io/api/v2
  baseurl_source: declared
  description: Events with market-based odds (V2)
  name: The Rundown V2 Events API
  slug: therundown-v2-events-api
- baseURL: https://therundown.io/api/v2
  baseurl_source: declared
  description: Market definitions, odds, deltas, and history (V2)
  name: The Rundown V2 Markets API
  slug: therundown-v2-markets-api
- baseURL: https://therundown.io/api/v2
  baseurl_source: declared
  description: Player data (V2)
  name: The Rundown V2 Players API
  slug: therundown-v2-players-api
- baseURL: https://therundown.io/api/v2
  baseurl_source: declared
  conformant_ops: 3
  description: Reference data — affiliates, sportsbooks, season types (V2)
  name: The Rundown V2 Reference API
  slug: therundown-v2-reference-api
- baseURL: https://therundown.io/api/v2
  baseurl_source: declared
  conformant_ops: 1
  description: Sport listings, dates, and teams (V2)
  name: The Rundown V2 Sports API
  slug: therundown-v2-sports-api
- baseURL: https://therundown.io/api/v2
  baseurl_source: declared
  description: Team and player statistics (V2)
  name: The Rundown V2 Stats API
  slug: therundown-v2-stats-api
- baseURL: https://therundown.io/api/v2
  baseurl_source: declared
  description: Team data, players, and stats (V2)
  name: The Rundown V2 Teams API
  slug: therundown-v2-teams-api
- baseURL: https://therundown.io/api/v2
  baseurl_source: declared
  description: Real-time streaming via WebSocket (V2)
  name: The Rundown V2 WebSocket API
  slug: therundown-v2-websocket-api
artifact_total: 129
collections:
- collection_type: open
  name: TheRundown Sports V1 Delta API
  slug: open-therundown-v1-delta-api
- collection_type: open
  name: TheRundown Sports V1 Delta V1 Events API
  slug: open-therundown-v1-events-api
- collection_type: open
  name: TheRundown Sports V1 Delta V1 Lines API
  slug: open-therundown-v1-lines-api
- collection_type: open
  name: TheRundown Sports V1 Delta V1 Reference API
  slug: open-therundown-v1-reference-api
- collection_type: open
  name: TheRundown Sports V1 Delta V1 Sports API
  slug: open-therundown-v1-sports-api
- collection_type: open
  name: TheRundown Sports V1 Delta V1 WebSocket API
  slug: open-therundown-v1-websocket-api
- collection_type: open
  name: TheRundown Sports V1 Delta V2 Events API
  slug: open-therundown-v2-events-api
- collection_type: open
  name: TheRundown Sports V1 Delta V2 Markets API
  slug: open-therundown-v2-markets-api
- collection_type: open
  name: TheRundown Sports V1 Delta V2 Players API
  slug: open-therundown-v2-players-api
- collection_type: open
  name: TheRundown Sports V1 Delta V2 Reference API
  slug: open-therundown-v2-reference-api
- collection_type: open
  name: TheRundown Sports V1 Delta V2 Sports API
  slug: open-therundown-v2-sports-api
- collection_type: open
  name: TheRundown Sports V1 Delta V2 Stats API
  slug: open-therundown-v2-stats-api
- collection_type: open
  name: TheRundown Sports V1 Delta V2 Teams API
  slug: open-therundown-v2-teams-api
- collection_type: open
  name: TheRundown Sports V1 Delta V2 WebSocket API
  slug: open-therundown-v2-websocket-api
common:
- group: design
  href: https://artifacts.apis.io/therundown/rules/therundown-rules.yml
  title: ''
  type: Spectral
  url: rules/therundown-rules.yml
- group: design
  href: https://artifacts.apis.io/therundown/rules/therundown-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/therundown-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/therundown/json-ld/therundown-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/therundown-context.jsonld
- group: design
  href: https://artifacts.apis.io/therundown/data-model/therundown-data-model.yml
  title: ''
  type: DataModel
  url: data-model/therundown-data-model.yml
- group: design
  href: https://artifacts.apis.io/therundown/errors/therundown-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/therundown-problem-types.yml
- group: design
  href: https://artifacts.apis.io/therundown/conformance/therundown-conformance.yml
  title: ''
  type: Conformance
  url: conformance/therundown-conformance.yml
- group: other
  href: https://artifacts.apis.io/therundown/overlays/therundown-v2-reference-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/therundown-v2-reference-api-certification-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/therundown/llms/therundown-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/therundown-llms.txt
- group: other
  href: https://artifacts.apis.io/therundown/a2a/therundown-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/therundown-a2a.yml
- group: agent
  href: https://artifacts.apis.io/therundown/mcp/therundown-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/therundown-mcp.yml
- group: agent
  href: https://artifacts.apis.io/therundown/well-known/therundown-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/therundown-well-known.yml
- group: other
  href: https://artifacts.apis.io/therundown/hosts/therundown-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/therundown-hosts.yml
- group: build
  href: https://artifacts.apis.io/therundown/integrations/therundown-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/therundown-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/therundown/vendors/therundown-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/therundown-vendors.yml
- group: build
  href: https://artifacts.apis.io/therundown/packages/therundown-packages.yml
  title: ''
  type: SDKs
  url: packages/therundown-packages.yml
- group: build
  href: https://artifacts.apis.io/therundown/packages/therundown-packages.yml
  title: ''
  type: Packages
  url: packages/therundown-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://therundown.io/terms-and-privacy
- group: start
  title: ''
  type: Login
  url: https://auth.therundown.io/login/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.therundown.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.therundown.io/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.therundown.io/changelog
- group: company
  title: ''
  type: Blog
  url: https://therundown.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://therundown.io/blog/feed.xml
- group: agent
  href: https://artifacts.apis.io/therundown/agentic-access/therundown-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/therundown-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/therundown/security/therundown-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/therundown-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/therundown/authentication/therundown-authentication.yml
  title: ''
  type: Authentication
  url: authentication/therundown-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://therundown.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.therundown.io/introduction
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/TheRundown
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/therundowninc
- group: commercial
  title: ''
  type: Pricing
  url: https://therundown.io/pricing/api
- group: operate
  title: ''
  type: StatusPage
  url: https://therundown.instatus.com/
- group: other
  title: ''
  type: X
  url: https://x.com/therundownio
- group: commercial
  href: https://artifacts.apis.io/therundown/plans/therundown-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/therundown-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/therundown/rate-limits/therundown-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/therundown-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/therundown/finops/therundown-finops.yml
  title: ''
  type: FinOps
  url: finops/therundown-finops.yml
- group: design
  href: https://artifacts.apis.io/therundown/vocabulary/therundown-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/therundown-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/therundown/json-ld/therundown-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/therundown-context.jsonld
created: '2026-06-12'
description: The Rundown is a sports betting data API platform providing real-time odds, lines, scores, and results across 30+ sports leagues including NFL, NBA, MLB, NHL, WNBA, MLS, college football and basketball, and international soccer, tennis, cricket, and Formula 1. The API aggregates data from 30+ sportsbooks including DraftKings, FanDuel, BetMGM, and Pinnacle, as well as prediction markets like Kalshi and Polymarket, normalizing everything into a single unified schema with 600+ market types covering moneylines, spreads, totals, player props, team totals, futures, and live in-play odds. Developers can access data via REST endpoints or WebSocket streaming for sub-second real-time updates, with historical odds data and line movement tracking available on higher tiers.
examples:
- key_count: 4
  name: The Rundown Get Best Line Example
  slug: therundown-get-best-line-example
- key_count: 4
  name: The Rundown Get Delta Example
  slug: therundown-get-delta-example
- key_count: 4
  name: The Rundown Get Events By Date Example
  slug: therundown-get-events-by-date-example
- key_count: 4
  name: The Rundown Get Market Odds Example
  slug: therundown-get-market-odds-example
- key_count: 4
  name: The Rundown List Sports Example
  slug: therundown-list-sports-example
finops:
- has_sources: false
  method: generated
  name: The Rundown Finops
  primary_unit: ''
  service_category: ''
  slug: therundown-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/therundown.png
json_schemas:
- name: Affiliate
  property_count: 4
  slug: therundown-affiliate
- name: AffiliatesResponse
  property_count: 1
  slug: therundown-affiliates-response
- name: AffiliatesResponse
  property_count: 1
  slug: therundown-affiliatesresponse
- name: BestLineResponse
  property_count: 5
  slug: therundown-best-line-response
- name: BestAffiliateInfo
  property_count: 3
  slug: therundown-bestaffiliateinfo
- name: BestLineResponse
  property_count: 5
  slug: therundown-bestlineresponse
- name: BestMoneyline
  property_count: 6
  slug: therundown-bestmoneyline
- name: BestSpread
  property_count: 6
  slug: therundown-bestspread
- name: BestTotal
  property_count: 6
  slug: therundown-besttotal
- name: ChartResponse
  property_count: 2
  slug: therundown-chart-response
- name: ChartResponse
  property_count: 2
  slug: therundown-chartresponse
- name: ChartSeries
  property_count: 2
  slug: therundown-chartseries
- name: Conference
  property_count: 3
  slug: therundown-conference
- name: ConferencesResponse
  property_count: 1
  slug: therundown-conferences-response
- name: ConferencesResponse
  property_count: 1
  slug: therundown-conferencesresponse
- name: DeltasResponse
  property_count: 2
  slug: therundown-deltas-response
- name: DeltasResponse
  property_count: 2
  slug: therundown-deltasresponse
- name: Division
  property_count: 4
  slug: therundown-division
- name: DivisionsResponse
  property_count: 1
  slug: therundown-divisions-response
- name: DivisionsResponse
  property_count: 1
  slug: therundown-divisionsresponse
- name: EventsV2Response
  property_count: 2
  slug: therundown-events-v2-response
- name: EventsV2Response
  property_count: 2
  slug: therundown-eventsv2response
- name: EventV2
  property_count: 12
  slug: therundown-eventv2
- name: MarketDeltaResponse
  property_count: 2
  slug: therundown-market-delta-response
- name: MarketHistoryResponse
  property_count: 2
  slug: therundown-market-history-response
- name: MarketParticipantsResponse
  property_count: 1
  slug: therundown-market-participants-response
- name: Market
  property_count: 9
  slug: therundown-market
- name: MarketDeltaEntry
  property_count: 15
  slug: therundown-marketdeltaentry
- name: MarketDeltaResponse
  property_count: 2
  slug: therundown-marketdeltaresponse
- name: MarketHistoryResponse
  property_count: 2
  slug: therundown-markethistoryresponse
- name: MarketLinePriceHistory
  property_count: 13
  slug: therundown-marketlinepricehistory
- name: MarketLinePriceResponse
  property_count: 6
  slug: therundown-marketlinepriceresponse
- name: MarketLinesResponse
  property_count: 5
  slug: therundown-marketlinesresponse
- name: MarketParticipant
  property_count: 6
  slug: therundown-marketparticipant
- name: MarketParticipantResponse
  property_count: 4
  slug: therundown-marketparticipantresponse
- name: MarketParticipantsResponse
  property_count: 1
  slug: therundown-marketparticipantsresponse
- name: MarketResponse
  property_count: 6
  slug: therundown-marketresponse
- name: Meta
  property_count: 1
  slug: therundown-meta
- name: OpeningPricesResponse
  property_count: 2
  slug: therundown-opening-prices-response
- name: OpeningPricesResponse
  property_count: 2
  slug: therundown-openingpricesresponse
- name: Pitcher
  property_count: 6
  slug: therundown-pitcher
- name: PlayerGameStatResponse
  property_count: 3
  slug: therundown-player-game-stat-response
- name: PlayerStatResponse
  property_count: 2
  slug: therundown-player-stat-response
- name: PlayerGameStatResponse
  property_count: 3
  slug: therundown-playergamestatresponse
- name: PlayerGameStats
  property_count: 7
  slug: therundown-playergamestats
- name: PlayerNormalized
  property_count: 25
  slug: therundown-playernormalized
- name: PlayersResponse
  property_count: 1
  slug: therundown-players-response
- name: PlayersResponse
  property_count: 1
  slug: therundown-playersresponse
- name: PlayerStatResponse
  property_count: 2
  slug: therundown-playerstatresponse
- name: PlayerStats
  property_count: 14
  slug: therundown-playerstats
- name: Region
  property_count: 2
  slug: therundown-region
- name: ScheduleResponse
  property_count: 1
  slug: therundown-schedule-response
- name: Schedule
  property_count: 11
  slug: therundown-schedule
- name: ScheduledEvent
  property_count: 22
  slug: therundown-scheduledevent
- name: ScheduleResponse
  property_count: 1
  slug: therundown-scheduleresponse
- name: Score
  property_count: 18
  slug: therundown-score
- name: SeasonTypesResponse
  property_count: 1
  slug: therundown-season-types-response
- name: SeasonTypeSport
  property_count: 4
  slug: therundown-seasontypesport
- name: SeasonTypesResponse
  property_count: 1
  slug: therundown-seasontypesresponse
- name: Sport
  property_count: 2
  slug: therundown-sport
- name: SportsResponse
  property_count: 1
  slug: therundown-sports-response
- name: SportsResponse
  property_count: 1
  slug: therundown-sportsresponse
- name: StatDefinition
  property_count: 7
  slug: therundown-stat-definition
- name: StatDefinition
  property_count: 7
  slug: therundown-statdefinition
- name: StatsMeta
  property_count: 1
  slug: therundown-statsmeta
- name: TeamGameStatResponse
  property_count: 3
  slug: therundown-team-game-stat-response
- name: Team
  property_count: 8
  slug: therundown-team
- name: TeamStats
  property_count: 13
  slug: therundown-team-stats
- name: TeamGameStatResponse
  property_count: 3
  slug: therundown-teamgamestatresponse
- name: TeamGameStats
  property_count: 6
  slug: therundown-teamgamestats
- name: TeamNormalized
  property_count: 10
  slug: therundown-teamnormalized
- name: TeamsResponse
  property_count: 1
  slug: therundown-teams-response
- name: TeamsResponse
  property_count: 1
  slug: therundown-teamsresponse
- name: TeamStats
  property_count: 13
  slug: therundown-teamstats
- name: V1Event
  property_count: 14
  slug: therundown-v1-event
- name: V1EventsResponse
  property_count: 2
  slug: therundown-v1-events-response
- name: V1Moneyline
  property_count: 8
  slug: therundown-v1-moneyline
- name: V1Spread
  property_count: 11
  slug: therundown-v1-spread
- name: V1Total
  property_count: 11
  slug: therundown-v1-total
- name: V1Event
  property_count: 14
  slug: therundown-v1event
- name: V1EventsResponse
  property_count: 2
  slug: therundown-v1eventsresponse
- name: V1Line
  property_count: 8
  slug: therundown-v1line
- name: V1LinePeriods
  property_count: 14
  slug: therundown-v1lineperiods
- name: V1Moneyline
  property_count: 8
  slug: therundown-v1moneyline
- name: V1Spread
  property_count: 11
  slug: therundown-v1spread
- name: V1Total
  property_count: 11
  slug: therundown-v1total
jsonld:
- class_count: 4
  name: Therundown Context
  property_count: 49
  slug: therundown-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.therundown.io over HTTP; 85 tools listed.
  name: The Rundown MCP Server
  slug: therundown
modified: '2026-10-06'
name: The Rundown
nav: Providers
network: true
overview: 'The Rundown publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including V1 Delta API, V1 Events API, V1 Lines API, and 11 more. Tagged areas include Sports, Betting, Odds, NFL, and NBA.


  The The Rundown catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  The Rundown''s developer surface includes getting-started guide, API reference, engineering blog, authentication, documentation, pricing, and 32 more developer resources.'
plans:
- name: The Rundown Plans Pricing
  plan_count: 8
  slug: therundown-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 8
  name: The Rundown Rate Limits
  slug: therundown-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: The Rundown — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: therundown-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: The Rundown API Rules
  rule_count: 62
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 9
  slug: therundown-rules
score:
  band: developing
  composite: 52.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 52.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.79
  coverage:
    artifact_dirs: 32
    catalog_earned: 83.8
    catalog_earned_first_party: 24.0
    catalog_gap: 31.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 19.5
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 62.7
    developer_ergonomics: 57.0
    discoverability: 75.0
    operational_transparency: 38.1
  previous_composite: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 14
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/therundown/therundown-2026-06-20T195255.png
security:
- kind: authentication
  name: The Rundown Authentication
  slug: therundown-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: The Rundown Domain Security
  slug: therundown-domain-security
  summary_line: TLSv1.3 · DMARC
slug: therundown
tags:
- Sports
- Betting
- Odds
- NFL
- NBA
- MLB
- NHL
- Soccer
- Real-Time
- Sports Data
- Sportsbook
website: https://therundown.io
---
