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
  name: Statorium Agentic Access
  operation_count: 22
  slug: statorium-agentic-access
  summary_line: 22 operations
api_count: 3
apis:
- baseURL: https://api.statorium.com/api/v1
  baseurl_source: declared
  description: Access NFL game data including live scores, results, and schedules.
  name: Statorium Games API
  slug: statorium-games-api
- baseURL: https://api.statorium.com/api/v1
  baseurl_source: declared
  description: Access basketball league listings and metadata.
  name: Statorium Leagues API
  slug: statorium-leagues-api
- baseURL: https://api.statorium.com/api/v1
  baseurl_source: declared
  description: Access match data including live scores, results, schedules, lineups, and head-to-head information.
  name: Statorium Matches API
  slug: statorium-matches-api
- baseURL: https://api.statorium.com/api/v1
  baseurl_source: declared
  description: Access daily news feeds for NFL players and teams.
  name: Statorium News API
  slug: statorium-news-api
- baseURL: https://api.statorium.com/api/v1
  baseurl_source: declared
  description: Access NFL player profiles, news, and statistics.
  name: Statorium Players API
  slug: statorium-players-api
- baseURL: https://api.statorium.com/api/v1
  baseurl_source: declared
  description: Retrieve season information, current and historical seasons for specific leagues.
  name: Statorium Seasons API
  slug: statorium-seasons-api
- baseURL: https://api.statorium.com/api/v1
  baseurl_source: declared
  description: Retrieve AFC and NFC standings.
  name: Statorium Standings API
  slug: statorium-standings-api
- baseURL: https://api.statorium.com/api/v1
  baseurl_source: declared
  description: Retrieve NFL team information, rosters, and statistics.
  name: Statorium Teams API
  slug: statorium-teams-api
artifact_total: 36
collections:
- collection_type: open
  name: Statorium American Football API
  slug: open-statorium-american-football-api
- collection_type: open
  name: Statorium Basketball API
  slug: open-statorium-basketball-api
- collection_type: open
  name: Statorium Football API
  slug: open-statorium-football-api
- collection_type: open
  name: Statorium American Football Games API
  slug: open-statorium-games-api
- collection_type: open
  name: Statorium American Football Games Leagues API
  slug: open-statorium-leagues-api
- collection_type: open
  name: Statorium American Football Games Matches API
  slug: open-statorium-matches-api
- collection_type: open
  name: Statorium American Football Games News API
  slug: open-statorium-news-api
- collection_type: open
  name: Statorium American Football Games Players API
  slug: open-statorium-players-api
- collection_type: open
  name: Statorium American Football Games Seasons API
  slug: open-statorium-seasons-api
- collection_type: open
  name: Statorium American Football Games Standings API
  slug: open-statorium-standings-api
- collection_type: open
  name: Statorium American Football Games Teams API
  slug: open-statorium-teams-api
common:
- group: commercial
  href: https://artifacts.apis.io/statorium/plans/statorium-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/statorium-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/statorium/rate-limits/statorium-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/statorium-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/statorium/finops/statorium-finops.yml
  title: ''
  type: FinOps
  url: finops/statorium-finops.yml
- group: agent
  href: https://artifacts.apis.io/statorium/agentic-access/statorium-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/statorium-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/statorium/security/statorium-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/statorium-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/statorium/authentication/statorium-authentication.yml
  title: ''
  type: Authentication
  url: authentication/statorium-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/statorium2
- group: company
  title: ''
  type: Website
  url: https://statorium.com/
- group: docs
  title: ''
  type: Documentation
  url: https://statorium.com/stats-api-documentation
- group: commercial
  title: ''
  type: Pricing
  url: https://statorium.com/
- group: docs
  href: https://artifacts.apis.io/statorium/json-schema/statorium-match-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/statorium-match-schema.json
- group: docs
  href: https://artifacts.apis.io/statorium/json-schema/statorium-team-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/statorium-team-schema.json
- group: docs
  href: https://artifacts.apis.io/statorium/json-schema/statorium-player-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/statorium-player-schema.json
- group: design
  href: https://artifacts.apis.io/statorium/json-structure/statorium-match-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/statorium-match-structure.json
- group: design
  href: https://artifacts.apis.io/statorium/json-structure/statorium-team-structure.json
  title: ''
  type: JSONStructure
  url: json-structure/statorium-team-structure.json
- group: design
  href: https://artifacts.apis.io/statorium/json-ld/statorium-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/statorium-context.jsonld
- group: design
  href: https://artifacts.apis.io/statorium/rules/statorium-rules.yml
  title: ''
  type: SpectralRules
  url: rules/statorium-rules.yml
- group: design
  href: https://artifacts.apis.io/statorium/vocabulary/statorium-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/statorium-vocabulary.yml
created: '2025-03-01'
description: Statorium is a sports data API provider delivering live scores, statistics, schedules, standings, and news across 6+ sports including Soccer, American Football, Basketball, Hockey, Volleyball, and Handball. The API provides JSON-format responses covering over 200 football leagues, NBA, NFL, and other major competitions with full coverage of live data, historical data, player stats, team stats, lineups, and predictions.
examples:
- key_count: 2
  name: Statorium Get Match Example
  slug: statorium-get-match-example
- key_count: 2
  name: Statorium Get Standings Example
  slug: statorium-get-standings-example
- key_count: 2
  name: Statorium List Leagues Example
  slug: statorium-list-leagues-example
finops:
- has_sources: true
  method: generated
  name: Statorium Finops
  primary_unit: ''
  service_category: Sports Data
  slug: statorium-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/statorium.png
json_schemas:
- name: Statorium Match
  property_count: 12
  slug: statorium-match
- name: Statorium Player
  property_count: 10
  slug: statorium-player
- name: Statorium Team
  property_count: 10
  slug: statorium-team
json_structures:
- name: Statorium Match Structure
  property_count: 0
  slug: statorium-match-structure
- name: Statorium Team Structure
  property_count: 0
  slug: statorium-team-structure
jsonld:
- class_count: 37
  name: Statorium Context
  property_count: 0
  slug: statorium-context
layout: provider
modified: '2026-05-19'
name: Statorium
nav: Providers
network: true
overview: 'Statorium publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Games API, Leagues API, Matches API, and 5 more. Tagged areas include Sports, Sports Data, Football, Soccer, and Basketball.


  The Statorium catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Statorium''s developer surface includes authentication, documentation, pricing, and 15 more developer resources.'
plans:
- name: Statorium Plans Pricing
  plan_count: 1
  slug: statorium-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 1
  name: Statorium Rate Limits
  slug: statorium-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Statorium — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: statorium-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Statorium API Rules
  rule_count: 8
  severity_counts:
    error: 2
    hint: 2
    info: 0
    warn: 4
  slug: statorium-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.74
      facet: regulatory
      mean: 15.1
      score: 10.2
      weight: 0.15
    base: 33.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.72
  coverage:
    artifact_dirs: 17
    catalog_earned: 61.0
    catalog_earned_first_party: 0.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 27.3
    contract_quality: 62.7
    developer_ergonomics: 20.9
    discoverability: 71.4
    operational_transparency: 4.8
  previous_composite: 32.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/statorium/statorium-2026-06-20T194526.png
security:
- kind: authentication
  name: Statorium Authentication
  slug: statorium-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Statorium Domain Security
  slug: statorium-domain-security
  summary_line: TLSv1.3
slug: statorium
tags:
- Sports
- Sports Data
- Football
- Soccer
- Basketball
- American Football
- Live Scores
- Statistics
website: https://statorium.com/
---
