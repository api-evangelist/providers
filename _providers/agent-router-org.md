---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: AgentRouter MCP API documented at https://www.agent-router.org/docs
  name: AgentRouter API
  slug: agentrouter-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/agent-router-org/llms/agent-router-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agent-router-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/agent-router-org/mcp/agent-router-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/agent-router-org-mcp.yml
- group: other
  href: https://artifacts.apis.io/agent-router-org/hosts/agent-router-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agent-router-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/agent-router-org/vendors/agent-router-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agent-router-org-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.agent-router.org/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://www.agent-router.org/docs
- group: auth
  href: https://artifacts.apis.io/agent-router-org/security/agent-router-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agent-router-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agent-router.org/
coverage:
  checked: '2026-11-01'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec is available.
  evidence:
  - status: 200
    url: https://www.agent-router.org/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-31'
description: AgentRouter provides a Model Context Protocol (MCP) platform that connects AI agents to a network of specialized tools and services. Users can configure their agents to discover and delegate tasks to hundreds of specialist agents without writing custom integrations. The platform offers a dashboard, documentation, and pricing details, enabling rapid setup in minutes with no API keys or credit cards required. It supports building custom agents, automation workflows, and integration with tools like n8n, Make, and custom Python agents.
image: https://agent-router.org/opengraph-image.png?opengraph-image.679ea0cd.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.agent-router.org.
  name: AgentRouter MCP Server
  slug: agent-router-org-mcp-yml
modified: '2026-10-31'
name: AgentRouter
nav: Providers
network: true
overview: 'AgentRouter is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, MCP, Integration, and Platform.


  AgentRouter''s developer surface includes pricing, documentation, and 6 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 10.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.12
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agent-router-org/agent-router-org-2026-12-08T091536.png
security:
- kind: domain-security
  name: AgentRouter Domain Security
  slug: agent-router-org-domain-security
  summary_line: TLSv1.3 · DMARC
slug: agent-router-org
tags:
- Company
- Artificial Intelligence
- MCP
- Integration
- Platform
website: https://agent-router.org/
---
