---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: acesapi-com Agentic Access
  operation_count: 13
  slug: acesapi-com-agentic-access
  summary_line: 13 operations
api_count: 1
apis:
- baseURL: https://mcp.acesapi.com
  baseurl_source: declared
  description: The Basic lookup API from acesapi-com — 6 operation(s) for basic lookup.
  name: acesapi-com Basic lookup API
  phrasing_intents:
  - id: get_tournament
    intent: Get a tournament's draw and results
    question: How do I get the full draw and scores of a Grand Slam edition?
  - id: get_matches
    intent: List match results by day, tournament or season
    question: What were the match scores on a given day?
  - id: get_schedule
    intent: Get upcoming singles matches
    question: Which singles matches are scheduled for the next week?
  - id: get_match
    intent: Get detailed match statistics and scores
    question: How many games and tiebreaks did each player win in a match?
  - id: get_rankings
    intent: Get the ATP or WTA rankings
    question: What is the current ATP rankings list?
  - id: get_ratings
    intent: Get Elo ratings by surface
    question: Who has the highest Elo rating on grass?
  phrasing_ops: 6
  slug: acesapi-com-basic-lookup-api
- baseURL: https://mcp.acesapi.com
  baseurl_source: declared
  description: The Multi-table API from acesapi-com — 3 operation(s) for multi-table.
  name: acesapi-com Multi Table API
  phrasing_intents:
  - id: get_head_to_head
    intent: Get head to head stats between two players
    question: How many times has Nadal beaten Djokovic on clay?
  - id: get_surface_splits
    intent: Get a player's record by surface
    question: What is a player's win rate on grass versus clay?
  - id: get_player_stats
    intent: Get a player's match stats by season
    question: How many retirements has a player had in a season?
  phrasing_ops: 3
  slug: acesapi-com-multi-table-api
- baseURL: https://mcp.acesapi.com
  baseurl_source: declared
  description: The Static reference API from acesapi-com — 2 operation(s) for static reference.
  name: acesapi-com Static reference API
  phrasing_intents:
  - id: list_tournaments
    intent: List tennis tournaments
    question: Which tournaments are on clay this season?
  - id: search_players
    intent: Find a tennis player's id
    question: How do I get a player's id from their name?
  phrasing_ops: 2
  slug: acesapi-com-static-reference-api
- baseURL: https://mcp.acesapi.com
  baseurl_source: declared
  description: The Stats + aggregation API from acesapi-com — 2 operation(s) for stats + aggregation.
  name: acesapi-com Stats + aggregation API
  phrasing_intents:
  - id: get_player
    intent: Get a player's profile and stats
    question: What is a player's date of birth, country and height?
  - id: get_player_matches
    intent: Get a player's matches
    question: What did a player play in each tournament and surface?
  phrasing_ops: 2
  slug: acesapi-com-stats-aggregation-api
artifact_total: 22
common:
- group: other
  href: https://artifacts.apis.io/acesapi-com/capabilities/acesapi-com-capability-edges.yml
  title: acesapi-com Business Capability Map
  type: CapabilityMap
  url: capabilities/acesapi-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/acesapi-com/agentic-access/acesapi-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/acesapi-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/acesapi-com/rules/acesapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/acesapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/acesapi-com/vocabulary/acesapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/acesapi-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/acesapi-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/acesapi-com/errors/acesapi-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/acesapi-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/acesapi-com/conformance/acesapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/acesapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/acesapi-com/llms/acesapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/acesapi-com-llms.txt
- group: build
  href: https://artifacts.apis.io/acesapi-com/mcp/acesapi-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/acesapi-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/acesapi-com/mcp/acesapi-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/acesapi-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/acesapi-com/well-known/acesapi-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/acesapi-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/acesapi-com/hosts/acesapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/acesapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/acesapi-com/vendors/acesapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/acesapi-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://acesapi.com/status
- group: start
  title: ''
  type: Sandbox
  url: https://acesapi.com/dashboard/playground
- group: start
  title: ''
  type: DeveloperPortal
  url: https://acesapi.com/for/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://acesapi.com/changelog
