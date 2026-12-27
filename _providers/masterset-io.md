---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: MasterSet Agentic Access
  operation_count: 15
  slug: masterset-io-agentic-access
  summary_line: 15 operations
api_count: 1
apis:
- baseURL: https://masterset.io/api/v1
  baseurl_source: declared
  description: 'Read-only REST API for Pokémon TCG master sets: master set definitions and checklists, cards with print variants, Pokémon and their cameos, artists, a changes feed, keyless sample endpoints (try https'
  name: MasterSet API
  slug: masterset-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/masterset-io/agentic-access/masterset-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/masterset-io-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/masterset-io/rate-limits/masterset-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/masterset-io-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/masterset-io/rules/masterset-io-rules.yml
  title: ''
  type: Spectral
  url: rules/masterset-io-rules.yml
- group: design
  href: https://artifacts.apis.io/masterset-io/json-ld/masterset-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/masterset-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/masterset-io/vocabulary/masterset-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/masterset-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/masterset-io/data-model/masterset-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/masterset-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/masterset-io/changelog/masterset-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/masterset-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/masterset-io/conventions/masterset-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/masterset-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/masterset-io/authentication/masterset-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/masterset-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/masterset-io/errors/masterset-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/masterset-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/masterset-io/conformance/masterset-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/masterset-io-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/masterset-io/plans/masterset-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/masterset-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/masterset-io/llms/masterset-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/masterset-io-llms.txt
- group: other
  href: https://artifacts.apis.io/masterset-io/hosts/masterset-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/masterset-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/masterset-io/security/masterset-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/masterset-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://masterset.io/
- group: docs
  title: ''
  type: Documentation
  url: https://masterset.io/developers/api
- group: start
  title: ''
  type: DeveloperPortal
  url: https://masterset.io/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://masterset.io/developers/docs/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://masterset.io/developers/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://masterset.io/developers/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://masterset.io/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://masterset.io/developers/api
- group: operate
  title: ''
  type: ChangeLog
  url: https://masterset.io/developers/docs/changelog.md
- group: start
  title: ''
  type: Login
  url: https://masterset.io/developers/dashboard
created: '2026-11-30'
description: MasterSet is a Pokémon Trading Card Game master set tracker and data API. The MasterSet API returns defined master sets (character, artist, expansion and promo), complete checklists with sections and print variants, cameo relationships, Pokémon and artist listings, a changes feed, and on higher plans PriceCharting card prices, set values and price history. It uses bearer keys, offers keyless sample endpoints, publishes an OpenAPI 3.1 contract and an llms.txt index, and has a 30-day free trial with paid plans.
json_schemas:
- name: CardDetail
  property_count: 9
  slug: masterset-io-card-detail
- name: Card
  property_count: 20
  slug: masterset-io-card
- name: Checklist
  property_count: 4
  slug: masterset-io-checklist
- name: MasterSet
  property_count: 13
  slug: masterset-io-master-set
- name: PriceHistory
  property_count: 6
  slug: masterset-io-price-history
- name: SetValue
  property_count: 13
  slug: masterset-io-set-value
jsonld:
- class_count: 14
  name: Masterset Io Context
  property_count: 62
  slug: masterset-io-context
layout: provider
modified: '2026-12-16'
name: MasterSet
nav: Providers
network: true
overview: 'MasterSet publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pokémon, TCG, Data, and Collectibles.


  The MasterSet catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MasterSet''s developer surface includes changelog, authentication, documentation, getting-started guide, pricing, API reference, and 19 more developer resources.'
plans:
- name: MasterSet Plans Pricing
  plan_count: 4
  slug: masterset-io-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 9
  name: MasterSet Rate Limits
  slug: masterset-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: MasterSet API Rules
  rule_count: 59
  severity_counts:
    error: 57
    hint: 0
    info: 1
    warn: 1
  slug: masterset-io-rules
score:
  band: strong
  composite: 58.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 58.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.59
  coverage:
    artifact_dirs: 25
    catalog_earned: 84.8
    catalog_earned_first_party: 24.0
    catalog_gap: 30.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.5
    developer_ergonomics: 55.8
    discoverability: 69.6
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/masterset-io/masterset-io-2026-12-08T230309.png
security:
- kind: authentication
  name: MasterSet Authentication
  slug: masterset-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: MasterSet Domain Security
  slug: masterset-io-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: masterset-io
tags:
- Company
- Pokémon
- TCG
- Data
- Collectibles
website: https://masterset.io/
---
