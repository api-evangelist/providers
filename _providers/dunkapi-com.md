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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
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
  score: 26.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: dunkapi-com Agentic Access
  operation_count: 18
  slug: dunkapi-com-agentic-access
  summary_line: 18 operations
api_count: 1
apis:
- baseURL: https://mcp.dunkapi.com
  baseurl_source: declared
  description: The Basic lookup API from dunkapi-com — 5 operation(s) for basic lookup.
  name: dunkapi-com Basic lookup API
  phrasing_intents:
  - id: list_games
    intent: List games with scores
    question: Which NBA games were played this season?
  - id: get_schedule
    intent: Get upcoming games with lines
    question: What are the upcoming games for a team with the spread and total?
  - id: get_standings
    intent: Get regular-season standings
    question: What are the regular-season standings for a league?
  - id: get_injuries
    intent: Get the injury report
    question: Who is out injured for a team today?
  - id: get_ratings
    intent: Get team power ratings
    question: What are the Elo ratings for teams in a league?
  phrasing_ops: 5
  slug: dunkapi-com-basic-lookup-api
- baseURL: https://mcp.dunkapi.com
  baseurl_source: declared
  description: The Multi-table API from dunkapi-com — 4 operation(s) for multi-table.
  name: dunkapi-com Multi Table API
  phrasing_intents:
  - id: get_plays
    intent: Get play-by-play events for a game or player
    question: How do I get every play of a game with score and expected points after each?
  - id: get_shot_chart
    intent: Get a player or team's shot profile by zone
    question: How do I see a player's shooting percentage in each zone?
  - id: get_player_props
    intent: Get player prop lines from sportsbooks
    question: Where can I see the over/under on a player's points before a game?
  - id: get_prop_history
    intent: Track a player's performance against his prop line
    question: How has a player done against his points over/under over time?
  phrasing_ops: 4
  slug: dunkapi-com-multi-table-api
- baseURL: https://mcp.dunkapi.com
  baseurl_source: declared
  description: The Static reference API from dunkapi-com — 2 operation(s) for static reference.
  name: dunkapi-com Static reference API
  phrasing_intents:
  - id: list_teams
    intent: List NBA, WNBA or college teams
    question: What team ids and abbreviations exist for the latest season?
  - id: search_players
    intent: Find a player's id by name
    question: How do I get a player's id from their name?
  phrasing_ops: 2
  slug: dunkapi-com-static-reference-api
- baseURL: https://mcp.dunkapi.com
  baseurl_source: declared
  description: The Stats + aggregation API from dunkapi-com — 6 operation(s) for stats + aggregation.
  name: dunkapi-com Stats + aggregation API
  phrasing_intents:
  - id: get_game
    intent: Get a full game with box scores and lines
    question: How do I get the final score, box scores and betting lines for one game?
  - id: get_player
    intent: Get a player's profile and splits
    question: What are a player's per-season averages and shooting splits?
  - id: get_player_games
    intent: Get a player's game log
    question: What did a player score in each of their last games?
  - id: get_leaders
    intent: Get a season's statistical leaders
    question: Who led the league in points per game last season?
  - id: get_team_stats
    intent: Get a team's efficiency stats
    question: What is a team's offensive and defensive rating per 100 possessions?
  - id: get_odds
    intent: Get betting lines for a game or day
    question: What were the opening and closing lines for a game?
  phrasing_ops: 6
  slug: dunkapi-com-stats-aggregation-api
- baseURL: https://mcp.dunkapi.com
  baseurl_source: declared
  description: The Time-series API from dunkapi-com — 1 operation(s) for time-series.
  name: dunkapi-com Time Series API
  phrasing_intents:
  - id: get_line_movement
    intent: Track how a game's betting line moved
    question: How did the betting line for a game move before tip-off?
  phrasing_ops: 1
  slug: dunkapi-com-time-series-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/dunkapi-com/capabilities/dunkapi-com-capability-edges.yml
  title: dunkapi-com Business Capability Map
  type: CapabilityMap
  url: capabilities/dunkapi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dunkapi-com/agentic-access/dunkapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dunkapi-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/dunkapi-com/plans/dunkapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dunkapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/dunkapi-com/rules/dunkapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/dunkapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/dunkapi-com/vocabulary/dunkapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/dunkapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/dunkapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/dunkapi-com/changelog/dunkapi-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/dunkapi-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/dunkapi-com/authentication/dunkapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dunkapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/dunkapi-com/errors/dunkapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/dunkapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/dunkapi-com/conformance/dunkapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/dunkapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/dunkapi-com/llms/dunkapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/dunkapi-com-llms.txt
