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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: TonePerfect (Pronunciation Assessment API) Agentic Access
  operation_count: 5
  slug: toneperfect-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.toneperfect.app
  baseurl_source: spec
  description: The Assessment API from TonePerfect (Pronunciation Assessment API) — 1 operation(s) for assessment.
  name: TonePerfect (Pronunciation Assessment API) Assessment API
  phrasing_intents:
  - id: assessPronunciation
    intent: Assess a pronunciation recording
    question: How do I score a learner's spoken phrase against a reference text?
  phrasing_ops: 1
  slug: toneperfect-assessment-api
- baseURL: https://api.toneperfect.app
  baseurl_source: spec
  conformant_ops: 1
  description: The Capabilities API from TonePerfect (Pronunciation Assessment API) — 1 operation(s) for capabilities.
  name: TonePerfect (Pronunciation Assessment API) Capabilities API
  phrasing_intents:
  - id: getCapabilities
    intent: List installed pronunciation assessment capabilities
    question: Which languages and dimensions does pronunciation assessment support?
  phrasing_ops: 1
  slug: toneperfect-capabilities-api
- baseURL: https://api.toneperfect.app
  baseurl_source: spec
  conformant_ops: 1
  description: The Utilities API from TonePerfect (Pronunciation Assessment API) — 3 operation(s) for utilities.
  name: TonePerfect (Pronunciation Assessment API) Utilities API
  phrasing_intents:
  - id: lintReference
    intent: Check a reference text before recording
    question: Can I check whether a reference text passes the pronunciation engine's rules before recording?
  - id: getStatus
    intent: Check the synthetic engine probe status
    question: Is the pronunciation engine's synthetic probe passing?
  - id: getTerms
    intent: List supported commercial terms
    question: What plans and credits does the pronunciation assessment service offer?
  phrasing_ops: 3
  slug: toneperfect-utilities-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/toneperfect/capabilities/toneperfect-capability-edges.yml
  title: TonePerfect (Pronunciation Assessment API) Business Capability Map
  type: CapabilityMap
  url: capabilities/toneperfect-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/toneperfect/agentic-access/toneperfect-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/toneperfect-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/toneperfect/plans/toneperfect-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/toneperfect-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/toneperfect/rules/toneperfect-rules.yml
  title: ''
  type: Spectral
  url: rules/toneperfect-rules.yml
- group: design
  href: https://artifacts.apis.io/toneperfect/json-ld/toneperfect-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/toneperfect-context.jsonld
- group: design
  href: https://artifacts.apis.io/toneperfect/vocabulary/toneperfect-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/toneperfect-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/toneperfect/data-model/toneperfect-data-model.yml
  title: ''
  type: DataModel
  url: data-model/toneperfect-data-model.yml
- group: design
  href: https://artifacts.apis.io/toneperfect/conventions/toneperfect-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/toneperfect-conventions.yml
- group: design
  href: https://artifacts.apis.io/toneperfect/conventions/toneperfect-conventions.yml
  title: ''
  type: Conventions
  url: conventions/toneperfect-conventions.yml
- group: auth
  href: https://artifacts.apis.io/toneperfect/authentication/toneperfect-authentication.yml
  title: ''
  type: Authentication
  url: authentication/toneperfect-authentication.yml
- group: design
  href: https://artifacts.apis.io/toneperfect/errors/toneperfect-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/toneperfect-problem-types.yml
- group: design
  href: https://artifacts.apis.io/toneperfect/conformance/toneperfect-conformance.yml
  title: ''
  type: Conformance
  url: conformance/toneperfect-conformance.yml
- group: agent
  href: https://artifacts.apis.io/toneperfect/llms/toneperfect-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/toneperfect-llms.txt
- group: other
  href: https://artifacts.apis.io/toneperfect/hosts/toneperfect-hosts.yml
  title: ''
  type: Hosts
  url: hosts/toneperfect-hosts.yml
- group: other
  href: https://artifacts.apis.io/toneperfect/vendors/toneperfect-vendors.yml
  title: ''
  type: Vendors
  url: vendors/toneperfect-vendors.yml
