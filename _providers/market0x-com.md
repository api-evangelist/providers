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
  href: https://artifacts.apis.io/market0x-com/llms/market0x-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/market0x-com-llms.txt
- group: other
  href: https://artifacts.apis.io/market0x-com/a2a/market0x-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/market0x-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/market0x-com/mcp/market0x-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/market0x-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/market0x-com/hosts/market0x-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/market0x-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/market0x-com/vendors/market0x-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/market0x-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/market0x-com/security/market0x-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/market0x-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://market0x.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.market0x.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://www.market0x.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://www.market0x.com/
- group: operate
  title: ''
  type: Support
  url: https://discord.gg/EfdXvwrSDe
coverage:
  checked: '2026-11-18'
  detail: Docs at https://www.market0x.com/docs are served as a JavaScript‑rendered Next.js site, preventing machine‑readable spec extraction.
  evidence:
  - status: 200
    url: https://www.market0x.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: Market0x is a technology provider offering a non-custodial software interface that enables users to format and submit instructions to independent blockchain protocols such as Seaport via self-custodial wallets. It aggregates vote‑escrowed positions across multiple chains, providing markets for assets like veHYDX, veAERO, and others, with transparent fee structures and on‑chain data sourced from DefiLlama. The platform emphasizes user custody until trade execution and supports agents (MCP) for automated trading.
image: https://www.market0x.com/opengraph-image?c62e6ba8cfd667df
layout: provider
mcp_servers:
- description: Remote MCP server at www.market0x.com.
  name: Market0x MCP Server
  slug: market0x-com-mcp-yml
modified: '2026-11-17'
name: Market0x
nav: Providers
network: true
overview: 'Market0x is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, DeFi, Blockchain, Marketplace, and Non-custodial.


  Market0x''s developer surface includes documentation, API reference, getting-started guide, support, and 7 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 12.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.58
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/market0x-com/market0x-com-2026-12-08T230132.png
security:
- kind: domain-security
  name: Market0x Domain Security
  slug: market0x-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: market0x-com
tags:
- Finance
- DeFi
- Blockchain
- Marketplace
- Non-custodial
website: https://market0x.com/
---
