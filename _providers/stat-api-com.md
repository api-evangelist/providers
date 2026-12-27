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
  band: agent-native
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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: stat-api-com Agentic Access
  operation_count: 341
  slug: stat-api-com-agentic-access
  summary_line: 341 operations
api_count: 1
apis:
- baseURL: https://api.stat-api.com
  baseurl_source: declared
  conformant_ops: 6
  description: Read-only catalog of DFS tables.
  name: stat-api-com DFS API
  phrasing_intents:
  - id: list_dfs_slate_settings
    intent: List daily fantasy slate settings
    question: What slate settings are published for daily fantasy?
  - id: get_dfs_slate_settings_by_id
    intent: Get one slate setting
    question: How do I read a single slate setting by its ID?
  - id: list_dfs_contest_users
    intent: List daily fantasy contest entrants
    question: Who has entered a daily fantasy contest for a given operator?
  - id: get_dfs_contest_users_by_id
    intent: Get one contest entrant
    question: How do I look up a single daily fantasy entrant by ID?
  - id: list_dfs_slates
    intent: List daily fantasy slates
    question: What daily fantasy slates are scheduled for a given date?
  - id: get_dfs_slates_by_id
    intent: Get one daily fantasy slate
    question: How do I fetch a single daily fantasy slate by ID?
  - id: contest_ownership_dfs_slates
    intent: Compare captain and flex ownership across contests
    question: How does captain ownership vary between the biggest contest and the cash game on a slate?
  - id: projections_dfs_slates
    intent: Get player projections for a slate
    question: What are the projected fantasy points for every player on a slate?
  phrasing_ops: 29
  slug: stat-api-com-dfs-api
- baseURL: https://api.stat-api.com
  baseurl_source: declared
  conformant_ops: 11
  description: Read-only catalog of MLB tables.
  name: stat-api-com MLB API
  phrasing_intents:
  - id: list_mlb_seasons
    intent: List MLB seasons
    question: What MLB seasons are in the database?
  - id: get_mlb_seasons_by_id
    intent: Get an MLB season
    question: What year and details does one MLB season have?
  - id: list_mlb_venues
    intent: List MLB ballparks
    question: Which stadiums are in the MLB database?
  - id: get_mlb_venues_by_id
    intent: Get an MLB ballpark
    question: What are the details of one MLB ballpark?
  - id: list_mlb_broadcasters
    intent: List MLB broadcasters
    question: Who are the broadcasters for MLB games?
  - id: get_mlb_broadcasters_by_id
    intent: Get an MLB broadcaster
    question: What team does a particular broadcaster call games for?
  - id: list_mlb_umpires
    intent: List MLB umpires
    question: Which umpires are currently in the MLB?
  - id: get_mlb_umpires_by_id
    intent: Get an MLB umpire
    question: What team and league does a particular umpire work in?
  phrasing_ops: 78
  slug: stat-api-com-mlb-api
- baseURL: https://api.stat-api.com
  baseurl_source: declared
  description: Read-only catalog of NBA tables.
  name: stat-api-com NBA API
  phrasing_intents:
  - id: list_nba_seasons
    intent: List NBA seasons
    question: Which NBA seasons are in the database?
  - id: get_nba_seasons_by_id
    intent: Get an NBA season
    question: How do I look up one NBA season by its ID?
  - id: list_nba_stadiums
    intent: List NBA stadiums
    question: Which stadiums have hosted NBA games?
  - id: get_nba_stadiums_by_id
    intent: Get an NBA stadium
    question: How do I look up one NBA stadium by its ID?
  - id: list_nba_broadcasters
    intent: List NBA broadcasters
    question: Which TV and radio broadcasters cover the NBA?
  - id: get_nba_broadcasters_by_id
    intent: Get an NBA broadcaster
    question: How do I look up one NBA broadcaster by its ID?
  - id: list_nba_coaching_staffs
    intent: List NBA coaching staffs
    question: Who are the coaches and staff on NBA teams?
  - id: get_nba_coaching_staffs_by_id
    intent: Get an NBA coaching staff
    question: How do I look up one NBA coaching staff by its ID?
  phrasing_ops: 65
  slug: stat-api-com-nba-api
