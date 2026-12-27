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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.sleeper.app/v1
  baseurl_source: declared
  description: The Drafts API from Sleeper — 6 operation(s) for drafts.
  name: Sleeper Drafts API
  phrasing_intents:
  - id: getLeagueTradedPicks
    intent: List traded picks in a league
    question: Which draft picks were traded in a league?
  - id: getUserDrafts
    intent: List a user's drafts
    question: What drafts has a particular user participated in?
  - id: getLeagueDrafts
    intent: List a league's drafts
    question: What drafts has a league had?
  - id: getDraft
    intent: Get a draft
    question: What are the details of a specific draft?
  - id: getDraftPicks
    intent: List picks in a draft
    question: Which picks were made in a draft?
  - id: getDraftTradedPicks
    intent: List picks traded in a draft
    question: Which picks were traded in a fantasy football draft?
  phrasing_ops: 6
  slug: sleeper-drafts-api
- baseURL: https://api.sleeper.app/v1
  baseurl_source: declared
  description: The Leagues API from Sleeper — 4 operation(s) for leagues.
  name: Sleeper Leagues API
  phrasing_intents:
  - id: getUserLeagues
    intent: List a user's leagues
    question: Which leagues is a given user in for a sport and season?
  - id: getLeague
    intent: Get a league's details
    question: What are the settings of a specific fantasy league?
  - id: getLeagueRosters
    intent: List a league's rosters
    question: Who are the teams in a fantasy league?
  - id: getLeagueUsers
    intent: List a league's members
    question: Which users are in a fantasy league?
  phrasing_ops: 4
  slug: sleeper-leagues-api
- baseURL: https://api.sleeper.app/v1
  baseurl_source: declared
  description: The Matchups API from Sleeper — 1 operation(s) for matchups.
  name: Sleeper Matchups API
  phrasing_intents:
  - id: getLeagueMatchups
    intent: Get a league's matchups for a week
    question: Which teams played against each other in my league this week?
  phrasing_ops: 1
  slug: sleeper-matchups-api
- baseURL: https://api.sleeper.app/v1
  baseurl_source: declared
  description: The Players API from Sleeper — 2 operation(s) for players.
  name: Sleeper Players API
  phrasing_intents:
  - id: getAllPlayers
    intent: Get every player in a sport
    question: How do I get the full roster of every player in a sport?
  - id: getTrendingPlayers
    intent: Get trending players (adds and drops)
    question: Which players are trending up or down in fantasy leagues?
  phrasing_ops: 2
  slug: sleeper-players-api
- baseURL: https://api.sleeper.app/v1
  baseurl_source: declared
  description: The Playoffs API from Sleeper — 2 operation(s) for playoffs.
  name: Sleeper Playoffs API
  phrasing_intents:
  - id: getWinnersBracket
    intent: Get a league's playoff winners bracket
    question: How do I see the winners bracket of a fantasy football league?
  - id: getLosersBracket
    intent: Get a league's consolation losers bracket
    question: How do I see the losers bracket of a fantasy football league?
  phrasing_ops: 2
  slug: sleeper-playoffs-api
- baseURL: https://api.sleeper.app/v1
  baseurl_source: declared
  description: The State API from Sleeper — 1 operation(s) for state.
  name: Sleeper State API
  phrasing_intents:
  - id: getSportState
    intent: Get the current state of a sport
    question: What week and season is a sport in right now?
  phrasing_ops: 1
  slug: sleeper-state-api
- baseURL: https://api.sleeper.app/v1
  baseurl_source: declared
  description: The Transactions API from Sleeper — 1 operation(s) for transactions.
  name: Sleeper Transactions API
  phrasing_intents:
  - id: getLeagueTransactions
    intent: Get a league's transactions for a week
    question: What trades, waivers and free-agent moves happened in my league last week?
  phrasing_ops: 1
  slug: sleeper-transactions-api
- baseURL: https://api.sleeper.app/v1
  baseurl_source: declared
  description: The Users API from Sleeper — 1 operation(s) for users.
  name: Sleeper Users API
  phrasing_intents:
  - id: getUser
    intent: Look up a Sleeper user
    question: How do I find a Sleeper user's display name and avatar from their username?
  phrasing_ops: 1
  slug: sleeper-users-api
artifact_total: 22
collections:
- collection_type: open
  name: Sleeper Drafts API
  slug: open-sleeper-drafts-api
- collection_type: open
  name: Sleeper Drafts Leagues API
  slug: open-sleeper-leagues-api
- collection_type: open
  name: Sleeper Drafts Matchups API
  slug: open-sleeper-matchups-api
- collection_type: open
  name: Sleeper Drafts Players API
  slug: open-sleeper-players-api
- collection_type: open
  name: Sleeper Drafts Playoffs API
  slug: open-sleeper-playoffs-api
