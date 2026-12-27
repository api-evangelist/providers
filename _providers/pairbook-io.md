---
access_model:
  confidence: medium
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: open
    cli: full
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/pairbook-io/plans/pairbook-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pairbook-io-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/pairbook-io/cli/pairbook-io-cli.yml
  title: ''
  type: CLI
  url: cli/pairbook-io-cli.yml
- group: design
  href: https://artifacts.apis.io/pairbook-io/conventions/pairbook-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pairbook-io-conventions.yml
- group: operate
  href: https://artifacts.apis.io/pairbook-io/lifecycle/pairbook-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/pairbook-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pairbook-io/lifecycle/pairbook-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pairbook-io-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/pairbook-io/mcp/pairbook-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pairbook-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/pairbook-io/hosts/pairbook-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/pairbook-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/pairbook-io/packages/pairbook-io-packages.yml
  title: ''
  type: SDKs
  url: packages/pairbook-io-packages.yml
- group: build
  href: https://artifacts.apis.io/pairbook-io/packages/pairbook-io-packages.yml
  title: ''
  type: Packages
  url: packages/pairbook-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/pairbook-io/security/pairbook-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pairbook-io-domain-security.yml
coverage:
  checked: '2026-12-24'
  detail: Provider discontinued. pairbook.io/www.pairbook.io serve HTTP 410 closure notice, including the former JSON API docs at www.pairbook.io/api/ (the base the deprecated pairbook-mcp 1.3.1 client calls), and no OpenAPI/AsyncAPI/GraphQL contract was ever bundled in the npm package; GitHub org pairbook-io and repo pairbook-mcp return 404; npm pairbook-mcp 1.3.1 deprecated "No longer maintained". Website pointer removed as confirmed dead (410); no replacement domain exists.
  evidence:
  - status: 410
    url: https://pairbook.io/
  - status: 410
    url: https://www.pairbook.io/
  - status: 404
    url: https://github.com/pairbook-io
  - status: 404
    url: https://github.com/pairbook-io/pairbook-mcp
  - status: 410
    url: https://www.pairbook.io/api/
  - status: 410
    url: https://pairbook.io/openapi.json
  - status: 200
    url: https://registry.npmjs.org/pairbook-mcp
  - status: 200
    url: https://registry.modelcontextprotocol.io/v0/servers?search=pairbook
  reason: defunct
  state: none
created: '2026-12-24'
description: 'PairBook (pairbook.io, published on npm under the author name VoidLab) offered free, keyless portfolio risk analytics for US stocks and ETFs: whole-portfolio risk contributions, diversification ratio, ETF holdings-overlap warnings, pair correlation, beta and volatility, exposed through an API and an MCP server/CLI (pairbook-mcp, listed in the MCP registry). The service has been discontinued: pairbook.io now returns HTTP 410 with the notice ''This site has closed. The pages, the API and the data that were served here are no longer available'', and the npm package is deprecated as ''No longer maintained''.'
layout: provider
mcp_servers:
- description: Official PairBook MCP server and CLI (npm package pairbook-mcp, bins pairbook and pairbook-mcp) for portfolio risk analysis, pair correlation, ETF holdings overlap, beta and volatility across 4,700+ U
  name: PairBook MCP Server
  slug: pairbook-mcp
modified: '2026-12-24'
name: PairBook
nav: Providers
network: true
overview: 'PairBook is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Portfolio Analytics, ETFs, and Stocks.


  PairBook''s developer surface includes CLI and 9 more developer resources.'
plans:
- name: PairBook Plans Pricing
  plan_count: 1
  slug: pairbook-io-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: PairBook Rate Limits
  slug: pairbook-io-rate-limits
score:
  band: minimal
  composite: 0.0
  coverage:
    artifact_dirs: 14
    catalog_earned: 33.0
    catalog_earned_first_party: 8.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 0.0
    operational_transparency: 0.0
  lifecycle: defunct
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: no_resolvable_host
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PairBook Authentication
  slug: pairbook-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PairBook Domain Security
  slug: pairbook-io-domain-security
  summary_line: TLSv1.3
slug: pairbook-io
tags:
- Company
- Finance
- Portfolio Analytics
- ETFs
- Stocks
- Risk Analysis
- MCP
- Discontinued
---
