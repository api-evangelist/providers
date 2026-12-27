---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - security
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
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 16.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server io.followin/market-data, published in the official MCP registry: "Investment-bank research, market data, news and trader signals for crypto and US equities." It is served over stream'
  name: Followin Market Data MCP Server
  slug: market-data-mcp
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/followin-io/plans/followin-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/followin-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/followin-io/changelog/followin-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/followin-io-changelog.yml
- group: auth
  href: https://artifacts.apis.io/followin-io/authentication/followin-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/followin-io-authentication.yml
- group: agent
  href: https://artifacts.apis.io/followin-io/mcp/followin-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/followin-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/followin-io/well-known/followin-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/followin-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/followin-io/hosts/followin-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/followin-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/followin-io/vendors/followin-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/followin-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/followin-io/security/followin-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/followin-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://followin.io/
- group: start
  title: ''
  type: SignUp
  url: https://followin.io/mcp
created: '2026-12-25'
description: Followin (Followin Tech Limited) runs followin.io, a global crypto news platform and app that aggregates blockchain news with automatic translation and personalised feeds. It publishes the io.followin/market-data MCP server, which serves investment-bank research, market data, news and trader signals for crypto and US equities. The server is remote, at mcp.followin.io over streamable HTTP and SSE, and requires an x-api-key header. Keys are issued on signup at followin.io/mcp, and there is a free tier.
layout: provider
mcp_servers:
- description: Investment-bank research, market data, news and trader signals for crypto and US equities.
  name: Followin MCP
  slug: followin-mcp
modified: '2026-12-25'
name: Followin
nav: Providers
network: true
overview: 'Followin is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Market Data, News, and MCP.


  Followin''s developer surface includes changelog, authentication, signup flow, and 7 more developer resources.'
plans:
- name: Followin Plans Pricing
  plan_count: 1
  slug: followin-io-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Followin Rate Limits
  slug: followin-io-rate-limits
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.2
      facet: regulatory
      mean: 20.6
      score: 12.6
      weight: 0.15
    base: 18.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.88
  coverage:
    artifact_dirs: 12
    catalog_earned: 43.0
    catalog_earned_first_party: 8.0
    catalog_gap: 72.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 65.0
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
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Followin Authentication
  slug: followin-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Followin Domain Security
  slug: followin-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: followin-io
tags:
- Company
- Cryptocurrency
- Market Data
- News
- MCP
- US Equities
- Financial Research
website: https://followin.io/
---
