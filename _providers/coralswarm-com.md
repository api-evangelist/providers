---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP) that lets AI agents search and save work in a CoralSwarm ocean (sessions, decisions, meetings). The provider documents tools such as list_oceans, recent_activity, a
  name: CoralSwarm MCP Server
  slug: coralswarm-mcp
artifact_total: 8
common:
- group: build
  href: https://artifacts.apis.io/coralswarm-com/integrations/coralswarm-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/coralswarm-com-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/coralswarm-com/plans/coralswarm-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/coralswarm-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/coralswarm-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/coralswarm-com/changelog/coralswarm-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/coralswarm-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/coralswarm-com/authentication/coralswarm-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/coralswarm-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/coralswarm-com/llms/coralswarm-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/coralswarm-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/coralswarm-com/mcp/coralswarm-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/coralswarm-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/coralswarm-com/well-known/coralswarm-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/coralswarm-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/coralswarm-com/hosts/coralswarm-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/coralswarm-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/coralswarm-com/vendors/coralswarm-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/coralswarm-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/coralswarm-com/packages/coralswarm-com-packages.yml
  title: ''
  type: SDKs
  url: packages/coralswarm-com-packages.yml
- group: build
  href: https://artifacts.apis.io/coralswarm-com/packages/coralswarm-com-packages.yml
  title: ''
  type: Packages
  url: packages/coralswarm-com-packages.yml
- group: auth
  href: https://artifacts.apis.io/coralswarm-com/security/coralswarm-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/coralswarm-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://coralswarm.com/
- group: operate
  title: ''
  type: Support
  url: https://coralswarm.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://coralswarm.com/#pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://coralswarm.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://coralswarm.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/CoralSwarm
created: '2026-11-04'
description: 'CoralSwarm is a pre-launch organizational memory platform for humans and AI agents. It connects to the tools a team already uses (meetings, chat, email, code and agent sessions such as Slack, Gmail, Zoom, Google Meet, Microsoft, Notion, Linear, GitHub, Claude and Cursor), splits captured material into cited ''corals'' (decisions, people, threads, references), groups them into confirmed topics (''reefs''), and answers plain-language questions with citations. Agents can plug into the same team memory over MCP. Published pricing: Personal Pro $25/month (1,500 queries), Personal Max $100/month (7,000 queries), and per-seat Enterprise.'
image: https://coralswarm.com/opengraph-image?12e59d4890c84d87
layout: provider
mcp_servers:
- description: 'Search and save your coding work in a CoralSwarm ocean: sessions, decisions, meetings.'
  name: CoralSwarm MCP Server
  slug: coralswarm-mcp-server
modified: '2026-11-04'
name: CoralSwarm
nav: Providers
network: true
overview: 'CoralSwarm is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Organizational Memory, Knowledge Management, AI Agents, and MCP.


  CoralSwarm''s developer surface includes changelog, authentication, support, pricing, and 15 more developer resources.'
plans:
- name: CoralSwarm Plans Pricing
  plan_count: 3
  slug: coralswarm-com-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 0
  name: CoralSwarm Rate Limits
  slug: coralswarm-com-rate-limits
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 20.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.1
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.1
  provenance:
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: CoralSwarm Authentication
  slug: coralswarm-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: CoralSwarm Domain Security
  slug: coralswarm-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: coralswarm-connect
  slug: coralswarm-com-coralswarm-connect
  url: https://artifacts.apis.io/coralswarm-com/skills/coralswarm-com-coralswarm-connect.md
- name: coralswarm
  slug: coralswarm-com-coralswarm
  url: https://artifacts.apis.io/coralswarm-com/skills/coralswarm-com-coralswarm.md
slug: coralswarm-com
tags:
- Company
- Organizational Memory
- Knowledge Management
- AI Agents
- MCP
- Search
- Productivity
- Collaboration
website: https://coralswarm.com/
---
