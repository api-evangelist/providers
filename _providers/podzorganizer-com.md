---
access_model:
  confidence: low
  label: Free
  onboarding: unknown
  pricing: free
  public: false
  source:
  - plans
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
api_count: 2
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, JSON-RPC 2.0) with read-only tools for the Podz app overview and pricing, help-guide search, reading any published Podz page as Markdown, the app
  name: Podz MCP Server
  slug: podz-mcp-server
- description: 'Agent2Agent (A2A 1.0, JSON-RPC binding) agent giving the same public, read-only answers about Podz as the MCP server: app overview, help search, page reading, features and releases.'
  name: Podz A2A Agent
  slug: podz-a2a-agent
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/podzorganizer-com/plans/podzorganizer-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/podzorganizer-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/podzorganizer-com/changelog/podzorganizer-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/podzorganizer-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/podzorganizer-com/conventions/podzorganizer-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/podzorganizer-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/podzorganizer-com/lifecycle/podzorganizer-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/podzorganizer-com-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/podzorganizer-com/llms/podzorganizer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/podzorganizer-com-llms.txt
- group: other
  href: https://artifacts.apis.io/podzorganizer-com/a2a/podzorganizer-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/podzorganizer-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/podzorganizer-com/mcp/podzorganizer-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/podzorganizer-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/podzorganizer-com/well-known/podzorganizer-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/podzorganizer-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/podzorganizer-com/hosts/podzorganizer-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/podzorganizer-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/podzorganizer-com/integrations/podzorganizer-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/podzorganizer-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/podzorganizer-com/vendors/podzorganizer-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/podzorganizer-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.podzorganizer.com/news/
- group: auth
  href: https://artifacts.apis.io/podzorganizer-com/security/podzorganizer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/podzorganizer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.podzorganizer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.podzorganizer.com/learn-how/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.podzorganizer.com/start/
- group: operate
  title: ''
  type: Support
  url: https://www.podzorganizer.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.podzorganizer.com/blog/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.podzorganizer.com/whats-new/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.podzorganizer.com/privacy-policy/
- group: start
  title: ''
  type: SignUp
  url: https://app.podzorganizer.com/register
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.podzorganizer.com/faqs/
- group: other
  title: ''
  type: NoticeAndAction
  url: https://www.podzorganizer.com/csam-policy/
created: '2026-12-23'
description: Podz is a private family and group organizer app for iPhone, iPad, Android and the web, built by Strikebright, Inc. A pod is the group you create, such as a family, friends, a team or a trip, and it shares one calendar, chat, to-dos and lists, photos, meal plans and trip plans, including Ask Podz, an AI travel planner. For agents, Podz publishes a public, anonymous, read-only remote MCP server and an A2A agent that answer questions about the app, search its help guides, return published pages as Markdown and list its features and releases, discoverable through llms.txt, an MCP server card and an RFC 9727 API catalog.
image: https://www.podzorganizer.com/og/index.jpg
layout: provider
mcp_servers:
- description: 'Official remote MCP server published by Podz (Strikebright, Inc.): read-only tools that return app information, help-guide search, published pages as Markdown, the feature map and release notes. Adver'
  name: Podz MCP Server
  slug: podz
modified: '2026-12-23'
name: Podz
nav: Providers
network: true
overview: 'Podz is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Family Organizer, Shared Calendar, Group Chat, and Trip Planning.


  Podz''s developer surface includes changelog, documentation, getting-started guide, support, engineering blog, signup flow, and 17 more developer resources.'
plans:
- name: Podz Plans Pricing
  plan_count: 1
  slug: podzorganizer-com-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Podz Rate Limits
  slug: podzorganizer-com-rate-limits
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 23.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.91
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 86.7
    operational_transparency: 14.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Podz Domain Security
  slug: podzorganizer-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: podzorganizer-com
tags:
- Company
- Family Organizer
- Shared Calendar
- Group Chat
- Trip Planning
- Consumer App
- MCP
- A2A
- Agents
website: https://www.podzorganizer.com/
---
