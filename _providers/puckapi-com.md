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
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: full
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: puckapi-com Agentic Access
  operation_count: 22
  slug: puckapi-com-agentic-access
  summary_line: 22 operations
api_count: 1
apis:
- baseURL: https://mcp.puckapi.com
  baseurl_source: declared
  description: The Basic lookup API from puckapi-com — 3 operation(s) for basic lookup.
  name: puckapi-com Basic lookup API
  phrasing_intents:
  - id: get_standings
    intent: Get team standings
    question: Where do teams rank in their division or conference?
  - id: get_schedule
    intent: Get upcoming games
    question: What games are coming up for a team?
  - id: search_players
    intent: Search NHL players by name
    question: How do I look up a player by name?
  phrasing_ops: 3
  slug: puckapi-com-basic-lookup-api
- baseURL: https://mcp.puckapi.com
  baseurl_source: declared
  description: The Model projections API from puckapi-com — 1 operation(s) for model projections.
  name: puckapi-com Model projections API
  phrasing_intents:
  - id: get_prop_projections
    intent: Get projected stat lines for tonight's NHL players
    question: What are the projected goals, assists and shots for tonight's NHL skaters?
  phrasing_ops: 1
  slug: puckapi-com-model-projections-api
- baseURL: https://mcp.puckapi.com
  baseurl_source: declared
  description: The Multi-table API from puckapi-com — 9 operation(s) for multi-table.
  name: puckapi-com Multi Table API
  phrasing_intents:
  - id: get_game_detail
    intent: Get full game detail with teams, odds and goalies
    question: Which team played in a given NHL game and who started in goal?
  - id: get_head_to_head
    intent: Compare two teams' head-to-head record
    question: How have two teams done against each other in recent seasons?
  - id: get_odds
    intent: Get betting lines for a game or season
    question: What were the closing puck lines for every bookmaker in a game?
  - id: get_player_props
    intent: Get player prop lines for a game
    question: What were the over/under lines for a player in a game?
  - id: get_prop_history
    intent: See a player's history against his prop line
    question: How has a player performed against his points prop over time?
  - id: get_plays
    intent: Get play-by-play events for a game
    question: Who scored goals and took shots in a game, and from where?
  - id: get_shot_map
    intent: Get shot locations for a game or season
    question: Where did a team shoot from in a game?
  - id: get_shifts
    intent: Get who was on the ice and when
    question: Which players were on the ice in a game and how long?
  phrasing_ops: 9
  slug: puckapi-com-multi-table-api
- baseURL: https://mcp.puckapi.com
  baseurl_source: declared
  description: The Static reference API from puckapi-com — 1 operation(s) for static reference.
  name: puckapi-com Static reference API
  phrasing_intents:
  - id: list_teams
    intent: List NHL teams
    question: What are the abbreviations of the 32 active NHL teams?
  phrasing_ops: 1
  slug: puckapi-com-static-reference-api
- baseURL: https://mcp.puckapi.com
  baseurl_source: declared
  description: The Stats + aggregation API from puckapi-com — 7 operation(s) for stats + aggregation.
  name: puckapi-com Stats + aggregation API
  phrasing_intents:
  - id: get_team_stats
    intent: Get a team's full stats
    question: How do I get a team's record, goals for and against, and 5v5 possession for the current season?
  - id: get_games
    intent: Search past and future games
    question: Which teams played on a particular date?
  - id: get_player_stats
    intent: Get a player's bio and stats
    question: How do I get a player's bio, team and physical attributes?
  - id: get_goalie_stats
    intent: Rank or compare goalies
    question: How do I rank goalies by save percentage or GAA?
  - id: get_skater_season_stats
    intent: Rank or compare skaters
    question: How do I rank skaters by points or goals?
  - id: get_player_game_log
    intent: Get a player's game-by-game log
    question: How do I see a player's goals, assists and shots game by game?
  - id: get_predictions
    intent: Get win probabilities for today's games
    question: What are the model's win probabilities for today's NHL games?
  phrasing_ops: 7
  slug: puckapi-com-stats-aggregation-api
- baseURL: https://mcp.puckapi.com
  baseurl_source: declared
  description: The Time-series API from puckapi-com — 1 operation(s) for time-series.
  name: puckapi-com Time Series API
  phrasing_intents:
  - id: get_line_movement
    intent: Get how betting lines moved over time
    question: How did the betting line on a game move over time?
  phrasing_ops: 1
  slug: puckapi-com-time-series-api
