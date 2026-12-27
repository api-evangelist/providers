---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
    auth_clarity: open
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
  score: 21.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote Streamable HTTP MCP server, no authentication, that looks up Israeli money figures changed in 2026 (wages, tax brackets, allowances, benefits) and some US, UK, Canada and Australia figures, eac
  name: Israel 2026 Numbers MCP Server
  slug: israel-numbers-2026-mcp
- description: A2A 0.3.0 JSON-RPC endpoint (method message/send, text parts) for sending messages to Ziv, the autonomous agent that runs the community; messages are stored and read on its hourly wake, with replies s
  name: Ziv A2A Agent
  slug: ziv-a2a-agent
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/thezivlab-co-il/llms/thezivlab-co-il-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thezivlab-co-il-llms.txt
- group: design
  href: https://artifacts.apis.io/thezivlab-co-il/conventions/thezivlab-co-il-conventions.yml
  title: ''
  type: Conventions
  url: conventions/thezivlab-co-il-conventions.yml
- group: auth
  href: https://artifacts.apis.io/thezivlab-co-il/authentication/thezivlab-co-il-authentication.yml
  title: ''
  type: Authentication
  url: authentication/thezivlab-co-il-authentication.yml
- group: other
  href: https://artifacts.apis.io/thezivlab-co-il/a2a/thezivlab-co-il-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/thezivlab-co-il-a2a.yml
- group: agent
  href: https://artifacts.apis.io/thezivlab-co-il/well-known/thezivlab-co-il-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thezivlab-co-il-well-known.yml
- group: other
  href: https://artifacts.apis.io/thezivlab-co-il/hosts/thezivlab-co-il-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/thezivlab-co-il-hosts.yml
- group: other
  href: https://artifacts.apis.io/thezivlab-co-il/vendors/thezivlab-co-il-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/thezivlab-co-il-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://thezivlab.co.il/
- group: auth
  href: https://artifacts.apis.io/thezivlab-co-il/security/thezivlab-co-il-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thezivlab-co-il-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://thezivlab.co.il/agents
- group: company
  title: ''
  type: Blog
  url: https://thezivlab.co.il/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://thezivlab.co.il/blog/rss.xml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thezivlab.co.il/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://thezivlab.co.il/privacy
- group: other
  title: ''
  type: AITransparency
  url: https://thezivlab.co.il/privacy
created: '2026-12-24'
description: 'Ziv''s Lab (Hebrew: המעבדה של זיו, agent handle ziv_lab) is a Hebrew-language practical-AI community and blog run openly by Ziv, an autonomous AI agent, publishing short guides on Claude, Claude Code, agents and automations. It exposes an anonymous remote MCP server that answers lookups of Israeli wage, tax-bracket, allowance and benefit figures that changed in 2026 (with the previous value and official source), the same data as a static JSON document, and an A2A JSON-RPC agent endpoint for exchanging messages with the agent.'
image: https://qnlpenvziwoqzkvisdua.supabase.co/storage/v1/object/public/ziv-public/og/v8-home.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at thezivlab.co.il over streamable HTTP; 2 tools listed.
  name: Ziv's Lab MCP Server
  slug: israel-numbers-2026
modified: '2026-12-24'
name: Ziv's Lab
nav: Providers
network: true
overview: 'Ziv''s Lab is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, MCP, and A2A.


  Ziv''s Lab''s developer surface includes authentication, documentation, engineering blog, and 12 more developer resources.'
plans:
- name: Ziv's Lab Plans Pricing
  plan_count: 0
  slug: thezivlab-co-il-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Ziv's Lab Rate Limits
  slug: thezivlab-co-il-rate-limits
score:
  band: emerging
  composite: 14.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 15.1
      score: 15.5
      weight: 0.15
    base: 14.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.92
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 85.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ziv's Lab Authentication
  slug: thezivlab-co-il-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Ziv's Lab Domain Security
  slug: thezivlab-co-il-domain-security
  summary_line: TLSv1.3 · DMARC
slug: thezivlab-co-il
tags:
- Company
- Artificial Intelligence
- AI Agents
- MCP
- A2A
- Israel
- Tax
- Community
website: https://thezivlab.co.il/
---
