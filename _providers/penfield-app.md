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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 36.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Penfield persistent memory platform, as documented in the Quick Start guide.
  name: Penfield API
  slug: penfield-api
- baseURL: https://api.penfield.app
  baseurl_source: declared
  description: 'Penfield API as documented publicly: 41 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: Penfield API
  slug: penfield-app-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/penfield-app/capabilities/penfield-app-capability-edges.yml
  title: Penfield Business Capability Map
  type: CapabilityMap
  url: capabilities/penfield-app-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/penfield-app/rules/penfield-app-rules.yml
  title: ''
  type: Spectral
  url: rules/penfield-app-rules.yml
- group: design
  href: https://artifacts.apis.io/penfield-app/json-ld/penfield-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/penfield-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/penfield-app/vocabulary/penfield-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/penfield-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/penfield-app/data-model/penfield-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/penfield-app-data-model.yml
- group: auth
  href: https://artifacts.apis.io/penfield-app/authentication/penfield-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/penfield-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/penfield-app/conformance/penfield-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/penfield-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/penfield-app/llms/penfield-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/penfield-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/penfield-app/mcp/penfield-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/penfield-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/penfield-app/well-known/penfield-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/penfield-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/penfield-app/hosts/penfield-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/penfield-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/penfield-app/vendors/penfield-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/penfield-app-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.penfield.app/onboarding/penfield-user-quick-reference/
- group: auth
  href: https://artifacts.apis.io/penfield-app/security/penfield-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/penfield-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.penfield.app/
- group: docs
  title: ''
  type: Documentation
  url: https://www.penfield.app/docs
- group: start
  title: ''
  type: SignUp
  url: https://portal.penfield.app/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.penfield.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.penfield.app/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/penfieldlabs
created: '2026-11-20'
description: Penfield® offers persistent memory for AI assistants, enabling long‑term context, knowledge graphs, semantic search, and document storage. The platform provides AI‑driven memory management with customizable personalities, secure cloud infrastructure, and integration via the Model Context Protocol (MCP). Plans include free trials and transparent pricing, targeting developers and enterprises seeking to enhance AI capabilities with durable memory.
json_schemas:
- name: GetApiV2AnalysisReflectResponse
  property_count: 3
  slug: penfield-app-get-api-v2-analysis-reflect-response
- name: GetApiV2MemoriesMemoryidHistoryResponse
  property_count: 10
  slug: penfield-app-get-api-v2-memories-memoryid-history-response
- name: PostApiV2AnalysisSummarizeResponse
  property_count: 3
  slug: penfield-app-post-api-v2-analysis-summarize-response
- name: PostApiV2MemoriesContradictionsRequest
  property_count: 5
  slug: penfield-app-post-api-v2-memories-contradictions-request
- name: PostApiV2MemoriesContradictionsResponse
  property_count: 7
  slug: penfield-app-post-api-v2-memories-contradictions-response
- name: PostApiV2MemoriesMemoryidEvolveResponse
  property_count: 6
  slug: penfield-app-post-api-v2-memories-memoryid-evolve-response
jsonld:
- class_count: 28
  name: Penfield App Context
  property_count: 55
  slug: penfield-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.penfield.app requiring OAuth.
  name: Penfield MCP Server
  slug: penfield-app-mcp-yml
modified: '2026-11-20'
name: Penfield
nav: Providers
network: true
overview: 'Penfield is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Memory, Platform, MCP, and Persistent.


  The Penfield catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Penfield''s developer surface includes authentication, getting-started guide, documentation, signup flow, and 16 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Penfield API Rules
  rule_count: 45
  severity_counts:
    error: 40
    hint: 0
    info: 3
    warn: 2
  slug: penfield-app-rules
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 27.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.53
  coverage:
    artifact_dirs: 19
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 32.6
    discoverability: 63.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Penfield Authentication
  slug: penfield-app-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Penfield Domain Security
  slug: penfield-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: penfield-app
tags:
- Artificial Intelligence
- Memory
- Platform
- MCP
- Persistent
- Developers
website: https://www.penfield.app/
---
