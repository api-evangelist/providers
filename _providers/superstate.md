---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    idempotency: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Programmatic access to Superstate data such as balances, transactions, and tokenized assets.
  name: Superstate API
  slug: superstate-api-2
- description: Superstate API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-18); not the provider's own document.
  name: Superstate API
  slug: superstate-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/superstate/rules/superstate-rules.yml
  title: ''
  type: Spectral
  url: rules/superstate-rules.yml
- group: design
  href: https://artifacts.apis.io/superstate/json-ld/superstate-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/superstate-context.jsonld
- group: design
  href: https://artifacts.apis.io/superstate/vocabulary/superstate-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/superstate-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/superstate/data-model/superstate-data-model.yml
  title: ''
  type: DataModel
  url: data-model/superstate-data-model.yml
- group: design
  href: https://artifacts.apis.io/superstate/conventions/superstate-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/superstate-conventions.yml
- group: design
  href: https://artifacts.apis.io/superstate/conventions/superstate-conventions.yml
  title: ''
  type: Conventions
  url: conventions/superstate-conventions.yml
- group: design
  href: https://artifacts.apis.io/superstate/conformance/superstate-conformance.yml
  title: ''
  type: Conformance
  url: conformance/superstate-conformance.yml
- group: agent
  href: https://artifacts.apis.io/superstate/llms/superstate-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/superstate-llms.txt
- group: agent
  href: https://artifacts.apis.io/superstate/well-known/superstate-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/superstate-well-known.yml
- group: other
  href: https://artifacts.apis.io/superstate/hosts/superstate-hosts.yml
  title: ''
  type: Hosts
  url: hosts/superstate-hosts.yml
- group: other
  href: https://artifacts.apis.io/superstate/vendors/superstate-vendors.yml
  title: ''
  type: Vendors
  url: vendors/superstate-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://superstate.com/newsroom
- group: start
  title: ''
  type: Login
  url: https://superstate.com/signin
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.superstate.com/investors/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.superstate.com\
- group: auth
  href: https://artifacts.apis.io/superstate/security/superstate-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/superstate-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/superstate/security/superstate-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superstate-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://superstate.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.superstate.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://superstate.com/terms
coverage:
  checked: '2026-12-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found despite accessible markdown documentation.
  evidence:
  - status: 404
    url: https://api.superstate.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Superstate provides a platform that tokenizes financial assets, enabling issuers and investors to access on‑chain capital markets. The service bridges traditional securities with crypto infrastructure, offering compliance tools, 24/7 trading, and integration options for wallets and exchanges. It aims to modernize fund management and expand investor reach globally.
image: https://assets.superstate.com/images/2025/09/02/og-home.jpg
json_schemas:
- name: PostV1AccountsOnboardEvmAddAllowlistRequest
  property_count: 7
  slug: superstate-post-v1-accounts-onboard-evm-add-allowlist-request
- name: PostV1AccountsOnboardEvmMockRequest
  property_count: 7
  slug: superstate-post-v1-accounts-onboard-evm-mock-request
- name: PostV1AccountsOnboardEvmRequest
  property_count: 7
  slug: superstate-post-v1-accounts-onboard-evm-request
- name: PostV1AccountsOnboardSvmAddAllowlistRequest
  property_count: 6
  slug: superstate-post-v1-accounts-onboard-svm-add-allowlist-request
- name: PostV1AccountsOnboardSvmMockRequest
  property_count: 6
  slug: superstate-post-v1-accounts-onboard-svm-mock-request
- name: PostV1AccountsOnboardSvmRequest
  property_count: 6
  slug: superstate-post-v1-accounts-onboard-svm-request
jsonld:
- class_count: 15
  name: Superstate Context
  property_count: 13
  slug: superstate-context
layout: provider
modified: '2026-12-17'
name: Superstate
nav: Providers
network: true
overview: 'Superstate is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Tokenization, Cryptocurrency, Finance, and Asset Management.


  The Superstate catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Superstate''s developer surface includes getting-started guide, documentation, and 18 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Superstate API Rules
  rule_count: 47
  severity_counts:
    error: 44
    hint: 0
    info: 2
    warn: 1
  slug: superstate-rules
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 15.1
      score: 18.5
      weight: 0.15
    base: 27.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.75
  coverage:
    artifact_dirs: 18
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 27.4
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.7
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
    score: 18.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Superstate Domain Security
  slug: superstate-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Superstate Trust Center
  slug: superstate-trust-center
  summary_line: trust center published
slug: superstate
tags:
- Company
- Tokenization
- Cryptocurrency
- Finance
- Asset Management
website: https://superstate.com
---
