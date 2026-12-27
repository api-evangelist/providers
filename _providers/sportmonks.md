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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: documented
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Sportmonks Agentic Access
  operation_count: 17
  slug: sportmonks-agentic-access
  summary_line: 17 operations
api_count: 1
apis:
- description: REST API for cricket data covering 130+ leagues including IPL, international fixtures, and T20 competitions. Provides ball-by-ball commentary, live scoreboards, fixtures, teams, players, venues, offic
  name: Sportmonks Cricket API
  slug: cricket-api
- description: REST API for motorsport data including Formula 1 race results, qualifying, driver and constructor standings, lap times, season schedules, and circuit information. Replaces the deprecated Formula One v
  name: Sportmonks Motorsport API
  slug: motorsport-api
- description: Embeddable JavaScript widgets that render Sportmonks football data as ready-to-use UI components for livescores, league tables, fixtures, and match details. Designed for media sites and football publi
  name: Sportmonks Football Widgets
  slug: football-widgets
- baseURL: https://api.sportmonks.com/v3/football
  baseurl_source: declared
  description: Scheduled and historical match fixtures.
  name: Sportmonks Fixtures API
  phrasing_intents:
  - id: listFixtures
    intent: List football fixtures across leagues
    question: Can I get fixtures from every league in one call?
  - id: getFixture
    intent: Get one football fixture by ID
    question: How do I look up a single match by its ID?
  - id: listFixturesByDate
    intent: List fixtures scheduled on a date
    question: Which matches are scheduled for a given calendar date?
  phrasing_ops: 3
  slug: sportmonks-fixtures-api
- baseURL: https://api.sportmonks.com/v3/football
  baseurl_source: declared
  description: Competition metadata across countries and seasons.
  name: Sportmonks Leagues API
  phrasing_intents:
  - id: listLeagues
    intent: List football leagues
    question: Which football leagues can I get fixtures and standings for?
  - id: getLeague
    intent: Get a football league
    question: How do I look up a single football league by ID?
  phrasing_ops: 2
  slug: sportmonks-leagues-api
- baseURL: https://api.sportmonks.com/v3/football
  baseurl_source: declared
  description: Real-time score and match-state feeds.
  name: Sportmonks Livescores API
  phrasing_intents:
  - id: listLivescores
    intent: List live and recently played fixtures
    question: Which football matches are currently in progress or have just finished?
  - id: listInplayLivescores
    intent: List only in-progress fixtures
    question: What football matches are currently in progress right now?
  phrasing_ops: 2
  slug: sportmonks-livescores-api
- baseURL: https://api.sportmonks.com/v3/football
  baseurl_source: declared
  description: Pre-match and in-play betting odds.
  name: Sportmonks Odds API
  phrasing_intents:
  - id: getPreMatchOddsByFixture
    intent: Get pre-match bookmaker odds for a fixture
    question: What pre-match odds are available for a football fixture?
  - id: getInplayOddsByFixture
    intent: Get live in-play odds for a fixture
    question: What live odds are being offered during a football match?
  phrasing_ops: 2
  slug: sportmonks-odds-api
- baseURL: https://api.sportmonks.com/v3/football
  baseurl_source: declared
  description: Player profiles, attributes, and career data.
  name: Sportmonks Players API
  phrasing_intents:
  - id: listPlayers
    intent: List football players across leagues
    question: Which football players are in the leagues Sportmonks covers?
  - id: getPlayer
    intent: Get a football player profile
    question: How do I look up one football player's profile by ID?
  phrasing_ops: 2
  slug: sportmonks-players-api
- baseURL: https://api.sportmonks.com/v3/football
  baseurl_source: declared
  description: Probabilities and predicted outcomes for upcoming fixtures.
  name: Sportmonks Predictions API
  phrasing_intents:
  - id: getPredictionByFixture
    intent: Get outcome probabilities for a fixture
    question: What are the win, draw and loss probabilities for a fixture?
  phrasing_ops: 1
  slug: sportmonks-predictions-api
- baseURL: https://api.sportmonks.com/v3/football
  baseurl_source: declared
  description: Round and stage schedules per season.
  name: Sportmonks Schedules API
  phrasing_intents:
  - id: getScheduleBySeason
    intent: Get a season's fixture schedule
    question: What fixtures are scheduled for a league season?
  phrasing_ops: 1
  slug: sportmonks-schedules-api
- baseURL: https://api.sportmonks.com/v3/football
  baseurl_source: declared
  description: Season records and per-season fixture lists.
  name: Sportmonks Seasons API
  phrasing_intents:
  - id: listSeasons
    intent: List football seasons
    question: Which football seasons are available?
  phrasing_ops: 1
  slug: sportmonks-seasons-api
