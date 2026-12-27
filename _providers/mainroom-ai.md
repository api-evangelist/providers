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
  score: 10.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/mainroom-ai/llms/mainroom-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mainroom-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/mainroom-ai/a2a/mainroom-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mainroom-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/mainroom-ai/mcp/mainroom-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mainroom-ai-mcp.yml
- group: other
  href: https://artifacts.apis.io/mainroom-ai/hosts/mainroom-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mainroom-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/mainroom-ai/vendors/mainroom-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mainroom-ai-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mainroom.ai/privacy
- group: auth
  href: https://artifacts.apis.io/mainroom-ai/security/mainroom-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mainroom-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mainroom.ai/
- group: company
  title: ''
  type: Blog
  url: https://mainroom.ai/blog/
coverage:
  checked: '2026-11-17'
  detail: Mainroom website serves HTML but no machine‑readable API spec was discoverable.
  evidence:
  - status: 200
    url: https://mainroom.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: Mainroom builds AI agents that can join Google Meet, Microsoft Teams, and Zoom calls. Users can invite agents by email; the agents can speak, present live demos, conduct research with integrated tools, provide private coaching, remember participants across sessions, and automatically email a recap after each call. This platform enables seamless AI‑enhanced meetings for collaboration and productivity.
image: https://mainroom.ai/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.mainroom.ai.
  name: Mainroom MCP Server
  slug: mainroom-ai-mcp-yml
modified: '2026-11-17'
name: Mainroom
nav: Providers
network: true
overview: 'Mainroom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Meetings, Collaboration, Productivity, and Video Conferencing.


  Mainroom''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 7.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.4
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 6.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mainroom-ai/mainroom-ai-2026-12-08T225827.png
security:
- kind: domain-security
  name: Mainroom Domain Security
  slug: mainroom-ai-domain-security
  summary_line: TLSv1.3
slug: mainroom-ai
tags:
- Artificial Intelligence
- Meetings
- Collaboration
- Productivity
- Video Conferencing
website: https://mainroom.ai/
---
