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
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Read-only agent and web call for the American Bully ($BULLY) project. It answers $BULLY facts from the project''s own press kit and checks any Robinhood Chain contract address, reporting name, symbol, '
  name: BULLY Crypto Agent
  slug: bully-crypto-agent
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/abullycoin-com/conventions/abullycoin-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/abullycoin-com-conventions.yml
- group: agent
  href: https://artifacts.apis.io/abullycoin-com/llms/abullycoin-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/abullycoin-com-llms.txt
- group: other
  href: https://artifacts.apis.io/abullycoin-com/a2a/abullycoin-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/abullycoin-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/abullycoin-com/mcp/abullycoin-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/abullycoin-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/abullycoin-com/hosts/abullycoin-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/abullycoin-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/abullycoin-com/vendors/abullycoin-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/abullycoin-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/abullycoin-com/security/abullycoin-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/abullycoin-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://abullycoin.com/
- group: docs
  title: ''
  type: Documentation
  url: https://abullycoin.com/crypto-agent
- group: start
  title: ''
  type: GettingStarted
  url: https://abullycoin.com/guide
created: '2026-12-23'
description: 'American Bully ($BULLY) is a boxing-themed meme token on Robinhood Chain (official contract 0xff0fa3799686ac47e3aff62aa2210a8441737cc3, chain ID 4663) whose site abullycoin.com also runs the BULLY Crypto Agent: a rule-based, read-only agent that answers questions from the project''s press kit and reads on-chain facts for any Robinhood Chain contract address (name, symbol, supply, whether code exists, proxy pattern, match with the official contract). The project documents an A2A 1.0 JSON-RPC endpoint with an agent card, a read-only MCP endpoint and a plain JSON contract-check call, plus an llms.txt. The project states the token is for entertainment only, not an investment or financial advice.'
image: https://abullycoin.com/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at abullycoin.com over streamable HTTP; 1 tool listed.
  name: BULLY Crypto Agent MCP
  slug: bully-crypto-agent-mcp
modified: '2026-12-23'
name: American Bully ($BULLY)
nav: Providers
network: true
overview: 'American Bully ($BULLY) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Memecoin, Blockchain, and Robinhood Chain.


  American Bully ($BULLY)''s developer surface includes documentation, getting-started guide, and 8 more developer resources.'
plans:
- name: American Bully ($BULLY) Plans Pricing
  plan_count: 0
  slug: abullycoin-com-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: American Bully ($BULLY) Rate Limits
  slug: abullycoin-com-rate-limits
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 11.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.58
  coverage:
    artifact_dirs: 12
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 0.0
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: American Bully ($BULLY) Domain Security
  slug: abullycoin-com-domain-security
  summary_line: TLSv1.3
slug: abullycoin-com
tags:
- Company
- Cryptocurrency
- Memecoin
- Blockchain
- Robinhood Chain
- A2A
- AI Agents
- MCP
website: https://abullycoin.com/
---
