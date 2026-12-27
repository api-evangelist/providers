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
api_count: 1
apis:
- description: API-Football provides comprehensive football data including leagues, fixtures, standings, events, line-ups, players, pre-match odds, live odds, and historical statistics for 1,200+ leagues and cups wo
  name: API-Football
  slug: api-football
artifact_total: 21
common:
- group: auth
  href: https://artifacts.apis.io/api-football/security/api-football-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/api-football-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/api-football/authentication/api-football-authentication.yml
  title: ''
  type: Authentication
  url: authentication/api-football-authentication.yml
- group: design
  href: https://artifacts.apis.io/api-football/conventions/api-football-conventions.yml
  title: ''
  type: Conventions
  url: conventions/api-football-conventions.yml
- group: design
  href: https://artifacts.apis.io/api-football/errors/api-football-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/api-football-problem-types.yml
- group: operate
  href: https://artifacts.apis.io/api-football/rate-limits/api-football-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/api-football-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/api-football/plans/api-football-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/api-football-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/api-football/packages/api-football-packages.yml
  title: ''
  type: Packages
  url: packages/api-football-packages.yml
- group: design
  href: https://artifacts.apis.io/api-football/components/api-football-components.yml
  title: ''
  type: Components
  url: components/api-football-components.yml
- group: design
  href: https://artifacts.apis.io/api-football/lifecycle/api-football-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/api-football-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/api-football/conformance/api-football-conformance.yml
  title: ''
  type: Conformance
  url: conformance/api-football-conformance.yml
- group: agent
  href: https://artifacts.apis.io/api-football/llms/api-football-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/api-football-llms.txt
- group: commercial
  href: https://artifacts.apis.io/api-football/finops/api-football-finops.yml
  title: ''
  type: FinOps
  url: finops/api-football-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.api-football.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.api-football.com/documentation-v3
- group: company
  title: ''
  type: Blog
  url: https://www.api-football.com/news/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.api-football.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.api-football.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://www.api-football.com/documentation-v3
- group: commercial
  title: ''
  type: Pricing
  url: https://www.api-football.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://dashboard.api-football.com/register
- group: start
  title: ''
  type: Login
  url: https://dashboard.api-football.com/login
- group: operate
  title: ''
  type: Support
  url: https://www.api-football.com/contact
created: '2025-03-01'
description: API-Football is a RESTful API providing comprehensive football (soccer) data covering 1,200+ leagues and cups worldwide. Operated by API-Sports, the platform delivers live scores, fixtures, standings, events, line-ups, player statistics, pre-match odds, and historical data. The API supports 9+ sports total including soccer, Formula 1, basketball, baseball, hockey, rugby, volleyball, and handball. Data is returned in JSON format and updates every 15 seconds during live matches.
features:
- description: Comprehensive coverage of over 1,200 football leagues and cups worldwide including major leagues, cups, and international competitions.
  name: 1200+ Leagues and Cups
- description: Real-time match data updated every 15 seconds during live matches, including scores, events, and match statistics.
  name: Live Scores
- description: Complete fixture schedules and match results including past, present, and upcoming matches with full event details.
  name: Fixtures and Results
- description: League standings and tables for all supported competitions with points, wins, draws, losses, and goal difference.
  name: Standings
- description: Individual player statistics including goals, assists, cards, appearances, and detailed performance metrics.
  name: Player Statistics
- description: Pre-match betting odds and live odds from major bookmakers available in all pricing tiers.
  name: Pre-Match and Live Odds
- description: Multiple years of historical match data available for statistical analysis, fantasy football, and predictive modeling.
  name: Historical Data
- description: Beyond football/soccer, API-Sports covers Formula 1, basketball, baseball, hockey, rugby, volleyball, and handball.
  name: Multi-Sport Coverage
finops:
- has_sources: false
  method: generated
  name: API Football Finops
  primary_unit: request
  service_category: API
  slug: api-football-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/api-football.png
integrations:
- description: API-Football is available on the RapidAPI hub enabling discovery and access through the RapidAPI marketplace.
  name: RapidAPI
- description: Subscriptions managed via Stripe or PayPal with no auto-renewal and prepaid plan options.
  name: Stripe and PayPal
layout: provider
modified: '2026-09-02'
name: API Football
nav: Providers
network: true
overview: 'API Football is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Sports, Football, Soccer, Live Scores, and Statistics.


  API Football''s developer surface includes authentication, API reference, engineering blog, documentation, pricing, signup flow, support, and 15 more developer resources.'
plans:
- name: API Football Plans Pricing
  plan_count: 4
  slug: api-football-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 5
  name: API Football Rate Limits
  slug: api-football-rate-limits
score:
  band: thin
  composite: 34.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 34.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.86
  coverage:
    artifact_dirs: 18
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 66.1
    operational_transparency: 28.6
  previous_composite: 34.9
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
  name: API Football Authentication
  slug: api-football-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: API Football Domain Security
  slug: api-football-domain-security
  summary_line: TLSv1.3 · DMARC
slug: api-football
tags:
- Sports
- Football
- Soccer
- Live Scores
- Statistics
use_cases:
- description: Build mobile and web apps displaying live scores, fixtures, standings, and player statistics for football fans.
  name: Sports Applications
- description: Power fantasy football platforms with player statistics, injury updates, match results, and historical performance data.
  name: Fantasy Football Platforms
- description: Integrate pre-match odds, live odds, and real-time match events into sports betting and prediction platforms.
  name: Sports Betting
- description: Analyze historical match data, player performance, and team statistics for sports analytics and scouting platforms.
  name: Sports Analytics
- description: Embed live score widgets and statistics panels into websites using API-Football's data and widget integrations.
  name: Widgets and Embeds
website: https://www.api-football.com/
---