- collection_type: open
  name: Sleeper Drafts State API
  slug: open-sleeper-state-api
- collection_type: open
  name: Sleeper Drafts Transactions API
  slug: open-sleeper-transactions-api
- collection_type: open
  name: Sleeper Drafts Users API
  slug: open-sleeper-users-api
common:
- group: other
  href: https://artifacts.apis.io/sleeper/capabilities/sleeper-capability-edges.yml
  title: Sleeper Business Capability Map
  type: CapabilityMap
  url: capabilities/sleeper-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.sleeper.com/
- group: auth
  href: https://artifacts.apis.io/sleeper/security/sleeper-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sleeper-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.sleeper.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sleeper.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sleeper.com/
- group: start
  title: ''
  type: SignUp
  url: https://sleeper.com/
- group: operate
  title: ''
  type: Support
  url: https://support.sleeper.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.sleeper.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sleeper.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sleeper.com/privacy
- group: auth
  href: https://artifacts.apis.io/sleeper/authentication/sleeper-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sleeper-authentication.yml
- group: design
  href: https://artifacts.apis.io/sleeper/errors/sleeper-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sleeper-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sleeper/conventions/sleeper-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sleeper-conventions.yml
- group: design
  href: https://artifacts.apis.io/sleeper/data-model/sleeper-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sleeper-data-model.yml
- group: agent
  href: https://artifacts.apis.io/sleeper/mcp/sleeper-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/sleeper-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sleeper/llms/sleeper-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sleeper-llms.txt
- group: other
  href: https://artifacts.apis.io/sleeper/overlays/sleeper-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sleeper-openapi-overlay.yaml
- group: design
  href: https://artifacts.apis.io/sleeper/conformance/sleeper-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sleeper-conformance.yml
- group: design
  href: https://artifacts.apis.io/sleeper/lifecycle/sleeper-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sleeper-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/sleeper/well-known/sleeper-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sleeper-well-known.yml
- group: build
  href: https://artifacts.apis.io/sleeper/packages/sleeper-packages.yml
  title: ''
  type: Packages
  url: packages/sleeper-packages.yml
- group: agent
  href: https://artifacts.apis.io/sleeper/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/sleeper/terms/sleeper-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sleeper-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sleeper/privacy/sleeper-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sleeper-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sleeper/eligibility/sleeper-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sleeper-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/sleeper/ai-preferences/sleeper-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/sleeper-ai-preferences.yml
created: '2026-07-17'
description: 'Sleeper is a fantasy sports platform — a mobile-first app for creating and managing fantasy football, basketball, and other sports leagues with chat, drafts, waivers, and real-time scoring built in. Sleeper publishes a free, read-only HTTP API at api.sleeper.app that exposes public fantasy data: users, leagues, rosters, matchups, transactions, drafts, draft picks, traded picks, trending players, and the current sport/season state. The API requires no API token or OAuth because no content can be modified through it; every endpoint is a GET request returning JSON, and callers are asked to stay under 1,000 requests per minute to avoid IP blocks. Sleeper is backed by a16z and General Catalyst.'
image: https://sleepercdn.com/images/v2/icons/app_icon_web.png
layout: provider
modified: '2026-07-21'
name: Sleeper
nav: Providers
network: true
overview: 'Sleeper publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Drafts API, Leagues API, Matchups API, and 5 more. Tagged areas include Company, Fantasy Sports, Sports, Fantasy Football, and Gaming.


  The Sleeper catalog on APIs.io includes 1 Spectral governance ruleset.


  Sleeper''s developer surface includes documentation, API reference, signup flow, support, engineering blog, authentication, and 21 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Sleeper API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: sleeper-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 30.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.07
  coverage:
    artifact_dirs: 28
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 14.4
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 31.1
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 8
      marker_coverage: 100.0
      total: 8
    mcp: derived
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
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/sleeper/sleeper-2026-09-02T155833.png
security:
- kind: authentication
  name: Sleeper Authentication
  slug: sleeper-authentication
  summary_line: none · 0 schemes
- kind: domain-security
  name: Sleeper Domain Security
  slug: sleeper-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Read a draft's picks and trends
  slug: sleeper-draft-results
  url: https://artifacts.apis.io/sleeper/skills/sleeper-draft-results.md
- name: Get a league's teams and weekly matchups
  slug: sleeper-league-standings
  url: https://artifacts.apis.io/sleeper/skills/sleeper-league-standings.md
- name: Find a user's leagues and drafts
  slug: sleeper-user-leagues
  url: https://artifacts.apis.io/sleeper/skills/sleeper-user-leagues.md
slug: sleeper
tags:
- Company
- Fantasy Sports
- Sports
- Fantasy Football
- Gaming
- Sports Data
- League
- Consumer
website: https://www.sleeper.com/
---
