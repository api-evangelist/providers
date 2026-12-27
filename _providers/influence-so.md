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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Influence Agentic Access
  operation_count: 9
  slug: influence-so-agentic-access
  summary_line: 9 operations · 1 acting
api_count: 2
apis:
- baseURL: https://docs.influence.so
  baseurl_source: declared
  description: Agent discovery documents.
  name: Influence Discovery API
  slug: influence-so-discovery-api
- baseURL: https://docs.influence.so
  baseurl_source: declared
  description: Plain-text and Markdown surfaces.
  name: Influence Markdown API
  slug: influence-so-markdown-api
- baseURL: https://docs.influence.so
  baseurl_source: declared
  description: The Model Context Protocol endpoint.
  name: Influence MCP API
  slug: influence-so-mcp-api
- baseURL: https://influence.so
  baseurl_source: declared
  description: The Media API from Influence — 1 operation(s) for media.
  name: Influence Media API
  slug: influence-so-media-api
- baseURL: https://docs.influence.so
  baseurl_source: declared
  description: How the docs are organized.
  name: Influence Navigation API
  slug: influence-so-navigation-api
- baseURL: https://docs.influence.so
  baseurl_source: declared
  description: Enumerate and read documentation pages.
  name: Influence Pages API
  slug: influence-so-pages-api
- baseURL: https://docs.influence.so
  baseurl_source: declared
  description: Full-text search over the docs.
  name: Influence Search API
  slug: influence-so-search-api
- baseURL: https://influence.so
  baseurl_source: declared
  description: The Tools API from Influence — 4 operation(s) for tools.
  name: Influence Tools API
  slug: influence-so-tools-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/influence-so/capabilities/influence-so-capability-edges.yml
  title: Influence Business Capability Map
  type: CapabilityMap
  url: capabilities/influence-so-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/influence-so/agentic-access/influence-so-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/influence-so-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/influence-so/rules/influence-so-rules.yml
  title: ''
  type: Spectral
  url: rules/influence-so-rules.yml
- group: design
  href: https://artifacts.apis.io/influence-so/json-ld/influence-so-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/influence-so-context.jsonld
- group: design
  href: https://artifacts.apis.io/influence-so/vocabulary/influence-so-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/influence-so-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/influence-so/data-model/influence-so-data-model.yml
  title: ''
  type: DataModel
  url: data-model/influence-so-data-model.yml
- group: build
  href: https://artifacts.apis.io/influence-so/cli/influence-so-cli.yml
  title: ''
  type: CLI
  url: cli/influence-so-cli.yml
- group: design
  href: https://artifacts.apis.io/influence-so/errors/influence-so-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/influence-so-problem-types.yml
- group: design
  href: https://artifacts.apis.io/influence-so/conformance/influence-so-conformance.yml
  title: ''
  type: Conformance
  url: conformance/influence-so-conformance.yml
- group: agent
  href: https://artifacts.apis.io/influence-so/llms/influence-so-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/influence-so-llms.txt
- group: agent
  href: https://artifacts.apis.io/influence-so/mcp/influence-so-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/influence-so-mcp.yml
- group: agent
  href: https://artifacts.apis.io/influence-so/well-known/influence-so-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/influence-so-well-known.yml
- group: other
  href: https://artifacts.apis.io/influence-so/hosts/influence-so-hosts.yml
  title: ''
  type: Hosts
  url: hosts/influence-so-hosts.yml
- group: other
  href: https://artifacts.apis.io/influence-so/vendors/influence-so-vendors.yml
  title: ''
  type: Vendors
  url: vendors/influence-so-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://influence.so/terms
- group: operate
  title: ''
  type: Support
  url: https://influence.so/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://influence.so/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://influence.so/for/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.influence.so/help/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://docs.influence.so/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.influence.so/llms.txt
- group: auth
  href: https://artifacts.apis.io/influence-so/security/influence-so-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/influence-so-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://influence.so/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.influence.so/.well-known/agent-skills/index.json
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.influence.so/openapi.json
  - status: null
    url: https://docs.influence.so/mcp
  - status: 401
    url: https://influence.so/api/mcp
  - status: 200
    url: https://influence.so/
  reason: partner-login
  state: gated
created: '2026-11-12'
description: Influence provides an AI-powered social media scheduling platform that helps brands create, review, and schedule posts across multiple channels. Users can generate content in their brand’s voice, get AI suggestions, and manage publishing calendars from a unified dashboard. The service integrates with major platforms like Instagram, Facebook, LinkedIn, X, TikTok, and more, offering analytics on impressions and engagement. It targets marketers, small businesses, and agencies seeking to automate social media workflows and improve content performance.
image: https://influence.so/_next/static/media/social-preview.40f88a4a.jpg
json_schemas:
- name: JsonRpcRequest
  property_count: 4
  slug: influence-so-json-rpc-request
- name: JsonRpcResponse
  property_count: 4
  slug: influence-so-json-rpc-response
- name: Navigation
  property_count: 8
  slug: influence-so-navigation
- name: Page
  property_count: 12
  slug: influence-so-page
- name: PagesIndex
  property_count: 4
  slug: influence-so-pages-index
- name: PreparedTool
  property_count: 6
  slug: influence-so-prepared-tool
- name: SearchResponse
  property_count: 3
  slug: influence-so-search-response
- name: ToolCatalog
  property_count: 1
  slug: influence-so-tool-catalog
- name: ToolError
  property_count: 3
  slug: influence-so-tool-error
- name: ToolRequest
  property_count: 1
  slug: influence-so-tool-request
- name: ToolResult
  property_count: 0
  slug: influence-so-tool-result
jsonld:
- class_count: 11
  name: Influence So Context
  property_count: 45
  slug: influence-so-context
layout: provider
mcp_servers:
- description: Remote MCP server at docs.influence.so.
  name: Influence MCP Server
  slug: influence-so-mcp-yml
modified: '2026-11-12'
name: Influence
nav: Providers
network: true
overview: 'Influence publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Discovery API, Markdown API, MCP API, and 5 more. Tagged areas include Social Media, Artificial Intelligence, Scheduling, Marketing, and Automation.


  The Influence catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Influence''s developer surface includes CLI, support, getting-started guide, documentation, API reference, and 19 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Influence API Rules
  rule_count: 51
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 1
  slug: influence-so-rules
score:
  band: developing
  composite: 42.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.47
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 69.7
    developer_ergonomics: 57.4
    discoverability: 85.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 42.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/influence-so/influence-so-2026-12-08T220502.png
security:
- kind: domain-security
  name: Influence Domain Security
  slug: influence-so-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: influence-so
tags:
- Social Media
- Artificial Intelligence
- Scheduling
- Marketing
- Automation
- Company
website: https://influence.so/
---
