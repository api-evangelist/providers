---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SportWizzard Agentic Access
  operation_count: 29
  slug: sportwizzard-com-agentic-access
  summary_line: 29 operations
api_count: 1
apis:
- baseURL: https://api.sportwizzard.com
  baseurl_source: declared
  description: Your plan, rate limit, and usage.
  name: SportWizzard Account API
  slug: sportwizzard-com-account-api
- baseURL: https://api.sportwizzard.com
  baseurl_source: declared
  description: Computed signals. Verify before you act on one.
  name: SportWizzard Edges & Arbitrage API
  slug: sportwizzard-com-edges-arbitrage-api
- baseURL: https://api.sportwizzard.com
  baseurl_source: declared
  description: 'Games and matches: the spine everything keys off.'
  name: SportWizzard Events API
  slug: sportwizzard-com-events-api
- baseURL: https://api.sportwizzard.com
  baseurl_source: declared
  description: Point-in-time odds and settled arbitrage for backtesting.
  name: SportWizzard Historical API
  slug: sportwizzard-com-historical-api
- baseURL: https://api.sportwizzard.com
  baseurl_source: declared
  description: The flat, normalized odds feed and its delta sync.
  name: SportWizzard Odds API
  slug: sportwizzard-com-odds-api
- baseURL: https://api.sportwizzard.com
  baseurl_source: declared
  description: Canonical player and competitor records and IDs.
  name: SportWizzard Players & Competitors API
  slug: sportwizzard-com-players-competitors-api
- baseURL: https://api.sportwizzard.com
  baseurl_source: declared
  description: 'Free catalog data: competitions, seasons, sportsbooks, markets, status.'
  name: SportWizzard Reference API
  slug: sportwizzard-com-reference-api
- baseURL: https://api.sportwizzard.com
  baseurl_source: declared
  description: The whole live board in one pull, with optional price history.
  name: SportWizzard Snapshot API
  slug: sportwizzard-com-snapshot-api
- baseURL: https://api.sportwizzard.com
  baseurl_source: declared
  description: Box scores for players and competitors.
  name: SportWizzard Stats API
  slug: sportwizzard-com-stats-api
artifact_total: 21
common:
- group: other
  href: https://artifacts.apis.io/sportwizzard-com/capabilities/sportwizzard-com-capability-edges.yml
  title: SportWizzard Business Capability Map
  type: CapabilityMap
  url: capabilities/sportwizzard-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sportwizzard-com/agentic-access/sportwizzard-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sportwizzard-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/sportwizzard-com/plans/sportwizzard-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sportwizzard-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sportwizzard-com/rules/sportwizzard-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sportwizzard-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sportwizzard-com/json-ld/sportwizzard-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sportwizzard-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sportwizzard-com/vocabulary/sportwizzard-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sportwizzard-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sportwizzard-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sportwizzard-com/data-model/sportwizzard-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sportwizzard-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/sportwizzard-com/conventions/sportwizzard-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sportwizzard-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sportwizzard-com/authentication/sportwizzard-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sportwizzard-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/sportwizzard-com/errors/sportwizzard-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sportwizzard-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sportwizzard-com/conformance/sportwizzard-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sportwizzard-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sportwizzard-com/llms/sportwizzard-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sportwizzard-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/sportwizzard-com/well-known/sportwizzard-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sportwizzard-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sportwizzard-com/hosts/sportwizzard-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sportwizzard-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sportwizzard-com/vendors/sportwizzard-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sportwizzard-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/sportwizzard-com/packages/sportwizzard-com-packages.yml
  title: ''
  type: SDKs
  url: packages/sportwizzard-com-packages.yml
- group: build
  href: https://artifacts.apis.io/sportwizzard-com/packages/sportwizzard-com-packages.yml
  title: ''
  type: Packages
  url: packages/sportwizzard-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sportwizzard.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sportwizzard.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sportwizzard.com/pricing
- group: start
  title: ''
  type: Login
  url: https://sportwizzard.com/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://sportwizzard.com/guides/line-shopping-methodology
- group: start
  title: ''
  type: GettingStarted
  url: https://sportwizzard.com/developers
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.sportwizzard.com`
- group: docs
  title: ''
  type: APIReference
  url: https://sportwizzard.com/developers/reference
- group: auth
  href: https://artifacts.apis.io/sportwizzard-com/security/sportwizzard-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sportwizzard-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sportwizzard.com/
created: '2026-11-25'
description: SportWizzard provides a platform for daily fantasy sports (DFS) line shopping, arbitrage, and market data via a REST API. It aggregates odds, player statistics, and historical pricing from multiple sportsbooks and DFS sources, offering real-time data for developers to build betting tools, AI agents, and analytics. The service includes endpoints for events, odds, stats, and context, with pagination and free API key access for testing.
json_schemas:
- name: ApiResponseCompetitorDto
  property_count: 4
  slug: sportwizzard-com-api-response-competitor-dto
- name: ApiResponseCompetitorStatRow
  property_count: 4
  slug: sportwizzard-com-api-response-competitor-stat-row
- name: ApiResponseEventDetailDto
  property_count: 4
  slug: sportwizzard-com-api-response-event-detail-dto
- name: ApiResponseEventStatsDto
  property_count: 4
  slug: sportwizzard-com-api-response-event-stats-dto
- name: ApiResponseHistoricalOddsRow
  property_count: 4
  slug: sportwizzard-com-api-response-historical-odds-row
- name: ApiResponsePlayerStatRow
  property_count: 4
  slug: sportwizzard-com-api-response-player-stat-row
jsonld:
- class_count: 49
  name: Sportwizzard Com Context
  property_count: 134
  slug: sportwizzard-com-context
layout: provider
modified: '2026-11-25'
name: SportWizzard
nav: Providers
network: true
overview: 'SportWizzard publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Account API, Edges & Arbitrage API, Events API, and 6 more. Tagged areas include Company, Sports, Betting, Data, and DFS.


  The SportWizzard catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SportWizzard''s developer surface includes authentication, pricing, documentation, getting-started guide, API reference, and 23 more developer resources.'
plans:
- name: SportWizzard Plans Pricing
  plan_count: 4
  slug: sportwizzard-com-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: SportWizzard API Rules
  rule_count: 61
  severity_counts:
    error: 53
    hint: 0
    info: 3
    warn: 5
  slug: sportwizzard-com-rules
score:
  band: developing
  composite: 51.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 51.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.66
  coverage:
    artifact_dirs: 24
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 70.8
    developer_ergonomics: 57.4
    discoverability: 69.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    mcp: unknown
    skills: unknown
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: SportWizzard Authentication
  slug: sportwizzard-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SportWizzard Domain Security
  slug: sportwizzard-com-domain-security
  summary_line: TLSv1.3
slug: sportwizzard-com
tags:
- Company
- Sports
- Betting
- Data
- DFS
website: https://sportwizzard.com/
---
