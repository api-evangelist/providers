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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 48.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 23
  human_in_the_loop: 1
  name: Rivaire Agentic Access
  operation_count: 42
  slug: rivaire-pro-agentic-access
  summary_line: 42 operations · 23 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.rivaire.pro
  baseurl_source: declared
  description: The Account API from Rivaire — 3 operation(s) for account.
  name: Rivaire Account API
  slug: rivaire-pro-account-api
- baseURL: https://api.rivaire.pro
  baseurl_source: declared
  description: The Categories API from Rivaire — 3 operation(s) for categories.
  name: Rivaire Categories API
  slug: rivaire-pro-categories-api
- baseURL: https://api.rivaire.pro
  baseurl_source: declared
  description: The Drafts API from Rivaire — 2 operation(s) for drafts.
  name: Rivaire Drafts API
  slug: rivaire-pro-drafts-api
- baseURL: https://api.rivaire.pro
  baseurl_source: declared
  description: The Insights API from Rivaire — 2 operation(s) for insights.
  name: Rivaire Insights API
  slug: rivaire-pro-insights-api
- baseURL: https://api.rivaire.pro
  baseurl_source: declared
  description: The Planned transactions API from Rivaire — 2 operation(s) for planned transactions.
  name: Rivaire Planned transactions API
  slug: rivaire-pro-planned-transactions-api
- baseURL: https://api.rivaire.pro
  baseurl_source: declared
  description: The Recently deleted API from Rivaire — 2 operation(s) for recently deleted.
  name: Rivaire Recently deleted API
  slug: rivaire-pro-recently-deleted-api
- baseURL: https://api.rivaire.pro
  baseurl_source: declared
  description: The Recurring series API from Rivaire — 2 operation(s) for recurring series.
  name: Rivaire Recurring series API
  slug: rivaire-pro-recurring-series-api
- baseURL: https://api.rivaire.pro
  baseurl_source: declared
  description: The Tags API from Rivaire — 3 operation(s) for tags.
  name: Rivaire Tags API
  slug: rivaire-pro-tags-api
- baseURL: https://api.rivaire.pro
  baseurl_source: declared
  description: The Transactions API from Rivaire — 3 operation(s) for transactions.
  name: Rivaire Transactions API
  slug: rivaire-pro-transactions-api
- baseURL: https://api.rivaire.pro
  baseurl_source: declared
  description: The Wallets API from Rivaire — 2 operation(s) for wallets.
  name: Rivaire Wallets API
  slug: rivaire-pro-wallets-api
- baseURL: https://api.rivaire.pro
  baseurl_source: declared
  description: The Workspaces API from Rivaire — 1 operation(s) for workspaces.
  name: Rivaire Workspaces API
  slug: rivaire-pro-workspaces-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/rivaire-pro/capabilities/rivaire-pro-capability-edges.yml
  title: Rivaire Business Capability Map
  type: CapabilityMap
  url: capabilities/rivaire-pro-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rivaire-pro/agentic-access/rivaire-pro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rivaire-pro-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/rivaire-pro/plans/rivaire-pro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rivaire-pro-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/rivaire-pro/rules/rivaire-pro-rules.yml
  title: ''
  type: Spectral
  url: rules/rivaire-pro-rules.yml
- group: design
  href: https://artifacts.apis.io/rivaire-pro/json-ld/rivaire-pro-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/rivaire-pro-context.jsonld
- group: design
  href: https://artifacts.apis.io/rivaire-pro/vocabulary/rivaire-pro-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/rivaire-pro-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/rivaire-pro/data-model/rivaire-pro-data-model.yml
  title: ''
  type: DataModel
  url: data-model/rivaire-pro-data-model.yml
- group: design
  href: https://artifacts.apis.io/rivaire-pro/conventions/rivaire-pro-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/rivaire-pro-conventions.yml
- group: design
  href: https://artifacts.apis.io/rivaire-pro/conventions/rivaire-pro-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rivaire-pro-conventions.yml
- group: design
  href: https://artifacts.apis.io/rivaire-pro/errors/rivaire-pro-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rivaire-pro-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rivaire-pro/conformance/rivaire-pro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rivaire-pro-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rivaire-pro/well-known/rivaire-pro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rivaire-pro-well-known.yml
- group: other
  href: https://artifacts.apis.io/rivaire-pro/hosts/rivaire-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rivaire-pro-hosts.yml
- group: other
  href: https://artifacts.apis.io/rivaire-pro/vendors/rivaire-pro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rivaire-pro-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rivaire-pro/authentication/rivaire-pro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rivaire-pro-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rivaire-pro/security/rivaire-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rivaire-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rivaire.pro/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rivaire.pro/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rivaire.pro/legal/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://rivaire.pro/pricing
- group: start
  title: ''
  type: SignUp
  url: https://finance.rivaire.pro/signup
- group: start
  title: ''
  type: Demo
  url: https://finance.rivaire.pro/demo
- group: other
  title: ''
  type: Install
  url: https://finance.rivaire.pro/install
- group: other
  title: ''
  type: SignIn
  url: https://finance.rivaire.pro/signin
created: '2026-11-23'
description: Rivaire is a private finance tracker and budget planner that helps users monitor spending, track debts, and manage multiple wallets across currencies. It offers offline transaction logging, real‑time insights, and encrypted balances stored locally, with a 12‑word recovery phrase. The service provides free personal finance tools and paid plans for shared workspaces and advanced features.
image: https://rivaire.pro/cms/assets/40695b11-e508-40e2-8b37-f53e3e9d4bb4.jpg
json_schemas:
- name: AccountKeys
  property_count: 9
  slug: rivaire-pro-account-keys
- name: DeletedTransaction
  property_count: 22
  slug: rivaire-pro-deleted-transaction
- name: PlannedTransaction
  property_count: 21
  slug: rivaire-pro-planned-transaction
- name: RecurringSeries
  property_count: 14
  slug: rivaire-pro-recurring-series
- name: Transaction
  property_count: 20
  slug: rivaire-pro-transaction
- name: Wallet
  property_count: 16
  slug: rivaire-pro-wallet
jsonld:
- class_count: 15
  name: Rivaire Pro Context
  property_count: 62
  slug: rivaire-pro-context
layout: provider
modified: '2026-11-23'
name: Rivaire
nav: Providers
network: true
overview: 'Rivaire publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Account API, Categories API, Drafts API, and 8 more. Tagged areas include Finance, Personal Finance, Budgeting, Privacy, and Encryption.


  The Rivaire catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rivaire''s developer surface includes authentication, pricing, signup flow, and 21 more developer resources.'
plans:
- name: Rivaire Plans Pricing
  plan_count: 1
  slug: rivaire-pro-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Rivaire API Rules
  rule_count: 51
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 6
  slug: rivaire-pro-rules
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 38.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.14
  coverage:
    artifact_dirs: 22
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 72.2
    developer_ergonomics: 11.6
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Rivaire Authentication
  slug: rivaire-pro-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Rivaire Domain Security
  slug: rivaire-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rivaire-pro
tags:
- Finance
- Personal Finance
- Budgeting
- Privacy
- Encryption
- Company
website: https://rivaire.pro/
---
