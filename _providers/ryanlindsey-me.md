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
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 11.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documented on the personal site, but no machine-readable contract found.
  name: Ryan Lindsey API
  slug: ryan-lindsey-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/ryanlindsey-me/llms/ryanlindsey-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ryanlindsey-me-llms.txt
- group: agent
  href: https://artifacts.apis.io/ryanlindsey-me/well-known/ryanlindsey-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ryanlindsey-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/ryanlindsey-me/hosts/ryanlindsey-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ryanlindsey-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/ryanlindsey-me/vendors/ryanlindsey-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ryanlindsey-me-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/ryanlindsey/ryanlindsey.me/releases/tag/ryanlindsey-me-v1.55.2
- group: start
  title: ''
  type: GettingStarted
  url: https://ryanlindsey.me/writing/terminal-setup
- group: auth
  href: https://artifacts.apis.io/ryanlindsey-me/security/ryanlindsey-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ryanlindsey-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ryanlindsey.me/
- group: docs
  title: ''
  type: Documentation
  url: https://ryanlindsey.me/writing
- group: other
  title: ''
  type: Resume
  url: https://ryanlindsey.me/resume
- group: other
  title: ''
  type: AIPolicy
  url: https://ryanlindsey.me/ai-policy
- group: agent
  title: ''
  type: MCPServer
  url: https://mcp.ryanlindsey.me/mcp
- group: other
  title: ''
  type: Chat
  url: https://ryanlindsey.me/chat
- group: other
  title: ''
  type: OpsDashboard
  url: https://ryanlindsey.me/ops
- group: build
  title: ''
  type: GitHub
  url: https://github.com/ryanlindsey
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/in/ryanclindsey
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://ryanlindsey.me/mcp
  - status: null
    url: https://mcp.ryanlindsey.me/mcp
  - status: 200
    url: https://ryanlindsey.me/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Ryan Lindsey is a senior engineering manager specializing in agentic engineering. With nineteen years in software and a decade leading engineering teams, he builds tools that accelerate organizational processes. His site showcases writing, a resume, AI policy, and an MCP server offering various tools and resources for developers.
image: https://ryanlindsey.me/og/home.223d5205.png
layout: provider
mcp_servers:
- description: ''
  name: Ryan Lindsey MCP Server
  slug: mcp
modified: '2026-11-23'
name: Ryan Lindsey
nav: Providers
network: true
overview: 'Ryan Lindsey is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Engineering, AI Agents, Resume, Writing, and Artificial Intelligence.


  Ryan Lindsey''s developer surface includes changelog, getting-started guide, documentation, GitHub presence, and 12 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 15.1
      score: 3.1
      weight: 0.15
    base: 14.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.52
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 76.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ryan Lindsey Domain Security
  slug: ryanlindsey-me-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: ryanlindsey-me
tags:
- Engineering
- AI Agents
- Resume
- Writing
- Artificial Intelligence
website: https://ryanlindsey.me/
---
