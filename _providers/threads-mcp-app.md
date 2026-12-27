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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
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
  score: 42.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Threads MCP Agentic Access
  operation_count: 14
  slug: threads-mcp-app-agentic-access
  summary_line: 14 operations · 1 acting
api_count: 1
apis:
- baseURL: https://threads-mcp.app
  baseurl_source: declared
  description: OAuth 2.1 discovery metadata. The authorization server is Supabase Auth.
  name: Threads MCP Authorization API
  slug: threads-mcp-app-authorization-api
- baseURL: https://threads-mcp.app
  baseurl_source: declared
  description: Machine-readable documents that describe the MCP server.
  name: Threads MCP Discovery API
  slug: threads-mcp-app-discovery-api
- baseURL: https://threads-mcp.app
  baseurl_source: declared
  description: The Model Context Protocol endpoint (JSON-RPC 2.0 over streamable HTTP).
  name: Threads MCP MCP API
  slug: threads-mcp-app-mcp-api
artifact_total: 16
common:
- group: other
  href: https://artifacts.apis.io/threads-mcp-app/capabilities/threads-mcp-app-capability-edges.yml
  title: Threads MCP Business Capability Map
  type: CapabilityMap
  url: capabilities/threads-mcp-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/threads-mcp-app/agentic-access/threads-mcp-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/threads-mcp-app-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/threads-mcp-app/rules/threads-mcp-app-rules.yml
  title: ''
  type: Spectral
  url: rules/threads-mcp-app-rules.yml
- group: design
  href: https://artifacts.apis.io/threads-mcp-app/json-ld/threads-mcp-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/threads-mcp-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/threads-mcp-app/vocabulary/threads-mcp-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/threads-mcp-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/threads-mcp-app/data-model/threads-mcp-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/threads-mcp-app-data-model.yml
- group: auth
  href: https://artifacts.apis.io/threads-mcp-app/authentication/threads-mcp-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/threads-mcp-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/threads-mcp-app/errors/threads-mcp-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/threads-mcp-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/threads-mcp-app/conformance/threads-mcp-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/threads-mcp-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/threads-mcp-app/llms/threads-mcp-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/threads-mcp-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/threads-mcp-app/mcp/threads-mcp-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/threads-mcp-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/threads-mcp-app/well-known/threads-mcp-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/threads-mcp-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/threads-mcp-app/hosts/threads-mcp-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/threads-mcp-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/threads-mcp-app/vendors/threads-mcp-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/threads-mcp-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/threads-mcp-app/scopes/threads-mcp-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/threads-mcp-app-scopes.yml
- group: auth
  href: https://artifacts.apis.io/threads-mcp-app/security/threads-mcp-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/threads-mcp-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://threads-mcp.app/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://threads-mcp.app/developers
- group: docs
  title: ''
  type: Documentation
  url: https://threads-mcp.app/developers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://threads-mcp.app/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://threads-mcp.app/terms
- group: operate
  title: ''
  type: Support
  url: https://threads-mcp.app/contact
created: '2026-11-26'
description: Threads MCP provides a connector service that links a user's Threads social media account to AI assistants such as Claude and ChatGPT via the Model Context Protocol (MCP). It enables drafting, publishing, replying, and moderating Threads posts directly from chat interfaces, while handling OAuth 2.1 authentication and storing only minimal user identifiers and encrypted access tokens. The service runs on Vercel and Supabase in the EU and respects user privacy, offering transparent data handling and compliance with applicable regulations.
image: https://threads-mcp.app/opengraph-image?f70163301b99aaeb
json_schemas:
- name: AgentSkillsIndex
  property_count: 2
  slug: threads-mcp-app-agent-skills-index
- name: AuthorizationServerMetadata
  property_count: 15
  slug: threads-mcp-app-authorization-server-metadata
- name: JsonRpcRequest
  property_count: 4
  slug: threads-mcp-app-json-rpc-request
- name: McpManifest
  property_count: 13
  slug: threads-mcp-app-mcp-manifest
- name: McpServerCard
  property_count: 18
  slug: threads-mcp-app-mcp-server-card
- name: ProtectedResourceMetadata
  property_count: 6
  slug: threads-mcp-app-protected-resource-metadata
jsonld:
- class_count: 16
  name: Threads Mcp App Context
  property_count: 67
  slug: threads-mcp-app-context
layout: provider
mcp_servers:
- description: Remote MCP server at threads-mcp.app requiring OAuth.
  name: Threads MCP MCP Server
  slug: threads-mcp-app-mcp-yml
modified: '2026-11-26'
name: Threads MCP
nav: Providers
network: true
overview: 'Threads MCP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Authorization API, Discovery API, and MCP API. Tagged areas include Company, Threads, MCP, Artificial Intelligence, and Connector.


  The Threads MCP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Threads MCP''s developer surface includes authentication, documentation, support, and 19 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 114
  extends:
  - spectral:oas
  name: Threads MCP API Rules
  rule_count: 73
  severity_counts:
    error: 69
    hint: 0
    info: 2
    warn: 2
  slug: threads-mcp-app-rules
scopes:
- name: Threads MCP Scopes
  scope_count: 4
  slug: threads-mcp-app-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.26
  coverage:
    artifact_dirs: 22
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 74.3
    developer_ergonomics: 34.9
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Threads MCP Authentication
  slug: threads-mcp-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Threads MCP Domain Security
  slug: threads-mcp-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: threads-mcp-app
tags:
- Company
- Threads
- MCP
- Artificial Intelligence
- Connector
website: https://threads-mcp.app/
---
