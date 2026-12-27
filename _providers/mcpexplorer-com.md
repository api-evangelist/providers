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
  band: human-only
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCPExplorer provides an MCP server API for accessing indexed MCP server data.
  name: MCPExplorer API
  slug: mcpexplorer-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/mcpexplorer-com/llms/mcpexplorer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcpexplorer-com-llms.txt
- group: other
  href: https://artifacts.apis.io/mcpexplorer-com/hosts/mcpexplorer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcpexplorer-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mcpexplorer-com/vendors/mcpexplorer-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mcpexplorer-com-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://mcpexplorer.com/loadouts/support
- group: auth
  title: ''
  type: Security
  url: https://mcpexplorer.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcpexplorer.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mcpexplorer.com/mcps/apex/pricing
- group: company
  title: ''
  type: Blog
  url: https://mcpexplorer.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mcpexplorer
- group: auth
  href: https://artifacts.apis.io/mcpexplorer-com/security/mcpexplorer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcpexplorer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcpexplorer.com/
created: '2026-11-18'
description: MCPExplorer is a trust graph for agent capabilities, indexing thousands of MCP servers, verifying their safety, and providing install commands, transport, provenance, and capability at a glance. It helps agents discover, compare, and securely integrate MCP servers.
image: https://mcpexplorer.com/opengraph-image?9374492801d75633
layout: provider
modified: '2026-11-18'
name: MCPExplorer
nav: Providers
network: true
overview: 'MCPExplorer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include MCP Server, Developer Tools, and Automation.


  MCPExplorer''s developer surface includes support, pricing, engineering blog, and 8 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.54
      facet: regulatory
      mean: 15.1
      score: 11.5
      weight: 0.15
    base: 12.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.66
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 11.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mcpexplorer-com/mcpexplorer-com-2026-12-08T230439.png
security:
- kind: domain-security
  name: MCPExplorer Domain Security
  slug: mcpexplorer-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mcpexplorer-com
tags:
- MCP Server
- Developer Tools
- Automation
website: https://mcpexplorer.com/
---
