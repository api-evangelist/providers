---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 27.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public API for Expense Budget Tracker providing access to expense and budgeting data.
  name: Expense Budget Tracker API
  slug: expense-budget-tracker-api
- description: 'Expense Budget Tracker API as documented publicly: 12 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: Expense Budget Tracker API
  slug: expense-budget-tracker-com-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/expense-budget-tracker-com/plans/expense-budget-tracker-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/expense-budget-tracker-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/expense-budget-tracker-com/rules/expense-budget-tracker-com-rules.yml
  title: ''
  type: Spectral
  url: rules/expense-budget-tracker-com-rules.yml
- group: design
  href: https://artifacts.apis.io/expense-budget-tracker-com/json-ld/expense-budget-tracker-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/expense-budget-tracker-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/expense-budget-tracker-com/vocabulary/expense-budget-tracker-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/expense-budget-tracker-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/expense-budget-tracker-com/data-model/expense-budget-tracker-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/expense-budget-tracker-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/expense-budget-tracker-com/authentication/expense-budget-tracker-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/expense-budget-tracker-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/expense-budget-tracker-com/conformance/expense-budget-tracker-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/expense-budget-tracker-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/expense-budget-tracker-com/llms/expense-budget-tracker-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/expense-budget-tracker-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/expense-budget-tracker-com/well-known/expense-budget-tracker-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/expense-budget-tracker-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/expense-budget-tracker-com/hosts/expense-budget-tracker-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/expense-budget-tracker-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/expense-budget-tracker-com/vendors/expense-budget-tracker-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/expense-budget-tracker-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://expense-budget-tracker.com/docs/getting-started/
- group: auth
  href: https://artifacts.apis.io/expense-budget-tracker-com/security/expense-budget-tracker-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/expense-budget-tracker-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://expense-budget-tracker.com/
- group: docs
  title: ''
  type: Documentation
  url: https://expense-budget-tracker.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://expense-budget-tracker.com/pricing/
- group: company
  title: ''
  type: Blog
  url: https://expense-budget-tracker.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://expense-budget-tracker.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://expense-budget-tracker.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://expense-budget-tracker.com/terms/
- group: build
  title: ''
  type: GitHub
  url: https://github.com/kirill-markin/expense-budget-tracker
coverage:
  checked: '2026-11-07'
  detail: No OpenAPI or other machine‑readable contract found despite a public API docs page.
  evidence:
  - status: 200
    url: https://api.expense-budget-tracker.com/v1/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: Expense Budget Tracker is an open‑source personal finance platform that lets users track expenses, plan budgets, and own their data. It supports multi‑currency, automatic FX conversion, dashboards, and self‑hosted deployment via Docker Compose. The service offers a public API for agents and MCP clients, with OAuth‑capable access and granular scopes. Operated by SAMO DANNI EOOD in Bulgaria, it provides documentation, pricing, and a blog.
image: https://expense-budget-tracker.com/opengraph-image
json_schemas:
- name: PostV1SqlExecuteRequest
  property_count: 1
  slug: expense-budget-tracker-com-post-v1-sql-execute-request
- name: PostV1SqlQueryRequest
  property_count: 1
  slug: expense-budget-tracker-com-post-v1-sql-query-request
- name: PostV1SqlRequest
  property_count: 1
  slug: expense-budget-tracker-com-post-v1-sql-request
jsonld:
- class_count: 3
  name: Expense Budget Tracker Com Context
  property_count: 1
  slug: expense-budget-tracker-com-context
layout: provider
modified: '2026-11-07'
name: Expense Budget Tracker
nav: Providers
network: true
overview: 'Expense Budget Tracker is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Open Source, Personal Finance, Budgeting, and Multi-Currency.


  The Expense Budget Tracker catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Expense Budget Tracker''s developer surface includes authentication, getting-started guide, documentation, pricing, engineering blog, support, GitHub presence, and 14 more developer resources.'
plans:
- name: Expense Budget Tracker Plans Pricing
  plan_count: 2
  slug: expense-budget-tracker-com-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Expense Budget Tracker API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: expense-budget-tracker-com-rules
score:
  band: thin
  composite: 31.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 31.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.91
  coverage:
    artifact_dirs: 20
    catalog_earned: 59.8
    catalog_earned_first_party: 8.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 21.7
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.9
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
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Expense Budget Tracker Authentication
  slug: expense-budget-tracker-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Expense Budget Tracker Domain Security
  slug: expense-budget-tracker-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: expense-budget-tracker-com
tags:
- Finance
- Open Source
- Personal Finance
- Budgeting
- Multi-Currency
website: https://expense-budget-tracker.com/
---
