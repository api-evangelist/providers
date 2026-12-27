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
  score: 35.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: fastballapi-com Agentic Access
  operation_count: 20
  slug: fastballapi-com-agentic-access
  summary_line: 20 operations
api_count: 1
apis:
- baseURL: https://mcp.fastballapi.com
  baseurl_source: declared
  description: The Basic lookup API from fastballapi-com — 5 operation(s) for basic lookup.
  name: fastballapi-com Basic lookup API
  phrasing_intents:
  - id: get_games
    intent: List baseball games with runs, hits and errors
    question: How do I see every final game a team played this season?
  - id: get_schedule
    intent: Get the next week's schedule with lines
    question: What are the moneylines, run lines and totals for the next few games?
  - id: get_standings
    intent: Get regular-season standings for a league
    question: How do I see the MLB regular-season standings for a given year?
  - id: get_injuries
    intent: Get the injury report
    question: Who is out injured on a team right now?
  - id: get_ratings
    intent: Get team power ratings (Elo)
    question: How strong are baseball teams rated right now in Elo?
  phrasing_ops: 5
  slug: fastballapi-com-basic-lookup-api
- baseURL: https://mcp.fastballapi.com
  baseurl_source: declared
  description: The Multi-table API from fastballapi-com — 5 operation(s) for multi-table.
  name: fastballapi-com Multi Table API
  phrasing_intents:
  - id: get_plate_appearances
    intent: Get plate appearances with base-out state
    question: How do I get the base-out state before each plate appearance in a game?
  - id: get_pitches
    intent: Get pitch-by-pitch data
    question: How do I get every pitch thrown in a game with its velocity and location?
  - id: get_spray_chart
    intent: Get a spray chart of where a batter hits
    question: How do I see where a batter hits the ball, by field and trajectory?
  - id: get_player_props
    intent: Get player prop lines by sportsbook
    question: Where can I see the over/under prop lines for a player across sportsbooks?
  - id: get_prop_history
    intent: Track a player's prop performance over time
    question: How has a player performed against his prop line over his career?
  phrasing_ops: 5
  slug: fastballapi-com-multi-table-api
- baseURL: https://mcp.fastballapi.com
  baseurl_source: declared
  description: The Static reference API from fastballapi-com — 2 operation(s) for static reference.
  name: fastballapi-com Static reference API
  phrasing_intents:
  - id: list_teams
    intent: List baseball teams
    question: What team ids and abbreviations exist for a season?
  - id: search_players
    intent: Find a player id by name
    question: How do I get a player's id from their name?
  phrasing_ops: 2
  slug: fastballapi-com-static-reference-api
- baseURL: https://mcp.fastballapi.com
  baseurl_source: declared
  description: The Stats + aggregation API from fastballapi-com — 7 operation(s) for stats + aggregation.
  name: fastballapi-com Stats + aggregation API
  phrasing_intents:
  - id: get_game
    intent: Get a full game report
    question: How do I get the line score, every batter's and pitcher's line, and the win-probability range for one game?
  - id: get_player
    intent: Get a player's season stats
    question: What are a player's batting and pitching stats for the season?
  - id: get_player_games
    intent: Get a player's game log
    question: What did a player hit and pitch in every game of the season?
  - id: get_leaders
    intent: Get the season leaders
    question: Who led the league in batting average or ERA this season?
  - id: get_team_stats
    intent: Get a team's season stats
    question: How many runs did a team score and allow per game this season?
  - id: get_pitch_mix
    intent: Get a pitcher's arsenal
    question: What pitches does a pitcher throw and how often?
  - id: get_odds
    intent: Get betting lines for a game
    question: What were the opening and closing moneylines and totals for a game?
  phrasing_ops: 7
  slug: fastballapi-com-stats-aggregation-api
- baseURL: https://mcp.fastballapi.com
  baseurl_source: declared
  description: The Time-series API from fastballapi-com — 1 operation(s) for time-series.
  name: fastballapi-com Time Series API
  phrasing_intents:
  - id: get_line_movement
    intent: See how a game's line moved before first pitch
    question: How did the moneyline and run line change on a game before the first pitch?
  phrasing_ops: 1
  slug: fastballapi-com-time-series-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/fastballapi-com/capabilities/fastballapi-com-capability-edges.yml
  title: fastballapi-com Business Capability Map
  type: CapabilityMap
  url: capabilities/fastballapi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/fastballapi-com/agentic-access/fastballapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/fastballapi-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/fastballapi-com/rate-limits/fastballapi-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/fastballapi-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/fastballapi-com/plans/fastballapi-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fastballapi-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fastballapi-com/rules/fastballapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fastballapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fastballapi-com/vocabulary/fastballapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fastballapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/fastballapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/fastballapi-com/conventions/fastballapi-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/fastballapi-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/fastballapi-com/conventions/fastballapi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fastballapi-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fastballapi-com/authentication/fastballapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fastballapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/fastballapi-com/errors/fastballapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/fastballapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/fastballapi-com/conformance/fastballapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fastballapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fastballapi-com/llms/fastballapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fastballapi-com-llms.txt
