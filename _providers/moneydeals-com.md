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
  score: 4.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MoneyDeals MCP (Machine-Readable Content) developer portal providing API documentation and tools.
  name: MoneyDeals MCP
  slug: moneydeals-mcp
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/moneydeals-com/llms/moneydeals-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/moneydeals-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/moneydeals-com/mcp/moneydeals-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/moneydeals-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/moneydeals-com/hosts/moneydeals-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/moneydeals-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/moneydeals-com/vendors/moneydeals-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/moneydeals-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.moneydeals.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.moneydeals.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.moneydeals.com/news
- group: docs
  title: ''
  type: Documentation
  url: https://www.moneydeals.com/guides
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.moneydeals.com/developers/mcp
- group: auth
  href: https://artifacts.apis.io/moneydeals-com/security/moneydeals-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/moneydeals-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://moneydeals.com/
created: '2026-11-19'
description: MoneyDeals is a US‑focused tech‑deals platform that curates, verifies and publishes daily discounts, coupons and price‑drops on consumer electronics from major retailers. The site aggregates offers, tracks price history, and provides editorial reviews to help shoppers find genuine savings. MoneyDeals earns affiliate commissions and labels sponsored placements, maintaining transparency about revenue sources. Content is updated continuously, with price checks and stock verification to ensure accuracy at the time of publishing.
image: https://www.moneydeals.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at go.moneydeals.com.
  name: MoneyDeals MCP Server
  slug: moneydeals-com-mcp-yml
modified: '2026-11-19'
name: MoneyDeals
nav: Providers
network: true
overview: 'MoneyDeals is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Tech Deals, E-Commerce, Affiliates, Consumer Electronics, and US Market.


  MoneyDeals'' developer surface includes documentation and 10 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 13.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.47
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 18.6
    discoverability: 68.3
    operational_transparency: 0.0
  previous_composite: 13.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MoneyDeals Domain Security
  slug: moneydeals-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: moneydeals-com
tags:
- Tech Deals
- E-Commerce
- Affiliates
- Consumer Electronics
- US Market
website: https://moneydeals.com/
---
