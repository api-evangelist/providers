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
  score: 28.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Stats Perform Agentic Access
  operation_count: 12
  slug: stats-perform-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- baseURL: https://api.stats.com/v1
  baseurl_source: declared
  description: Retrieve editorial content including news articles, previews, and recaps associated with events, teams, and players.
  name: Stats Perform Editorial API
  slug: stats-perform-editorial-api
- baseURL: https://api.stats.com/v1
  baseurl_source: declared
  description: Access event (game/match) data including live scores, box scores, play-by-play, and results across all supported sports.
  name: Stats Perform Events API
  slug: stats-perform-events-api
- baseURL: https://api.stats.com/v1
  baseurl_source: declared
  description: Access player profiles, career statistics, and game-level performance data.
  name: Stats Perform Players API
  slug: stats-perform-players-api
- baseURL: https://api.stats.com/v1
  baseurl_source: declared
  description: Access reference data including league definitions, network types, and decode tables for API response values.
  name: Stats Perform Reference Data API
  slug: stats-perform-reference-data-api
- baseURL: https://api.stats.com/v1
  baseurl_source: declared
  description: Retrieve league and conference standings with win/loss records and tiebreaker data.
  name: Stats Perform Standings API
  slug: stats-perform-standings-api
- baseURL: https://api.stats.com/v1
  baseurl_source: declared
  description: Access cumulative season statistics for teams and players across all supported sports.
  name: Stats Perform Statistics API
  slug: stats-perform-statistics-api
- baseURL: https://api.stats.com/v1
  baseurl_source: declared
  description: Retrieve team rosters, statistics, and metadata for all supported sports and leagues.
  name: Stats Perform Teams API
  slug: stats-perform-teams-api
artifact_total: 29
collections:
- collection_type: open
  name: Stats Perform STATS Editorial API
  slug: open-stats-perform-editorial-api
- collection_type: open
  name: Stats Perform STATS Editorial Events API
  slug: open-stats-perform-events-api
- collection_type: open
  name: Stats Perform STATS Editorial Players API
  slug: open-stats-perform-players-api
- collection_type: open
  name: Stats Perform STATS Editorial Reference Data API
  slug: open-stats-perform-reference-data-api
- collection_type: open
  name: Stats Perform STATS Editorial Standings API
  slug: open-stats-perform-standings-api
- collection_type: open
  name: Stats Perform STATS Editorial Statistics API
  slug: open-stats-perform-statistics-api
- collection_type: open
  name: Stats Perform STATS API
  slug: open-stats-perform-stats-api
- collection_type: open
  name: Stats Perform STATS Editorial Teams API
  slug: open-stats-perform-teams-api
common:
- group: commercial
  href: https://artifacts.apis.io/stats-perform/plans/stats-perform-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stats-perform-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stats-perform/rate-limits/stats-perform-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stats-perform-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stats-perform/finops/stats-perform-finops.yml
  title: ''
  type: FinOps
  url: finops/stats-perform-finops.yml
- group: agent
  href: https://artifacts.apis.io/stats-perform/agentic-access/stats-perform-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stats-perform-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/stats-perform/security/stats-perform-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stats-perform-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/stats-perform/authentication/stats-perform-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stats-perform-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/statsperform
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stats-perform
- group: company
  title: ''
  type: Website
  url: https://developer.stats.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.stats.com/docs/get_started
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.stats.com/docs/get_started
- group: other
  title: ''
  type: Glossary
  url: https://developer.stats.com/docs/Glossary
- group: docs
  title: ''
  type: InteractiveDocs
  url: https://developer.stats.com/io-docs
- group: docs
  href: https://artifacts.apis.io/stats-perform/json-schema/stats-perform-event-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/stats-perform-event-schema.json
- group: docs
  href: https://artifacts.apis.io/stats-perform/json-schema/stats-perform-team-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/stats-perform-team-schema.json
- group: design
  href: https://artifacts.apis.io/stats-perform/json-structure/stats-perform-event-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/stats-perform-event-structure.json
- group: design
  href: https://artifacts.apis.io/stats-perform/json-ld/stats-perform-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stats-perform-context.jsonld
- group: design
  href: https://artifacts.apis.io/stats-perform/rules/stats-perform-rules.yml
  title: ''
  type: SpectralRules
  url: rules/stats-perform-rules.yml
- group: design
  href: https://artifacts.apis.io/stats-perform/vocabulary/stats-perform-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stats-perform-vocabulary.yml
created: '2025-03-01'
description: Stats Perform is the world's leading sports data and AI-powered sports intelligence company. The STATS API provides access to a vast collection of sports data through a unified REST API, including live sports data, cumulative season data, and historical data for leagues from around the world. Data covers American Football, Baseball, Basketball, Hockey, Soccer, Golf, Tennis, and more with in-depth player and team statistics, editorial coverage, live scores, standings, schedules, and play-by-play data.
examples:
- key_count: 2
  name: Stats Perform Get Event Score Example
  slug: stats-perform-get-event-score-example
- key_count: 2
  name: Stats Perform List Teams Example
  slug: stats-perform-list-teams-example
finops:
- has_sources: false
  method: generated
  name: Stats Perform Finops
  primary_unit: request
  service_category: API
  slug: stats-perform-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stats-perform.png
json_schemas:
- name: Stats Perform Event
  property_count: 12
  slug: stats-perform-event
- name: Stats Perform Team
  property_count: 11
  slug: stats-perform-team
json_structures:
- name: Stats Perform Event Structure
  property_count: 0
  slug: stats-perform-event-structure
jsonld:
- class_count: 42
  name: Stats Perform Context
  property_count: 0
  slug: stats-perform-context
layout: provider
modified: '2026-05-19'
name: Stats Perform
nav: Providers
network: true
overview: 'Stats Perform publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Editorial API, Events API, Players API, and 4 more. Tagged areas include Sports, Sports Data, Football, Baseball, and Basketball.


  The Stats Perform catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Stats Perform''s developer surface includes authentication, documentation, getting-started guide, and 16 more developer resources.'
plans:
- name: Stats Perform Plans Pricing
  plan_count: 3
  slug: stats-perform-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: Stats Perform Rate Limits
  slug: stats-perform-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Stats Perform — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: stats-perform-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Stats Perform API Rules
  rule_count: 8
  severity_counts:
    error: 3
    hint: 2
    info: 0
    warn: 3
  slug: stats-perform-rules
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 30.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.94
  coverage:
    artifact_dirs: 20
    catalog_earned: 60.0
    catalog_earned_first_party: 0.0
    catalog_gap: 55.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 27.3
    contract_quality: 61.9
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 29.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/stats-perform/stats-perform-2026-06-20T194526.png
security:
- kind: authentication
  name: Stats Perform Authentication
  slug: stats-perform-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Stats Perform Domain Security
  slug: stats-perform-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stats-perform
tags:
- Sports
- Sports Data
- Football
- Baseball
- Basketball
- Hockey
- Soccer
- Golf
- Tennis
- Live Scores
- Statistics
- Sports Analytics
website: https://developer.stats.com/
---