- baseURL: https://api.stat-api.com
  baseurl_source: declared
  description: Read-only catalog of NFL tables.
  name: stat-api-com NFL API
  phrasing_intents:
  - id: list_nfl_seasons
    intent: List NFL seasons
    question: Which seasons has the NFL played?
  - id: get_nfl_seasons_by_id
    intent: Get one NFL season
    question: What year and details does a given NFL season have?
  - id: context_nfl_seasons
    intent: Get the current NFL week and DFS slates
    question: What week is the NFL in right now and what are the daily fantasy slates?
  - id: list_nfl_stadiums
    intent: List NFL stadiums
    question: Which stadiums have hosted NFL games?
  - id: get_nfl_stadiums_by_id
    intent: Get one NFL stadium
    question: Where is a specific NFL stadium located?
  - id: list_nfl_referees
    intent: List NFL referees
    question: Who are the current NFL referees?
  - id: get_nfl_referees_by_id
    intent: Get one NFL referee
    question: Which team does a given referee officiate?
  - id: list_nfl_teams
    intent: List NFL teams
    question: Which teams are in the NFL?
  phrasing_ops: 91
  slug: stat-api-com-nfl-api
- baseURL: https://api.stat-api.com
  baseurl_source: declared
  description: NHL — schema is published but handlers return 503 until data is loaded.
  name: stat-api-com NHL API
  phrasing_intents:
  - id: list_nhl_seasons
    intent: List NHL seasons
    question: What NHL seasons are available in the Stat API?
  - id: get_nhl_seasons_by_id
    intent: Get an NHL season
    question: How do I look up one NHL season by its id?
  - id: list_nhl_arenas
    intent: List NHL arenas
    question: Which arenas have hosted NHL games?
  - id: get_nhl_arenas_by_id
    intent: Get an NHL arena
    question: How do I look up one NHL arena by its id?
  - id: list_nhl_teams
    intent: List NHL teams
    question: Which NHL teams are currently active?
  - id: get_nhl_teams_by_id
    intent: Get an NHL team
    question: How do I look up one NHL team by its id?
  - id: list_nhl_players
    intent: List NHL players
    question: Who are the active NHL players on a given team?
  - id: get_nhl_players_by_id
    intent: Get an NHL player
    question: How do I look up one NHL player by its id?
  phrasing_ops: 46
  slug: stat-api-com-nhl-api
- baseURL: https://api.stat-api.com
  baseurl_source: declared
  description: Read-only catalog of PGA tables.
  name: stat-api-com PGA API
  phrasing_intents:
  - id: list_pga_players
    intent: List PGA golfers
    question: Who are the PGA golfers in the database?
  - id: get_pga_players_by_id
    intent: Get one PGA golfer
    question: What are the details of a single PGA golfer?
  - id: list_pga_tours
    intent: List PGA tours
    question: Which tours does the PGA cover?
  - id: get_pga_tours_by_id
    intent: Get one PGA tour
    question: What are the details of a single PGA tour?
  - id: list_pga_courses
    intent: List PGA golf courses
    question: Which golf courses are in the PGA database?
  - id: get_pga_courses_by_id
    intent: Get one PGA golf course
    question: What are the details of a single PGA golf course?
  - id: list_pga_seasons
    intent: List PGA seasons
    question: What seasons does the PGA cover?
  - id: get_pga_seasons_by_id
    intent: Get one PGA season
    question: What are the details of a single PGA season?
  phrasing_ops: 30
  slug: stat-api-com-pga-api
- baseURL: https://api.stat-api.com
  baseurl_source: declared
  description: Read-only catalog of Reference tables.
  name: stat-api-com Reference API
  phrasing_intents:
  - id: list_reference_operators
    intent: List reference operators
    question: Which operators are in the reference data?
  - id: get_reference_operators_by_id
    intent: Get a reference operator
    question: What details are stored for one reference operator?
  phrasing_ops: 2
  slug: stat-api-com-reference-api
