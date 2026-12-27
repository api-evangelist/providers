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
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    mcp_server: documented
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
  score: 17.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: MCP server exposing Front-End Checklist rules to AI agents
  name: Front-End Checklist MCP
  slug: front-end-checklist-mcp
- description: 'Front-End Checklist API as documented publicly: 5 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: Front-End Checklist API
  slug: frontendchecklist-io-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/frontendchecklist-io/rules/frontendchecklist-io-rules.yml
  title: ''
  type: Spectral
  url: rules/frontendchecklist-io-rules.yml
- group: design
  href: https://artifacts.apis.io/frontendchecklist-io/json-ld/frontendchecklist-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/frontendchecklist-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/frontendchecklist-io/vocabulary/frontendchecklist-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/frontendchecklist-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/frontendchecklist-io/data-model/frontendchecklist-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/frontendchecklist-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/frontendchecklist-io/conformance/frontendchecklist-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/frontendchecklist-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/frontendchecklist-io/llms/frontendchecklist-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/frontendchecklist-io-llms.txt
- group: other
  href: https://artifacts.apis.io/frontendchecklist-io/a2a/frontendchecklist-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/frontendchecklist-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/frontendchecklist-io/mcp/frontendchecklist-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/frontendchecklist-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/frontendchecklist-io/hosts/frontendchecklist-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frontendchecklist-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/frontendchecklist-io/vendors/frontendchecklist-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/frontendchecklist-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://frontendchecklist.io/terms
- group: auth
  title: ''
  type: Security
  url: https://frontendchecklist.io/rules/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://frontendchecklist.io/privacy
- group: auth
  href: https://artifacts.apis.io/frontendchecklist-io/security/frontendchecklist-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frontendchecklist-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://frontendchecklist.io/
- group: docs
  title: ''
  type: Documentation
  url: https://frontendchecklist.io/guide
- group: docs
  title: ''
  type: APIReference
  url: https://frontendchecklist.io/mcp
coverage:
  checked: '2026-11-09'
  detail: Documentation pages are static HTML without machine‑readable OpenAPI/AsyncAPI/GraphQL specs.
  evidence:
  - status: 200
    url: https://frontendchecklist.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-08'
description: Front-End Checklist is an open-source project created by David Dias to provide developers with a comprehensive set of best‑practice rules for modern web development. It covers accessibility, performance, security, privacy, SEO, and more across 350+ curated rules, helping teams ship high‑quality front‑ends efficiently. The community‑driven checklist is MIT‑licensed and integrates with AI tools via MCP.
image: https://frontendchecklist.io/og-image.png
json_schemas:
- name: GetUserResponse
  property_count: 2
  slug: frontendchecklist-io-get-user-response
- name: GetUsersIdResponse
  property_count: 2
  slug: frontendchecklist-io-get-users-id-response
- name: GetUsersResponse
  property_count: 1
  slug: frontendchecklist-io-get-users-response
- name: PostApiUsersRequest
  property_count: 2
  slug: frontendchecklist-io-post-api-users-request
- name: PostApiUsersResponse
  property_count: 2
  slug: frontendchecklist-io-post-api-users-response
jsonld:
- class_count: 5
  name: Frontendchecklist Io Context
  property_count: 4
  slug: frontendchecklist-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.frontendchecklist.io.
  name: Front-End Checklist MCP Server
  slug: frontendchecklist-io-mcp-yml
modified: '2026-11-08'
name: Front-End Checklist
nav: Providers
network: true
overview: 'Front-End Checklist is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Frontend, Web Development, Accessibility, and Performance.


  The Front-End Checklist catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Front-End Checklist''s developer surface includes documentation, API reference, and 15 more developer resources.'
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Front-End Checklist API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: frontendchecklist-io-rules
score:
  band: emerging
  composite: 23.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 23.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.72
  coverage:
    artifact_dirs: 17
    catalog_earned: 54.8
    catalog_earned_first_party: 0.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 23.9
    developer_ergonomics: 16.3
    discoverability: 66.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/frontendchecklist-io/frontendchecklist-io-2026-12-08T210902.png
security:
- kind: domain-security
  name: Front-End Checklist Domain Security
  slug: frontendchecklist-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: frontendchecklist-io
tags:
- Company
- Frontend
- Web Development
- Accessibility
- Performance
- Open Source
website: https://frontendchecklist.io/
---
