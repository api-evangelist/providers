---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source: []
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP) that exposes noduty planner issues, epics, releases, docs and boards to AI assistants, as listed by the provider in the official MCP Registry.
  name: noduty planner MCP Server
  slug: noduty-planner-mcp
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/noduty-io/mcp/noduty-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/noduty-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/noduty-io/hosts/noduty-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/noduty-io-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://noduty.io/
created: '2026-12-25'
description: noduty planner is an issue-tracking product for software projects from noduty (noduty.io), covering issues, epics, releases, docs and boards. It publishes a remote Model Context Protocol server, registered in the official MCP Registry under the io.noduty namespace, so AI assistants can work with planner data over streamable HTTP at planner.noduty.io/mcp.
layout: provider
mcp_servers:
- description: 'Issue tracking for software projects: issues, epics, releases, docs and boards, from your AI.'
  name: noduty planner MCP server
  slug: noduty-planner
modified: '2026-12-25'
name: noduty planner
nav: Providers
network: true
overview: noduty planner is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Issue Tracking, Project Management, Software Development, and MCP.
random_paper: 16
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 15.1
      score: 0.0
      weight: 0.15
    base: 8.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.1
  coverage:
    artifact_dirs: 5
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 65.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
slug: noduty-io
tags:
- Company
- Issue Tracking
- Project Management
- Software Development
- MCP
- AI Agents
website: https://noduty.io/
---