- group: build
  href: https://artifacts.apis.io/dunkapi-com/mcp/dunkapi-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/dunkapi-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/dunkapi-com/mcp/dunkapi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/dunkapi-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/dunkapi-com/well-known/dunkapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/dunkapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/dunkapi-com/hosts/dunkapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dunkapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/dunkapi-com/vendors/dunkapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/dunkapi-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/dunkapi-com/packages/dunkapi-com-packages.yml
  title: ''
  type: SDKs
  url: packages/dunkapi-com-packages.yml
- group: build
  href: https://artifacts.apis.io/dunkapi-com/packages/dunkapi-com-packages.yml
  title: ''
  type: Packages
  url: packages/dunkapi-com-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://dunkapi.com/status
- group: start
  title: ''
  type: Sandbox
  url: https://dunkapi.com/dashboard/playground
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dunkapi.com/for/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://dunkapi.com/changelog
- group: auth
  href: https://artifacts.apis.io/dunkapi-com/security/dunkapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dunkapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dunkapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dunkapi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://dunkapi.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://dunkapi.com/docs
- group: operate
  title: ''
  type: Support
  url: https://dunkapi.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://dunkapi.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dunkapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dunkapi.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://dunkapi.com/signup
- group: commercial
  href: https://artifacts.apis.io/dunkapi-com/terms/dunkapi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/dunkapi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/dunkapi-com/privacy/dunkapi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/dunkapi-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/dunkapi-com/eligibility/dunkapi-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/dunkapi-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/dunkapi-com/ai-preferences/dunkapi-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/dunkapi-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/dunkapi-com/data-license/dunkapi-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/dunkapi-com-data-license.yml
created: '2026-10-30'
description: DunkAPI provides real‑time NBA data including player statistics, game odds, play‑by‑play events, shot locations and historical odds. The service offers both a traditional REST API and a Model Context Protocol (MCP) server, delivering data to developers building sports‑analytics, betting, fantasy‑sports and fan‑engagement applications. Since 2023 the platform covers NBA, WNBA and college basketball, with tiered pricing plans and a free tier granting 500 monthly credits. Documentation, pricing, support and terms are publicly available on the company’s website.
finops:
- has_sources: true
  method: derived
  name: dunkapi-com Finops
  primary_unit: ''
  service_category: ''
  slug: dunkapi-com-finops
  template: true
image: https://dunkapi.com/opengraph-image?8a6b7f7b7786f567
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.dunkapi.com requiring an API key.
  name: dunkapi-com MCP Server
  slug: dunkapi-com-mcp-yml
modified: '2026-10-30'
name: dunkapi-com
nav: Providers
network: true
overview: 'dunkapi-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Basic lookup API, Multi Table API, Static reference API, and 2 more. Tagged areas include Company, Sports, Basketball, NBA, and Data.


  The dunkapi-com catalog on APIs.io includes 1 Spectral governance ruleset.


  dunkapi-com''s developer surface includes changelog, authentication, sandbox, documentation, API reference, getting-started guide, support, and 30 more developer resources.'
plans:
- name: dunkapi-com Plans Pricing
  plan_count: 4
  slug: dunkapi-com-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: dunkapi-com Rate Limits
  slug: dunkapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: dunkapi-com API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: dunkapi-com-rules
score:
  band: strong
  composite: 58.3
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
    base: 58.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.25
  coverage:
    artifact_dirs: 42
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 58.0
    developer_ergonomics: 73.7
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dunkapi-com/dunkapi-com-2026-11-03T131121.png
security:
- kind: authentication
  name: dunkapi-com Authentication
  slug: dunkapi-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: dunkapi-com Domain Security
  slug: dunkapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: dunkapi-com-basic
  slug: dunkapi-com-basic
  url: https://artifacts.apis.io/dunkapi-com/skills/dunkapi-com-basic.md
slug: dunkapi-com
tags:
- Company
- Sports
- Basketball
- NBA
- Data
website: https://dunkapi.com/
---
