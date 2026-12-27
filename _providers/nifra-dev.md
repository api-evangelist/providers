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
    operation_distinctiveness: false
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Nifra API as documented publicly: 19 operations. Contract generated from the documentation by API Evangelist (2026-11-19); not the provider''s own document.'
  name: Nifra API
  slug: nifra-dev-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/nifra-dev/rules/nifra-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/nifra-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/nifra-dev/json-ld/nifra-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nifra-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/nifra-dev/vocabulary/nifra-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nifra-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/nifra-dev/data-model/nifra-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nifra-dev-data-model.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/nifrajs/nifra/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/nifra-dev/authentication/nifra-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nifra-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/nifra-dev/conformance/nifra-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nifra-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nifra-dev/llms/nifra-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nifra-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/nifra-dev/well-known/nifra-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/nifra-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/nifra-dev/well-known/nifra-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nifra-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/nifra-dev/hosts/nifra-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/nifra-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/nifra-dev/vendors/nifra-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/nifra-dev-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nifra.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nifra.dev/privacy
- group: auth
  href: https://artifacts.apis.io/nifra-dev/security/nifra-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/nifra-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/nifra-dev/security/nifra-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nifra-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://nifra.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://nifra.dev/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://nifra.dev/docs
- group: company
  title: ''
  type: Blog
  url: https://nifra.dev/blog
- group: operate
  title: ''
  type: Support
  url: https://nifra.dev/contact
created: '2026-11-19'
description: Nifra is the AI‑native full‑stack TypeScript framework that provides a typed client, comprehensive documentation, MCP tools, and a security policy. It enables developers to build one application across Bun, Node, Deno, and edge runtimes, supporting multiple UI libraries and offering a contract‑first API approach with typed APIs and full‑stack SSR.
image: https://nifra.dev/assets/og.jpg
json_schemas:
- name: PostApiSyncRequest
  property_count: 1
  slug: nifra-dev-post-api-sync-request
- name: PostApiSyncResponse
  property_count: 2
  slug: nifra-dev-post-api-sync-response
- name: PostChargeResponse
  property_count: 2
  slug: nifra-dev-post-charge-response
- name: PostNifraFnTodosAddtodoRequest
  property_count: 1
  slug: nifra-dev-post-nifra-fn-todos-addtodo-request
- name: PostNotesRequest
  property_count: 2
  slug: nifra-dev-post-notes-request
- name: PostSessionCreateResponse
  property_count: 2
  slug: nifra-dev-post-session-create-response
jsonld:
- class_count: 10
  name: Nifra Dev Context
  property_count: 11
  slug: nifra-dev-context
layout: provider
modified: '2026-11-19'
name: Nifra
nav: Providers
network: true
overview: 'Nifra is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, TypeScript, Framework, and Full-Stack.


  The Nifra catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Nifra''s developer surface includes authentication, documentation, getting-started guide, engineering blog, support, and 16 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Nifra API Rules
  rule_count: 37
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 1
  slug: nifra-dev-rules
score:
  band: thin
  composite: 31.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    base: 29.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.25
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.3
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
  name: Nifra Authentication
  slug: nifra-dev-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Nifra Domain Security
  slug: nifra-dev-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Nifra Vulnerability Disclosure
  slug: nifra-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: nifra-dev
tags:
- Company
- Artificial Intelligence
- TypeScript
- Framework
- Full-Stack
- Open Source
website: https://nifra.dev/
---
