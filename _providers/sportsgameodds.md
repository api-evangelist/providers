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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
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
    oss_license_coverage: full
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SportsGameOdds Agentic Access
  operation_count: 11
  slug: sportsgameodds-agentic-access
  summary_line: 11 operations
api_count: 2
apis:
- baseURL: https://api.sportsgameodds.com/v1
  baseurl_source: declared
  description: The Leagues API from SportsGameOdds — 1 operation(s) for leagues.
  name: SportsGameOdds Leagues API
  phrasing_intents:
  - id: listLeagues
    intent: List supported sports leagues
    question: Which leagues are supported for betting odds?
  phrasing_ops: 1
  slug: sportsgameodds-leagues-api
- baseURL: https://api.sportsgameodds.com/v1
  baseurl_source: declared
  description: The Markets API from SportsGameOdds — 1 operation(s) for markets.
  name: SportsGameOdds Markets API
  phrasing_intents:
  - id: listMarkets
    intent: List supported betting markets
    question: What market types does the sports betting odds API support?
  phrasing_ops: 1
  slug: sportsgameodds-markets-api
- baseURL: https://api.sportsgameodds.com/v1
  baseurl_source: declared
  description: The Players API from SportsGameOdds — 2 operation(s) for players.
  name: SportsGameOdds Players API
  phrasing_intents:
  - id: listPlayers
    intent: List players
    question: Which players are on a given team?
  - id: getPlayer
    intent: Get a player's stats and props odds
    question: What are a player's stats and props odds?
  phrasing_ops: 2
  slug: sportsgameodds-players-api
- baseURL: https://api.sportsgameodds.com/v1
  baseurl_source: declared
  description: The Sports API from SportsGameOdds — 1 operation(s) for sports.
  name: SportsGameOdds Sports API
  phrasing_intents:
  - id: listSports
    intent: List sports and their leagues
    question: Which sports and leagues does the sports odds API support?
  phrasing_ops: 1
  slug: sportsgameodds-sports-api
- baseURL: https://api.sportsgameodds.com/v1
  baseurl_source: declared
  description: The Stats API from SportsGameOdds — 1 operation(s) for stats.
  name: SportsGameOdds Stats API
  phrasing_intents:
  - id: listStats
    intent: Get statistical data for events
    question: What stats are available for a particular game?
  phrasing_ops: 1
  slug: sportsgameodds-stats-api
- baseURL: https://api.sportsgameodds.com/v1
  baseurl_source: declared
  description: The Teams API from SportsGameOdds — 2 operation(s) for teams.
  name: SportsGameOdds Teams API
  phrasing_intents:
  - id: listTeams
    intent: List teams in a sport or league
    question: Which teams play in the NBA?
  - id: getTeam
    intent: Get a team by ID
    question: What are the details of a specific team?
  phrasing_ops: 2
  slug: sportsgameodds-teams-api
- baseURL: https://api.sportsgameodds.com/v1
  baseurl_source: declared
  description: The Account API from SportsGameOdds, for account.
  name: SportsGameOdds Account API
  phrasing_intents:
  - id: getAccountUsage
    intent: Get current API usage metrics
    question: How many API requests have I used so far?
  - id: getUsageData
    intent: Get rate-limits and usage for my API key
    question: What rate limits apply to my API key?
  phrasing_ops: 2
  slug: sportsgameodds-account-api
- baseURL: https://api.sportsgameodds.com/v1
  baseurl_source: declared
  description: Get info about Events (includes odds, results, teams, and other metadata)
  name: SportsGameOdds Events API
  phrasing_intents:
  - id: listEvents
    intent: List sporting events
    question: Which football games are scheduled for this weekend?
  - id: getEvent
    intent: Get a sporting event and its odds
    question: What are the live odds and scores for a specific game?
  - id: streamEvents
    intent: Stream live sporting events over WebSocket
    question: How do I get live updates on a single event?
  phrasing_ops: 3
  slug: sportsgameodds-events-api
artifact_total: 38
collections:
- collection_type: open
  name: SportsGameOdds Account API
  slug: open-sportsgameodds-account-api
- collection_type: open
  name: SportsGameOdds Account Events API
  slug: open-sportsgameodds-events-api
