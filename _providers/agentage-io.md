---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Read and write your memories over plain HTTPS, using the same OAuth token your MCP clients already use. No SDK, no API key.
  name: Agentage Memory REST API
  slug: agentage-memory-rest-api
- baseURL: https://api.agentage.io
  baseurl_source: declared
  description: 'agentage-io API as documented publicly: 11 operations. Contract generated from the documentation by API Evangelist (2026-10-29); not the provider''s own document.'
  name: agentage-io API
  slug: agentage-io-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/agentage-io/capabilities/agentage-io-capability-edges.yml
  title: agentage-io Business Capability Map
  type: CapabilityMap
  url: capabilities/agentage-io-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/agentage-io/rules/agentage-io-rules.yml
  title: ''
  type: Spectral
  url: rules/agentage-io-rules.yml
- group: design
  href: https://artifacts.apis.io/agentage-io/json-ld/agentage-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agentage-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/agentage-io/vocabulary/agentage-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentage-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/agentage-io/data-model/agentage-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentage-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/agentage-io/conventions/agentage-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentage-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/agentage-io/authentication/agentage-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentage-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/agentage-io/scopes/agentage-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/agentage-io-scopes.yml
- group: operate
  href: https://artifacts.apis.io/agentage-io/lifecycle/agentage-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/agentage-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agentage-io/lifecycle/agentage-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agentage-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agentage-io/errors/agentage-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentage-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/agentage-io/conformance/agentage-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentage-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/agentage-io/llms/agentage-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentage-io-llms.txt
- group: build
  href: https://artifacts.apis.io/agentage-io/mcp/agentage-io-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/agentage-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/agentage-io/mcp/agentage-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentage-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agentage-io/well-known/agentage-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentage-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentage-io/hosts/agentage-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentage-io-hosts.yml
- group: auth
  href: https://artifacts.apis.io/agentage-io/security/agentage-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentage-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentage.io/
- group: docs
  title: ''
  type: Documentation
  url: https://agentage.io/docs
- group: company
  title: ''
  type: Blog
  url: https://agentage.io/blog
- group: operate
  title: ''
  type: Support
  url: https://agentage.io/contacts
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentage.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentage.io/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agentage
- group: start
  title: ''
  type: GettingStarted
  url: https://agentage.io/docs
- group: commercial
  href: https://artifacts.apis.io/agentage-io/terms/agentage-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentage-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentage-io/privacy/agentage-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentage-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agentage-io/eligibility/agentage-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agentage-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/agentage-io/ai-preferences/agentage-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/agentage-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/agentage-io/data-license/agentage-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agentage-io-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: Docs provide a Base URL but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://docs.agentage.io/rest-api.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Agentage provides a shared markdown memory layer for AI assistants like Claude, ChatGPT, Cursor, and others. Users can store notes, decisions, and context in plain markdown, which is EU‑hosted, exportable, and portable across tools. The platform emphasizes privacy, open data formats, and avoids lock‑in, offering a collaborative memory that syncs across multiple AI interfaces without requiring API keys.
image: https://agentage.io/favicon.ico
json_schemas:
- name: GetV1MemoriesMemoryNotesPathResponse
  property_count: 7
  slug: agentage-io-get-v1-memories-memory-notes-path-response
- name: GetV1MemoriesMemoryNotesResponse
  property_count: 13
  slug: agentage-io-get-v1-memories-memory-notes-response
- name: GetV1MemoriesMemorySearchResponse
  property_count: 7
  slug: agentage-io-get-v1-memories-memory-search-response
- name: GetV1MemoriesResponse
  property_count: 1
  slug: agentage-io-get-v1-memories-response
- name: PatchV1MemoriesMemoryNotesPathRequest
  property_count: 5
  slug: agentage-io-patch-v1-memories-memory-notes-path-request
- name: PostV1MemoriesResponse
  property_count: 7
  slug: agentage-io-post-v1-memories-response
jsonld:
- class_count: 14
  name: Agentage Io Context
  property_count: 22
  slug: agentage-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at memory.agentage.io requiring OAuth.
  name: agentage-io MCP Server
  slug: agentage-io-mcp-yml
modified: '2026-10-29'
name: agentage-io
nav: Providers
network: true
overview: 'agentage-io is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Memory, Collaboration, and Privacy.


  The agentage-io catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  agentage-io''s developer surface includes authentication, documentation, engineering blog, support, getting-started guide, and 26 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 55
  extends:
  - spectral:oas
  name: agentage-io API Rules
  rule_count: 14
  severity_counts:
    error: 13
    hint: 0
    info: 1
    warn: 0
  slug: agentage-io-rules
scopes:
- name: agentage-io Scopes
  scope_count: 2
  slug: agentage-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 34.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.64
      facet: regulatory
      mean: 15.1
      score: 26.0
      weight: 0.15
    base: 32.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.55
  coverage:
    artifact_dirs: 32
    catalog_earned: 62.0
    catalog_earned_first_party: 0.0
    catalog_gap: 53.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 19.7
    contract_quality: 28.9
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agentage-io/agentage-io-2026-11-03T120346.png
security:
- kind: authentication
  name: agentage-io Authentication
  slug: agentage-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: agentage-io Domain Security
  slug: agentage-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agentage-io
tags:
- Company
- Artificial Intelligence
- Memory
- Collaboration
- Privacy
- EU-hosted
website: https://agentage.io/
---
