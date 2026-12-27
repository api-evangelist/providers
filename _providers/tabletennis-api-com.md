---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Table Tennis API API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-16); not the provider's own document.
  name: Table Tennis API API
  slug: tabletennis-api-com-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/tabletennis-api-com/plans/tabletennis-api-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tabletennis-api-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tabletennis-api-com/rules/tabletennis-api-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tabletennis-api-com-rules.yml
- group: design
  href: https://artifacts.apis.io/tabletennis-api-com/json-ld/tabletennis-api-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tabletennis-api-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/tabletennis-api-com/vocabulary/tabletennis-api-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tabletennis-api-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/tabletennis-api-com/data-model/tabletennis-api-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tabletennis-api-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/tabletennis-api-com/conformance/tabletennis-api-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tabletennis-api-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/tabletennis-api-com/hosts/tabletennis-api-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tabletennis-api-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/tabletennis-api-com/security/tabletennis-api-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tabletennis-api-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tabletennis-api.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tabletennis-api.com/api-documentation/
coverage:
  checked: '2026-12-16'
  detail: Documentation provides only illustrative examples and placeholders without a real OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://tabletennis-api.com/api-documentation/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Table Tennis API provides real-time data for table tennis enthusiasts and developers, offering live scores, point‑by‑point match details, fixtures, results, player rankings, profiles, and comprehensive statistics. The service supports both REST and WebSocket APIs, enabling integration of live match feeds, historical data, head‑to‑head comparisons, and tournament information into applications, websites, and analytics platforms.
json_schemas:
- name: GetV1TableTennisMatchesMatchidEventsResponse
  property_count: 8
  slug: tabletennis-api-com-get-v1-table-tennis-matches-matchid-events-response
- name: GetV1TableTennisMatchesResponse
  property_count: 8
  slug: tabletennis-api-com-get-v1-table-tennis-matches-response
- name: GetV1TableTennisPlayersPlayeridRankingsResponse
  property_count: 3
  slug: tabletennis-api-com-get-v1-table-tennis-players-playerid-rankings-response
- name: GetV1TableTennisPlayersPlayeridStatisticsResponse
  property_count: 29
  slug: tabletennis-api-com-get-v1-table-tennis-players-playerid-statistics-response
- name: GetV1TableTennisPlayersResponse
  property_count: 5
  slug: tabletennis-api-com-get-v1-table-tennis-players-response
- name: GetV1TableTennisTournamentsResponse
  property_count: 6
  slug: tabletennis-api-com-get-v1-table-tennis-tournaments-response
jsonld:
- class_count: 11
  name: Tabletennis Api Com Context
  property_count: 68
  slug: tabletennis-api-com-context
layout: provider
modified: '2026-12-16'
name: Table Tennis API
nav: Providers
network: true
overview: 'Table Tennis API is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sports, Data, Real-Time, and Statistics.


  The Table Tennis API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Table Tennis API''s developer surface includes documentation and 9 more developer resources.'
plans:
- name: Table Tennis API Plans Pricing
  plan_count: 10
  slug: tabletennis-api-com-plans-pricing
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Table Tennis API API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: tabletennis-api-com-rules
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.37
      facet: regulatory
      mean: 15.1
      score: 6.0
      weight: 0.15
    base: 21.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.45
  coverage:
    artifact_dirs: 15
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 9.3
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Table Tennis API Domain Security
  slug: tabletennis-api-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tabletennis-api-com
tags:
- Company
- Sports
- Data
- Real-Time
- Statistics
website: https://tabletennis-api.com/
---