artifact_total: 47
common:
- group: other
  href: https://artifacts.apis.io/stat-api-com/capabilities/stat-api-com-capability-edges.yml
  title: stat-api-com Business Capability Map
  type: CapabilityMap
  url: capabilities/stat-api-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/stat-api-com/agentic-access/stat-api-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stat-api-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/stat-api-com/plans/stat-api-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stat-api-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stat-api-com/rules/stat-api-com-rules.yml
  title: ''
  type: Spectral
  url: rules/stat-api-com-rules.yml
- group: design
  href: https://artifacts.apis.io/stat-api-com/json-ld/stat-api-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stat-api-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/stat-api-com/vocabulary/stat-api-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stat-api-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stat-api-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stat-api-com/data-model/stat-api-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stat-api-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/stat-api-com/errors/stat-api-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stat-api-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stat-api-com/conformance/stat-api-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stat-api-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stat-api-com/llms/stat-api-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stat-api-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/stat-api-com/well-known/stat-api-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stat-api-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/stat-api-com/hosts/stat-api-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stat-api-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/stat-api-com/vendors/stat-api-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stat-api-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/stat-api-com/packages/stat-api-com-packages.yml
  title: ''
  type: SDKs
  url: packages/stat-api-com-packages.yml
- group: build
  href: https://artifacts.apis.io/stat-api-com/packages/stat-api-com-packages.yml
  title: ''
  type: Packages
  url: packages/stat-api-com-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://stat-api.com/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://stat-api.com/docs/examples/quickstart/
- group: auth
  href: https://artifacts.apis.io/stat-api-com/authentication/stat-api-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stat-api-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/stat-api-com/security/stat-api-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stat-api-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stat-api.com/
- group: docs
  title: ''
  type: Documentation
  url: https://stat-api.com/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://stat-api.com/docs/api/
- group: commercial
  title: ''
  type: Pricing
  url: https://stat-api.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://stat-api.com/faq/
- group: company
  title: ''
  type: Blog
  url: https://stat-api.com/insights/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stat-api
- group: commercial
  title: ''
  type: TermsOfService
  url: https://stat-api.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://stat-api.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/stat-api-com/terms/stat-api-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/stat-api-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/stat-api-com/privacy/stat-api-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/stat-api-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/stat-api-com/eligibility/stat-api-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/stat-api-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/stat-api-com/ai-preferences/stat-api-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/stat-api-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/stat-api-com/data-license/stat-api-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/stat-api-com-data-license.yml
created: '2026-10-31'
description: STAT-API provides a comprehensive sports data API delivering play-by-play data for major leagues (NFL, NBA, MLB, NHL, PGA Tour) and daily fantasy contest results from DraftKings and FanDuel, with tiered pricing starting at $49 per month and a free preview of sample data. The service offers real-time updates, historical archives, and extensive data dictionaries, supporting developers with SDKs, GraphQL, and detailed documentation.
finops:
- has_sources: true
  method: derived
  name: stat-api-com Finops
  primary_unit: ''
  service_category: ''
  slug: stat-api-com-finops
  template: true
image: https://stat-api.com/og/home-2026-10-18.png
json_schemas:
- name: DFSContestsProjections_DfsContestProjectionsResponse
  property_count: 10
  slug: stat-api-com-dfscontests-projections-dfs-contest-projections-response
- name: DFSContestsUserLineups_DfsContestUserLineupsResponse
  property_count: 9
  slug: stat-api-com-dfscontests-user-lineups-dfs-contest-user-lineups-response
- name: DFSSlatesContestOwnership_DfsSlateContestOwnershipResponse
  property_count: 16
  slug: stat-api-com-dfsslates-contest-ownership-dfs-slate-contest-ownership-response
- name: DFSSlatesProjections_DfsSlateProjectionsResponse
  property_count: 8
  slug: stat-api-com-dfsslates-projections-dfs-slate-projections-response
- name: MLBAtBats
  property_count: 39
  slug: stat-api-com-mlbat-bats
- name: MLBGamePlayerPitchingStats
  property_count: 68
  slug: stat-api-com-mlbgame-player-pitching-stats
- name: MLBGames
  property_count: 31
  slug: stat-api-com-mlbgames
