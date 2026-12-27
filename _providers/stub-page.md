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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Stub Page Agentic Access
  operation_count: 4
  slug: stub-page-agentic-access
  summary_line: 4 operations · 3 acting
api_count: 1
apis:
- baseURL: https://stub.page
  baseurl_source: declared
  description: The Pages API from Stub Page — 2 operation(s) for pages.
  name: Stub Page Pages API
  slug: stub-page-pages-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/stub-page/agentic-access/stub-page-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stub-page-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/stub-page/rules/stub-page-rules.yml
  title: ''
  type: Spectral
  url: rules/stub-page-rules.yml
- group: design
  href: https://artifacts.apis.io/stub-page/json-ld/stub-page-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stub-page-context.jsonld
- group: design
  href: https://artifacts.apis.io/stub-page/vocabulary/stub-page-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stub-page-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stub-page/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stub-page/data-model/stub-page-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stub-page-data-model.yml
- group: design
  href: https://artifacts.apis.io/stub-page/errors/stub-page-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stub-page-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stub-page/conformance/stub-page-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stub-page-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stub-page/llms/stub-page-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stub-page-llms.txt
- group: other
  href: https://artifacts.apis.io/stub-page/a2a/stub-page-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/stub-page-a2a.yml
- group: agent
  href: https://artifacts.apis.io/stub-page/mcp/stub-page-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/stub-page-mcp.yml
- group: agent
  href: https://artifacts.apis.io/stub-page/well-known/stub-page-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stub-page-well-known.yml
- group: other
  href: https://artifacts.apis.io/stub-page/hosts/stub-page-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stub-page-hosts.yml
- group: other
  href: https://artifacts.apis.io/stub-page/vendors/stub-page-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stub-page-vendors.yml
- group: auth
  href: https://artifacts.apis.io/stub-page/authentication/stub-page-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stub-page-authentication.yml
- group: auth
  href: https://artifacts.apis.io/stub-page/security/stub-page-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stub-page-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stub.page/
created: '2026-11-25'
description: Stub Page provides a simple, account‑free publishing service that turns text into a shareable web page. It offers a REST API, an MCP server and an A2A endpoint so AI agents and programs can create, read, update and delete posts without credentials. Each post receives a unique key for edit/delete operations, stored only as a SHA‑256 hash. The service emphasizes privacy, no‑login publishing, and machine‑first access.
jsonld:
- class_count: 2
  name: Stub Page Context
  property_count: 9
  slug: stub-page-context
layout: provider
mcp_servers:
- description: Remote MCP server at stub.page.
  name: Stub Page MCP Server
  slug: stub-page-mcp-yml
modified: '2026-11-25'
name: Stub Page
nav: Providers
network: true
overview: 'Stub Page publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Pages API. Tagged areas include Publishing, Text, No-Login, and AI-First.


  The Stub Page catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Stub Page''s developer surface includes authentication and 16 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Stub Page API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: stub-page-rules
score:
  band: thin
  composite: 28.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.46
  coverage:
    artifact_dirs: 19
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 64.1
    developer_ergonomics: 17.9
    discoverability: 73.3
    operational_transparency: 0.0
  previous_composite: 28.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Stub Page Authentication
  slug: stub-page-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Stub Page Domain Security
  slug: stub-page-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 1
skills:
- name: create-page
  slug: stub-page-create_page
  url: https://artifacts.apis.io/stub-page/skills/stub-page-create_page.md
slug: stub-page
tags:
- Publishing
- Text
- No-Login
- AI-First
website: https://stub.page/
---
