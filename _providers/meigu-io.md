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
  - rate-limits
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
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'REST API over source-traced SEC and market data: 13F institutions and holdings, stock profiles, holders and prices, insider and Congress trades, Form 144, fails-to-deliver and Reg SHO, crypto ETF expo'
  name: meigu.io REST API
  slug: meigu-io-rest-api
- description: 'Hosted remote MCP server (Streamable HTTP, stateless) exposing read-only tools over institutions, stocks, insiders, Congress, government contracts, crypto ETF exposure, SEC filings, short data, macro '
  name: meigu.io MCP Server (meigu-data)
  slug: meigu-io-mcp-server
artifact_total: 8
common:
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.meigu.io/
- group: operate
  href: https://artifacts.apis.io/meigu-io/rate-limits/meigu-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/meigu-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/meigu-io/plans/meigu-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/meigu-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/meigu-io/conventions/meigu-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/meigu-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/meigu-io/sandbox/meigu-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/meigu-io-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/SharpLu/meigu-mcp/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/meigu-io/authentication/meigu-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/meigu-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/meigu-io/errors/meigu-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/meigu-io-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/meigu-io/mcp/meigu-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/meigu-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/meigu-io/well-known/meigu-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/meigu-io-security.txt
- group: auth
  href: https://artifacts.apis.io/meigu-io/well-known/meigu-io-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/meigu-io-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/meigu-io/well-known/meigu-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meigu-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/meigu-io/hosts/meigu-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/meigu-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/meigu-io/vendors/meigu-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/meigu-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://meigu.io/
- group: auth
  href: https://artifacts.apis.io/meigu-io/security/meigu-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/meigu-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/meigu-io/security/meigu-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meigu-io-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://blog.meigu.io/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SharpLu
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/SharpLu/meigu-mcp
- group: start
  title: ''
  type: Login
  url: https://meigu.io/login/
- group: start
  title: ''
  type: SignUp
  url: https://meigu.io/login/?mode=register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://meigu.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://meigu.io/privacy/
- group: docs
  title: ''
  type: Documentation
  url: https://meigu.io/methodology/
- group: operate
  title: ''
  type: Support
  url: mailto:hi@meigu.io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://meigu.io/privacy/
created: '2026-12-25'
description: 'meigu.io (美股.io) is an institutional-tracking data platform operated by the Swedish company Meigu AB. It turns public disclosures into source-traced data: SEC 13F institutional holdings (family-consolidated), insider trades from Forms 3/4/5, U.S. Congress STOCK Act trades, Form 144 notices, fails-to-deliver, crypto ETF exposure, XBRL-derived financials, U.S. federal contracts, macro series and European regulatory disclosures. It serves this data to AI agents through a hosted remote MCP server and to developers through a REST API with keyless demo mode plus official Python and TypeScript SDKs.'
image: https://meigu.io/brand/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.meigu.io requiring an API key; 32 tools listed.
  name: meigu.io MCP Server (meigu-data)
  slug: meigu-io-mcp-server-meigu-data
modified: '2026-12-25'
name: meigu.io
nav: Providers
network: true
overview: 'meigu.io is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Financial Data, SEC Filings, Institutional Holdings, Insider Trading, and Market Data.


  meigu.io''s developer surface includes sandbox, authentication, engineering blog, signup flow, documentation, support, and 21 more developer resources.'
plans:
- name: meigu.io Plans Pricing
  plan_count: 3
  slug: meigu-io-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 3
  name: meigu.io Rate Limits
  slug: meigu-io-rate-limits
score:
  band: thin
  composite: 36.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.97
      facet: regulatory
      mean: 20.6
      score: 33.7
      weight: 0.15
    base: 34.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.25
  coverage:
    artifact_dirs: 14
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 51.2
    discoverability: 78.3
    operational_transparency: 42.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 33.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: meigu.io Authentication
  slug: meigu-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: meigu.io Domain Security
  slug: meigu-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: meigu.io Vulnerability Disclosure
  slug: meigu-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: meigu-io
tags:
- Financial Data
- SEC Filings
- Institutional Holdings
- Insider Trading
- Market Data
- MCP
- AI Agents
- Fintech
website: https://meigu.io/
---