- group: build
  href: https://artifacts.apis.io/fastballapi-com/mcp/fastballapi-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/fastballapi-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/fastballapi-com/mcp/fastballapi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fastballapi-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/fastballapi-com/well-known/fastballapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fastballapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fastballapi-com/hosts/fastballapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fastballapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fastballapi-com/vendors/fastballapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fastballapi-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://fastballapi.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://fastballapi.com/status
- group: start
  title: ''
  type: Sandbox
  url: https://fastballapi.com/dashboard/playground
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fastballapi.com/for/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://fastballapi.com/changelog
- group: auth
  href: https://artifacts.apis.io/fastballapi-com/security/fastballapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fastballapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fastballapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://fastballapi.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://fastballapi.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fastballapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fastballapi.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://fastballapi.com/signup
- group: start
  title: ''
  type: Login
  url: https://fastballapi.com/login
- group: docs
  title: ''
  type: APIReference
  url: https://fastballapi.com/docs
- group: commercial
  href: https://artifacts.apis.io/fastballapi-com/terms/fastballapi-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fastballapi-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fastballapi-com/privacy/fastballapi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fastballapi-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fastballapi-com/eligibility/fastballapi-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fastballapi-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fastballapi-com/ai-preferences/fastballapi-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fastballapi-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fastballapi-com/data-license/fastballapi-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fastballapi-com-data-license.yml
created: '2026-10-30'
description: FastballAPI provides a comprehensive baseball data API offering MLB and college baseball statistics, play‑by‑play details, pitch data, and betting odds. Since 2015 it serves developers with both REST endpoints and a Model Context Protocol (MCP) server, delivering real‑time game information, historical records, and analytical tools across 20 distinct endpoints. The service includes tiered pricing, a free credit tier, and extensive documentation to help integrate baseball data into apps, analytics platforms, and betting services.
finops:
- has_sources: true
  method: derived
  name: fastballapi-com Finops
  primary_unit: ''
  service_category: ''
  slug: fastballapi-com-finops
  template: true
image: https://fastballapi.com/opengraph-image?8a6b7f7b7786f567
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.fastballapi.com requiring an API key.
  name: fastballapi-com MCP Server
  slug: fastballapi-com-mcp-yml
modified: '2026-10-30'
name: fastballapi-com
nav: Providers
network: true
overview: 'fastballapi-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Basic lookup API, Multi Table API, Static reference API, and 2 more. Tagged areas include Baseball, Sports, Data, and MLB.


  The fastballapi-com catalog on APIs.io includes 1 Spectral governance ruleset.


  fastballapi-com''s developer surface includes authentication, support, sandbox, changelog, documentation, pricing, signup flow, and 30 more developer resources.'
plans:
- name: fastballapi-com Plans Pricing
  plan_count: 4
  slug: fastballapi-com-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 2
  name: fastballapi-com Rate Limits
  slug: fastballapi-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: fastballapi-com API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: fastballapi-com-rules
score:
  band: strong
  composite: 56.2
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
    base: 56.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.17
  coverage:
    artifact_dirs: 33
    catalog_earned: 57.8
    catalog_earned_first_party: 20.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 22.0
    contract_quality: 58.0
    developer_ergonomics: 55.1
    discoverability: 66.7
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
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
screenshot: https://apis.io/screenshots/fastballapi-com/fastballapi-com-2026-11-03T131858.png
security:
- kind: authentication
  name: fastballapi-com Authentication
  slug: fastballapi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: fastballapi-com Domain Security
  slug: fastballapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: fastballapi-com-get-game-skill
  slug: fastballapi-com-get-game-skill
  url: https://artifacts.apis.io/fastballapi-com/skills/fastballapi-com-get-game-skill.md
slug: fastballapi-com
tags:
- Baseball
- Sports
- Data
- MLB
website: https://fastballapi.com/
---
