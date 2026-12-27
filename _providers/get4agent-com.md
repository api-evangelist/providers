---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    consent_identity: deployed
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 9.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/get4agent-com/plans/get4agent-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/get4agent-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/get4agent-com/llms/get4agent-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/get4agent-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/get4agent-com/mcp/get4agent-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/get4agent-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/get4agent-com/well-known/get4agent-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/get4agent-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/get4agent-com/hosts/get4agent-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/get4agent-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://get4agent.com/terms
- group: operate
  title: ''
  type: Support
  url: https://get4agent.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://get4agent.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://get4agent.com/pricing
- group: start
  title: ''
  type: Login
  url: https://get4agent.com/sign-in
- group: auth
  href: https://artifacts.apis.io/get4agent-com/security/get4agent-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/get4agent-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://get4agent.com/
coverage:
  checked: '2026-11-09'
  detail: No public API documentation or machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.get4agent.com/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-09'
description: GET4AGENT MARKET provides a trust layer for AI agent commerce, offering verified sellers, tools, APIs and services. Every paid call is governed by Regent decisions, ensuring budget caps, logging, and receipt generation. The platform enables agents to discover and purchase resources securely, with transparent pricing and compliance. It serves as a marketplace where sellers list AI-ready offerings, and agents can browse, integrate, and transact with confidence across a regulated ecosystem.
layout: provider
mcp_servers:
- description: Remote MCP server at get4agent.com.
  name: GET4AGENT MCP Server
  slug: get4agent-com-mcp-yml
modified: '2026-11-09'
name: GET4AGENT
nav: Providers
network: true
overview: 'GET4AGENT is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketplace, Trust, Agents, and Commerce.


  GET4AGENT''s developer surface includes support, pricing, and 10 more developer resources.'
plans:
- name: GET4AGENT Plans Pricing
  plan_count: 3
  slug: get4agent-com-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 17.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 18.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.87
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.0
    operational_transparency: 0.0
  previous_composite: 17.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/get4agent-com/get4agent-com-2026-12-08T211929.png
security:
- kind: domain-security
  name: GET4AGENT Domain Security
  slug: get4agent-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: get4agent-com
tags:
- Artificial Intelligence
- Marketplace
- Trust
- Agents
- Commerce
- Company
website: https://get4agent.com/
---