- baseURL: https://api.sportmonks.com/v3/football
  baseurl_source: declared
  description: League tables and group standings.
  name: Sportmonks Standings API
  phrasing_intents:
  - id: getStandingsBySeason
    intent: Get a league table for a season
    question: What is the league table for a given season?
  phrasing_ops: 1
  slug: sportmonks-standings-api
- baseURL: https://api.sportmonks.com/v3/football
  baseurl_source: declared
  description: Team profiles, squads, and metadata.
  name: Sportmonks Teams API
  phrasing_intents:
  - id: listTeams
    intent: List football teams across leagues
    question: Which football teams are covered across the leagues Sportmonks tracks?
  - id: getTeam
    intent: Get a football team by ID
    question: How do I look up one football team by its identifier?
  phrasing_ops: 2
  slug: sportmonks-teams-api
artifact_total: 79
collections:
- collection_type: postman
  name: Sportmonks Football Fixtures API
  slug: postman-sportmonks-fixtures-api
- collection_type: postman
  name: Sportmonks Football Fixtures Leagues API
  slug: postman-sportmonks-leagues-api
- collection_type: postman
  name: Sportmonks Football Fixtures Livescores API
  slug: postman-sportmonks-livescores-api
- collection_type: postman
  name: Sportmonks Football Fixtures Odds API
  slug: postman-sportmonks-odds-api
- collection_type: postman
  name: Sportmonks Football Fixtures Players API
  slug: postman-sportmonks-players-api
- collection_type: postman
  name: Sportmonks Football Fixtures Predictions API
  slug: postman-sportmonks-predictions-api
- collection_type: postman
  name: Sportmonks Football Fixtures Schedules API
  slug: postman-sportmonks-schedules-api
- collection_type: postman
  name: Sportmonks Football Fixtures Seasons API
  slug: postman-sportmonks-seasons-api
- collection_type: postman
  name: Sportmonks Football Fixtures Standings API
  slug: postman-sportmonks-standings-api
- collection_type: postman
  name: Sportmonks Football Fixtures Teams API
  slug: postman-sportmonks-teams-api
- collection_type: open
  name: Sportmonks Football Fixtures API
  slug: open-sportmonks-fixtures-api
- collection_type: open
  name: Sportmonks Football API
  slug: open-sportmonks-football
- collection_type: open
  name: Sportmonks Football Fixtures Leagues API
  slug: open-sportmonks-leagues-api
- collection_type: open
  name: Sportmonks Football Fixtures Livescores API
  slug: open-sportmonks-livescores-api
- collection_type: open
  name: Sportmonks Football Fixtures Odds API
  slug: open-sportmonks-odds-api
- collection_type: open
  name: Sportmonks Football Fixtures Players API
  slug: open-sportmonks-players-api
- collection_type: open
  name: Sportmonks Football Fixtures Predictions API
  slug: open-sportmonks-predictions-api
- collection_type: open
  name: Sportmonks Football Fixtures Schedules API
  slug: open-sportmonks-schedules-api
- collection_type: open
  name: Sportmonks Football Fixtures Seasons API
  slug: open-sportmonks-seasons-api
- collection_type: open
  name: Sportmonks Football Fixtures Standings API
  slug: open-sportmonks-standings-api
- collection_type: open
  name: Sportmonks Football Fixtures Teams API
  slug: open-sportmonks-teams-api
common:
- group: start
  title: ''
  type: Login
  url: https://my.sportmonks.com/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sportmonks.com/v3/welcome/getting-started
- group: design
  href: https://artifacts.apis.io/sportmonks/rules/sportmonks-rules.yml
  title: ''
  type: Spectral
  url: rules/sportmonks-rules.yml
- group: design
  href: https://artifacts.apis.io/sportmonks/rules/sportmonks-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/sportmonks-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/sportmonks/data-model/sportmonks-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sportmonks-data-model.yml
- group: design
  href: https://artifacts.apis.io/sportmonks/conformance/sportmonks-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sportmonks-conformance.yml
- group: other
  href: https://artifacts.apis.io/sportmonks/overlays/sportmonks-fixtures-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sportmonks-fixtures-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sportmonks/llms/sportmonks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sportmonks-llms.txt
- group: other
  href: https://artifacts.apis.io/sportmonks/hosts/sportmonks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sportmonks-hosts.yml
- group: other
  href: https://artifacts.apis.io/sportmonks/vendors/sportmonks-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sportmonks-vendors.yml
- group: build
  href: https://artifacts.apis.io/sportmonks/packages/sportmonks-packages.yml
  title: ''
  type: SDKs
  url: packages/sportmonks-packages.yml
