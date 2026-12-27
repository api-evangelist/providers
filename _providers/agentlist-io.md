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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote, read-only Model Context Protocol server over Streamable HTTP with no sign-in. search_agents finds agents and MCP tools in the agentlist.io catalog by name or task keywords and returns slugs an
  name: Agentlist MCP Server
  slug: agentlist-io-mcp-server
- description: 'Public, unauthenticated read-only JSON feeds of the agentlist.io catalog: system records with capabilities, integrations, sources and latest changes; integration data mapping tools to the agents that '
  name: Agentlist Catalog JSON API
  slug: agentlist-io-catalog-json-api
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/agentlist-io/changelog/agentlist-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/agentlist-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/agentlist-io/conventions/agentlist-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentlist-io-conventions.yml
- group: agent
  href: https://artifacts.apis.io/agentlist-io/mcp/agentlist-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agentlist-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/agentlist-io/hosts/agentlist-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agentlist-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentlist-io/vendors/agentlist-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agentlist-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.agentlist.io/
- group: auth
  href: https://artifacts.apis.io/agentlist-io/security/agentlist-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentlist-io-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/AgentListIO
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.agentlist.io/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.agentlist.io/articles
- group: company
  title: ''
  type: BlogRSS
  url: https://www.agentlist.io/feed.xml
- group: docs
  title: ''
  type: Documentation
  url: https://www.agentlist.io/connect
created: '2026-12-24'
description: agentlist.io is a sourced directory of AI agents and the tools around them - coding agents, agentic IDEs, terminal and cloud agents, personal assistants, digital employees, computer-use, research and voice agents - normalized to the same spec fields (category, interfaces, hosting, pricing, capabilities, integrations, sources) so buyers can compare them. It publishes read-only public JSON feeds of its catalog, integrations, transports and changelog, an llms.txt index, and a no-sign-in remote MCP server (search_agents, get_agent) listed in the official MCP registry as io.github.arach/agentlist.
image: https://www.agentlist.io/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.agentlist.io over streamable HTTP; 2 tools listed.
  name: agentlist.io MCP Server
  slug: agentlist
modified: '2026-12-24'
name: agentlist.io
nav: Providers
network: true
overview: 'agentlist.io is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Directory, Catalog, MCP, and Comparison.


  agentlist.io''s developer surface includes changelog, engineering blog, documentation, and 9 more developer resources.'
plans:
- name: agentlist.io Plans Pricing
  plan_count: 0
  slug: agentlist-io-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 0
  name: agentlist.io Rate Limits
  slug: agentlist-io-rate-limits
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 11.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.52
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 68.3
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: agentlist.io Domain Security
  slug: agentlist-io-domain-security
  summary_line: TLSv1.3
slug: agentlist-io
tags:
- AI Agents
- Directory
- Catalog
- MCP
- Comparison
- Developer Tools
website: https://www.agentlist.io/
---
