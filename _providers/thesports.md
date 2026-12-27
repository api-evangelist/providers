---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 24.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: TheSports Agentic Access
  operation_count: 13
  slug: thesports-agentic-access
  summary_line: 13 operations
api_count: 1
apis:
- description: Real-time basketball data feeds including NBA, EuroLeague, and other major leagues. Covers teams, players, matches, live scores, box scores, and season statistics.
  name: TheSports Basketball API
  slug: basketball-api
- description: Tennis data feeds covering ATP, WTA, and Grand Slam tournaments. Includes player profiles, match results, live scores, rankings, and tournament brackets.
  name: TheSports Tennis API
  slug: tennis-api
- description: Esports data feeds for CS:GO, League of Legends, and other major titles. Covers teams, players, tournaments, matches, live scores, and statistics.
  name: TheSports Esports API
  slug: esports-api
- baseURL: https://api.thesports.com/v1
  baseurl_source: declared
  description: Football competition and league data
  name: TheSports Competitions API
  slug: thesports-competitions-api
- baseURL: https://api.thesports.com/v1
  baseurl_source: declared
  description: Football match fixtures, results, and live data
  name: TheSports Matches API
  slug: thesports-matches-api
- baseURL: https://api.thesports.com/v1
  baseurl_source: declared
  description: Football player profiles and statistics
  name: TheSports Players API
  slug: thesports-players-api
- baseURL: https://api.thesports.com/v1
  baseurl_source: declared
  description: League tables and competition standings
  name: TheSports Standings API
  slug: thesports-standings-api
- baseURL: https://api.thesports.com/v1
  baseurl_source: declared
  description: Match and player statistics
  name: TheSports Statistics API
  slug: thesports-statistics-api
- baseURL: https://api.thesports.com/v1
  baseurl_source: declared
  description: Football team information and statistics
  name: TheSports Teams API
  slug: thesports-teams-api
artifact_total: 38
collections:
- collection_type: open
  name: TheSports Football Competitions API
  slug: open-thesports-competitions-api
- collection_type: open
  name: TheSports Football API
  slug: open-thesports-football
- collection_type: open
  name: TheSports Football Competitions Matches API
  slug: open-thesports-matches-api
- collection_type: open
  name: TheSports Football Competitions Players API
  slug: open-thesports-players-api
- collection_type: open
  name: TheSports Football Competitions Standings API
  slug: open-thesports-standings-api
- collection_type: open
  name: TheSports Football Competitions Statistics API
  slug: open-thesports-statistics-api
- collection_type: open
  name: TheSports Football Competitions Teams API
  slug: open-thesports-teams-api
common:
- group: commercial
  href: https://artifacts.apis.io/thesports/plans/thesports-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/thesports-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/thesports/rate-limits/thesports-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/thesports-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/thesports/finops/thesports-finops.yml
  title: ''
  type: FinOps
  url: finops/thesports-finops.yml
- group: agent
  href: https://artifacts.apis.io/thesports/agentic-access/thesports-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thesports-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/thesports/security/thesports-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thesports-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/thesports/authentication/thesports-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thesports-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/thesportsapi
- group: company
  title: ''
  type: Website
  url: https://www.thesports.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.thesports.com/docs
- group: start
  title: ''
  type: Signup
  url: https://www.thesports.com/register
- group: commercial
  title: ''
  type: Pricing
  url: https://www.thesports.com/api
- group: start
  title: ''
  type: FreeTrial
  url: https://www.thesports.com/api
- group: operate
  title: ''
  type: Support
  url: https://www.thesports.com/
- group: company
  title: ''
  type: Blog
  url: https://www.thesports.com/newsroom
created: '2025-03-01'
description: TheSports provides real-time sports data feeds, live trackers, and widgets covering football, basketball, tennis, esports, and other major sports worldwide. Their API delivers live scores, match statistics, player data, standings, and comprehensive sports analytics for media, broadcasters, OTT platforms, and developers.
examples:
- key_count: 2
  name: TheSports Get Match Details Example
  slug: thesports-get-match-details-example
- key_count: 2
  name: TheSports Get Standings Example
  slug: thesports-get-standings-example
- key_count: 2
  name: TheSports List Competitions Example
  slug: thesports-list-competitions-example
finops:
- has_sources: true
  method: generated
  name: TheSports Finops
  primary_unit: ''
  service_category: Sports Data
  slug: thesports-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/thesports.png
json_schemas:
- name: CompetitionDetailsResponse
  property_count: 3
  slug: thesports-competition-details-response
- name: CompetitionListResponse
  property_count: 3
  slug: thesports-competition-list-response
- name: CountryListResponse
  property_count: 3
  slug: thesports-country-list-response
- name: Match
  property_count: 12
  slug: thesports-match
- name: MatchStatisticsResponse
  property_count: 3
  slug: thesports-match-statistics-response
- name: PlayerDetailsResponse
  property_count: 3
  slug: thesports-player-details-response
- name: PlayerListResponse
  property_count: 3
  slug: thesports-player-list-response
- name: StandingsResponse
  property_count: 3
  slug: thesports-standings-response
- name: Team
  property_count: 8
  slug: thesports-team
json_structures:
- name: TheSports Match Structure
  property_count: 0
  slug: thesports-match-structure
jsonld:
- class_count: 27
  name: Thesports Context
  property_count: 0
  slug: thesports-context
layout: provider
modified: '2026-05-19'
name: TheSports
nav: Providers
network: true
overview: 'TheSports publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Competitions API, Matches API, Players API, and 6 more. Tagged areas include Sports, Football, Basketball, Tennis, and Esports.


  The TheSports catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  TheSports'' developer surface includes authentication, documentation, signup flow, pricing, support, engineering blog, and 8 more developer resources.'
plans:
- name: TheSports Plans Pricing
  plan_count: 1
  slug: thesports-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 1
  name: TheSports Rate Limits
  slug: thesports-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: TheSports — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: thesports-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 47
  extends:
  - spectral:oas
  name: TheSports API Rules
  rule_count: 6
  severity_counts:
    error: 2
    hint: 0
    info: 0
    warn: 4
  slug: thesports-rules
score:
  band: thin
  composite: 35.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    base: 35.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.4
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.5
    catalog_earned_first_party: 0.0
    catalog_gap: 52.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 13.6
    contract_quality: 66.7
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 4.8
  previous_composite: 35.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/thesports/thesports-2026-06-20T195259.png
security:
- kind: authentication
  name: TheSports Authentication
  slug: thesports-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: TheSports Domain Security
  slug: thesports-domain-security
  summary_line: TLSv1.3 · DMARC
slug: thesports
tags:
- Sports
- Football
- Basketball
- Tennis
- Esports
- Data
- Real-Time
website: https://www.thesports.com/
---