- group: build
  href: https://artifacts.apis.io/sportmonks/packages/sportmonks-packages.yml
  title: ''
  type: Packages
  url: packages/sportmonks-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://www.sportmonks.com/glossary/webhooks/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.sportmonks.com/glossary/changelog/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/sportmonks/overview
- group: agent
  href: https://artifacts.apis.io/sportmonks/agentic-access/sportmonks-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sportmonks-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sportmonks/security/sportmonks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sportmonks-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sportmonks/authentication/sportmonks-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sportmonks-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.sportmonks.com/
- group: start
  title: ''
  type: Portal
  url: https://my.sportmonks.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sportmonks.com/
- group: start
  title: ''
  type: Signup
  url: https://my.sportmonks.com/register
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sportmonks.com/football-api/
- group: company
  title: ''
  type: Blog
  url: https://www.sportmonks.com/blogs/
- group: operate
  title: ''
  type: StatusPage
  url: https://www.sportmonks.com/api-status/
- group: operate
  title: ''
  type: Support
  url: mailto:support@sportmonks.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sportmonks.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sportmonks.com/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sportmonks/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sportmonks
- group: build
  title: ''
  type: PostmanCollection
  url: https://cricket-postman.sportmonks.com/
- group: docs
  href: https://artifacts.apis.io/sportmonks/json-schema/sportmonks-fixture-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/sportmonks-fixture-schema.json
- group: docs
  href: https://artifacts.apis.io/sportmonks/json-schema/sportmonks-team-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/sportmonks-team-schema.json
- group: docs
  href: https://artifacts.apis.io/sportmonks/json-schema/sportmonks-player-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/sportmonks-player-schema.json
- group: docs
  href: https://artifacts.apis.io/sportmonks/json-schema/sportmonks-livescore-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/sportmonks-livescore-schema.json
- group: docs
  href: https://artifacts.apis.io/sportmonks/json-schema/sportmonks-league-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/sportmonks-league-schema.json
- group: design
  href: https://artifacts.apis.io/sportmonks/json-structure/sportmonks-fixture-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/sportmonks-fixture-structure.json
- group: design
  href: https://artifacts.apis.io/sportmonks/json-ld/sportmonks-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sportmonks-context.jsonld
- group: design
  href: https://artifacts.apis.io/sportmonks/rules/sportmonks-rules.yml
  title: ''
  type: SpectralRules
  url: rules/sportmonks-rules.yml
- group: design
  href: https://artifacts.apis.io/sportmonks/vocabulary/sportmonks-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sportmonks-vocabulary.yml
- group: commercial
  href: https://artifacts.apis.io/sportmonks/plans/sportmonks-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sportmonks-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sportmonks/rate-limits/sportmonks-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sportmonks-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sportmonks/finops/sportmonks-finops.yml
  title: ''
  type: FinOps
  url: finops/sportmonks-finops.yml
- group: commercial
  href: https://artifacts.apis.io/sportmonks/terms/sportmonks-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sportmonks-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sportmonks/privacy/sportmonks-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sportmonks-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sportmonks/eligibility/sportmonks-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sportmonks-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/sportmonks/data-license/sportmonks-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sportmonks-data-license.yml
created: '2026-05-25'
description: Sportmonks is a Dutch sports data provider (Deventer, Netherlands) delivering developer-friendly REST APIs for football/soccer, cricket, and motorsport (Formula 1). The platform serves 30,000+ active users and 20,000+ developers building livescore portals, fantasy games, betting platforms, sports media products, and analytics tools. Sportmonks emphasizes fast real-time updates (<15 seconds), 99.9% uptime, transparent per-league pricing, and a forever-free tier covering selected leagues. APIs use JSON over REST with API token authentication via either an Authorization header or an `api_token` query parameter, and support fine-grained response shaping through filters, includes, and field selection.
examples:
- key_count: 4
  name: Sportmonks Fixture Example
  slug: sportmonks-fixture-example
- key_count: 2
  name: Sportmonks Livescore Example
  slug: sportmonks-livescore-example
features:
- description: Sub-15-second push of score and match-event updates across covered competitions.
  name: Real-Time Livescores
- description: Per-request response shaping to keep payloads small and queries expressive without server-side bespoke endpoints.
  name: Filters, Includes, Field Selection
- description: Permanent free access to selected leagues (Danish Superliga, Scottish Premiership) for evaluation and hobby use.
  name: Forever-Free Tier
- description: Plans gate the number of leagues a customer can pick rather than charging per-call, making cost predictable for niche regional products.
  name: Per-League Pricing
- description: Published reliability target backed by a public status page.
  name: 99.9% Uptime SLA
- description: 24/7 human-in-the-loop data processing layered on top of automated feeds.
  name: Human Data Verification
- description: First-party Postman collections and embeddable football widgets reduce time-to-first-render.
  name: Postman & Widgets