- collection_type: open
  name: SportsGameOdds Account Leagues API
  slug: open-sportsgameodds-leagues-api
- collection_type: open
  name: SportsGameOdds Account Markets API
  slug: open-sportsgameodds-markets-api
- collection_type: open
  name: SportsGameOdds Account Players API
  slug: open-sportsgameodds-players-api
- collection_type: open
  name: SportsGameOdds Account Sports API
  slug: open-sportsgameodds-sports-api
- collection_type: open
  name: SportsGameOdds Account Stats API
  slug: open-sportsgameodds-stats-api
- collection_type: open
  name: SportsGameOdds Account Teams API
  slug: open-sportsgameodds-teams-api
- collection_type: open
  name: SportsGameOdds API
  slug: open-sportsgameodds
common:
- group: agent
  href: https://artifacts.apis.io/sportsgameodds/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sportsgameodds/rules/sportsgameodds-rules.yml
  title: ''
  type: Spectral
  url: rules/sportsgameodds-rules.yml
- group: design
  href: https://artifacts.apis.io/sportsgameodds/rules/sportsgameodds-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sportsgameodds-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sportsgameodds/json-ld/sportsgameodds-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sportsgameodds-context.jsonld
- group: design
  href: https://artifacts.apis.io/sportsgameodds/vocabulary/sportsgameodds-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sportsgameodds-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sportsgameodds/data-model/sportsgameodds-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sportsgameodds-data-model.yml
- group: design
  href: https://artifacts.apis.io/sportsgameodds/conventions/sportsgameodds-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sportsgameodds-conventions.yml
- group: design
  href: https://artifacts.apis.io/sportsgameodds/errors/sportsgameodds-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sportsgameodds-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sportsgameodds/conformance/sportsgameodds-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sportsgameodds-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sportsgameodds/llms/sportsgameodds-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sportsgameodds-llms.txt
- group: other
  href: https://artifacts.apis.io/sportsgameodds/hosts/sportsgameodds-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sportsgameodds-hosts.yml
- group: other
  href: https://artifacts.apis.io/sportsgameodds/vendors/sportsgameodds-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sportsgameodds-vendors.yml
- group: build
  href: https://artifacts.apis.io/sportsgameodds/packages/sportsgameodds-packages.yml
  title: ''
  type: Packages
  url: packages/sportsgameodds-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sportsgameodds.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sportsgameodds.com/privacy
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/downloads/
- group: start
  title: ''
  type: GettingStarted
  url: https://sportsgameodds.com/docs/basics/setup.mdx
- group: other
  href: https://artifacts.apis.io/sportsgameodds/capabilities/sportsgameodds-capability-edges.yml
  title: SportsGameOdds Business Capability Map
  type: CapabilityMap
  url: capabilities/sportsgameodds-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/sportsgameodds/overview
- group: commercial
  href: https://artifacts.apis.io/sportsgameodds/plans/sportsgameodds-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sportsgameodds-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sportsgameodds/rate-limits/sportsgameodds-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sportsgameodds-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sportsgameodds/finops/sportsgameodds-finops.yml
  title: ''
  type: FinOps
  url: finops/sportsgameodds-finops.yml
- group: agent
  href: https://artifacts.apis.io/sportsgameodds/agentic-access/sportsgameodds-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sportsgameodds-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sportsgameodds/security/sportsgameodds-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sportsgameodds-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sportsgameodds/authentication/sportsgameodds-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sportsgameodds-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://sportsgameodds.com/
- group: start
  title: ''
  type: Portal
  url: https://sportsgameodds.com/docs/
- group: docs
  title: ''
  type: Documentation
  url: https://sportsgameodds.com/docs/reference
- group: commercial
  title: ''
  type: Pricing
  url: https://sportsgameodds.com/pricing
- group: build
  title: ''
  type: GitHub
  url: https://github.com/SportsGameOdds
- group: build
  title: ''
  type: SDKs
  url: https://github.com/SportsGameOdds/sports-odds-api-python
- group: build
  title: ''
  type: SDKs
  url: https://github.com/SportsGameOdds/sports-odds-api-typescript
