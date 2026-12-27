---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://konstruct.aerware.ai
  baseurl_source: declared
  description: REST API for the Konstruct typed knowledge graph. Lists the catalog of knowledge packs, returns a single pack with its concepts and typed edges, runs natural-language queries against a loaded pack, an
  name: Konstruct REST API
  slug: konstruct-api
- description: Hosted remote Model Context Protocol server (streamable HTTP) that exposes the Konstruct knowledge graph to MCP clients such as Claude Desktop, Cursor and Windsurf, with tools to query, search, explor
  name: Konstruct MCP Server
  slug: konstruct-mcp
artifact_total: 14
common:
- group: operate
  href: https://artifacts.apis.io/aerware-ai/rate-limits/aerware-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aerware-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aerware-ai/plans/aerware-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aerware-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aerware-ai/rules/aerware-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/aerware-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/aerware-ai/json-ld/aerware-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/aerware-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/aerware-ai/vocabulary/aerware-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/aerware-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/aerware-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/aerware-ai/data-model/aerware-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/aerware-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/aerware-ai/conventions/aerware-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aerware-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aerware-ai/authentication/aerware-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aerware-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/aerware-ai/errors/aerware-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/aerware-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/aerware-ai/conformance/aerware-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aerware-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aerware-ai/llms/aerware-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aerware-ai-llms.txt
- group: build
  href: https://artifacts.apis.io/aerware-ai/mcp/aerware-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/aerware-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/aerware-ai/mcp/aerware-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aerware-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/aerware-ai/well-known/aerware-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aerware-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/aerware-ai/hosts/aerware-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aerware-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/aerware-ai/vendors/aerware-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aerware-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aerware-ai/security/aerware-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aerware-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aerware.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://konstruct.aerware.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://konstruct.aerware.ai/docs
- group: docs
  title: ''
  type: APIReference
  url: https://konstruct.aerware.ai/docs
- group: start
  title: ''
  type: SignUp
  url: https://app.aerware.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aerware.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aerwareai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://aerware.ai/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://registry.modelcontextprotocol.io/openapi.json
  - status: 401
    url: https://konstruct.aerware.ai/mcp
  - status: 200
    url: https://aerware.ai/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'AerwareAI is a Redmond, Washington company (Delaware C-corp, founded 2025) building knowledge and memory infrastructure for AI systems. Its live product, Konstruct, is a typed relational knowledge graph engine: composable knowledge packs of concepts joined by named relations such as causes, requires and contradicts, traversed deterministically rather than by vector similarity. Konstruct is offered as a hosted remote MCP server and a REST API, both authenticated with pk_live_ Bearer API keys issued from the AerwareAI account dashboard. A second product, Persis, a biological memory engine, is announced as coming next.'
image: https://aerware.ai/images/og-default.png
json_schemas:
- name: GetPacksPackidResponse
  property_count: 5
  slug: aerware-ai-get-packs-packid-response
- name: PostAdvisoryRequest
  property_count: 3
  slug: aerware-ai-post-advisory-request
- name: PostQueryRequest
  property_count: 5
  slug: aerware-ai-post-query-request
jsonld:
- class_count: 3
  name: Aerware Ai Context
  property_count: 9
  slug: aerware-ai-context
layout: provider
mcp_servers:
- description: Hosted remote MCP server for the Konstruct typed knowledge graph, published by AerwareAI. Clients connect over streamable HTTP with a pk_live_ API key in the Authorization header.
  name: Konstruct MCP Server
  slug: io-github-alright-alright-konstruct
modified: '2026-12-24'
name: AerwareAI
nav: Providers
network: true
overview: 'AerwareAI is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including Konstruct REST API, and 1 more. Tagged areas include Company, Knowledge Graph, Artificial Intelligence, MCP, and AI Agents.


  The AerwareAI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AerwareAI''s developer surface includes authentication, documentation, API reference, signup flow, and 22 more developer resources.'
plans:
- name: AerwareAI Plans Pricing
  plan_count: 1
  slug: aerware-ai-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 3
  name: AerwareAI Rate Limits
  slug: aerware-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: AerwareAI API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: aerware-ai-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    base: 34.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.69
  coverage:
    artifact_dirs: 22
    catalog_earned: 76.8
    catalog_earned_first_party: 20.0
    catalog_gap: 38.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 39.0
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AerwareAI Authentication
  slug: aerware-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AerwareAI Domain Security
  slug: aerware-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: get-advisory
  slug: aerware-ai-get-advisory
  url: https://artifacts.apis.io/aerware-ai/skills/aerware-ai-get-advisory.md
- name: query-knowledge-pack
  slug: aerware-ai-query-knowledge-pack
  url: https://artifacts.apis.io/aerware-ai/skills/aerware-ai-query-knowledge-pack.md
slug: aerware-ai
tags:
- Company
- Knowledge Graph
- Artificial Intelligence
- MCP
- AI Agents
- Knowledge Management
- Reasoning
website: https://aerware.ai/
---
