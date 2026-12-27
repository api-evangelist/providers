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
  band: agent-aware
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 22.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Trovata Agentic Access
  operation_count: 25
  slug: trovata-agentic-access
  summary_line: 25 operations · 2 acting
api_count: 2
apis:
- baseURL: https://api.trovata.io
  baseurl_source: declared
  description: Payments API for Trovata
  name: Trovata Payments API
  slug: trovata-payments-api
- baseURL: https://api.trovata.io/developer
  baseurl_source: declared
  description: Customer Accounts
  name: Trovata Accounts API
  slug: trovata-accounts-api
- baseURL: https://api.trovata.io/developer
  baseurl_source: declared
  description: Customer Balances
  name: Trovata Balances API
  slug: trovata-balances-api
- baseURL: https://api.trovata.io/developer
  baseurl_source: declared
  description: The Exports API from Trovata, for exports.
  name: Trovata Exports API
  slug: trovata-exports-api
- baseURL: https://api.trovata.io/developer
  baseurl_source: declared
  description: Customer Invoices
  name: Trovata Invoices API
  slug: trovata-invoices-api
- baseURL: https://api.trovata.io/developer
  baseurl_source: declared
  description: Customer Manual Institutions
  name: Trovata Manual Institutions API
  slug: trovata-manual-institutions-api
- baseURL: https://api.trovata.io/developer
  baseurl_source: declared
  description: The Reconciliation API from Trovata, for reconciliation.
  name: Trovata Reconciliation API
  slug: trovata-reconciliation-api
- baseURL: https://api.trovata.io/developer
  baseurl_source: declared
  description: The Reports API from Trovata, for reports.
  name: Trovata Reports API
  slug: trovata-reports-api
- baseURL: https://api.trovata.io/developer
  baseurl_source: declared
  description: Customer Transactions
  name: Trovata Transactions API
  slug: trovata-transactions-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/trovata/well-known/trovata-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trovata-well-known.yml
- group: agent
  href: https://artifacts.apis.io/trovata/agentic-access/trovata-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/trovata-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/trovata/plans/trovata-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trovata-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trovata/rules/trovata-rules.yml
  title: ''
  type: Spectral
  url: rules/trovata-rules.yml
- group: design
  href: https://artifacts.apis.io/trovata/json-ld/trovata-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/trovata-context.jsonld
- group: design
  href: https://artifacts.apis.io/trovata/vocabulary/trovata-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/trovata-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/trovata/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/trovata/data-model/trovata-data-model.yml
  title: ''
  type: DataModel
  url: data-model/trovata-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.trovata.io/
- group: auth
  href: https://artifacts.apis.io/trovata/authentication/trovata-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trovata-authentication.yml
- group: operate
  href: https://artifacts.apis.io/trovata/lifecycle/trovata-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/trovata-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trovata/lifecycle/trovata-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/trovata-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/trovata/errors/trovata-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/trovata-problem-types.yml
- group: design
  href: https://artifacts.apis.io/trovata/conformance/trovata-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trovata-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trovata/llms/trovata-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trovata-llms.txt
- group: other
  href: https://artifacts.apis.io/trovata/hosts/trovata-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trovata-hosts.yml
- group: other
  href: https://artifacts.apis.io/trovata/vendors/trovata-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trovata-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://trovata.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trovata.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://trovata.io/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://trovata.io/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.trovata.io/changelog
- group: company
  title: ''
  type: Blog
  url: https://trovata.io/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.trovata.io/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.trovata.io/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://dev.trovata.io/
- group: auth
  href: https://artifacts.apis.io/trovata/security/trovata-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/trovata-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/trovata/security/trovata-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trovata-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trovata.io
created: '2026-12-23'
description: Trovata provides a modern cash and liquidity management platform for treasury teams, CFOs, and finance professionals. The platform offers real‑time cash visibility, multi‑bank connectivity, AI‑driven insights, and automation tools for cash forecasting, reporting, and risk management. It integrates with major banking systems and supports stablecoin operations, helping enterprises optimize treasury operations and improve financial decision‑making.
image: https://cdn.trovata.io/tro-lpp-option1a-1-1024x512.png
json_schemas:
- name: BeneficiaryBank
  property_count: 3
  slug: trovata-beneficiary-bank
- name: Beneficiary
  property_count: 3
  slug: trovata-beneficiary
- name: EntitledDeletedTransactionsBody
  property_count: 12
  slug: trovata-entitled-deleted-transactions-body
- name: GetFiltersResponse
  property_count: 12
  slug: trovata-get-filters-response
- name: GetInvoicesResponse
  property_count: 5
  slug: trovata-get-invoices-response
- name: ReconObject
  property_count: 19
  slug: trovata-recon-object
- name: ReportOutput
  property_count: 6
  slug: trovata-report-output
- name: TransactionAnalysisResponse
  property_count: 3
  slug: trovata-transaction-analysis-response
jsonld:
- class_count: 64
  name: Trovata Context
  property_count: 232
  slug: trovata-context
layout: provider
modified: '2026-12-23'
name: Trovata
nav: Providers
network: true
overview: 'Trovata publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Payments API, Accounts API, Balances API, and 6 more. Tagged areas include Finance, Treasury, Cash Management, API Platform, and Fintech.


  The Trovata catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Trovata''s developer surface includes authentication, pricing, changelog, engineering blog, API reference, getting-started guide, documentation, and 22 more developer resources.'
plans:
- name: Trovata Plans Pricing
  plan_count: 1
  slug: trovata-plans-pricing
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Trovata API Rules
  rule_count: 56
  severity_counts:
    error: 40
    hint: 0
    info: 8
    warn: 8
  slug: trovata-rules
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.84
      facet: regulatory
      mean: 15.1
      score: 27.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.91
  coverage:
    artifact_dirs: 22
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 78.1
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 31.0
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
      marker_coverage: 100.0
      total: 9
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Trovata Authentication
  slug: trovata-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Trovata Domain Security
  slug: trovata-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Trovata Trust Center
  slug: trovata-trust-center
  summary_line: SOC 2, GDPR
skill_count: 1
skills:
- name: trovata-get-transaction-summary
  slug: trovata-get-transaction-summary
  url: https://artifacts.apis.io/trovata/skills/trovata-get-transaction-summary.md
slug: trovata
tags:
- Finance
- Treasury
- Cash Management
- API Platform
- Fintech
website: https://trovata.io
---
