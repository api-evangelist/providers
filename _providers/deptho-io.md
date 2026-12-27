---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
  score: 5.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Local MCP server (io.deptho/deptho-mcp, PyPI package deptho-mcp, stdio transport) that gives coding assistants Deptho''s backtest checks - replay_orders, tearsheet, pro_status, pro_sync and pro_replay '
  name: Deptho MCP Server
  slug: deptho-mcp
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/deptho-io/plans/deptho-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/deptho-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/deptho-io/llms/deptho-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/deptho-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/deptho-io/mcp/deptho-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/deptho-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/deptho-io/hosts/deptho-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/deptho-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/deptho-io/integrations/deptho-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/deptho-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/deptho-io/vendors/deptho-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/deptho-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/deptho-io/packages/deptho-io-packages.yml
  title: ''
  type: SDKs
  url: packages/deptho-io-packages.yml
- group: build
  href: https://artifacts.apis.io/deptho-io/packages/deptho-io-packages.yml
  title: ''
  type: Packages
  url: packages/deptho-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/deptho-io/security/deptho-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deptho-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://deptho.io/
- group: docs
  title: ''
  type: Documentation
  url: https://deptho.io/fix/
- group: commercial
  title: ''
  type: Pricing
  url: https://deptho.io/pro.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/jjinaustin/deptho
- group: auth
  title: ''
  type: Security
  url: https://deptho.io/security.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://deptho.io/terms.html
coverage:
  checked: '2026-12-24'
  detail: Deptho ships a local Python library and a stdio-only MCP server (server.json in jjinaustin/deptho-mcp lists a single PyPI stdio package and no remote), so there is no hosted HTTP API and no OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract; api.deptho.io and deptho.io carried no contract in pre-flight.
  evidence:
  - status: 200
    url: https://deptho.io/llms.txt
  - status: 200
    url: https://raw.githubusercontent.com/jjinaustin/deptho-mcp/HEAD/server.json
  - status: 200
    url: https://deptho.io/go/mcp
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Deptho makes a Python library for checking crypto perpetual futures backtests at tick level. It replays a backtest's market orders against the trades that followed them, from Binance's public archive or Tardis.dev trade files, estimates what each order would have paid, and attributes returns to fees, funding and slippage in an interactive HTML tearsheet. Everything runs locally and offline; the free library is open source (Apache-2.0) and Deptho Pro adds a licensed memory-mapped engine for replaying months of tick data on a laptop.
image: https://deptho.io/assets/og.png
layout: provider
mcp_servers:
- description: Local MCP server that gives coding assistants Deptho's backtest checks (replay a backtest's market orders against subsequent trades, write a fees/funding/slippage tearsheet). Runs on the user's machin
  name: Deptho MCP Server
  slug: io-deptho-deptho-mcp
modified: '2026-12-24'
name: Deptho
nav: Providers
network: true
overview: 'Deptho is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Backtesting, Cryptocurrency, Trading, and Market Data.


  Deptho''s developer surface includes documentation, pricing, and 13 more developer resources.'
plans:
- name: Deptho Plans Pricing
  plan_count: 4
  slug: deptho-io-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: Deptho Rate Limits
  slug: deptho-io-rate-limits
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 20.6
      score: 15.1
      weight: 0.15
    base: 19.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.14
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 63.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Deptho Domain Security
  slug: deptho-io-domain-security
  summary_line: TLSv1.3
slug: deptho-io
tags:
- Company
- Backtesting
- Cryptocurrency
- Trading
- Market Data
- Python
- Open Source
website: https://deptho.io/
---
