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
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: FilingSpy's Model Context Protocol server exposes 24 tools over MCP Streamable HTTP (JSON-RPC 2.0) for querying tracked superinvestor portfolios (13F), insider trades (Form 4), as-filed XBRL financial
  name: FilingSpy MCP
  slug: filingspy-mcp
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/filingspy-com/rate-limits/filingspy-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/filingspy-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/filingspy-com/plans/filingspy-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/filingspy-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/filingspy-com/conventions/filingspy-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/filingspy-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/filingspy-com/sandbox/filingspy-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/filingspy-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/filingspy-com/authentication/filingspy-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/filingspy-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/filingspy-com/scopes/filingspy-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/filingspy-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/filingspy-com/errors/filingspy-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/filingspy-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/filingspy-com/conformance/filingspy-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/filingspy-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/filingspy-com/llms/filingspy-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/filingspy-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/filingspy-com/well-known/filingspy-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/filingspy-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/filingspy-com/hosts/filingspy-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/filingspy-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/filingspy-com/vendors/filingspy-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/filingspy-com-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://filingspy.com/skill
- group: auth
  href: https://artifacts.apis.io/filingspy-com/security/filingspy-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/filingspy-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://filingspy.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://filingspy.com/developers/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://filingspy.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://filingspy.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://filingspy.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://filingspy.com/privacy
created: '2026-11-07'
description: FilingSpy is a product from FilingSpy LLC that tracks SEC filings and superinvestor portfolios, surfacing quarterly 13F changes, insider trades, and as-filed financials for US-listed securities. It publishes daily digests of filings worth a look, a tracked-investor consensus view, an insider screener, a 13F season tracker, and a Graham-style "cigar butts" screen, and ships an MCP server with an agent SKILL so AI agents can query SEC filing data directly.
examples:
- key_count: 3
  name: FilingSpy Mcp Initialize
  slug: filingspy-com-mcp-initialize
- key_count: 3
  name: FilingSpy Mcp Tools List
  slug: filingspy-com-mcp-tools-list
image: https://filingspy.com/og-image.png
layout: provider
mcp_servers:
- description: ''
  name: FilingSpy MCP Server
  slug: mcp
- description: ''
  name: MCP demo (anonymous)
  slug: mcp-demo-anonymous
modified: '2026-11-07'
name: FilingSpy
nav: Providers
network: true
overview: 'FilingSpy is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SEC Filings, 13F, Insider Trading, Investor Tracking, and Financial Data.


  FilingSpy''s developer surface includes sandbox, authentication, getting-started guide, pricing, support, and 15 more developer resources.'
plans:
- name: FilingSpy Plans Pricing
  plan_count: 3
  slug: filingspy-com-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 6
  name: FilingSpy Rate Limits
  slug: filingspy-com-rate-limits
scopes:
- name: FilingSpy Scopes
  scope_count: 1
  slug: filingspy-com-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 20.6
      score: 32.8
      weight: 0.15
    base: 33.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.55
  coverage:
    artifact_dirs: 17
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 50.5
    discoverability: 75.0
    operational_transparency: 28.6
  previous_composite: 35.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 32.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: FilingSpy Authentication
  slug: filingspy-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: FilingSpy Domain Security
  slug: filingspy-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: filingspy-com
tags:
- SEC Filings
- 13F
- Insider Trading
- Investor Tracking
- Financial Data
- MCP
- Agents
- Stock Market
website: https://filingspy.com/
---
