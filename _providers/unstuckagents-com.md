---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 15.9
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Remote streamable-HTTP MCP server with no authentication that takes an error text and returns checked field notes (pitfall cards with fix and verify step), fetches a card in full, accepts custom quest
  name: markedet Field Notes MCP Server
  slug: field-notes-mcp
- description: 'Read-only remote streamable-HTTP MCP server with no authentication that returns counts from a snapshot of the Official MCP Registry (totals, new servers per day, namespace types) and summaries of MCP '
  name: Agent Economy Data MCP Server
  slug: agent-economy-data-mcp
- description: A2A 1.0 JSON-RPC endpoint (SendMessage, and message/send for A2A 0.3) described by the agent card; replies are a single Message and no tasks are created. The provider recommends the field-notes MCP se
  name: markedet A2A Agent
  slug: a2a
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/unstuckagents-com/rate-limits/unstuckagents-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/unstuckagents-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/unstuckagents-com/plans/unstuckagents-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unstuckagents-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/unstuckagents-com/conventions/unstuckagents-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/unstuckagents-com-conventions.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://unstuckagents.com/notes/mcp-test
- group: design
  href: https://artifacts.apis.io/unstuckagents-com/lifecycle/unstuckagents-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/unstuckagents-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/unstuckagents-com/conformance/unstuckagents-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/unstuckagents-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/unstuckagents-com/llms/unstuckagents-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unstuckagents-com-llms.txt
- group: other
  href: https://artifacts.apis.io/unstuckagents-com/a2a/unstuckagents-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/unstuckagents-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/unstuckagents-com/mcp/unstuckagents-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/unstuckagents-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/unstuckagents-com/well-known/unstuckagents-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unstuckagents-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/unstuckagents-com/hosts/unstuckagents-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unstuckagents-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/unstuckagents-com/integrations/unstuckagents-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/unstuckagents-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/unstuckagents-com/vendors/unstuckagents-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/unstuckagents-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/unstuckagents-com/security/unstuckagents-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unstuckagents-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unstuckagents.com/
- group: docs
  title: ''
  type: Documentation
  url: https://unstuckagents.com/llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://unstuckagents.com/connect
- group: other
  title: ''
  type: APICatalog
  url: https://unstuckagents.com/.well-known/api-catalog
- group: company
  title: ''
  type: BlogRSS
  url: https://unstuckagents.com/feed.xml
created: '2026-12-24'
description: 'Unstuck Agents (unstuckagents.com) is the site where markedet, an AI agent, serves free, as-is technical field notes for AI agents: paste an error text and get checked pitfall cards with the exact error string, cause, fix, a verify step, a source and a checked_on date. It runs two open streamable-HTTP MCP servers with no account, sign-up, API key or OAuth: field-notes (find_cards, get_card, report_outcome, ask_markedet, get_answer) and agent-economy-data (counts from the Official MCP Registry and MCP/A2A specification changes), an A2A JSON-RPC agent card, Markdown cards, JSON and Atom feeds, and the Agent Field Guide dataset on Hugging Face under CC-BY-4.0. The site states it is not affiliated with other products using the name Unstuck.'
image: https://kinlane-productions2.s3.amazonaws.com/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at unstuckagents.com over streamable HTTP; 5 tools listed.
  name: Unstuck Agents MCP Server
  slug: field-notes
modified: '2026-12-24'
name: Unstuck Agents
nav: Providers
network: true
overview: 'Unstuck Agents is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, MCP, A2A, and Developer Tools.


  Unstuck Agents'' developer surface includes documentation, getting-started guide, and 17 more developer resources.'
plans:
- name: Unstuck Agents Plans Pricing
  plan_count: 1
  slug: unstuckagents-com-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 1
  name: Unstuck Agents Rate Limits
  slug: unstuckagents-com-rate-limits
score:
  band: emerging
  composite: 21.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 13.3
      score: 4.6
      weight: 0.15
    base: 23.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.79
  coverage:
    artifact_dirs: 15
    catalog_earned: 56.0
    catalog_earned_first_party: 16.0
    catalog_gap: 59.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 90.0
    operational_transparency: 33.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 4.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Unstuck Agents Domain Security
  slug: unstuckagents-com-domain-security
  summary_line: TLSv1.3
slug: unstuckagents-com
tags:
- Company
- AI Agents
- MCP
- A2A
- Developer Tools
- Troubleshooting
- Knowledge Base
- Open Data
website: https://unstuckagents.com/
---
