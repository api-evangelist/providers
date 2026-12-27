---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/qmax-exchange/llms/qmax-exchange-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qmax-exchange-llms.txt
- group: agent
  href: https://artifacts.apis.io/qmax-exchange/mcp/qmax-exchange-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/qmax-exchange-mcp.yml
- group: other
  href: https://artifacts.apis.io/qmax-exchange/hosts/qmax-exchange-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qmax-exchange-hosts.yml
- group: auth
  href: https://artifacts.apis.io/qmax-exchange/security/qmax-exchange-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qmax-exchange-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qmax.exchange/
- group: docs
  title: ''
  type: APIReference
  url: https://qmax.exchange/api/v1/openapi.json
- group: docs
  title: ''
  type: Documentation
  url: https://qmax.exchange/llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://qmax.exchange/qubic-dex/
coverage:
  checked: '2026-11-22'
  detail: Provider only offers an MCP endpoint without public OpenAPI or docs.
  evidence:
  - status: 200
    url: https://qmax.exchange/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: QMax is a non-custodial liquidity router and trading terminal for the Qubic blockchain. It aggregates order books from QX and liquidity pools from QSwap, automatically splitting trades to achieve the best price. The service is free to use, requires no API keys for basic quotes, and offers paid Max plans for higher volume via x402 payment rails. It provides an HTTP API documented in OpenAPI, a plain‑text guide at /llms.txt, and SDKs for developers and AI agents.
layout: provider
mcp_servers:
- description: Remote MCP server at qmax.exchange.
  name: QMax MCP Server
  slug: qmax-exchange-mcp-yml
modified: '2026-11-22'
name: QMax
nav: Providers
network: true
overview: 'QMax is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Cryptocurrency, DeFi, Trading, and Liquidity.


  QMax''s developer surface includes API reference, documentation, getting-started guide, and 5 more developer resources.'
random_paper: 39
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 20.6
      score: 2.1
      weight: 0.15
    base: 11.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.31
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: QMax Domain Security
  slug: qmax-exchange-domain-security
  summary_line: TLSv1.3 · HSTS
slug: qmax-exchange
tags:
- Finance
- Cryptocurrency
- DeFi
- Trading
- Liquidity
website: https://qmax.exchange/
---
