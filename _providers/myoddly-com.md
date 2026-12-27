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
    consent_identity: deployed
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: derived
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: oddly Agentic Access
  operation_count: 13
  slug: myoddly-com-agentic-access
  summary_line: 13 operations · 1 acting
api_count: 1
apis:
- baseURL: https://myoddly.com
  baseurl_source: declared
  description: The operator's action queue.
  name: oddly Action Cards API
  slug: myoddly-com-action-cards-api
- baseURL: https://myoddly.com
  baseurl_source: declared
  description: Dry-run and verify deterministic action plans.
  name: oddly Actions API
  slug: myoddly-com-actions-api
- baseURL: https://myoddly.com
  baseurl_source: declared
  description: Cross-tenant cohort benchmarks.
  name: oddly Benchmarks API
  slug: myoddly-com-benchmarks-api
- baseURL: https://myoddly.com
  baseurl_source: declared
  description: Per-channel stats and the growth-path recommendation.
  name: oddly Channels API
  slug: myoddly-com-channels-api
- baseURL: https://myoddly.com
  baseurl_source: declared
  description: 'The metered corpus: citable benchmark claims, billed per answer served.'
  name: oddly Data API
  slug: myoddly-com-data-api
- baseURL: https://myoddly.com
  baseurl_source: declared
  description: Per-variant product margins and cost coverage.
  name: oddly Margins API
  slug: myoddly-com-margins-api
- baseURL: https://myoddly.com
  baseurl_source: declared
  description: Playbook run history and rule coverage.
  name: oddly Playbooks API
  slug: myoddly-com-playbooks-api
- baseURL: https://myoddly.com
  baseurl_source: declared
  description: Margin-aware prescriptive recommendations and held-mutate previews.
  name: oddly Prescriptions API
  slug: myoddly-com-prescriptions-api
artifact_total: 21
common:
- group: agent
  href: https://artifacts.apis.io/myoddly-com/agentic-access/myoddly-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/myoddly-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/myoddly-com/plans/myoddly-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/myoddly-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/myoddly-com/rules/myoddly-com-rules.yml
  title: ''
  type: Spectral
  url: rules/myoddly-com-rules.yml
- group: design
  href: https://artifacts.apis.io/myoddly-com/json-ld/myoddly-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/myoddly-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/myoddly-com/vocabulary/myoddly-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/myoddly-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/myoddly-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/myoddly-com/data-model/myoddly-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/myoddly-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/myoddly-com/changelog/myoddly-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/myoddly-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/myoddly-com/conventions/myoddly-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/myoddly-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/myoddly-com/conventions/myoddly-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/myoddly-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.myoddly.com/
- group: design
  href: https://artifacts.apis.io/myoddly-com/errors/myoddly-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/myoddly-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/myoddly-com/conformance/myoddly-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/myoddly-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/myoddly-com/llms/myoddly-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/myoddly-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/myoddly-com/well-known/myoddly-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/myoddly-com-security.txt
- group: agent
  href: https://artifacts.apis.io/myoddly-com/well-known/myoddly-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/myoddly-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/myoddly-com/hosts/myoddly-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/myoddly-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/myoddly-com/vendors/myoddly-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/myoddly-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://myoddly.com/legal/terms/
- group: auth
  title: ''
  type: Security
  url: https://myoddly.com/legal/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://myoddly.com/legal/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://myoddly.com/pricing
- group: start
  title: ''
  type: Login
  url: https://myoddly.com/login/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://myoddly.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://myoddly.com/developers/reference/
- group: auth
  href: https://artifacts.apis.io/myoddly-com/authentication/myoddly-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/myoddly-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/myoddly-com/security/myoddly-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/myoddly-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/myoddly-com/security/myoddly-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/myoddly-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/myoddly-com/security/myoddly-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/myoddly-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://myoddly.com/
created: '2026-11-18'
description: Oddly provides a verification layer for AI agents, ensuring every agent action is recorded, gated, sealed, and anchored immutably. The platform offers tools for payments, sign‑in, and compliance, allowing developers to integrate trustworthy action receipts into their applications without requiring API keys or accounts.
image: https://myoddly.com/assets/og-image.png
json_schemas:
- name: DryRunRequest
  property_count: 7
  slug: myoddly-com-dry-run-request
- name: Envelope
  property_count: 2
  slug: myoddly-com-envelope
- name: PrescriptionDryRunRequest
  property_count: 2
  slug: myoddly-com-prescription-dry-run-request
jsonld:
- class_count: 5
  name: Myoddly Com Context
  property_count: 14
  slug: myoddly-com-context
layout: provider
modified: '2026-11-18'
name: oddly
nav: Providers
network: true
overview: 'oddly publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Action Cards API, Actions API, Benchmarks API, and 5 more. Tagged areas include Artificial Intelligence, Verification, Data Integrity, Compliance, and Platform.


  The oddly catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  oddly''s developer surface includes changelog, pricing, API reference, authentication, and 26 more developer resources.'
plans:
- name: oddly Plans Pricing
  plan_count: 5
  slug: myoddly-com-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 102
  extends:
  - spectral:oas
  name: oddly API Rules
  rule_count: 61
  severity_counts:
    error: 58
    hint: 0
    info: 2
    warn: 1
  slug: myoddly-com-rules
score:
  band: strong
  composite: 58.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.55
      facet: regulatory
      mean: 15.1
      score: 32.1
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 54.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.75
  coverage:
    artifact_dirs: 23
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 35.6
    contract_quality: 70.1
    developer_ergonomics: 29.7
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.7
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
security:
- kind: authentication
  name: oddly Authentication
  slug: myoddly-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: oddly Domain Security
  slug: myoddly-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: oddly Vulnerability Disclosure
  slug: myoddly-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: oddly Trust Center
  slug: myoddly-com-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 2
skills:
- name: myoddly-com-prescriptions-preview
  slug: myoddly-com-prescriptions-preview
  url: https://artifacts.apis.io/myoddly-com/skills/myoddly-com-prescriptions-preview.md
- name: myoddly-com-preview-and-verify-action
  slug: myoddly-com-preview-and-verify-action
  url: https://artifacts.apis.io/myoddly-com/skills/myoddly-com-preview-and-verify-action.md
slug: myoddly-com
tags:
- Artificial Intelligence
- Verification
- Data Integrity
- Compliance
- Platform
website: https://myoddly.com/
---
