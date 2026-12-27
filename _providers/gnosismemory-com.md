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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Gnosis Memory API as documented publicly: 4 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Gnosis Memory API
  slug: gnosismemory-com-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/gnosismemory-com/plans/gnosismemory-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gnosismemory-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gnosismemory-com/rules/gnosismemory-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gnosismemory-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gnosismemory-com/json-ld/gnosismemory-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gnosismemory-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/gnosismemory-com/vocabulary/gnosismemory-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gnosismemory-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gnosismemory-com/data-model/gnosismemory-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gnosismemory-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/gnosismemory-com/authentication/gnosismemory-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gnosismemory-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/gnosismemory-com/conformance/gnosismemory-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gnosismemory-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gnosismemory-com/well-known/gnosismemory-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gnosismemory-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gnosismemory-com/hosts/gnosismemory-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gnosismemory-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gnosismemory-com/vendors/gnosismemory-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gnosismemory-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gnosismemory.com/terms
- group: auth
  title: ''
  type: Security
  url: https://gnosismemory.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gnosismemory.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://gnosismemory.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://gnosismemory.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://gnosismemory.com/setup
- group: auth
  href: https://artifacts.apis.io/gnosismemory-com/security/gnosismemory-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/gnosismemory-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/gnosismemory-com/security/gnosismemory-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gnosismemory-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gnosismemory.com/
coverage:
  checked: '2026-11-10'
  detail: Documentation is provided as HTML pages without any OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://gnosismemory.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Gnosis Memory provides portable, encrypted, and efficient AI memory solutions that persist across tools. It supports cross‑platform shared collections, structured tasks, and encryption by architecture. Compatible with Claude, ChatGPT, Cursor, and over 13 MCP‑compatible clients, it aims to streamline persistent AI context for developers and enterprises.
json_schemas:
- name: PostApiOpaqueRecoveryStoreRequest
  property_count: 1
  slug: gnosismemory-com-post-api-opaque-recovery-store-request
jsonld:
- class_count: 1
  name: Gnosismemory Com Context
  property_count: 1
  slug: gnosismemory-com-context
layout: provider
modified: '2026-11-10'
name: Gnosis Memory
nav: Providers
network: true
overview: 'Gnosis Memory is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Memory, Encryption, Cross-Platform, and Developer Tools.


  The Gnosis Memory catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Gnosis Memory''s developer surface includes authentication, pricing, documentation, getting-started guide, and 15 more developer resources.'
plans:
- name: Gnosis Memory Plans Pricing
  plan_count: 8
  slug: gnosismemory-com-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 74
  extends:
  - spectral:oas
  name: Gnosis Memory API Rules
  rule_count: 33
  severity_counts:
    error: 31
    hint: 0
    info: 1
    warn: 1
  slug: gnosismemory-com-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.91
      facet: regulatory
      mean: 15.1
      score: 27.8
      weight: 0.15
    base: 32.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.44
  coverage:
    artifact_dirs: 19
    catalog_earned: 58.2
    catalog_earned_first_party: 12.0
    catalog_gap: 56.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 19.7
    developer_ergonomics: 32.6
    discoverability: 53.6
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.4
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gnosismemory-com/gnosismemory-com-2026-12-08T212613.png
security:
- kind: authentication
  name: Gnosis Memory Authentication
  slug: gnosismemory-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Gnosis Memory Domain Security
  slug: gnosismemory-com-domain-security
  summary_line: TLSv1.3 · DNSSEC
- kind: vulnerability-disclosure
  name: Gnosis Memory Vulnerability Disclosure
  slug: gnosismemory-com-vulnerability-disclosure
  summary_line: no policy recorded
slug: gnosismemory-com
tags:
- Artificial Intelligence
- Memory
- Encryption
- Cross-Platform
- Developer Tools
- Company
website: https://gnosismemory.com/
---
