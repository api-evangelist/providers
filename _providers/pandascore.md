---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 22.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: PandaScore Agentic Access
  operation_count: 19
  slug: pandascore-agentic-access
  summary_line: 19 operations
api_count: 1
apis:
- description: Unified REST API for esports fixtures, matches, tournaments, leagues, series, teams, players, and historical statistics across all supported videogames. Bearer-token authenticated, paginated, and game
  name: PandaScore REST API
  slug: rest-api
- description: Esports betting odds and markets including pre-match and live odds, player props, BetBuilder, and Kill Maker markets across 308+ unique markets for supported titles. Delivered through the same REST su
  name: PandaScore Odds API
  slug: odds-api
- description: Real-time in-game state, frames, and event timelines streamed over WebSocket for supported esports titles. Used for live score apps, live trading, and second-screen experiences.
  name: PandaScore Live Data API
  slug: live-data-api
- baseURL: https://api.pandascore.co
  baseurl_source: declared
  description: The Changes API from PandaScore — 3 operation(s) for changes.
  name: PandaScore Changes API
  slug: pandascore-changes-api
- baseURL: https://api.pandascore.co
  baseurl_source: declared
  description: The Game - CS:GO API from PandaScore — 1 operation(s) for game - cs:go.
  name: PandaScore Game - CS:GO API
  slug: pandascore-game-cs-go-api
- baseURL: https://api.pandascore.co
  baseurl_source: declared
  description: The Game - Dota 2 API from PandaScore — 1 operation(s) for game - dota 2.
  name: PandaScore Game - Dota 2 API
  slug: pandascore-game-dota-2-api
- baseURL: https://api.pandascore.co
  baseurl_source: declared
  description: The Game - League of Legends API from PandaScore — 1 operation(s) for game - league of legends.
  name: PandaScore Game - League of Legends API
  slug: pandascore-game-league-of-legends-api
- baseURL: https://api.pandascore.co
  baseurl_source: declared
  description: The Game - Valorant API from PandaScore — 1 operation(s) for game - valorant.
  name: PandaScore Game - Valorant API
  slug: pandascore-game-valorant-api
- baseURL: https://api.pandascore.co
  baseurl_source: declared
  description: The Leagues API from PandaScore — 2 operation(s) for leagues.
  name: PandaScore Leagues API
  slug: pandascore-leagues-api
- baseURL: https://api.pandascore.co
  baseurl_source: declared
  description: The Matches API from PandaScore — 5 operation(s) for matches.
  name: PandaScore Matches API
  slug: pandascore-matches-api
- baseURL: https://api.pandascore.co
  baseurl_source: declared
  description: The Players API from PandaScore — 1 operation(s) for players.
  name: PandaScore Players API
  slug: pandascore-players-api
- baseURL: https://api.pandascore.co
  baseurl_source: declared
  description: The Series API from PandaScore — 1 operation(s) for series.
  name: PandaScore Series API
  slug: pandascore-series-api
- baseURL: https://api.pandascore.co
  baseurl_source: declared
  description: The Teams API from PandaScore — 1 operation(s) for teams.
  name: PandaScore Teams API
  slug: pandascore-teams-api
- baseURL: https://api.pandascore.co
  baseurl_source: declared
  description: The Tournaments API from PandaScore — 2 operation(s) for tournaments.
  name: PandaScore Tournaments API
  slug: pandascore-tournaments-api
artifact_total: 33
collections:
- collection_type: open
  name: PandaScore Changes API
  slug: open-pandascore-changes-api
- collection_type: open
  name: PandaScore Changes Game - CS:GO API
  slug: open-pandascore-game-cs-go-api
- collection_type: open
  name: PandaScore Changes Game - Dota 2 API
  slug: open-pandascore-game-dota-2-api
- collection_type: open
  name: PandaScore Changes Game - League of Legends API
  slug: open-pandascore-game-league-of-legends-api
- collection_type: open
  name: PandaScore Changes Game - Valorant API
  slug: open-pandascore-game-valorant-api
- collection_type: open
  name: PandaScore Changes Leagues API
  slug: open-pandascore-leagues-api
- collection_type: open
  name: PandaScore Changes Matches API
  slug: open-pandascore-matches-api
- collection_type: open
  name: PandaScore Changes Players API
  slug: open-pandascore-players-api