artifact_total: 17
common:
- group: other
  href: https://artifacts.apis.io/puckapi-com/capabilities/puckapi-com-capability-edges.yml
  title: puckapi-com Business Capability Map
  type: CapabilityMap
  url: capabilities/puckapi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/puckapi-com/agentic-access/puckapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/puckapi-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/puckapi-com/rate-limits/puckapi-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/puckapi-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/puckapi-com/plans/puckapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/puckapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/puckapi-com/rules/puckapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/puckapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/puckapi-com/vocabulary/puckapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/puckapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/puckapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/puckapi-com/changelog/puckapi-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/puckapi-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/puckapi-com/conventions/puckapi-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/puckapi-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/puckapi-com/conventions/puckapi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/puckapi-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/puckapi-com/authentication/puckapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/puckapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/puckapi-com/errors/puckapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/puckapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/puckapi-com/conformance/puckapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/puckapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/puckapi-com/llms/puckapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/puckapi-com-llms.txt
- group: build
  href: https://artifacts.apis.io/puckapi-com/mcp/puckapi-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/puckapi-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/puckapi-com/mcp/puckapi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/puckapi-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/puckapi-com/well-known/puckapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/puckapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/puckapi-com/hosts/puckapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/puckapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/puckapi-com/vendors/puckapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/puckapi-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/puckapi-com/packages/puckapi-com-packages.yml
  title: ''
  type: SDKs
  url: packages/puckapi-com-packages.yml
- group: build
  href: https://artifacts.apis.io/puckapi-com/packages/puckapi-com-packages.yml
  title: ''
  type: Packages
  url: packages/puckapi-com-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://puckapi.com/status
- group: start
  title: ''
  type: Sandbox
  url: https://puckapi.com/dashboard/playground
- group: start
  title: ''
  type: Login
  url: https://puckapi.com/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://puckapi.com/for/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://puckapi.com/changelog
- group: auth
  href: https://artifacts.apis.io/puckapi-com/security/puckapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/puckapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://puckapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://puckapi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://puckapi.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://puckapi.com/signup
- group: operate
  title: ''
  type: Support
  url: https://puckapi.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://puckapi.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://puckapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://puckapi.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/puckapi
- group: commercial
  href: https://artifacts.apis.io/puckapi-com/terms/puckapi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/puckapi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/puckapi-com/privacy/puckapi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/puckapi-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/puckapi-com/eligibility/puckapi-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/puckapi-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/puckapi-com/ai-preferences/puckapi-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/puckapi-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/puckapi-com/data-license/puckapi-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/puckapi-com-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/puckapi/mcp
created: '2026-10-31'
description: PuckAPI provides comprehensive hockey data through a REST API and Model Context Protocol (MCP) server. It offers NHL and PWHL statistics, play‑by‑play data, expected goals, and betting odds. Users can start for free with 500 credits per month and upgrade to paid plans for higher limits. The service includes detailed documentation, pricing information, and support channels.
finops:
- has_sources: true
  method: derived
  name: puckapi-com Finops
  primary_unit: ''
  service_category: ''
  slug: puckapi-com-finops
  template: true
image: https://puckapi.com/opengraph-image?8a6b7f7b7786f567
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.puckapi.com requiring an API key.
  name: puckapi-com MCP Server
  slug: puckapi-com-mcp-yml
modified: '2026-10-31'
name: puckapi-com
nav: Providers
network: true
overview: 'puckapi-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Basic lookup API, Model projections API, Multi Table API, and 3 more. Tagged areas include Sports, Hockey, Data, and Statistics.


  The puckapi-com catalog on APIs.io includes 1 Spectral governance ruleset.


  puckapi-com''s developer surface includes changelog, authentication, sandbox, documentation, API reference, getting-started guide, support, and 35 more developer resources.'
plans:
- name: puckapi-com Plans Pricing
  plan_count: 4
  slug: puckapi-com-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 2
  name: puckapi-com Rate Limits
  slug: puckapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: puckapi-com API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: puckapi-com-rules
score:
  band: strong
  composite: 61.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.25
  coverage:
    artifact_dirs: 40
    catalog_earned: 57.8
    catalog_earned_first_party: 20.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 35.6
    contract_quality: 58.0
    developer_ergonomics: 69.2
    discoverability: 66.7
    operational_transparency: 52.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.2
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/puckapi-com/puckapi-com-2026-11-03T141710.png
security:
- kind: authentication
  name: puckapi-com Authentication
  slug: puckapi-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: puckapi-com Domain Security
  slug: puckapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: get-standings
  slug: puckapi-com-get-standings
  url: https://artifacts.apis.io/puckapi-com/skills/puckapi-com-get-standings.md
- name: get-team-stats
  slug: puckapi-com-get-team-stats
  url: https://artifacts.apis.io/puckapi-com/skills/puckapi-com-get-team-stats.md
- name: list-teams
  slug: puckapi-com-list-teams
  url: https://artifacts.apis.io/puckapi-com/skills/puckapi-com-list-teams.md
slug: puckapi-com
tags:
- Sports
- Hockey
- Data
- Statistics
website: https://puckapi.com/
---
