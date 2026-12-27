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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 60.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Statshawk Agentic Access
  operation_count: 46
  slug: statshawk-ai-agentic-access
  summary_line: 46 operations
api_count: 1
apis:
- baseURL: https://api.statshawk.ai
  baseurl_source: declared
  description: Authenticated account reads. `GET /v1/account/usage` reports plan, period usage, remaining units, reset time, and analysis access. Unmetered by design so checking quota never reserves units or trips t
  name: Statshawk Account API
  slug: statshawk-ai-account-api
- baseURL: https://api.statshawk.ai
  baseurl_source: declared
  description: 'Composite analysis reads: a person-keyed player-prop card (per-game values, average, over-rate), a slate stat board, and a side-by-side team comparison. Available on all current plans; quota weights a'
  name: Statshawk Analysis API
  slug: statshawk-ai-analysis-api
- baseURL: https://api.statshawk.ai
  baseurl_source: declared
  description: Static asset proxy for team logo PNGs with long-lived cache headers; suitable for direct embedding in client apps.
  name: Statshawk Assets API
  slug: statshawk-ai-assets-api
- baseURL: https://api.statshawk.ai
  baseurl_source: declared
  description: Competitions and their editions, edition participants / games / standings, and per-competition capability discovery. Replaces the old league lens.
  name: Statshawk Competitions API
  slug: statshawk-ai-competitions-api
- baseURL: https://api.statshawk.ai
  baseurl_source: declared
  description: Contest detail (the team-Match home/away/score view) and the person-keyed boxscore — one typed per-phase stat line per appearance, with a `finalized` flag.
  name: Statshawk Contests API
  slug: statshawk-ai-contests-api
- baseURL: https://api.statshawk.ai
  baseurl_source: declared
  description: Person profile, appearances, game log, team memberships, materialized season stats, per-person capability discovery (which phases/measures a person actually recorded in a season), and the composed, CD
  name: Statshawk Persons API
  slug: statshawk-ai-persons-api
- baseURL: https://api.statshawk.ai
  baseurl_source: declared
  description: Team profile, as-of roster (reconstructed from appearance facts), games, game log, and materialized season stats. A national side is just a team with a typed country-representation trait.
  name: Statshawk Teams API
  slug: statshawk-ai-teams-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/statshawk-ai/agentic-access/statshawk-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/statshawk-ai-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/statshawk-ai/plans/statshawk-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/statshawk-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/statshawk-ai/rules/statshawk-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/statshawk-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/statshawk-ai/json-ld/statshawk-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/statshawk-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/statshawk-ai/vocabulary/statshawk-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/statshawk-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/statshawk-ai/data-model/statshawk-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/statshawk-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/statshawk-ai/changelog/statshawk-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/statshawk-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/statshawk-ai/conventions/statshawk-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/statshawk-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/statshawk-ai/authentication/statshawk-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/statshawk-ai-authentication.yml
- group: operate
  href: https://artifacts.apis.io/statshawk-ai/lifecycle/statshawk-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/statshawk-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/statshawk-ai/lifecycle/statshawk-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/statshawk-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/statshawk-ai/errors/statshawk-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/statshawk-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/statshawk-ai/conformance/statshawk-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/statshawk-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/statshawk-ai/llms/statshawk-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/statshawk-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/statshawk-ai/well-known/statshawk-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/statshawk-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/statshawk-ai/hosts/statshawk-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/statshawk-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/statshawk-ai/vendors/statshawk-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/statshawk-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.statshawk.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.statshawk.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.statshawk.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://www.statshawk.ai/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.statshawk.ai/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.statshawk.ai/docs/whats-new
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.statshawk.ai</code
- group: docs
  title: ''
  type: APIReference
  url: https://www.statshawk.ai/docs/reference
- group: auth
  href: https://artifacts.apis.io/statshawk-ai/security/statshawk-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/statshawk-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.statshawk.ai/
created: '2026-11-25'
description: Statshawk provides sports statistics via a REST API and an MCP for AI assistants. It offers comprehensive data on leagues, teams, and players, enabling developers to integrate real-time scores, schedules, and analytics into applications. The platform supports self‑serve API keys, detailed documentation, and a hosted MCP for Claude, ChatGPT, and other LLMs, with a single billing account and flexible pricing.
image: https://www.statshawk.ai/opengraph-image.png?opengraph-image.03sn_~8kl.ggl.png?dpl=dpl_HbAJ7hSUwuwoiofFPjTDs6EvptW9
json_schemas:
- name: ApiResponseContestDetailList
  property_count: 2
  slug: statshawk-ai-api-response-contest-detail-list
- name: ApiResponsePersonGameLogList
  property_count: 2
  slug: statshawk-ai-api-response-person-game-log-list
- name: ApiResponseStandingsEntryList
  property_count: 2
  slug: statshawk-ai-api-response-standings-entry-list
- name: PublicStatResponseFixtureAudit
  property_count: 2
  slug: statshawk-ai-public-stat-response-fixture-audit
- name: PublicStatResponseStatDetail
  property_count: 2
  slug: statshawk-ai-public-stat-response-stat-detail
- name: PublicStatResponseStatHistoryPage
  property_count: 2
  slug: statshawk-ai-public-stat-response-stat-history-page
jsonld:
- class_count: 120
  name: Statshawk Ai Context
  property_count: 291
  slug: statshawk-ai-context
layout: provider
modified: '2026-11-25'
name: Statshawk
nav: Providers
network: true
overview: 'Statshawk publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Analysis API, Assets API, and 4 more. Tagged areas include Company, Sports, Statistics, MCP, and Artificial Intelligence.


  The Statshawk catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Statshawk''s developer surface includes changelog, authentication, pricing, documentation, API reference, and 22 more developer resources.'
plans:
- name: Statshawk Plans Pricing
  plan_count: 6
  slug: statshawk-ai-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: Statshawk API Rules
  rule_count: 69
  severity_counts:
    error: 55
    hint: 0
    info: 4
    warn: 10
  slug: statshawk-ai-rules
score:
  band: developing
  composite: 47.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 46.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.07
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 55.6
    developer_ergonomics: 32.6
    discoverability: 83.9
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 28.6
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Statshawk Authentication
  slug: statshawk-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Statshawk Domain Security
  slug: statshawk-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: statshawk-ai
tags:
- Company
- Sports
- Statistics
- MCP
- Artificial Intelligence
website: https://www.statshawk.ai/
---
