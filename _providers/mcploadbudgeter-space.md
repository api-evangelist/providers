---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
- description: API for MCPLoad Budgeter providing pricing and tool loading optimization.
  name: MCPLoad Budgeter API
  slug: mcpload-budgeter-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/mcploadbudgeter-space/plans/mcploadbudgeter-space-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mcploadbudgeter-space-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mcploadbudgeter-space/llms/mcploadbudgeter-space-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcploadbudgeter-space-llms.txt
- group: agent
  href: https://artifacts.apis.io/mcploadbudgeter-space/mcp/mcploadbudgeter-space-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mcploadbudgeter-space-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mcploadbudgeter-space/well-known/mcploadbudgeter-space-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mcploadbudgeter-space-well-known.yml
- group: other
  href: https://artifacts.apis.io/mcploadbudgeter-space/hosts/mcploadbudgeter-space-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mcploadbudgeter-space-hosts.yml
- group: other
  href: https://artifacts.apis.io/mcploadbudgeter-space/vendors/mcploadbudgeter-space-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mcploadbudgeter-space-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mcploadbudgeter-space/security/mcploadbudgeter-space-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcploadbudgeter-space-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mcploadbudgeter.space/
- group: commercial
  title: ''
  type: Pricing
  url: https://mcploadbudgeter.space/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mcploadbudgeter.space/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mcploadbudgeter.space/terms/
- group: auth
  title: ''
  type: Security
  url: https://mcploadbudgeter.space/mcp/security/
coverage:
  checked: '2026-11-18'
  detail: Provider documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 0
    url: https://api.mcploadbudgeter.space/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MCPLoad Budgeter provides a progressive tool loading optimizer for MCP (Machine Control Protocol) agents. The platform offers a catalog of MCP tools, enabling users to load only the necessary tools for their AI agents, reducing token waste and latency. It includes pricing plans, security documentation, and a suite of example use‑cases to help teams manage budget and performance of AI‑driven workflows.
layout: provider
mcp_servers:
- description: Remote MCP server at mcploadbudgeter.space requiring an API key.
  name: MCPLoad Budgeter MCP Server
  slug: mcploadbudgeter-space-mcp-yml
modified: '2026-11-18'
name: MCPLoad Budgeter
nav: Providers
network: true
overview: 'MCPLoad Budgeter is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Budgeting, Tools, MCP, and Optimization.


  MCPLoad Budgeter''s developer surface includes pricing and 11 more developer resources.'
plans:
- name: MCPLoad Budgeter Plans Pricing
  plan_count: 3
  slug: mcploadbudgeter-space-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 17.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.49
  coverage:
    artifact_dirs: 10
    catalog_earned: 42.0
    catalog_earned_first_party: 12.0
    catalog_gap: 73.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 63.3
    operational_transparency: 9.5
  previous_composite: 17.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mcploadbudgeter-space/mcploadbudgeter-space-2026-12-08T230447.png
security:
- kind: domain-security
  name: MCPLoad Budgeter Domain Security
  slug: mcploadbudgeter-space-domain-security
  summary_line: TLSv1.3 · HSTS
slug: mcploadbudgeter-space
tags:
- Artificial Intelligence
- Budgeting
- Tools
- MCP
- Optimization
website: https://mcploadbudgeter.space/
---
