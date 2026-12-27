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
  score: 3.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Baraka provides a financial services platform offering trading of US stocks, ETFs, options, and gold.
  name: Baraka API
  slug: baraka-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/baraka/mcp/baraka-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/baraka-mcp.yml
- group: other
  href: https://artifacts.apis.io/baraka/hosts/baraka-hosts.yml
  title: ''
  type: Hosts
  url: hosts/baraka-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getbaraka.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.getbaraka.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getbaraka.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.getbaraka.com/press
- group: company
  title: ''
  type: Blog
  url: https://www.getbaraka.com/blog
- group: auth
  href: https://artifacts.apis.io/baraka/security/baraka-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baraka-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.getbaraka.com/
coverage:
  checked: '2026-12-10'
  detail: Provider only offers MCP JSON-RPC endpoint with no OpenAPI/AsyncAPI/GraphQL spec and docs are absent.
  evidence:
  - status: 406
    url: https://www.getbaraka.com/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-10'
description: Baraka Financial Limited is a DFSA‑regulated investing platform based in Dubai, offering UAE and GCC residents access to US stocks, ETFs, options, and physical gold. Users can buy fractional shares starting from $1, with real ownership and compliance under the Dubai International Financial Centre. The service provides a mobile app for iOS and Android, multilingual support, and a secure trading environment.
image: https://getbaraka.com/og/home.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.getbaraka.com.
  name: Baraka MCP Server
  slug: baraka-mcp-yml
modified: '2026-12-10'
name: Baraka
nav: Providers
network: true
overview: 'Baraka is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Finance, Investment, Trading, and Fintech.


  Baraka''s developer surface includes support, engineering blog, and 7 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.73
      facet: regulatory
      mean: 20.6
      score: 9.1
      weight: 0.15
    base: 10.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.25
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 61.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 9.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Baraka Domain Security
  slug: baraka-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: baraka
tags:
- Company
- Finance
- Investment
- Trading
- Fintech
website: https://www.getbaraka.com/
---
