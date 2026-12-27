---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Underly Agentic Access
  operation_count: 16
  slug: underly-agentic-access
  summary_line: 16 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.underly.app/v1
  baseurl_source: declared
  description: The Analyses API from Underly — 7 operation(s) for analyses.
  name: Underly Analyses API
  phrasing_intents:
  - id: getAnalyses
    intent: List analyses
    question: Which analyses have I run?
  - id: postAnalyses
    intent: Start an analysis from statements
    question: How do I send a merchant's statements to start an analysis?
  - id: getAnalysesByAnalysisId
    intent: Get an analysis
    question: What is the status of an analysis?
  - id: postAnalysesByAnalysisIdStatements
    intent: Add statements to an analysis
    question: Can I add more statements to an analysis after it started?
  - id: getAnalysesByAnalysisIdPositions
    intent: List debt positions in an analysis
    question: Which debt positions were found in an analysis?
  - id: getAnalysesByAnalysisIdTransactions
    intent: List transactions in an analysis
    question: Can I filter an analysis's transactions by date or amount?
  - id: getAnalysesByAnalysisIdWorkbook
    intent: Download an analysis's Excel workbook
    question: Can I download the Excel workbook of an analysis?
  - id: getAnalysesByAnalysisIdReport
    intent: Download an analysis's PDF report
    question: Can I download a PDF report of an analysis?
  phrasing_ops: 8
  slug: underly-analyses-api
artifact_total: 15
asyncapis:
- description: ''
  name: Underly Webhooks
  slug: underly-webhooks
common:
- group: other
  href: https://artifacts.apis.io/underly/capabilities/underly-capability-edges.yml
  title: Underly Business Capability Map
  type: CapabilityMap
  url: capabilities/underly-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/underly/agentic-access/underly-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/underly-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/underly/rate-limits/underly-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/underly-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/underly/plans/underly-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/underly-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/underly/rules/underly-rules.yml
  title: ''
  type: Spectral
  url: rules/underly-rules.yml
- group: design
  href: https://artifacts.apis.io/underly/json-ld/underly-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/underly-context.jsonld
- group: design
  href: https://artifacts.apis.io/underly/vocabulary/underly-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/underly-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/underly/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/underly/asyncapi/underly-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/underly-webhooks.yml
- group: design
  href: https://artifacts.apis.io/underly/data-model/underly-data-model.yml
  title: ''
  type: DataModel
  url: data-model/underly-data-model.yml
- group: operate
  href: https://artifacts.apis.io/underly/changelog/underly-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/underly-changelog.yml
- group: design
  href: https://artifacts.apis.io/underly/conventions/underly-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/underly-conventions.yml
- group: design
  href: https://artifacts.apis.io/underly/conventions/underly-conventions.yml
  title: ''
  type: Conventions
  url: conventions/underly-conventions.yml
- group: auth
  href: https://artifacts.apis.io/underly/authentication/underly-authentication.yml
  title: ''
  type: Authentication
  url: authentication/underly-authentication.yml
- group: design
  href: https://artifacts.apis.io/underly/errors/underly-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/underly-problem-types.yml
- group: design
  href: https://artifacts.apis.io/underly/conformance/underly-conformance.yml
  title: ''
  type: Conformance
  url: conformance/underly-conformance.yml
- group: agent
  href: https://artifacts.apis.io/underly/llms/underly-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/underly-llms.txt
- group: other
  href: https://artifacts.apis.io/underly/hosts/underly-hosts.yml
  title: ''
  type: Hosts
  url: hosts/underly-hosts.yml
- group: other
  href: https://artifacts.apis.io/underly/vendors/underly-vendors.yml
  title: ''
  type: Vendors
  url: vendors/underly-vendors.yml
- group: build
  href: https://artifacts.apis.io/underly/packages/underly-packages.yml
  title: ''
  type: SDKs
  url: packages/underly-packages.yml
- group: build
  href: https://artifacts.apis.io/underly/packages/underly-packages.yml
  title: ''
  type: Packages
  url: packages/underly-packages.yml
- group: start
  title: ''
  type: Login
  url: https://underly.app/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://underly.app/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://underly.app/docs/api
- group: auth
  href: https://artifacts.apis.io/underly/security/underly-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/underly-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://underly.app
- group: commercial
  title: ''
  type: Pricing
  url: https://underly.app/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://underly.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://underly.app/privacy
- group: commercial
  href: https://artifacts.apis.io/underly/terms/underly-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/underly-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/underly/privacy/underly-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/underly-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/underly/eligibility/underly-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/underly-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/underly/ai-preferences/underly-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/underly-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/underly/data-license/underly-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/underly-data-license.yml
created: '2026-10-30'
description: Underly provides automated bank statement analysis for lenders, brokers, and accountants, extracting true revenue, positions, NSF events, and exportable data. By parsing every line of a bank statement against printed balances, Underly delivers accurate financial insights that streamline underwriting, risk assessment, and accounting workflows. The platform is built to integrate with lending and accounting systems, offering real‑time verification and compliance reporting.
finops:
- has_sources: true
  method: derived
  name: Underly Finops
  primary_unit: ''
  service_category: ''
  slug: underly-finops
  template: true
image: https://underly.app/_next/static/immutable/media/social-image.3o7a6ninl_6dd.png
json_schemas:
- name: AnalysisListItem
  property_count: 10
  slug: underly-analysis-list-item
- name: Analysis
  property_count: 9
  slug: underly-analysis
- name: Intake
  property_count: 3
  slug: underly-intake
- name: Position
  property_count: 12
  slug: underly-position
- name: TransactionPage
  property_count: 4
  slug: underly-transaction-page
jsonld:
- class_count: 7
  name: Underly Context
  property_count: 31
  slug: underly-context
layout: provider
modified: '2026-10-30'
name: Underly
nav: Providers
network: true
overview: 'Underly publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Analyses API. Tagged areas include Fintech, Banking, Data Analysis, Lending, and Accounting.


  The Underly catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Underly''s developer surface includes changelog, authentication, API reference, pricing, and 30 more developer resources.'
plans:
- name: Underly Plans Pricing
  plan_count: 2
  slug: underly-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 1
  name: Underly Rate Limits
  slug: underly-rate-limits
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: Underly API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: underly-rules
score:
  band: developing
  composite: 53.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.4
      score: 15.2
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 53.12
  coverage:
    artifact_dirs: 43
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 71.0
    developer_ergonomics: 31.9
    discoverability: 73.2
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 53.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/underly/underly-2026-11-03T145413.png
security:
- kind: authentication
  name: Underly Authentication
  slug: underly-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Underly Domain Security
  slug: underly-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: underly
tags:
- Fintech
- Banking
- Data Analysis
- Lending
- Accounting
website: https://underly.app
---
