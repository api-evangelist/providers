---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 14.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote MCP server that lets a customer connect Claude, ChatGPT or another AI agent to their Spherecast workspace. A connected agent acts with the user's permissions to read the plan and projections, m
  name: Spherecast MCP Server
  slug: spherecast-mcp-server
- description: Public, unauthenticated documentation MCP server hosted on the Spherecast Mintlify docs site, offering search across the knowledge base, a read-only query over the documentation filesystem, and a feed
  name: Spherecast Docs MCP
  slug: spherecast-docs-mcp
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/spherecast/rate-limits/spherecast-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spherecast-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/spherecast/llms/spherecast-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spherecast-llms.txt
- group: other
  href: https://artifacts.apis.io/spherecast/a2a/spherecast-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/spherecast-a2a.yml
- group: agent
  href: https://artifacts.apis.io/spherecast/mcp/spherecast-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/spherecast-mcp.yml
- group: agent
  href: https://artifacts.apis.io/spherecast/well-known/spherecast-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spherecast-well-known.yml
- group: other
  href: https://artifacts.apis.io/spherecast/hosts/spherecast-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spherecast-hosts.yml
- group: build
  href: https://artifacts.apis.io/spherecast/integrations/spherecast-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/spherecast-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/spherecast/vendors/spherecast-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spherecast-vendors.yml
- group: auth
  href: https://artifacts.apis.io/spherecast/security/spherecast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spherecast-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.spherecast.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.spherecast.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.spherecast.ai/getting-started/quickstart
- group: start
  title: ''
  type: Login
  url: https://app.spherecast.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.spherecast.ai/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://conscious-supply-chain.beehiiv.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spherecast-ai/
- group: build
  title: ''
  type: Integrations
  url: https://docs.spherecast.ai/integrations
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.spherecast.ai/privacy-policy
created: '2026-12-23'
description: Spherecast is an agentic supply chain planning platform for omnichannel consumer packaged goods (CPG) brands, covering demand planning, S&OP consensus, supply planning and purchase orders written back to the ERP. It connects to ERPs such as NetSuite, Xentral and Odoo and to data warehouses such as Snowflake, Databricks and BigQuery, and its Agnes agent works in the app and in Slack. Spherecast documents a product MCP server that lets customers connect Claude, ChatGPT or other agents to their planning workspace, and its Mintlify documentation site serves llms.txt and a public docs-search MCP endpoint. Operated by Spherecast Technologies Inc. (Delaware) and Spherecast Technologies UG (haftungsbeschraenkt), Munich; Y Combinator backed.
image: https://cdn.prod.website-files.com/68d1019362216d12f87a9446/68d1019362216d12f87a9597_Spherecast%20Logo.svg
layout: provider
mcp_servers:
- description: Spherecast documents a product MCP server under Settings -> Integrations -> AI agents that lets a customer connect Claude, ChatGPT or another agent (personal token) to their Spherecast planning worksp
  name: Spherecast MCP servers
  slug: spherecast-mcp-servers
modified: '2026-12-23'
name: Spherecast
nav: Providers
network: true
overview: 'Spherecast is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Supply Chain, Demand Planning, Inventory, and Consumer Packaged Goods.


  Spherecast''s developer surface includes documentation, getting-started guide, engineering blog, and 15 more developer resources.'
plans:
- name: Spherecast Plans Pricing
  plan_count: 0
  slug: spherecast-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 1
  name: Spherecast Rate Limits
  slug: spherecast-rate-limits
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 18.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.79
  coverage:
    artifact_dirs: 11
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Spherecast Domain Security
  slug: spherecast-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spherecast
tags:
- Company
- Supply Chain
- Demand Planning
- Inventory
- Consumer Packaged Goods
- S&OP
- MCP
- AI Agents
website: https://www.spherecast.ai/
---
