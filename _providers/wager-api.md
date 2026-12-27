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
    error_semantics: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Wager API Agentic Access
  operation_count: 9
  slug: wager-api-agentic-access
  summary_line: 9 operations
api_count: 1
apis:
- baseURL: https://api.wagerapi.com
  baseurl_source: declared
  description: Season and championship futures markets
  name: Wager API Futures API
  slug: wager-api-futures-api
- baseURL: https://api.wagerapi.com
  baseurl_source: declared
  description: Game schedules, results, and team information
  name: Wager API Games API
  slug: wager-api-games-api
- baseURL: https://api.wagerapi.com
  baseurl_source: declared
  description: Real-time game odds including spreads, moneylines, and totals
  name: Wager API Odds API
  slug: wager-api-odds-api
- baseURL: https://api.wagerapi.com
  baseurl_source: declared
  description: Player statistics, projections, and injury information
  name: Wager API Players API
  slug: wager-api-players-api
- baseURL: https://api.wagerapi.com
  baseurl_source: declared
  description: Player proposition odds
  name: Wager API Props API
  slug: wager-api-props-api
artifact_total: 24
collections:
- collection_type: open
  name: Wager Futures API
  slug: open-wager-api-futures-api
- collection_type: open
  name: Wager Futures Games API
  slug: open-wager-api-games-api
- collection_type: open
  name: Wager Futures Odds API
  slug: open-wager-api-odds-api
- collection_type: open
  name: Wager Futures Players API
  slug: open-wager-api-players-api
- collection_type: open
  name: Wager Futures Props API
  slug: open-wager-api-props-api
- collection_type: open
  name: Wager API
  slug: open-wager-api
common:
- group: commercial
  href: https://artifacts.apis.io/wager-api/plans/wager-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wager-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/wager-api/rate-limits/wager-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wager-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/wager-api/finops/wager-api-finops.yml
  title: ''
  type: FinOps
  url: finops/wager-api-finops.yml
- group: agent
  href: https://artifacts.apis.io/wager-api/agentic-access/wager-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/wager-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/wager-api/security/wager-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wager-api-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/wager-api/authentication/wager-api-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wager-api-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://wagerapi.com/
- group: operate
  title: ''
  type: Contact
  url: https://wagerapi.com/#contact
created: '2025-02-08'
description: Wager API is a modern sports betting data platform that enables developers to build sports betting applications, bots, and predictive models with a single API. The platform provides real-time sports odds including spreads, moneylines, totals, player props, and futures markets across NFL, NCAA, NBA, MLB, NHL, soccer, tennis, and golf. Wager API also delivers player statistics, projections, fantasy data, injury reports, lineup updates, game schedules, and depth charts, making it a comprehensive data source for sports betting and fantasy sports applications.
examples:
- key_count: 2
  name: Wager API Get Game Odds Example
  slug: wager-api-get-game-odds-example
- key_count: 2
  name: Wager API Get Player Props Example
  slug: wager-api-get-player-props-example
finops:
- has_sources: false
  method: generated
  name: Wager API Finops
  primary_unit: request
  service_category: API
  slug: wager-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/wager-api.png
json_schemas:
- name: Wager API Game Odds
  property_count: 8
  slug: wager-api-game-odds
json_structures:
- name: Wager API Game Odds Structure
  property_count: 0
  slug: wager-api-game-odds-structure
jsonld:
- class_count: 34
  name: Wager Api Context
  property_count: 4
  slug: wager-api-context
layout: provider
modified: '2026-05-19'
name: Wager API
nav: Providers
network: true
overview: 'Wager API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Futures API, Games API, Odds API, and 2 more. Tagged areas include Sports Betting, Sports Odds, Fantasy Sports, Sports Data, and NFL.


  The Wager API catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Wager API''s developer surface includes authentication and 7 more developer resources.'
plans:
- name: Wager API Plans Pricing
  plan_count: 3
  slug: wager-api-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 5
  name: Wager API Rate Limits
  slug: wager-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Wager API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: wager-api-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Wager API API Rules
  rule_count: 8
  severity_counts:
    error: 4
    hint: 0
    info: 0
    warn: 4
  slug: wager-api-rules
score:
  band: thin
  composite: 30.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 15.1
      score: 11.3
      weight: 0.15
    base: 30.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.08
  coverage:
    artifact_dirs: 18
    catalog_earned: 60.9
    catalog_earned_first_party: 0.0
    catalog_gap: 54.1
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 64.1
    developer_ergonomics: 20.9
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 30.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 5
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
screenshot: https://apis.io/screenshots/wager-api/wager-api-2026-06-20T201159.png
security:
- kind: authentication
  name: Wager API Authentication
  slug: wager-api-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Wager API Domain Security
  slug: wager-api-domain-security
  summary_line: TLSv1.3 · HSTS
slug: wager-api
tags:
- Sports Betting
- Sports Odds
- Fantasy Sports
- Sports Data
- NFL
- NBA
- MLB
- NHL
- NCAA
website: https://wagerapi.com/
---
