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
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: RESTful enterprise API for real-time private market data across 6,000+ companies - Notice Price, verified trades and indications of interest - retrievable up to once per minute. Sold as a 12-month ent
  name: Notice API
  slug: notice-api
- description: Live remote Model Context Protocol server for Notice, discovered by probe. Anonymous JSON-RPC calls return an RFC 9728-linked 401 challenge; the tool list requires an authenticated Notice OAuth sessio
  name: Notice MCP Server
  slug: notice-mcp-server
artifact_total: 8
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://learn.notice.co/en/articles/8422141-how-does-the-notice-api-work
- group: auth
  href: https://artifacts.apis.io/notice/security/notice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/notice-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://notice.co
- group: docs
  title: ''
  type: Documentation
  url: https://learn.notice.co/en/
- group: operate
  title: ''
  type: Support
  url: https://learn.notice.co/en/articles/8590059-how-do-i-get-support
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/notice-co
- group: agent
  href: https://artifacts.apis.io/notice/llms/notice-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/notice-llms.txt
- group: agent
  href: https://artifacts.apis.io/notice/well-known/notice-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/notice-well-known.yml
- group: agent
  href: https://artifacts.apis.io/notice/mcp/notice-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/notice-mcp.yml
- group: auth
  href: https://artifacts.apis.io/notice/authentication/notice-authentication.yml
  title: ''
  type: Authentication
  url: authentication/notice-authentication.yml
- group: auth
  href: https://artifacts.apis.io/notice/scopes/notice-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/notice-scopes.yml
- group: design
  href: https://artifacts.apis.io/notice/conformance/notice-conformance.yml
  title: ''
  type: Conformance
  url: conformance/notice-conformance.yml
- group: design
  href: https://artifacts.apis.io/notice/conventions/notice-conventions.yml
  title: ''
  type: Conventions
  url: conventions/notice-conventions.yml
- group: design
  href: https://artifacts.apis.io/notice/lifecycle/notice-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/notice-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/notice/changelog/notice-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/notice-changelog.yml
- group: commercial
  href: https://artifacts.apis.io/notice/plans/notice-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/notice-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/notice/rate-limits/notice-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/notice-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/notice/components/notice-components.yml
  title: ''
  type: Components
  url: components/notice-components.yml
created: '2026-08-26'
description: Notice (notice.co) is a private-market data and investing platform founded in 2021 by Philip West and Tyson Hendricksen and headquartered in Wilmington, Delaware. It publishes Notice Price, a real-time evaluated price for private company stock recomputed every three seconds from private market transactions, indications of interest and public comparables, alongside company profiles, rankings, industry screeners and the Notice.co 50 Index (N50) covering 6,000+ private companies. Its commercial surface is a RESTful enterprise API that imports that same real-time data - Notice Price, verified trades and indications of interest - into a subscriber's own systems, plus a live OAuth-protected MCP server at api.notice.co/mcp and a free embeddable chart widget. Notice shares trade on secondary marketplaces including Forge and Nasdaq Private Market.
layout: provider
mcp_servers:
- description: 'Notice runs a live, remote MCP server at https://api.notice.co/mcp. It was established by probe, not by a vendor claim: an unauthenticated POST of tools/list returns HTTP 401 with a WWW-Authenticate: '
  name: Notice MCP Server
  slug: notice
modified: '2026-08-26'
name: Notice
nav: Providers
network: true
overview: 'Notice is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Private Markets, Market Data, Financial Data, and Investing.


  Notice''s developer surface includes pricing, documentation, support, authentication, changelog, and 13 more developer resources.'
plans:
- name: Notice Plans Pricing
  plan_count: 3
  slug: notice-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 1
  name: Notice Rate Limits
  slug: notice-rate-limits
scopes:
- name: Notice Scopes
  scope_count: 6
  slug: notice-scopes
  summary_line: 6 scopes
score:
  band: thin
  composite: 26.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.61
      facet: regulatory
      mean: 20.6
      score: 24.7
      weight: 0.15
    base: 26.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.84
  coverage:
    artifact_dirs: 16
    catalog_earned: 55.0
    catalog_earned_first_party: 20.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 71.7
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 26.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/notice/notice-2026-09-02T150805.png
security:
- kind: authentication
  name: Notice Authentication
  slug: notice-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Notice Domain Security
  slug: notice-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: notice
tags:
- Company
- Private Markets
- Market Data
- Financial Data
- Investing
- Pre-IPO
- Secondary Market
- Valuation
- Fintech
- MCP
website: https://notice.co
---
