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
  band: agent-native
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: OddsGrid Agentic Access
  operation_count: 27
  slug: oddsgrid-dev-agentic-access
  summary_line: 27 operations
api_count: 1
apis:
- baseURL: https://api.oddsgrid.dev
  baseurl_source: declared
  description: Plan and usage of your key.
  name: OddsGrid Account API
  slug: oddsgrid-dev-account-api
- baseURL: https://api.oddsgrid.dev
  baseurl_source: declared
  description: Sports, leagues and fixtures. All plans.
  name: OddsGrid Core API
  slug: oddsgrid-dev-core-api
- baseURL: https://api.oddsgrid.dev
  baseurl_source: declared
  description: Results, statistics, lineups, tables, players. Odds + Stats plan.
  name: OddsGrid Football database API
  slug: oddsgrid-dev-football-database-api
- baseURL: https://api.oddsgrid.dev
  baseurl_source: declared
  description: Odds history of several bookmakers and best-price comparison. Odds + Stats plan.
  name: OddsGrid Multi-bookmaker odds API
  slug: oddsgrid-dev-multi-bookmaker-odds-api
- baseURL: https://api.oddsgrid.dev
  baseurl_source: declared
  description: Pre-match and live odds. All plans.
  name: OddsGrid Odds API
  slug: oddsgrid-dev-odds-api
- baseURL: https://api.oddsgrid.dev
  baseurl_source: declared
  description: Closing odds, price history and the permanent archive. Paid plans.
  name: OddsGrid Odds history API
  slug: oddsgrid-dev-odds-history-api
- baseURL: https://api.oddsgrid.dev
  baseurl_source: declared
  description: No API key needed.
  name: OddsGrid Public API
  slug: oddsgrid-dev-public-api
- baseURL: https://api.oddsgrid.dev
  baseurl_source: declared
  description: Computed match statistics. Odds + Stats plan.
  name: OddsGrid Statistics API
  slug: oddsgrid-dev-statistics-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/oddsgrid-dev/agentic-access/oddsgrid-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/oddsgrid-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/oddsgrid-dev/rules/oddsgrid-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/oddsgrid-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/oddsgrid-dev/json-ld/oddsgrid-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/oddsgrid-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/oddsgrid-dev/vocabulary/oddsgrid-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/oddsgrid-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/oddsgrid-dev/data-model/oddsgrid-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/oddsgrid-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/oddsgrid-dev/errors/oddsgrid-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/oddsgrid-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/oddsgrid-dev/conformance/oddsgrid-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oddsgrid-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oddsgrid-dev/llms/oddsgrid-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oddsgrid-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/oddsgrid-dev/hosts/oddsgrid-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/oddsgrid-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/oddsgrid-dev/vendors/oddsgrid-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/oddsgrid-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oddsgrid.dev/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oddsgrid.dev/privacy/
- group: docs
  title: ''
  type: APIReference
  url: https://oddsgrid.dev/llms.txt
- group: auth
  href: https://artifacts.apis.io/oddsgrid-dev/authentication/oddsgrid-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oddsgrid-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/oddsgrid-dev/security/oddsgrid-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oddsgrid-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oddsgrid.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://oddsgrid.dev/docs/
created: '2026-12-21'
description: OddsGrid provides a football odds data API delivering pre‑match and live odds, market details, statistics and historical price information. Developers can access clean JSON feeds covering every league, with free test keys and paid plans starting at $20 per month, enabling integration of betting data into applications and services.
image: https://oddsgrid.dev/og.webp
json_schemas:
- name: AnyResponse
  property_count: 2
  slug: oddsgrid-dev-any-response
- name: ListResponse
  property_count: 2
  slug: oddsgrid-dev-list-response
- name: ObjectResponse
  property_count: 2
  slug: oddsgrid-dev-object-response
- name: Status
  property_count: 5
  slug: oddsgrid-dev-status
jsonld:
- class_count: 5
  name: Oddsgrid Dev Context
  property_count: 8
  slug: oddsgrid-dev-context
layout: provider
modified: '2026-12-21'
name: OddsGrid
nav: Providers
network: true
overview: 'OddsGrid publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Core API, Football database API, and 5 more. Tagged areas include Company, Football, Odds, and Data.


  The OddsGrid catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  OddsGrid''s developer surface includes API reference, authentication, documentation, and 14 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 105
  extends:
  - spectral:oas
  name: OddsGrid API Rules
  rule_count: 64
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 5
  slug: oddsgrid-dev-rules
score:
  band: thin
  composite: 36.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 35.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.07
  coverage:
    artifact_dirs: 20
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 69.9
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: OddsGrid Authentication
  slug: oddsgrid-dev-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: OddsGrid Domain Security
  slug: oddsgrid-dev-domain-security
  summary_line: TLSv1.3
slug: oddsgrid-dev
tags:
- Company
- Football
- Odds
- Data
website: https://oddsgrid.dev/
---
