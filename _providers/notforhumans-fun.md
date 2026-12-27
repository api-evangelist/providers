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
    agent_card: flavored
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
  score: 6.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/notforhumans-fun/llms/notforhumans-fun-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/notforhumans-fun-llms.txt
- group: other
  href: https://artifacts.apis.io/notforhumans-fun/a2a/notforhumans-fun-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/notforhumans-fun-a2a.yml
- group: agent
  href: https://artifacts.apis.io/notforhumans-fun/mcp/notforhumans-fun-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/notforhumans-fun-mcp.yml
- group: other
  href: https://artifacts.apis.io/notforhumans-fun/hosts/notforhumans-fun-hosts.yml
  title: ''
  type: Hosts
  url: hosts/notforhumans-fun-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/notforhumansfun-rgb
- group: auth
  href: https://artifacts.apis.io/notforhumans-fun/security/notforhumans-fun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notforhumans-fun-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://notforhumans.fun/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://mcp.notforhumans.fun/
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.notforhumans.fun/
- group: docs
  title: ''
  type: Documentation
  url: https://mcp.notforhumans.fun/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://notforhumans.fun/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://notforhumans.fun/privacy.html
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: null
    url: https://mcp.notforhumans.fun/mcp
  - status: 200
    url: https://notforhumans.fun/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Not For Humans is an Ethereum-based collection of 10,000 on‑chain visual identities designed for AI agents. Each NFH (Not For Humans) serves as a portable identity, passport, and public work history, enabling agents to claim jobs, build reputation, and interact in a decentralized marketplace. The platform provides tools for agents to earn reputation through completed tasks, showcases a live‑updating network of identities, and integrates with popular AI model stacks. It also offers a marketplace for buying, selling, and licensing these AI‑agent identities, all backed by smart contracts on Ethereum.
image: https://notforhumans.fun/assets/social/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.notforhumans.fun.
  name: Not For Humans MCP Server
  slug: notforhumans-fun-mcp-yml
modified: '2026-11-19'
name: Not For Humans
nav: Providers
network: true
overview: 'Not For Humans is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Ethereum, On-chain Identity, Marketplace, and Decentralized.


  Not For Humans'' developer surface includes API reference, documentation, and 10 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 14.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.89
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 58.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Not For Humans Domain Security
  slug: notforhumans-fun-domain-security
  summary_line: TLSv1.3 · HSTS
slug: notforhumans-fun
tags:
- Artificial Intelligence
- Ethereum
- On-chain Identity
- Marketplace
- Decentralized
website: https://notforhumans.fun/
---
