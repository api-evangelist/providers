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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.8
  scored_at: '2026-12-26'
api_count: 12
apis:
- description: API-Football provides real-time and historical football (soccer) data including fixtures, live scores, standings, player and team statistics, lineups, events, injuries, transfers, coaches, venues, odd
  name: API-Football
  slug: api-football
- description: API-Basketball provides real-time and historical basketball data including games, standings, team and player statistics and season coverage across hundreds of leagues and competitions worldwide. Disti
  name: API-Basketball
  slug: api-basketball
- description: API-NBA provides NBA-specific data including games, live scores, standings, team and player statistics and season history. It is the only sport API in the family at major version 2.
  name: API-NBA
  slug: api-nba
- description: API-Baseball provides real-time and historical baseball data including games, standings, team and player statistics across MLB, NPB, KBO and other international leagues.
  name: API-Baseball
  slug: api-baseball
- description: API-American-Football provides NFL and NCAA football data including games, live scores, standings, team and player statistics, and season history.
  name: API-American-Football
  slug: api-american-football
- description: API-Formula-1 provides Formula 1 data including races, circuits, drivers, teams, rankings, pit stops and lap-by-lap results across current and historical seasons.
  name: API-Formula-1
  slug: api-formula-1
- description: API-Hockey provides ice hockey data including games, live scores, standings and team statistics across the NHL, KHL and more than a hundred other competitions.
  name: API-Hockey
  slug: api-hockey
- description: API-Handball provides handball data including games, live scores, standings and team statistics across European and international competitions.
  name: API-Handball
  slug: api-handball
- description: API-Rugby provides rugby union and rugby league data including games, live scores, standings and team statistics across international and domestic competitions.
  name: API-Rugby
  slug: api-rugby
- description: API-Volleyball provides volleyball data including games, live scores, standings and team statistics across national leagues and international championships.
  name: API-Volleyball
  slug: api-volleyball
- description: API-MMA provides mixed martial arts data including fights, fighters, events and results. Released out of the API-Sports beta programme alongside API-AFL.
  name: API-MMA
  slug: api-mma
- description: API-AFL provides Australian Football League data including games, live scores, standings and team and player statistics. Released out of the API-Sports beta programme alongside API-MMA.
  name: API-AFL
  slug: api-afl
artifact_total: 30
common:
- group: commercial
  href: https://artifacts.apis.io/api-sports/plans/api-sports-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/api-sports-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/api-sports/finops/api-sports-finops.yml
  title: ''
  type: FinOps
  url: finops/api-sports-finops.yml
- group: company
  title: ''
  type: Website
  url: https://api-sports.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dashboard.api-football.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.api-football.com/documentation-v3
- group: docs
  title: ''
  type: APIReference
  url: https://api-sports.io/documentation/football/v3
- group: start
  title: ''
  type: GettingStarted
  url: https://www.api-football.com/news/post/how-to-get-started-with-api-football-the-complete-beginners-guide
- group: start
  title: ''
  type: Sandbox
  url: https://www.api-football.com/demo
- group: commercial
  title: ''
  type: Pricing
  url: https://www.api-football.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.api-football.com/register
- group: start
  title: ''
  type: Login
  url: https://dashboard.api-football.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api-sports.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api-sports.io/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.api-football.com/news/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/api-sports
- group: auth
  href: https://artifacts.apis.io/api-sports/authentication/api-sports-authentication.yml
  title: ''
  type: Authentication
  url: authentication/api-sports-authentication.yml
- group: design
  href: https://artifacts.apis.io/api-sports/errors/api-sports-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/api-sports-problem-types.yml
- group: design
  href: https://artifacts.apis.io/api-sports/conventions/api-sports-conventions.yml
  title: ''
  type: Conventions
  url: conventions/api-sports-conventions.yml
- group: operate
  href: https://artifacts.apis.io/api-sports/rate-limits/api-sports-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/api-sports-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/api-sports/lifecycle/api-sports-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/api-sports-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/api-sports/changelog/api-sports-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/api-sports-changelog.yml
- group: design
  href: https://artifacts.apis.io/api-sports/components/api-sports-components.yml
  title: ''
  type: Components
  url: components/api-sports-components.yml
- group: build
  href: https://artifacts.apis.io/api-sports/packages/api-sports-packages.yml
  title: ''
  type: Packages
  url: packages/api-sports-packages.yml