- group: build
  title: ''
  type: SDKs
  url: https://github.com/SportsGameOdds/sports-odds-api-java
- group: build
  title: ''
  type: SDKs
  url: https://github.com/SportsGameOdds/sports-odds-api-go
- group: build
  title: ''
  type: SDKs
  url: https://github.com/SportsGameOdds/sports-odds-api-ruby
- group: agent
  title: ''
  type: LlmsText
  url: https://sportsgameodds.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://sportsgameodds.com/blog
created: '2025-02-08'
description: SportsGameOdds API provides real-time sports betting odds data from 80+ sportsbooks across 50+ leagues. The API delivers live and pre-match odds across 3,000+ markets including moneylines, spreads, over/unders, team props, and player props for NFL, NBA, MLB, NHL, NCAAF, NCAAB, EPL, UCL, UFC, PGA, ATP and more. Features include consensus odds calculations, streaming for live data, an interactive data explorer, and official SDKs for JavaScript/TypeScript and Python.
examples:
- key_count: 4
  name: SportsGameOdds List Events Example
  slug: sportsgameodds-list-events-example
- key_count: 4
  name: SportsGameOdds List Markets Example
  slug: sportsgameodds-list-markets-example
finops:
- has_sources: true
  method: derived
  name: SportsGameOdds Finops
  primary_unit: subscription
  service_category: ''
  slug: sportsgameodds-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sportsgameodds.png
json_schemas:
- name: AccountUsage
  property_count: 6
  slug: sportsgameodds-account-usage
- name: SportsGameOdds Event
  property_count: 8
  slug: sportsgameodds-event
- name: League
  property_count: 4
  slug: sportsgameodds-league
- name: SportsGameOdds Market
  property_count: 7
  slug: sportsgameodds-market
- name: Player
  property_count: 10
  slug: sportsgameodds-player
- name: Sport
  property_count: 14
  slug: sportsgameodds-sport
- name: Stats
  property_count: 7
  slug: sportsgameodds-stats
- name: Team
  property_count: 12
  slug: sportsgameodds-team
json_structures:
- name: SportsGameOdds Event Structure
  property_count: 0
  slug: sportsgameodds-event-structure
jsonld:
- class_count: 36
  name: Sportsgameodds Context
  property_count: 5
  slug: sportsgameodds-context
layout: provider
modified: '2026-05-19'
name: SportsGameOdds
nav: Providers
network: true
overview: 'SportsGameOdds publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Leagues API, Markets API, Players API, and 5 more. Tagged areas include Sports Betting, Odds, Sports Data, Fantasy Sports, and Gambling.


  The SportsGameOdds catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SportsGameOdds'' developer surface includes getting-started guide, authentication, developer portal, documentation, pricing, GitHub presence, engineering blog, and 30 more developer resources.'
plans:
- name: SportsGameOdds Plans Pricing
  plan_count: 4
  slug: sportsgameodds-plans-pricing
- name: SportsGameOdds Price Estimates
  plan_count: 0
  slug: sportsgameodds-price-estimates
random_paper: 39
rate_limits:
- limit_count: 5
  name: SportsGameOdds Rate Limits
  slug: sportsgameodds-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SportsGameOdds — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: sportsgameodds-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: SportsGameOdds API Rules
  rule_count: 9
  severity_counts:
    error: 5
    hint: 0
    info: 0
    warn: 4
  slug: sportsgameodds-rules
score:
  band: strong
  composite: 57.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 56.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.43
  coverage:
    artifact_dirs: 40
    catalog_earned: 77.4
    catalog_earned_first_party: 12.0
    catalog_gap: 37.6
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 31.8
    contract_quality: 68.2
    developer_ergonomics: 78.4
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 57.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 50.0
      total: 8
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/sportsgameodds/sportsgameodds-2026-06-20T194349.png
security:
- kind: authentication
  name: SportsGameOdds Authentication
  slug: sportsgameodds-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SportsGameOdds Domain Security
  slug: sportsgameodds-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sportsgameodds
tags:
- Sports Betting
- Odds
- Sports Data
- Fantasy Sports
- Gambling
website: https://sportsgameodds.com/
---