- collection_type: open
  name: PandaScore Changes Series API
  slug: open-pandascore-series-api
- collection_type: open
  name: PandaScore Changes Teams API
  slug: open-pandascore-teams-api
- collection_type: open
  name: PandaScore Changes Tournaments API
  slug: open-pandascore-tournaments-api
- collection_type: open
  name: PandaScore API
  slug: open-pandascore
common:
- group: other
  href: https://artifacts.apis.io/pandascore/capabilities/pandascore-capability-edges.yml
  title: PandaScore Business Capability Map
  type: CapabilityMap
  url: capabilities/pandascore-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/pandascore/plans/pandascore-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pandascore-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/pandascore/rate-limits/pandascore-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/pandascore-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/pandascore/finops/pandascore-finops.yml
  title: ''
  type: FinOps
  url: finops/pandascore-finops.yml
- group: agent
  href: https://artifacts.apis.io/pandascore/agentic-access/pandascore-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pandascore-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/pandascore/security/pandascore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pandascore-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/pandascore/authentication/pandascore-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pandascore-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://pandascore.co/
- group: start
  title: ''
  type: Portal
  url: https://app.pandascore.co/dashboard/main
- group: docs
  title: ''
  type: Documentation
  url: https://developers.pandascore.co/docs
- group: start
  title: ''
  type: Signup
  url: https://app.pandascore.co/signup
- group: company
  title: ''
  type: Blog
  url: https://pandascore.co/blog
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pandascore
- group: company
  title: ''
  type: Careers
  url: https://www.welcometothejungle.com/fr/companies/pandascore
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pandascore.co/terms-and-condition
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pandascore.co/privacy
- group: operate
  title: ''
  type: Contact
  url: mailto:sales@pandascore.co
- group: commercial
  href: https://artifacts.apis.io/pandascore/terms/pandascore-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pandascore-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pandascore/privacy/pandascore-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pandascore-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pandascore/eligibility/pandascore-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pandascore-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/pandascore/ai-preferences/pandascore-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/pandascore-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/pandascore/data-license/pandascore-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pandascore-data-license.yml
created: '2026-05-23'
description: PandaScore is a Paris-based esports data and odds provider supplying real-time fixtures, live statistics, historical data, and betting markets across 13+ esports titles including League of Legends, Counter-Strike 2, Dota 2, Valorant, Rainbow Six Siege, Overwatch, Call of Duty, Rocket League, EA Sports FC, King of Glory, Wild Rift, StarCraft, and Mobile Legends Bang Bang. The PandaScore REST API at api.pandascore.co plus WebSocket feeds power fantasy platforms, media outlets, predictive analytics, live score apps, and regulated sportsbooks.
finops:
- has_sources: false
  method: generated
  name: PandaScore Finops
  primary_unit: ''
  service_category: API
  slug: pandascore-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pandascore.png
layout: provider
modified: '2026-05-23'
name: PandaScore
nav: Providers
network: true
overview: 'PandaScore publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Changes API, Game - CS:GO API, Game - Dota 2 API, and 11 more. Tagged areas include Esports, Odds, Betting, Live Data, and Stats.


  The PandaScore catalog on APIs.io includes 1 Spectral governance ruleset.


  PandaScore''s developer surface includes authentication, developer portal, documentation, signup flow, engineering blog, and 17 more developer resources.'
plans:
- name: PandaScore Plans Pricing
  plan_count: 1
  slug: pandascore-plans-pricing
random_paper: 16
rate_limits:
- limit_count: 2
  name: PandaScore Rate Limits
  slug: pandascore-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: PandaScore API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: pandascore-rules
score:
  band: developing
  composite: 39.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 39.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.68
  coverage:
    artifact_dirs: 23
    catalog_earned: 45.5
    catalog_earned_first_party: 0.0
    catalog_gap: 69.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 13.6
    contract_quality: 51.3
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  previous_composite: 39.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/pandascore/pandascore-2026-08-17T083019.png
security:
- kind: authentication
  name: PandaScore Authentication
  slug: pandascore-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: PandaScore Domain Security
  slug: pandascore-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: pandascore
tags:
- Esports
- Odds
- Betting
- Live Data
- Stats
- Fantasy
- WebSocket
- REST
website: https://pandascore.co/
---
