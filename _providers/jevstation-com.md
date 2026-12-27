---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 18.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Public API for JevStation providing access to model evaluation, credit usage, and workspace management.
  name: JevStation API
  slug: api
- description: 'JevStation API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-13); not the provider''s own document.'
  name: JevStation API
  slug: jevstation-com-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/jevstation-com/capabilities/jevstation-com-capability-edges.yml
  title: JevStation Business Capability Map
  type: CapabilityMap
  url: capabilities/jevstation-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/jevstation-com/plans/jevstation-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jevstation-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/jevstation-com/rules/jevstation-com-rules.yml
  title: ''
  type: Spectral
  url: rules/jevstation-com-rules.yml
- group: design
  href: https://artifacts.apis.io/jevstation-com/json-ld/jevstation-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/jevstation-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/jevstation-com/vocabulary/jevstation-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/jevstation-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/jevstation-com/data-model/jevstation-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/jevstation-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/jevstation-com/security/jevstation-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/jevstation-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jevstation-com/authentication/jevstation-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jevstation-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/jevstation-com/conformance/jevstation-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jevstation-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/jevstation-com/llms/jevstation-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jevstation-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/jevstation-com/well-known/jevstation-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jevstation-com-security.txt
- group: agent
  href: https://artifacts.apis.io/jevstation-com/well-known/jevstation-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jevstation-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/jevstation-com/hosts/jevstation-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jevstation-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/jevstation-com/vendors/jevstation-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jevstation-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jevstation.com/terms-of-service
- group: start
  title: ''
  type: Sandbox
  url: https://jevstation.com/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jevstation.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://jevstation.com/pricing
- group: start
  title: ''
  type: Login
  url: https://jevstation.com/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://jevstation.com/docs
- group: company
  title: ''
  type: Blog
  url: https://jevstation.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://jevstation.com/blog/jev-seo-audit-tool
- group: auth
  href: https://artifacts.apis.io/jevstation-com/security/jevstation-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jevstation-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jevstation-com/security/jevstation-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jevstation-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jevstation.com/
coverage:
  checked: '2026-11-13'
  detail: Documentation pages are public but no machine‑readable OpenAPI, GraphQL, AsyncAPI or gRPC specs were found.
  evidence:
  - status: 200
    url: https://jevstation.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: JevStation provides a workspace for running the Jev typed‑question model, offering structured answers, credit‑metered evaluations, saved threads, and shared playbooks. It integrates TypeSafe’s System One model via a cloud‑native platform built on Cloudflare Workers, with a public API, documentation, pricing, and support resources. The service emphasizes transparency, independent operation, and clear usage limits.
image: https://jevstation.com/og-image.png
json_schemas:
- name: PostApiV1SystemoneRequest
  property_count: 3
  slug: jevstation-com-post-api-v1-systemone-request
jsonld:
- class_count: 1
  name: Jevstation Com Context
  property_count: 3
  slug: jevstation-com-context
layout: provider
modified: '2026-11-12'
name: JevStation
nav: Providers
network: true
overview: 'JevStation is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Workspace, Structured Answers, and Credit Metered.


  The JevStation catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  JevStation''s developer surface includes authentication, sandbox, pricing, documentation, engineering blog, getting-started guide, and 19 more developer resources.'
plans:
- name: JevStation Plans Pricing
  plan_count: 3
  slug: jevstation-com-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: JevStation API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: jevstation-com-rules
score:
  band: developing
  composite: 40.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 38.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.71
  coverage:
    artifact_dirs: 22
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 19.7
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.7
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: JevStation Authentication
  slug: jevstation-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: JevStation Domain Security
  slug: jevstation-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: JevStation Vulnerability Disclosure
  slug: jevstation-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: jevstation-com
tags:
- Company
- Artificial Intelligence
- Workspace
- Structured Answers
- Credit Metered
website: https://jevstation.com/
---
