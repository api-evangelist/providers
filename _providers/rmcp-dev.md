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
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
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
  score: 23.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: rmcp-dev Agentic Access
  operation_count: 14
  slug: rmcp-dev-agentic-access
  summary_line: 14 operations · 1 acting
api_count: 1
apis:
- baseURL: https://rmcp.dev
  baseurl_source: declared
  description: The Categories API from rmcp-dev — 1 operation(s) for categories.
  name: rmcp-dev Categories API
  slug: rmcp-dev-categories-api
- baseURL: https://rmcp.dev
  baseurl_source: declared
  description: The Health API from rmcp-dev — 1 operation(s) for health.
  name: rmcp-dev Health API
  slug: rmcp-dev-health-api
- baseURL: https://rmcp.dev
  baseurl_source: declared
  description: The Mcp API from rmcp-dev — 1 operation(s) for mcp.
  name: rmcp-dev MCP API
  slug: rmcp-dev-mcp-api
- baseURL: https://rmcp.dev
  baseurl_source: declared
  description: The Recently Added API from rmcp-dev — 1 operation(s) for recently added.
  name: rmcp-dev Recently Added API
  slug: rmcp-dev-recently-added-api
- baseURL: https://rmcp.dev
  baseurl_source: declared
  description: The Search API from rmcp-dev — 1 operation(s) for search.
  name: rmcp-dev Search API
  slug: rmcp-dev-search-api
- baseURL: https://rmcp.dev
  baseurl_source: declared
  description: The Servers API from rmcp-dev — 7 operation(s) for servers.
  name: rmcp-dev Servers API
  slug: rmcp-dev-servers-api
- baseURL: https://rmcp.dev
  baseurl_source: declared
  description: The Tools API from rmcp-dev — 2 operation(s) for tools.
  name: rmcp-dev Tools API
  slug: rmcp-dev-tools-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/rmcp-dev/capabilities/rmcp-dev-capability-edges.yml
  title: rmcp-dev Business Capability Map
  type: CapabilityMap
  url: capabilities/rmcp-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/rmcp-dev/agentic-access/rmcp-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/rmcp-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/rmcp-dev/rules/rmcp-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/rmcp-dev-rules.yml
- group: agent
  href: https://artifacts.apis.io/rmcp-dev/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/rmcp-dev/errors/rmcp-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/rmcp-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/rmcp-dev/conformance/rmcp-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rmcp-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/rmcp-dev/llms/rmcp-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rmcp-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/rmcp-dev/mcp/rmcp-dev-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rmcp-dev-mcp.yml
- group: other
  href: https://artifacts.apis.io/rmcp-dev/hosts/rmcp-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rmcp-dev-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://rmcp.dev/docs/api
- group: docs
  title: ''
  type: APIReference
  url: https://rmcp.dev/llms.txt
- group: auth
  href: https://artifacts.apis.io/rmcp-dev/security/rmcp-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rmcp-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rmcp.dev/
created: '2026-11-23'
description: RMCP operates a public Model Context Protocol (MCP) server registry that lets developers search, inspect, and connect to thousands of MCP servers and their tools without requiring an API key. The platform provides instant updates, fuzzy search, and categorization across domains such as AI, analytics, eCommerce, and cloud services.
layout: provider
mcp_servers:
- description: Remote MCP server at rmcp.dev.
  name: rmcp-dev MCP Server
  slug: rmcp-dev-mcp-yml
modified: '2026-11-23'
name: rmcp-dev
nav: Providers
network: true
overview: 'rmcp-dev publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Categories API, Health API, MCP API, and 4 more. Tagged areas include Directory, MCP, Developer Tools, API Tools, and Search.


  The rmcp-dev catalog on APIs.io includes 1 Spectral governance ruleset.


  rmcp-dev''s developer surface includes documentation, API reference, and 11 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: rmcp-dev API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: rmcp-dev-rules
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.12
  coverage:
    artifact_dirs: 17
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 44.4
    developer_ergonomics: 18.0
    discoverability: 71.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: rmcp-dev Domain Security
  slug: rmcp-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 1
skills:
- name: rmcp-dev-lookup-server
  slug: rmcp-dev-lookup-server
  url: https://artifacts.apis.io/rmcp-dev/skills/rmcp-dev-lookup-server.md
slug: rmcp-dev
tags:
- Directory
- MCP
- Developer Tools
- API Tools
- Search
- Cloud Services
website: https://rmcp.dev/
---
