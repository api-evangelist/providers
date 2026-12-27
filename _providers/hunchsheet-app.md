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
    openapi_examples: partial
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Hunch Agentic Access
  operation_count: 5
  slug: hunchsheet-app-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://hunchsheet.app
  baseurl_source: declared
  description: The Ask API from Hunch — 1 operation(s) for ask.
  name: Hunch Ask API
  slug: hunchsheet-app-ask-api
- baseURL: https://hunchsheet.app
  baseurl_source: declared
  description: The Balance API from Hunch — 1 operation(s) for balance.
  name: Hunch Balance API
  slug: hunchsheet-app-balance-api
- baseURL: https://hunchsheet.app
  baseurl_source: declared
  description: The Checkout API from Hunch — 1 operation(s) for checkout.
  name: Hunch Checkout API
  slug: hunchsheet-app-checkout-api
- baseURL: https://hunchsheet.app
  baseurl_source: declared
  description: The Quote API from Hunch — 1 operation(s) for quote.
  name: Hunch Quote API
  slug: hunchsheet-app-quote-api
- baseURL: https://hunchsheet.app
  baseurl_source: declared
  description: The Trial API from Hunch — 1 operation(s) for trial.
  name: Hunch Trial API
  slug: hunchsheet-app-trial-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/hunchsheet-app/capabilities/hunchsheet-app-capability-edges.yml
  title: Hunch Business Capability Map
  type: CapabilityMap
  url: capabilities/hunchsheet-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/hunchsheet-app/agentic-access/hunchsheet-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/hunchsheet-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/hunchsheet-app/plans/hunchsheet-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hunchsheet-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/hunchsheet-app/rules/hunchsheet-app-rules.yml
  title: ''
  type: Spectral
  url: rules/hunchsheet-app-rules.yml
- group: design
  href: https://artifacts.apis.io/hunchsheet-app/json-ld/hunchsheet-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/hunchsheet-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/hunchsheet-app/vocabulary/hunchsheet-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/hunchsheet-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/hunchsheet-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/hunchsheet-app/data-model/hunchsheet-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/hunchsheet-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/hunchsheet-app/errors/hunchsheet-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/hunchsheet-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/hunchsheet-app/conformance/hunchsheet-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hunchsheet-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hunchsheet-app/llms/hunchsheet-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hunchsheet-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/hunchsheet-app/well-known/hunchsheet-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hunchsheet-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/hunchsheet-app/hosts/hunchsheet-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hunchsheet-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/hunchsheet-app/vendors/hunchsheet-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hunchsheet-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hunchsheet.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hunchsheet.app/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://hunchsheet.app/docs
- group: docs
  title: ''
  type: APIReference
  url: https://hunchsheet.app/llms.txt
- group: auth
  href: https://artifacts.apis.io/hunchsheet-app/authentication/hunchsheet-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hunchsheet-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/hunchsheet-app/security/hunchsheet-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hunchsheet-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hunchsheet.app/
created: '2026-11-11'
description: Hunch provides AI-powered formulas for Google Sheets and Microsoft Excel that enable users to apply machine‑learning judgments directly within their spreadsheets. Users can ask questions, classify text, score rows, and pick options, with credits purchased for larger workloads. The service offers a free tier of 100 rows and paid plans starting at $29 for 5,000 rows, delivering fast, cached responses via TypeSafe's System One model. Hunch emphasizes privacy, storing only keys and minimal metadata, and integrates with both Google Workspace and Microsoft Office environments.
image: https://hunchsheet.app/og.png
json_schemas:
- name: AskRequest
  property_count: 5
  slug: hunchsheet-app-ask-request
- name: AskResponse
  property_count: 4
  slug: hunchsheet-app-ask-response
- name: BalanceResponse
  property_count: 3
  slug: hunchsheet-app-balance-response
- name: PaymentOffer
  property_count: 9
  slug: hunchsheet-app-payment-offer
- name: QuoteResponse
  property_count: 10
  slug: hunchsheet-app-quote-response
- name: TrialKeyResponse
  property_count: 6
  slug: hunchsheet-app-trial-key-response
jsonld:
- class_count: 9
  name: Hunchsheet App Context
  property_count: 41
  slug: hunchsheet-app-context
layout: provider
modified: '2026-11-11'
name: Hunch
nav: Providers
network: true
overview: 'Hunch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Ask API, Balance API, Checkout API, and 2 more. Tagged areas include Artificial Intelligence, Spreadsheets, Productivity, Software-as-a-Service, and Automation.


  The Hunch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hunch''s developer surface includes documentation, API reference, authentication, and 18 more developer resources.'
plans:
- name: Hunch Plans Pricing
  plan_count: 3
  slug: hunchsheet-app-plans-pricing
random_paper: 37
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: Hunch API Rules
  rule_count: 60
  severity_counts:
    error: 58
    hint: 0
    info: 1
    warn: 1
  slug: hunchsheet-app-rules
score:
  band: developing
  composite: 43.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.85
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 74.3
    developer_ergonomics: 29.7
    discoverability: 83.9
    operational_transparency: 0.0
  previous_composite: 43.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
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
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/hunchsheet-app/hunchsheet-app-2026-12-08T215439.png
security:
- kind: authentication
  name: Hunch Authentication
  slug: hunchsheet-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Hunch Domain Security
  slug: hunchsheet-app-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: hunchsheet-app-run-job
  slug: hunchsheet-app-run-job
  url: https://artifacts.apis.io/hunchsheet-app/skills/hunchsheet-app-run-job.md
slug: hunchsheet-app
tags:
- Artificial Intelligence
- Spreadsheets
- Productivity
- Software-as-a-Service
- Automation
- Company
website: https://hunchsheet.app/
---
