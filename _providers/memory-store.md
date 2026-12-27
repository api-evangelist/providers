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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Memory Store Model Context Protocol (MCP) server exposes shared team memory to AI clients (Claude, ChatGPT, Cursor, Raycast). It lets agents record and recall organizational context, search memory
  name: Memory Store MCP Server
  slug: memory-store-mcp-server
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.memory.store/
- group: auth
  href: https://artifacts.apis.io/memory-store/security/memory-store-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memory-store-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://memory.store/guides
- group: docs
  title: ''
  type: Documentation
  url: https://memory.store/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://memory.store/guides
- group: start
  title: ''
  type: SignUp
  url: https://app.memory.store
- group: commercial
  title: ''
  type: Pricing
  url: https://memory.store/pricing
- group: company
  title: ''
  type: Blog
  url: https://memory.store/blog
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/eREzXMqFpE
- group: operate
  title: ''
  type: StatusPage
  url: https://status.memory.store
- group: commercial
  title: ''
  type: TermsOfService
  url: https://memory.store/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://memory.store/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/memorydotstore
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/memorystore
- group: agent
  href: https://artifacts.apis.io/memory-store/mcp/memory-store-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/memory-store-mcp.yml
- group: design
  href: https://artifacts.apis.io/memory-store/lifecycle/memory-store-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/memory-store-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/memory-store/eligibility/memory-store-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/memory-store-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/memory-store/ai-preferences/memory-store-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/memory-store-ai-preferences.yml
created: '2026-07-17'
description: Memory Store is a Y Combinator (Spring 2026) startup building a universal, shared memory layer for teams and AI agents. It automatically collects insights from communication and productivity tools — Gmail, Slack, Granola, Claude, ChatGPT and more — and synthesizes them into an organized, searchable "company brain." Memory Store is delivered primarily as a Model Context Protocol (MCP) server, letting AI clients such as Claude, ChatGPT, Cursor and Raycast record what matters and recall it anywhere without changing existing workflows. A signature feature, "Briefs," maintains self-updating living documents (decision logs, team status, customer requests) as new information arrives.
image: https://memory.store/opengraph-image.png
layout: provider
mcp_servers:
- description: Memory Store is delivered primarily AS a hosted Model Context Protocol (MCP) server — it is the company's core product, not a candidate surface. The MCP server gives AI clients a shared, cross-tool te
  name: Memory Store MCP Server
  slug: memory-store-mcp-yml
modified: '2026-07-20'
name: Memory Store
nav: Providers
network: true
overview: 'Memory Store is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Memory, AI Agents, MCP, and Knowledge Management.


  Memory Store''s developer surface includes documentation, getting-started guide, signup flow, pricing, engineering blog, support, and 12 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 7.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 9.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.23
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 56.7
    operational_transparency: 14.3
  previous_composite: 7.2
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/memory-store/memory-store-2026-08-07T172505.png
security:
- kind: domain-security
  name: Memory Store Domain Security
  slug: memory-store-domain-security
  summary_line: TLSv1.3 · DMARC
slug: memory-store
tags:
- Company
- Memory
- AI Agents
- MCP
- Knowledge Management
- Context
- Productivity
- Y Combinator
website: https://www.memory.store/
---
