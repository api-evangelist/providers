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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: quarter
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation and developer portal for XMemo
  name: XMemo API
  slug: xmemo-api
- description: XMemo API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-29); not the provider's own document.
  name: XMemo API
  slug: xmemo-dev-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/xmemo-dev/rules/xmemo-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/xmemo-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/xmemo-dev/json-ld/xmemo-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xmemo-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/xmemo-dev/vocabulary/xmemo-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xmemo-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/xmemo-dev/data-model/xmemo-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xmemo-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/xmemo-dev/cli/xmemo-dev-cli.yml
  title: ''
  type: CLI
  url: cli/xmemo-dev-cli.yml
- group: auth
  href: https://artifacts.apis.io/xmemo-dev/authentication/xmemo-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xmemo-dev-authentication.yml
- group: design
  href: https://artifacts.apis.io/xmemo-dev/conformance/xmemo-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xmemo-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xmemo-dev/llms/xmemo-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xmemo-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/xmemo-dev/a2a/xmemo-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/xmemo-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/xmemo-dev/well-known/xmemo-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xmemo-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/xmemo-dev/hosts/xmemo-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xmemo-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/xmemo-dev/vendors/xmemo-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xmemo-dev-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://xmemo.dev/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xmemo.dev/legal/tos
- group: operate
  title: ''
  type: Support
  url: https://xmemo.dev/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xmemo.dev/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://xmemo.dev/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://xmemo.dev/product/changelog
- group: start
  title: ''
  type: Login
  url: https://xmemo.dev/login
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.xmemo.dev/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.xmemo.dev/
- group: auth
  href: https://artifacts.apis.io/xmemo-dev/security/xmemo-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xmemo-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xmemo.dev/
coverage:
  checked: '2026-11-29'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 404
    url: https://api.xmemo.dev/openapi.json
  - status: 404
    url: https://api.xmemo.dev/openapi.yaml
  - status: 404
    url: https://api.xmemo.dev/swagger.json
  - status: 404
    url: https://api.xmemo.dev/v1/openapi.json
  - status: 404
    url: https://api.xmemo.dev/api-docs
  - status: 404
    url: https://api.xmemo.dev/redoc
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: XMemo, developed by Yonro Co., Ltd., provides a Memory OS that enables AI agents and assistants to share persistent, cross‑agent memory. It offers an MCP endpoint, OAuth‑scoped tokens, data export, deletion controls, and a developer‑friendly API for building agents that can remember preferences, project decisions, tasks, and knowledge across multiple AI tools.
image: https://xmemo.dev/images/og-xmemo-summary-large.png
json_schemas:
- name: PatchV1MemoriesMemoryidRequest
  property_count: 24
  slug: xmemo-dev-patch-v1-memories-memoryid-request
- name: PostV1ProjectsProjectidDecisionsDecisionidReopenResponse
  property_count: 21
  slug: xmemo-dev-post-v1-projects-projectid-decisions-decisionid-reopen-response
- name: PostV1ProjectsProjectidDecisionsDecisionidResolveResponse
  property_count: 21
  slug: xmemo-dev-post-v1-projects-projectid-decisions-decisionid-resolve-response
- name: PostV1ProjectsProjectidDecisionsDecisionidSupersedeResponse
  property_count: 21
  slug: xmemo-dev-post-v1-projects-projectid-decisions-decisionid-supersede-response
- name: PostV1ProjectsProjectidDecisionsResponse
  property_count: 21
  slug: xmemo-dev-post-v1-projects-projectid-decisions-response
- name: PostV1RecallContextRequest
  property_count: 13
  slug: xmemo-dev-post-v1-recall-context-request
jsonld:
- class_count: 41
  name: Xmemo Dev Context
  property_count: 113
  slug: xmemo-dev-context
layout: provider
modified: '2026-11-28'
name: XMemo
nav: Providers
network: true
overview: 'XMemo is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Memory, Artificial Intelligence, Agents, and MCP.


  The XMemo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  XMemo''s developer surface includes CLI, authentication, support, pricing, changelog, getting-started guide, documentation, and 16 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: XMemo API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: xmemo-dev-rules
score:
  band: thin
  composite: 38.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.46
      facet: regulatory
      mean: 15.1
      score: 24.8
      weight: 0.15
    base: 37.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.5
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 46.5
    discoverability: 75.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.5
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
    score: 24.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: XMemo Authentication
  slug: xmemo-dev-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: XMemo Domain Security
  slug: xmemo-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: xmemo-dev
tags:
- Company
- Memory
- Artificial Intelligence
- Agents
- MCP
website: https://xmemo.dev/
---
