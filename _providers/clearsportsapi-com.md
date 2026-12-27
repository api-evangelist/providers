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
    operation_distinctiveness: distinct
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: ClearSports provides a self‑serve REST API delivering normalized sports data including NFL odds, injuries, schedules, and statistics. Documentation is at https://www.clearsportsapi.com/docs.
  name: ClearSports API
  slug: clearsports
- baseURL: https://api.clearsportsapi.com
  baseurl_source: declared
  description: 'ClearSports API as documented publicly: 16 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: ClearSports API
  slug: clearsportsapi-com-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/clearsportsapi-com/capabilities/clearsportsapi-com-capability-edges.yml
  title: ClearSports Business Capability Map
  type: CapabilityMap
  url: capabilities/clearsportsapi-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/clearsportsapi-com/rules/clearsportsapi-com-rules.yml
  title: ''
  type: Spectral
  url: rules/clearsportsapi-com-rules.yml
- group: design
  href: https://artifacts.apis.io/clearsportsapi-com/json-ld/clearsportsapi-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/clearsportsapi-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/clearsportsapi-com/vocabulary/clearsportsapi-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/clearsportsapi-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/clearsportsapi-com/data-model/clearsportsapi-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/clearsportsapi-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/clearsportsapi-com/conventions/clearsportsapi-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clearsportsapi-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/clearsportsapi-com/authentication/clearsportsapi-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clearsportsapi-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/clearsportsapi-com/conformance/clearsportsapi-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clearsportsapi-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clearsportsapi-com/llms/clearsportsapi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clearsportsapi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/clearsportsapi-com/hosts/clearsportsapi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/clearsportsapi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/clearsportsapi-com/vendors/clearsportsapi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/clearsportsapi-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.clearsportsapi.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.clearsportsapi.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.clearsportsapi.com/news
- group: auth
  href: https://artifacts.apis.io/clearsportsapi-com/security/clearsportsapi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clearsportsapi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clearsportsapi.com
- group: docs
  title: ''
  type: Documentation
  url: https://clearsportsapi.com/docs
coverage:
  checked: '2026-11-13'
  detail: Documentation is HTML with a JavaScript playground and no machine‑readable OpenAPI/AsyncAPI spec.
  evidence:
  - status: 200
    url: https://www.clearsportsapi.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-12'
description: ClearSports provides a self‑serve REST API delivering normalized sports data for developers. It offers real‑time NFL odds, injuries, schedules, and statistics, plus comprehensive coverage of NBA, NHL, MLB, and global soccer. Pricing starts at $9 for 1,000 calls, with higher tiers for larger volumes. The platform emphasizes quick onboarding, extensive documentation, and reliable data for betting models, fantasy sports apps, and content sites.
image: https://clearsportsapi.com/opengraph-image?8aa99dd1c4b56674
json_schemas:
- name: GetApiV1LeagueGameOddsResponse
  property_count: 2
  slug: clearsportsapi-com-get-api-v1-league-game-odds-response
- name: GetApiV1LeagueGamesResponse
  property_count: 2
  slug: clearsportsapi-com-get-api-v1-league-games-response
- name: GetApiV1LeaguePlayerStatsResponse
  property_count: 2
  slug: clearsportsapi-com-get-api-v1-league-player-stats-response
- name: GetApiV1LeagueTeamStatsResponse
  property_count: 2
  slug: clearsportsapi-com-get-api-v1-league-team-stats-response
- name: GetApiV1LeagueTeamsResponse
  property_count: 2
  slug: clearsportsapi-com-get-api-v1-league-teams-response
- name: GetApiV1LeagueTeamsTeamidResponse
  property_count: 1
  slug: clearsportsapi-com-get-api-v1-league-teams-teamid-response
jsonld:
- class_count: 6
  name: Clearsportsapi Com Context
  property_count: 5
  slug: clearsportsapi-com-context
layout: provider
modified: '2026-11-12'
name: ClearSports
nav: Providers
network: true
overview: 'ClearSports is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Sports, Data, Betting, and Odds.


  The ClearSports catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ClearSports'' developer surface includes authentication, documentation, and 15 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: ClearSports API Rules
  rule_count: 45
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 1
  slug: clearsportsapi-com-rules
score:
  band: emerging
  composite: 24.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 23.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.05
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 26.7
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ClearSports Authentication
  slug: clearsportsapi-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ClearSports Domain Security
  slug: clearsportsapi-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: clearsportsapi-com
tags:
- Sports
- Data
- Betting
- Odds
website: https://clearsportsapi.com
---
