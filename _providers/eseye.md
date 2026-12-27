---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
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
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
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
  score: 35.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API reference for Eseye's IoT connectivity platform
  name: Eseye API
  slug: eseye-api-2
- description: Eseye API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-01); not the provider's own document.
  name: Eseye API
  slug: eseye-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/eseye/rules/eseye-rules.yml
  title: ''
  type: Spectral
  url: rules/eseye-rules.yml
- group: design
  href: https://artifacts.apis.io/eseye/json-ld/eseye-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/eseye-context.jsonld
- group: design
  href: https://artifacts.apis.io/eseye/vocabulary/eseye-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/eseye-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/eseye/data-model/eseye-data-model.yml
  title: ''
  type: DataModel
  url: data-model/eseye-data-model.yml
- group: design
  href: https://artifacts.apis.io/eseye/conventions/eseye-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eseye-conventions.yml
- group: auth
  href: https://artifacts.apis.io/eseye/authentication/eseye-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eseye-authentication.yml
- group: design
  href: https://artifacts.apis.io/eseye/conformance/eseye-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eseye-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eseye/llms/eseye-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eseye-llms.txt
- group: agent
  href: https://artifacts.apis.io/eseye/well-known/eseye-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eseye-well-known.yml
- group: other
  href: https://artifacts.apis.io/eseye/hosts/eseye-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eseye-hosts.yml
- group: other
  href: https://artifacts.apis.io/eseye/vendors/eseye-vendors.yml
  title: ''
  type: Vendors
  url: vendors/eseye-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eseye.com/company/policies/terms-conditions/
- group: operate
  title: ''
  type: Support
  url: https://www.eseye.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eseye.com/company/policies/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.eseye.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.eseye.com/resources/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.eseye.com/company/team/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.eseye.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.eseye.com/hera204/configure/setup-wizards
- group: docs
  title: ''
  type: Documentation
  url: https://docs.eseye.com/
- group: auth
  href: https://artifacts.apis.io/eseye/scopes/eseye-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/eseye-scopes.yml
- group: auth
  href: https://artifacts.apis.io/eseye/security/eseye-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eseye-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eseye.com
coverage:
  checked: '2026-12-01'
  detail: Docs are public but no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract was found.
  evidence:
  - status: 200
    url: https://docs.eseye.com/api-reference
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Eseye is a global leader in IoT connectivity and eSIM orchestration, providing a comprehensive platform for device management, connectivity services, and IoT solutions across multiple industries. Their offerings include the Infinity IoT Platform, AnyNet eSIM solutions, and a suite of services such as device certification, launchpad assistance, and managed connectivity for enterprises, automotive, energy, healthcare, and retail sectors. Eseye enables reliable, secure, and scalable IoT deployments worldwide, supporting MNOs and enterprises with advanced SIM management, global coverage, and dedicated support.
image: https://www.eseye.com/wp-content/uploads/2025/07/Eseye-Hero_Neon-Bridge-1440x902-1.jpg
json_schemas:
- name: GetApiV2SimIccidResponse
  property_count: 4
  slug: eseye-get-api-v2-sim-iccid-response
- name: GetApiV2SimResponse
  property_count: 5
  slug: eseye-get-api-v2-sim-response
- name: GetHera204ReferenceGlossaryMdResponse
  property_count: 1
  slug: eseye-get-hera204-reference-glossary-md-response
jsonld:
- class_count: 3
  name: Eseye Context
  property_count: 7
  slug: eseye-context
layout: provider
modified: '2026-12-01'
name: Eseye
nav: Providers
network: true
overview: 'Eseye is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include IoT, Connectivity, eSIM, Platform, and Enterprise.


  The Eseye catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Eseye''s developer surface includes authentication, support, pricing, API reference, getting-started guide, documentation, and 17 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Eseye API Rules
  rule_count: 44
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 4
  slug: eseye-rules
scopes:
- name: Eseye Scopes
  scope_count: 1
  slug: eseye-scopes
  summary_line: 1 scope · clientCredentials
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 28.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.07
  coverage:
    artifact_dirs: 20
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 44.2
    discoverability: 67.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.1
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
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Eseye Authentication
  slug: eseye-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Eseye Domain Security
  slug: eseye-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: eseye
tags:
- IoT
- Connectivity
- eSIM
- Platform
- Enterprise
website: https://www.eseye.com
---
