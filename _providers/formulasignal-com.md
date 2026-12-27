---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 50.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: FormulaSignal Agentic Access
  operation_count: 19
  slug: formulasignal-com-agentic-access
  summary_line: 19 operations · 4 acting
api_count: 1
apis:
- baseURL: https://formulasignal.com
  baseurl_source: declared
  description: Bounded category movement.
  name: FormulaSignal Category API
  slug: formulasignal-com-category-api
- baseURL: https://formulasignal.com
  baseurl_source: declared
  description: Research and regulatory context for declared ingredients.
  name: FormulaSignal Context API
  slug: formulasignal-com-context-api
- baseURL: https://formulasignal.com
  baseurl_source: declared
  description: Category Ledger editions. Requires the ledger:read scope.
  name: FormulaSignal Ledger API
  slug: formulasignal-com-ledger-api
- baseURL: https://formulasignal.com
  baseurl_source: declared
  description: 'Self-description: version, coverage, liveness.'
  name: FormulaSignal Meta API
  slug: formulasignal-com-meta-api
- baseURL: https://formulasignal.com
  baseurl_source: declared
  description: Canonical identity, current state, history, economics.
  name: FormulaSignal Products API
  slug: formulasignal-com-products-api
- baseURL: https://formulasignal.com
  baseurl_source: declared
  description: Ask one bounded question of the Record.
  name: FormulaSignal Record API
  slug: formulasignal-com-record-api
- baseURL: https://formulasignal.com
  baseurl_source: declared
  description: Confirmed, reviewed changes and the release feed.
  name: FormulaSignal Signals API
  slug: formulasignal-com-signals-api
- baseURL: https://formulasignal.com
  baseurl_source: declared
  description: One bound account's watchlist. Requires watch:manage.
  name: FormulaSignal Watch API
  slug: formulasignal-com-watch-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/formulasignal-com/capabilities/formulasignal-com-capability-edges.yml
  title: FormulaSignal Business Capability Map
  type: CapabilityMap
  url: capabilities/formulasignal-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/formulasignal-com/agentic-access/formulasignal-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/formulasignal-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/formulasignal-com/plans/formulasignal-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/formulasignal-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/formulasignal-com/rules/formulasignal-com-rules.yml
  title: ''
  type: Spectral
  url: rules/formulasignal-com-rules.yml
- group: design
  href: https://artifacts.apis.io/formulasignal-com/json-ld/formulasignal-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/formulasignal-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/formulasignal-com/vocabulary/formulasignal-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/formulasignal-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/formulasignal-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/formulasignal-com/data-model/formulasignal-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/formulasignal-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/formulasignal-com/changelog/formulasignal-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/formulasignal-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/formulasignal-com/authentication/formulasignal-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/formulasignal-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/formulasignal-com/lifecycle/formulasignal-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/formulasignal-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/formulasignal-com/lifecycle/formulasignal-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/formulasignal-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/formulasignal-com/errors/formulasignal-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/formulasignal-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/formulasignal-com/conformance/formulasignal-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/formulasignal-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/formulasignal-com/llms/formulasignal-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/formulasignal-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/formulasignal-com/well-known/formulasignal-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/formulasignal-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/formulasignal-com/hosts/formulasignal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/formulasignal-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/formulasignal-com/vendors/formulasignal-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/formulasignal-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://formulasignal.com/terms
- group: operate
  title: ''
  type: Support
  url: https://formulasignal.com/support
- group: operate
  title: ''
  type: StatusPage
  url: https://formulasignal.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://formulasignal.com/privacy
- group: start
  title: ''
  type: Login
  url: https://formulasignal.com/pro/signin
- group: docs
  title: ''
  type: Documentation
  url: https://formulasignal.com/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://formulasignal.com/developers/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://formulasignal.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://formulasignal.com/developers/reference
- group: auth
  href: https://artifacts.apis.io/formulasignal-com/security/formulasignal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/formulasignal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://formulasignal.com/
created: '2026-11-08'
description: FormulaSignal provides a supplement record and monitoring service that tracks label changes, alerts users to formula updates, and maintains a personal Locker of supplement histories. Users can monitor products for changes, view detailed label histories, and receive notifications, helping them stay informed about ingredient adjustments and dosage variations.
image: https://formulasignal.com/link-card.png
jsonld:
- class_count: 12
  name: Formulasignal Com Context
  property_count: 72
  slug: formulasignal-com-context
layout: provider
modified: '2026-11-08'
name: FormulaSignal
nav: Providers
network: true
overview: 'FormulaSignal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Category API, Context API, Ledger API, and 5 more. Tagged areas include Health, Supplements, Monitoring, Consumer App, and Nutrition.


  The FormulaSignal catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  FormulaSignal''s developer surface includes changelog, authentication, support, documentation, getting-started guide, API reference, and 23 more developer resources.'
plans:
- name: FormulaSignal Plans Pricing
  plan_count: 2
  slug: formulasignal-com-plans-pricing
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: FormulaSignal API Rules
  rule_count: 70
  severity_counts:
    error: 64
    hint: 0
    info: 1
    warn: 5
  slug: formulasignal-com-rules
score:
  band: developing
  composite: 51.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 12.1
      score: 15.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.92
  coverage:
    artifact_dirs: 25
    catalog_earned: 61.8
    catalog_earned_first_party: 8.0
    catalog_gap: 53.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 22.0
    contract_quality: 77.8
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/formulasignal-com/formulasignal-com-2026-12-08T210514.png
security:
- kind: authentication
  name: FormulaSignal Authentication
  slug: formulasignal-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: FormulaSignal Domain Security
  slug: formulasignal-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: formulasignal-com-get-context
  slug: formulasignal-com-get-context
  url: https://artifacts.apis.io/formulasignal-com/skills/formulasignal-com-get-context.md
- name: formulasignal-com-resolve-and-fetch-product
  slug: formulasignal-com-resolve-and-fetch-product
  url: https://artifacts.apis.io/formulasignal-com/skills/formulasignal-com-resolve-and-fetch-product.md
slug: formulasignal-com
tags:
- Health
- Supplements
- Monitoring
- Consumer App
- Nutrition
website: https://formulasignal.com/
---