- group: design
  href: https://artifacts.apis.io/api-sports/conformance/api-sports-conformance.yml
  title: ''
  type: Conformance
  url: conformance/api-sports-conformance.yml
- group: agent
  href: https://artifacts.apis.io/api-sports/llms/api-sports-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/api-sports-llms.txt
- group: other
  href: https://artifacts.apis.io/api-sports/well-known/api-sports-robots.txt
  title: ''
  type: ContentSignal
  url: well-known/api-sports-robots.txt
- group: auth
  href: https://artifacts.apis.io/api-sports/security/api-sports-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/api-sports-domain-security.yml
created: '2025-03-01'
description: API-Sports is a sports-data provider selling twelve independent read-only REST APIs — one per sport — covering football, basketball, baseball, American football (NFL and NCAA), NBA, Formula 1, ice hockey, handball, rugby, volleyball, MMA and Australian rules football. Each API returns live scores, fixtures and schedules, standings, team and player statistics, lineups, injuries, transfers, odds and multi-season historical results, and each is versioned independently with its major version carried in the hostname. A single API key works across every sport an account subscribes to, authenticated with an x-apisports-key header, and the same APIs are resold through the RapidAPI marketplace. API-Sports also ships a first-party embeddable widget library that renders games and standings with no client code.
features:
- description: Football, basketball, NBA, baseball, American football (NFL and NCAA), Formula 1, ice hockey, handball, rugby, volleyball, MMA and AFL, each a separately versioned host.
  name: Twelve sport APIs
- description: Live score updates, fixture statuses and in-play event data across the supported sports.
  name: Real-time live scores
- description: Multi-season historical results, player statistics and standings.
  name: Historical data
- description: A single x-apisports-key works for every sport API the account subscribes to; there are no scopes or per-service credentials.
  name: One key across every sport
- description: A first-party widget library renders games and standings for seven sports from data- attributes, with no client code to write.
  name: Embeddable widgets
- description: A per-day quota and a per-minute rate, each signalled by its own response header family; logo and image calls do not count against the daily quota.
  name: Two rate-limit windows
- description: The same APIs are resold through the RapidAPI marketplace under RapidAPI billing and quota.
  name: RapidAPI distribution
finops:
- has_sources: false
  method: generated
  name: API-Sports Finops
  primary_unit: request
  service_category: API
  slug: api-sports-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/api-sports.png
layout: provider
modified: '2026-09-02'
name: API-Sports
nav: Providers
network: true
overview: 'API-Sports is listed with 12 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Sports Data, Live Scores, Statistics, Football, and Basketball.


  API-Sports'' developer surface includes documentation, API reference, getting-started guide, sandbox, pricing, signup flow, engineering blog, and 20 more developer resources.'
plans:
- name: API-Sports Plans Pricing
  plan_count: 3
  slug: api-sports-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 2
  name: API-Sports Rate Limits
  slug: api-sports-rate-limits
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 32.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.66
  coverage:
    artifact_dirs: 19
    catalog_earned: 51.0
    catalog_earned_first_party: 8.0
    catalog_gap: 64.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 58.1
    discoverability: 78.6
    operational_transparency: 38.1
  previous_composite: 33.7
  provenance:
    conformance: first-party
    mcp: derived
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: API-Sports Authentication
  slug: api-sports-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: API-Sports Domain Security
  slug: api-sports-domain-security
  summary_line: TLSv1.3 · DMARC
slug: api-sports
tags:
- Sports Data
- Live Scores
- Statistics
- Football
- Basketball
- Baseball
- American Football
- Ice Hockey
- Formula 1
- Rugby
- Volleyball
- Handball
- MMA
- Real-Time
- Fixtures
- Standings
- Odds
- Sports
use_cases:
- description: Integrate live scores, odds data and historical statistics to power betting applications.
  name: Sports betting platforms
- description: Build fantasy platforms with real-time player statistics, injury data and performance metrics.
  name: Fantasy sports apps
- description: Automate sports content with live scores, match results and team standings.
  name: Sports news portals
- description: Analyse historical data, player statistics and match performance.
  name: Sports analytics
- description: Build companion apps with live scores, notifications and statistics dashboards.
  name: Mobile sports apps
- description: Drop live game and standings widgets into an existing site or CMS without writing an integration.
  name: Embedded scoreboards
website: https://api-sports.io/
---
