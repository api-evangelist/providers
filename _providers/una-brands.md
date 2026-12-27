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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://una-brands.com
- group: company
  title: ''
  type: Blog
  url: https://www.una-brands.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.una-brands.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/una-brands
- group: agent
  href: https://artifacts.apis.io/una-brands/llms/una-brands-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/una-brands-llms.txt
- group: agent
  href: https://artifacts.apis.io/una-brands/mcp/una-brands-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/una-brands-mcp.yml
- group: agent
  href: https://artifacts.apis.io/una-brands/well-known/una-brands-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/una-brands-well-known.yml
- group: auth
  href: https://artifacts.apis.io/una-brands/security/una-brands-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/una-brands-domain-security.yml
- group: other
  href: https://artifacts.apis.io/una-brands/privacy/una-brands-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/una-brands-privacy-policy.yml
created: '2026-07-17'
description: Una Brands is a Singapore-headquartered, digital-age e-commerce house of brands that acquires and operates consumer e-commerce businesses across the APAC region, accelerating their growth with operational expertise and AI-led innovation from teams in Singapore, China, and Indonesia. The company publishes no public developer API, but its website ships an llms.txt and a live Wix Site MCP endpoint that lets AI agents retrieve business details, search products and services, book appointments, and start purchases.
image: https://static.wixstatic.com/media/03f066_d9823e9814064837bca83ee35ddfbb57%7Emv2.png/v1/fit/w_2500,h_1330,al_c/03f066_d9823e9814064837bca83ee35ddfbb57%7Emv2.png
layout: provider
mcp_servers:
- description: Hosted Model Context Protocol server for the Una Brands website, provided by the Wix Site MCP platform. AI agents can connect directly to retrieve live site content, business details, and product/serv
  name: Una Brands Site MCP
  slug: una-brands-site-mcp
modified: '2026-07-21'
name: Una Brands
nav: Providers
network: true
overview: 'Una Brands is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, House of Brands, Brand Aggregator, and Consumer Goods.


  Una Brands'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 9.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.76
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - singapore
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  previous_composite: 7.8
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/una-brands/una-brands-2026-09-02T164825.png
security:
- kind: domain-security
  name: Una Brands Domain Security
  slug: una-brands-domain-security
  summary_line: TLSv1.3 · HSTS
slug: una-brands
tags:
- Company
- E-Commerce
- House of Brands
- Brand Aggregator
- Consumer Goods
- Retail
- Singapore
- Asia Pacific
website: https://una-brands.com
---
