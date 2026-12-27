---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
    mcp_server: platform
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://thenakedmarket.com
- group: operate
  title: ''
  type: Support
  url: https://www.thenakedmarket.com/pages/contact
- group: company
  title: ''
  type: Blog
  url: https://www.thenakedmarket.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/the-naked-market/security/the-naked-market-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-naked-market-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/the-naked-market/well-known/the-naked-market-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/the-naked-market-well-known.yml
- group: agent
  href: https://artifacts.apis.io/the-naked-market/llms/the-naked-market-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-naked-market-llms.txt
- group: agent
  href: https://artifacts.apis.io/the-naked-market/mcp/the-naked-market-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/the-naked-market-mcp.yml
- group: auth
  href: https://artifacts.apis.io/the-naked-market/authentication/the-naked-market-authentication.yml
  title: ''
  type: Authentication
  url: authentication/the-naked-market-authentication.yml
- group: auth
  href: https://artifacts.apis.io/the-naked-market/scopes/the-naked-market-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/the-naked-market-scopes.yml
- group: design
  href: https://artifacts.apis.io/the-naked-market/conformance/the-naked-market-conformance.yml
  title: ''
  type: Conformance
  url: conformance/the-naked-market-conformance.yml
created: '2026-07-17'
description: 'The Naked Market is a San Francisco-based consumer packaged goods (CPG) company and brand incubator founded in 2019 by Harrison Fugman, Alex Kost, and Tim Marbach. It uses a "fast fail" end-to-end infrastructure to take a food or beverage product from idea to market in roughly three months, launching and acquiring socially conscious direct-to-consumer brands across snacks, drinks, and better-for-you categories. Its portfolio has included Project Breakfast, Flock crispy chicken chips, Avocrazy avocado puffs, Beach House Bowls, Rob''s Backstage Popcorn, and the low-alcohol aperitif brand Haus. The company raised $27.5 million in Series A funding in 2021 and is backed by HV Capital. It operates as a consumer brand holding company and does not publish a traditional developer API program, but its Shopify-hosted storefront exposes an agent-commerce surface: llms.txt agent instructions, a Universal Commerce Protocol (UCP) merchant profile, OpenID Connect discovery, and a live MCP
  endpoint for catalog search, cart, and buyer-approved checkout.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/the-naked-market.png
layout: provider
mcp_servers:
- description: Remote MCP server over streamable HTTP; 13 tools listed.
  name: The Naked Market Storefront MCP (Universal Commerce Protocol)
  slug: the-naked-market-storefront-mcp-universal-commerce-protocol
modified: '2026-07-21'
name: The Naked Market
nav: Providers
network: true
overview: 'The Naked Market is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Consumer Packaged Goods, Food and Beverage, and Direct to Consumer.


  The Naked Market''s developer surface includes support, engineering blog, authentication, and 7 more developer resources.'
random_paper: 10
scopes:
- name: The Naked Market Scopes
  scope_count: 4
  slug: the-naked-market-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 11.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.39
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.4
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/the-naked-market/the-naked-market-2026-09-02T163403.png
security:
- kind: authentication
  name: The Naked Market Authentication
  slug: the-naked-market-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: The Naked Market Domain Security
  slug: the-naked-market-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: the-naked-market
tags:
- Company
- Consumer
- Consumer Packaged Goods
- Food and Beverage
- Direct to Consumer
- Snacks
- Brand Incubator
- E-Commerce
website: https://thenakedmarket.com
---