- group: build
  href: https://artifacts.apis.io/toneperfect/packages/toneperfect-packages.yml
  title: ''
  type: Packages
  url: packages/toneperfect-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.toneperfect.app/terms/
- group: operate
  title: ''
  type: StatusPage
  url: https://api.toneperfect.app/status/
- group: auth
  title: ''
  type: Security
  url: https://api.toneperfect.app/security/
- group: build
  title: ''
  type: SDKs
  url: https://api.toneperfect.app/sdk/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.toneperfect.app/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://api.toneperfect.app/pricing/
- group: start
  title: ''
  type: Login
  url: https://api.toneperfect.app/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://api.toneperfect.app/changelog/
- group: company
  title: ''
  type: Blog
  url: https://api.toneperfect.app/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://api.toneperfect.app/quickstart/
- group: auth
  href: https://artifacts.apis.io/toneperfect/security/toneperfect-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/toneperfect-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://api.toneperfect.app
- group: docs
  title: ''
  type: Documentation
  url: https://api.toneperfect.app/docs
- group: commercial
  href: https://artifacts.apis.io/toneperfect/terms/toneperfect-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/toneperfect-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/toneperfect/privacy/toneperfect-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/toneperfect-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/toneperfect/eligibility/toneperfect-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/toneperfect-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/toneperfect/ai-preferences/toneperfect-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/toneperfect-ai-preferences.yml
created: '2026-10-08'
description: TonePerfect offers an AI‑powered pronunciation assessment API for language learning applications. It supports ten languages and provides a single endpoint that returns a detailed score (0‑100) for the whole sentence, each word, and individual sounds, including tone information for Mandarin. The service includes free tier credits, transparent pricing, and robust error handling, making it suitable for developers integrating speech evaluation into apps.
finops:
- has_sources: true
  method: derived
  name: TonePerfect (Pronunciation Assessment API) Finops
  primary_unit: subscription
  service_category: ''
  slug: toneperfect-finops
  template: false
image: https://api.toneperfect.app/static/og-image.png
json_schemas:
- name: Assessment
  property_count: 19
  slug: toneperfect-assessment
- name: Capabilities
  property_count: 3
  slug: toneperfect-capabilities
- name: CompactAssessment
  property_count: 11
  slug: toneperfect-compact-assessment
- name: StatusWindow
  property_count: 6
  slug: toneperfect-status-window
jsonld:
- class_count: 11
  name: Toneperfect Context
  property_count: 62
  slug: toneperfect-context
layout: provider
modified: '2026-10-08'
name: TonePerfect (Pronunciation Assessment API)
nav: Providers
network: true
overview: 'TonePerfect (Pronunciation Assessment API) publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Assessment API, Capabilities API, and Utilities API. Tagged areas include Company, Artificial Intelligence, Speech, Language Learning, and Pronunciation.


  The TonePerfect (Pronunciation Assessment API) catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TonePerfect (Pronunciation Assessment API)''s developer surface includes authentication, pricing, changelog, engineering blog, getting-started guide, documentation, and 27 more developer resources.'
plans:
- name: TonePerfect (Pronunciation Assessment API) Plans Pricing
  plan_count: 3
  slug: toneperfect-plans-pricing
- name: TonePerfect (Pronunciation Assessment API) Price Estimates
  plan_count: 0
  slug: toneperfect-price-estimates
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: TonePerfect (Pronunciation Assessment API) API Rules
  rule_count: 14
  severity_counts:
    error: 12
    hint: 0
    info: 1
    warn: 1
  slug: toneperfect-rules
score:
  band: strong
  composite: 57.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 57.89
  coverage:
    artifact_dirs: 35
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 22.0
    contract_quality: 72.1
    developer_ergonomics: 41.9
    discoverability: 71.4
    operational_transparency: 38.1
  previous_composite: 57.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/toneperfect/toneperfect-2026-11-03T144851.png
security:
- kind: authentication
  name: TonePerfect (Pronunciation Assessment API) Authentication
  slug: toneperfect-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TonePerfect (Pronunciation Assessment API) Domain Security
  slug: toneperfect-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: toneperfect
tags:
- Company
- Artificial Intelligence
- Speech
- Language Learning
- Pronunciation
website: https://api.toneperfect.app
---