- group: auth
  href: https://artifacts.apis.io/acesapi-com/authentication/acesapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/acesapi-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/acesapi-com/security/acesapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/acesapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://acesapi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://acesapi.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://acesapi.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://acesapi.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://acesapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://acesapi.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://acesapi.com/support
- group: start
  title: ''
  type: SignUp
  url: https://acesapi.com/signup
- group: start
  title: ''
  type: Login
  url: https://acesapi.com/login
- group: other
  href: https://artifacts.apis.io/acesapi-com/privacy/acesapi-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/acesapi-com-privacy-policy.yml
created: '2026-10-30'
description: AcesAPI provides a comprehensive tennis data API offering ATP and WTA match results, player rankings, head‑to‑head records, surface Elo ratings, and sportsbook lines since 2007. The service includes 13 endpoints accessible via REST or Model Context Protocol (MCP), with free and paid tiers, detailed documentation, and a developer portal.
image: https://acesapi.com/opengraph-image?8a6b7f7b7786f567
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.acesapi.com requiring an API key.
  name: acesapi-com MCP Server
  slug: acesapi-com-mcp-yml
modified: '2026-10-30'
name: acesapi-com
nav: Providers
network: true
overview: 'acesapi-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Basic lookup API, Multi Table API, Static reference API, and 1 more. Tagged areas include Tennis, Sports, Data, MCP, and Rankings.


  The acesapi-com catalog on APIs.io includes 1 Spectral governance ruleset.


  acesapi-com''s developer surface includes sandbox, changelog, authentication, documentation, API reference, pricing, support, and 22 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: acesapi-com API Rules
  rule_count: 17
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 1
  slug: acesapi-com-rules
score:
  band: developing
  composite: 47.3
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
    base: 47.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.29
  coverage:
    artifact_dirs: 21
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 22.0
    contract_quality: 58.0
    developer_ergonomics: 55.1
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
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
screenshot: https://apis.io/screenshots/acesapi-com/acesapi-com-2026-11-03T120201.png
security:
- kind: authentication
  name: acesapi-com Authentication
  slug: acesapi-com-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: acesapi-com Domain Security
  slug: acesapi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 13
skills:
- name: get-head-to-head
  slug: get-head-to-head
  url: https://artifacts.apis.io/acesapi-com/skills/get-head-to-head.md
- name: get-match
  slug: get-match
  url: https://artifacts.apis.io/acesapi-com/skills/get-match.md
- name: get-matches
  slug: get-matches
  url: https://artifacts.apis.io/acesapi-com/skills/get-matches.md
- name: get-player-matches
  slug: get-player-matches
  url: https://artifacts.apis.io/acesapi-com/skills/get-player-matches.md
- name: get-player-stats
  slug: get-player-stats
  url: https://artifacts.apis.io/acesapi-com/skills/get-player-stats.md
- name: get-player
  slug: get-player
  url: https://artifacts.apis.io/acesapi-com/skills/get-player.md
- name: get-rankings
  slug: get-rankings
  url: https://artifacts.apis.io/acesapi-com/skills/get-rankings.md
- name: get-ratings
  slug: get-ratings
  url: https://artifacts.apis.io/acesapi-com/skills/get-ratings.md
- name: get-schedule
  slug: get-schedule
  url: https://artifacts.apis.io/acesapi-com/skills/get-schedule.md
- name: get-surface-splits
  slug: get-surface-splits
  url: https://artifacts.apis.io/acesapi-com/skills/get-surface-splits.md
- name: get-tournament
  slug: get-tournament
  url: https://artifacts.apis.io/acesapi-com/skills/get-tournament.md
- name: list-tournaments
  slug: list-tournaments
  url: https://artifacts.apis.io/acesapi-com/skills/list-tournaments.md
- name: search-players
  slug: search-players
  url: https://artifacts.apis.io/acesapi-com/skills/search-players.md
slug: acesapi-com
tags:
- Tennis
- Sports
- Data
- MCP
- Rankings
website: https://acesapi.com/
---