- name: MLBPitches
  property_count: 73
  slug: stat-api-com-mlbpitches
- name: MLBPlayerNews
  property_count: 19
  slug: stat-api-com-mlbplayer-news
- name: MLBSeasonPlayerStats
  property_count: 69
  slug: stat-api-com-mlbseason-player-stats
- name: NBAGamePlayerStats
  property_count: 113
  slug: stat-api-com-nbagame-player-stats
- name: NBAGameTeamStats
  property_count: 70
  slug: stat-api-com-nbagame-team-stats
- name: NBAPlayers
  property_count: 40
  slug: stat-api-com-nbaplayers
- name: NBAProjectedPlayerStats
  property_count: 37
  slug: stat-api-com-nbaprojected-player-stats
- name: NBAProjectedTeamStats
  property_count: 33
  slug: stat-api-com-nbaprojected-team-stats
- name: NBASeasonPlayerStats
  property_count: 49
  slug: stat-api-com-nbaseason-player-stats
- name: NFLPlayByPlays
  property_count: 371
  slug: stat-api-com-nflplay-by-plays
- name: NFLSeasonsContext_NflContextResponse
  property_count: 21
  slug: stat-api-com-nflseasons-context-nfl-context-response
- name: NHLGamePlayerStats
  property_count: 67
  slug: stat-api-com-nhlgame-player-stats
- name: NHLGames
  property_count: 35
  slug: stat-api-com-nhlgames
- name: NHLPlayerNews
  property_count: 21
  slug: stat-api-com-nhlplayer-news
- name: NHLPlayers
  property_count: 35
  slug: stat-api-com-nhlplayers
- name: NHLSeasonPlayerStats
  property_count: 62
  slug: stat-api-com-nhlseason-player-stats
- name: NHLSeasonTeamStats
  property_count: 36
  slug: stat-api-com-nhlseason-team-stats
- name: PGALeaderboards
  property_count: 23
  slug: stat-api-com-pgaleaderboards
- name: PGAPlayerRounds
  property_count: 25
  slug: stat-api-com-pgaplayer-rounds
- name: PGAPlayerSeasonStats
  property_count: 40
  slug: stat-api-com-pgaplayer-season-stats
- name: PGAPlayerShots
  property_count: 30
  slug: stat-api-com-pgaplayer-shots
- name: PGATournamentOdds
  property_count: 22
  slug: stat-api-com-pgatournament-odds
- name: PGATournaments
  property_count: 21
  slug: stat-api-com-pgatournaments
- name: ReferenceOperatorsListResponse
  property_count: 4
  slug: stat-api-com-reference-operators-list-response
- name: ReferenceOperators
  property_count: 7
  slug: stat-api-com-reference-operators
jsonld:
- class_count: 120
  name: Stat Api Com Context
  property_count: 758
  slug: stat-api-com-context
layout: provider
modified: '2026-10-31'
name: stat-api-com
nav: Providers
network: true
overview: 'stat-api-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including DFS API, MLB API, NBA API, and 4 more. Tagged areas include Sports, Data, DFS, and Fantasy.


  The stat-api-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  stat-api-com''s developer surface includes changelog, getting-started guide, authentication, documentation, API reference, pricing, support, and 27 more developer resources.'
plans:
- name: stat-api-com Plans Pricing
  plan_count: 3
  slug: stat-api-com-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: stat-api-com Rate Limits
  slug: stat-api-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: stat-api-com API Rules
  rule_count: 13
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 2
  slug: stat-api-com-rules
score:
  band: strong
  composite: 55.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 54.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.4
  coverage:
    artifact_dirs: 41
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 69.8
    developer_ergonomics: 59.8
    discoverability: 71.4
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: unknown
    skills: unknown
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
screenshot: https://apis.io/screenshots/stat-api-com/stat-api-com-2026-11-03T143746.png
security:
- kind: authentication
  name: stat-api-com Authentication
  slug: stat-api-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: stat-api-com Domain Security
  slug: stat-api-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: stat-api-com
tags:
- Sports
- Data
- DFS
- Fantasy
website: https://stat-api.com/
---