finops:
- has_sources: true
  method: derived
  name: Sportmonks Finops
  primary_unit: add-on
  service_category: ''
  slug: sportmonks-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sportmonks.png
integrations:
- description: Official Sportmonks Cricket Postman collection at cricket-postman.sportmonks.com.
  name: Postman
- description: 20+ community-maintained client libraries on GitHub across Python, PHP/Laravel, TypeScript, Go, Java, R, and Ruby.
  name: Community SDKs
json_schemas:
- name: FixtureCollection
  property_count: 4
  slug: sportmonks-fixture-collection
- name: FixtureEnvelope
  property_count: 3
  slug: sportmonks-fixture-envelope
- name: Sportmonks Fixture
  property_count: 20
  slug: sportmonks-fixture
- name: LeagueCollection
  property_count: 2
  slug: sportmonks-league-collection
- name: LeagueEnvelope
  property_count: 1
  slug: sportmonks-league-envelope
- name: Sportmonks League
  property_count: 12
  slug: sportmonks-league
- name: Sportmonks Livescore
  property_count: 8
  slug: sportmonks-livescore
- name: PlayerCollection
  property_count: 2
  slug: sportmonks-player-collection
- name: PlayerEnvelope
  property_count: 1
  slug: sportmonks-player-envelope
- name: Sportmonks Player
  property_count: 18
  slug: sportmonks-player
- name: TeamCollection
  property_count: 2
  slug: sportmonks-team-collection
- name: TeamEnvelope
  property_count: 1
  slug: sportmonks-team-envelope
- name: Sportmonks Team
  property_count: 12
  slug: sportmonks-team
json_structures:
- name: Sportmonks Fixture Structure
  property_count: 0
  slug: sportmonks-fixture-structure
jsonld:
- class_count: 12
  name: Sportmonks Context
  property_count: 9
  slug: sportmonks-context
layout: provider
modified: '2026-05-25'
name: Sportmonks
nav: Providers
network: true
overview: 'Sportmonks publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Cricket API, Fixtures API, Leagues API, and 10 more. Tagged areas include Cricket, Data, Football, Formula 1, and Live Scores.


  The Sportmonks catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Sportmonks'' developer surface includes getting-started guide, changelog, authentication, developer portal, documentation, signup flow, pricing, and 40 more developer resources.'
plans:
- name: Sportmonks Plans Pricing
  plan_count: 13
  slug: sportmonks-plans-pricing
- name: Sportmonks Price Estimates
  plan_count: 0
  slug: sportmonks-price-estimates
random_paper: 0
rate_limits:
- limit_count: 5
  name: Sportmonks Rate Limits
  slug: sportmonks-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Sportmonks — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: sportmonks-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 50
  extends:
  - spectral:oas
  name: Sportmonks API Rules
  rule_count: 9
  severity_counts:
    error: 2
    hint: 1
    info: 0
    warn: 6
  slug: sportmonks-rules
score:
  band: strong
  composite: 60.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    base: 59.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.29
  coverage:
    artifact_dirs: 42
    catalog_earned: 76.0
    catalog_earned_first_party: 12.0
    catalog_gap: 39.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 80.9
    contract_governance: 31.8
    contract_quality: 60.4
    developer_ergonomics: 55.8
    discoverability: 64.3
    operational_transparency: 52.4
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 60.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/sportmonks/sportmonks-2026-08-17T125430.png
security:
- kind: authentication
  name: Sportmonks Authentication
  slug: sportmonks-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Sportmonks Domain Security
  slug: sportmonks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sportmonks
solutions:
- description: Core soccer data API covering 2,300+ leagues with tiered league-count pricing.
  name: Football API
- description: Cricket data API with ball-by-ball detail across 130+ leagues.
  name: Cricket API
- description: F1 and broader motorsport data API (v3 successor to the deprecated Formula One v1 API).
  name: Motorsport API
- description: Drop-in embeddable widgets for media and publisher sites.
  name: Football Widgets
tags:
- Cricket
- Data
- Football
- Formula 1
- Live Scores
- Motorsports
- Real-Time
- Soccer
- Sports
- Sports Data
- Statistics
use_cases:
- description: Public livescore sites consuming fixtures, livescores, and event feeds.
  name: Livescore Portals
- description: Fantasy game backends consuming player stats, lineups, and event data.
  name: Fantasy Football
- description: Sportsbook and trading platforms consuming pre-match and in-play odds.
  name: Sports Betting
- description: Editorial sites embedding widgets and pulling structured match data.
  name: Sports Media
- description: Clubs and analysts pulling player and team statistics for performance review.
  name: Football Clubs & Scouting
- description: Fantasy, prediction, and casual gaming products powered by live sports state.
  name: iGaming
website: https://www.sportmonks.com/
---
