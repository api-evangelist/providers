---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_registry_listing: listed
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
  score: 8.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: JSON-RPC 2.0 MCP server at https://mcp.fillstub.com exposing five read-only tools over the authenticated subscriber's own trading journal (ledger_summary, positions, strategy_stats, tax_year, contract
  name: FillStub MCP
  slug: fillstub-mcp
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/fillstub-com/plans/fillstub-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fillstub-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/fillstub-com/conventions/fillstub-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/fillstub-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/fillstub-com/authentication/fillstub-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fillstub-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/fillstub-com/conformance/fillstub-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fillstub-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fillstub-com/llms/fillstub-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fillstub-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/fillstub-com/mcp/fillstub-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fillstub-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/fillstub-com/hosts/fillstub-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fillstub-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fillstub-com/vendors/fillstub-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fillstub-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fillstub-com/security/fillstub-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fillstub-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fillstub.com/
- group: docs
  title: ''
  type: Documentation
  url: https://fillstub.com/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://fillstub.com/pricing
- group: company
  title: ''
  type: About
  url: https://fillstub.com/about
- group: start
  title: ''
  type: SignUp
  url: https://fillstub.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fillstub.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fillstub.com/terms
coverage:
  checked: '2026-11-07'
  detail: FillStub publishes exactly one machine-readable surface, an MCP JSON-RPC server at https://mcp.fillstub.com, and tools/list returns an empty tools array without a subscriber-issued Bearer fsk_... token (the provider documents this as intentional in llms-full.txt because the content is the caller's own trading journal). No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract is published on fillstub.com or mcp.fillstub.com, and api.fillstub.com does not resolve.
  evidence:
  - status: 200
    url: https://mcp.fillstub.com/
  - status: 200
    url: https://fillstub.com/llms-full.txt
  reason: auth-required
  state: gated
created: '2026-11-07'
description: FillStub is an options trading journal that reconstructs the true lifecycle of every option contract from a broker export, chains rolls, resolves assignments into real share lots, settles index options in cash, and splits realised P&L between Section 1256 (Form 6781) and Form 8949 for US tax reporting. The product parses Tastytrade, Interactive Brokers, Thinkorswim and Robinhood exports entirely in the browser, attaches confidence intervals to every statistic (win rate, expectancy, spread cost) and prices each fill against the tape so the realised cost of the spread is visible per strategy and per hour.
image: https://fillstub.com/og.png
layout: provider
mcp_servers:
- description: 'JSON-RPC 2.0 MCP server at https://mcp.fillstub.com exposing five read-only tools

    over the authenticated subscriber''s own trading journal: ledger_summary, positions,

    strategy_stats, tax_year and contr'
  name: FillStub MCP
  slug: fillstub-mcp
modified: '2026-11-07'
name: FillStub
nav: Providers
network: true
overview: 'FillStub is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Options Trading, Trading Journal, Tax Reporting, Section 1256, and Form 8949.


  FillStub''s developer surface includes authentication, documentation, pricing, signup flow, and 12 more developer resources.'
plans:
- name: FillStub Plans Pricing
  plan_count: 4
  slug: fillstub-com-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: FillStub Rate Limits
  slug: fillstub-com-rate-limits
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.36
      facet: regulatory
      mean: 20.6
      score: 23.0
      weight: 0.15
    base: 26.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.56
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 26.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 23.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FillStub Authentication
  slug: fillstub-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: FillStub Domain Security
  slug: fillstub-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fillstub-com
tags:
- Options Trading
- Trading Journal
- Tax Reporting
- Section 1256
- Form 8949
- Brokerage Analytics
- P&L Analysis
- Fintech
website: https://fillstub.com/
---
