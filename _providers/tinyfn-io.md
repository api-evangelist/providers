---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 18.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: TinyFn API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: TinyFn API
  slug: tinyfn-io-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/tinyfn-io/rules/tinyfn-io-rules.yml
  title: ''
  type: Spectral
  url: rules/tinyfn-io-rules.yml
- group: design
  href: https://artifacts.apis.io/tinyfn-io/json-ld/tinyfn-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/tinyfn-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/tinyfn-io/vocabulary/tinyfn-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/tinyfn-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/tinyfn-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tinyfn-io/data-model/tinyfn-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/tinyfn-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/tinyfn-io/authentication/tinyfn-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tinyfn-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/tinyfn-io/conformance/tinyfn-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tinyfn-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tinyfn-io/llms/tinyfn-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tinyfn-io-llms.txt
- group: other
  href: https://artifacts.apis.io/tinyfn-io/hosts/tinyfn-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tinyfn-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/tinyfn-io/vendors/tinyfn-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tinyfn-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tinyfn.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tinyfn.io/privacy
- group: start
  title: ''
  type: Login
  url: https://tinyfn.io/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tinyfn
- group: company
  title: ''
  type: Blog
  url: https://tinyfn.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://tinyfn.io/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.tinyfn.io/
- group: docs
  title: ''
  type: APIReference
  url: https://tinyfn.io/docs/api-reference/validation-utilities/validate-email
- group: auth
  href: https://artifacts.apis.io/tinyfn-io/security/tinyfn-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tinyfn-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tinyfn.io/
created: '2026-11-26'
description: TinyFn provides a suite of over 500 deterministic Model Context Protocol (MCP) tools for AI agents, covering math, timezone conversion, input validation, statistics, hashing, encoding, unit conversion, string manipulation, date/time calculations, color utilities, JSON processing and more. These utilities are offered via a RESTful API designed for seamless integration into AI workflows, enabling reliable, repeatable operations without external dependencies.
image: https://tinyfn.io/static/images/og-image.png
json_schemas:
- name: GetV1DatetimeNowResponse
  property_count: 2
  slug: tinyfn-io-get-v1-datetime-now-response
- name: GetV1EncodeRot13Response
  property_count: 2
  slug: tinyfn-io-get-v1-encode-rot13-response
- name: GetV1HashAllResponse
  property_count: 2
  slug: tinyfn-io-get-v1-hash-all-response
- name: GetV1HashHashidResponse
  property_count: 2
  slug: tinyfn-io-get-v1-hash-hashid-response
- name: GetV1HashHmacMd5Response
  property_count: 2
  slug: tinyfn-io-get-v1-hash-hmac-md5-response
- name: GetV1HashMd5Response
  property_count: 2
  slug: tinyfn-io-get-v1-hash-md5-response
jsonld:
- class_count: 24
  name: Tinyfn Io Context
  property_count: 2
  slug: tinyfn-io-context
layout: provider
modified: '2026-11-26'
name: TinyFn
nav: Providers
network: true
overview: 'TinyFn is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Tools, MCP, and Utilities.


  The TinyFn catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TinyFn''s developer surface includes authentication, engineering blog, getting-started guide, documentation, API reference, and 15 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: TinyFn API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: tinyfn-io-rules
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.26
      facet: regulatory
      mean: 13.2
      score: 14.9
      weight: 0.15
    base: 30.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.52
  coverage:
    artifact_dirs: 20
    catalog_earned: 49.8
    catalog_earned_first_party: 0.0
    catalog_gap: 65.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 25.2
    developer_ergonomics: 48.1
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.5
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 14.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: TinyFn Authentication
  slug: tinyfn-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: TinyFn Domain Security
  slug: tinyfn-io-domain-security
  summary_line: TLSv1.3
slug: tinyfn-io
tags:
- Artificial Intelligence
- Tools
- MCP
- Utilities
website: https://tinyfn.io/
---
