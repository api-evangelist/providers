---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    event_surface_described: verified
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 55.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Guarita Agentic Access
  operation_count: 8
  slug: guarita-dev-agentic-access
  summary_line: 8 operations · 2 acting
api_count: 1
apis:
- baseURL: https://api.guarita.dev/v1/public
  baseurl_source: declared
  description: Os apps (hostnames) monitorados.
  name: Guarita Apps API
  slug: guarita-dev-apps-api
- baseURL: https://api.guarita.dev/v1/public
  baseurl_source: declared
  description: A chave e a conta dona dela.
  name: Guarita Conta API
  slug: guarita-dev-conta-api
- baseURL: https://api.guarita.dev/v1/public
  baseurl_source: declared
  description: O relatório completo de uma ronda, em JSON e em PDF.
  name: Guarita Relatório API
  slug: guarita-dev-relat-rio-api
- baseURL: https://api.guarita.dev/v1/public
  baseurl_source: declared
  description: Histórico, disparo, estado e cancelamento de rondas.
  name: Guarita Rondas API
  slug: guarita-dev-rondas-api
artifact_total: 20
asyncapis:
- description: ''
  name: Guarita Dev Webhooks
  slug: guarita-dev-webhooks
common:
- group: other
  href: https://artifacts.apis.io/guarita-dev/capabilities/guarita-dev-capability-edges.yml
  title: Guarita Business Capability Map
  type: CapabilityMap
  url: capabilities/guarita-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/guarita-dev/agentic-access/guarita-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/guarita-dev-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/guarita-dev/rate-limits/guarita-dev-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/guarita-dev-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/guarita-dev/plans/guarita-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/guarita-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/guarita-dev/rules/guarita-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/guarita-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/guarita-dev/json-ld/guarita-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/guarita-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/guarita-dev/vocabulary/guarita-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/guarita-dev-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/guarita-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/guarita-dev/asyncapi/guarita-dev-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/guarita-dev-webhooks.yml
- group: design
  href: https://artifacts.apis.io/guarita-dev/data-model/guarita-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/guarita-dev-data-model.yml
- group: operate
  href: https://artifacts.apis.io/guarita-dev/changelog/guarita-dev-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/guarita-dev-changelog.yml
- group: design
  href: https://artifacts.apis.io/guarita-dev/conventions/guarita-dev-conventions.yml
  title: ''
  type: Conventions
  url: conventions/guarita-dev-conventions.yml
- group: auth
  href: https://artifacts.apis.io/guarita-dev/security/guarita-dev-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/guarita-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/guarita-dev/authentication/guarita-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/guarita-dev-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.guarita.dev/docs/api/versioning
- group: design
  href: https://artifacts.apis.io/guarita-dev/lifecycle/guarita-dev-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/guarita-dev-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/guarita-dev/errors/guarita-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/guarita-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/guarita-dev/conformance/guarita-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/guarita-dev-conformance.yml
- group: auth
  href: https://artifacts.apis.io/guarita-dev/well-known/guarita-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/guarita-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/guarita-dev/well-known/guarita-dev-guarita-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/guarita-dev-guarita-security.txt
- group: agent
  href: https://artifacts.apis.io/guarita-dev/well-known/guarita-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/guarita-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/guarita-dev/hosts/guarita-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/guarita-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/guarita-dev/vendors/guarita-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/guarita-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.guarita.dev/legal/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.guarita.dev/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.guarita.dev/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.guarita.dev/pricing
- group: start
  title: ''
  type: Login
  url: https://www.guarita.dev/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.guarita.dev/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://guarita.dev/docs/api/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.guarita.dev/docs/api/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://www.guarita.dev/docs/api/reference
- group: auth
  href: https://artifacts.apis.io/guarita-dev/security/guarita-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/guarita-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/guarita-dev/security/guarita-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/guarita-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://guarita.dev/
created: '2026-11-10'
description: Guarita provides automated penetration testing for applications built with AI. It offers dozens of checks on your app, delivering each finding explained in Portuguese by experts. Targeted at developers leveraging artificial intelligence, the service scans for security weaknesses, misconfigurations, and vulnerable code patterns, helping teams improve their AI‑driven products. Based in Brazil, Guarita emphasizes continuous security monitoring and easy integration into development pipelines.
image: https://guarita.dev/opengraph-image?v=20261014
json_schemas:
- name: Me
  property_count: 4
  slug: guarita-dev-me
- name: Report
  property_count: 7
  slug: guarita-dev-report
- name: ScanCanceled
  property_count: 3
  slug: guarita-dev-scan-canceled
- name: ScanCreateRequest
  property_count: 9
  slug: guarita-dev-scan-create-request
- name: ScanCreated
  property_count: 2
  slug: guarita-dev-scan-created
- name: Scan
  property_count: 8
  slug: guarita-dev-scan
jsonld:
- class_count: 30
  name: Guarita Dev Context
  property_count: 117
  slug: guarita-dev-context
layout: provider
modified: '2026-11-10'
name: Guarita
nav: Providers
network: true
overview: 'Guarita publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Apps API, Conta API, Relatório API, and 1 more. Tagged areas include Company.


  The Guarita catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Guarita''s developer surface includes changelog, authentication, support, pricing, documentation, getting-started guide, API reference, and 28 more developer resources.'
plans:
- name: Guarita Plans Pricing
  plan_count: 4
  slug: guarita-dev-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 6
  name: Guarita Rate Limits
  slug: guarita-dev-rate-limits
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Guarita API Rules
  rule_count: 73
  severity_counts:
    error: 63
    hint: 0
    info: 7
    warn: 3
  slug: guarita-dev-rules
score:
  band: strong
  composite: 60.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.04
      facet: regulatory
      mean: 15.1
      score: 28.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.38
  coverage:
    artifact_dirs: 27
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 77.7
    developer_ergonomics: 45.9
    discoverability: 67.9
    operational_transparency: 66.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 60.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/guarita-dev/guarita-dev-2026-12-08T213538.png
security:
- kind: authentication
  name: Guarita Authentication
  slug: guarita-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Guarita Domain Security
  slug: guarita-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Guarita Vulnerability Disclosure
  slug: guarita-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: guarita-dev-run-ronda
  slug: guarita-dev-run-ronda
  url: https://artifacts.apis.io/guarita-dev/skills/guarita-dev-run-ronda.md
slug: guarita-dev
tags:
- Company
website: https://guarita.dev/
---
