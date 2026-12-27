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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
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
  score: 6.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/undefeated/llms/undefeated-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/undefeated-llms.txt
- group: agent
  href: https://artifacts.apis.io/undefeated/mcp/undefeated-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/undefeated-mcp.yml
- group: agent
  href: https://artifacts.apis.io/undefeated/well-known/undefeated-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/undefeated-well-known.yml
- group: other
  href: https://artifacts.apis.io/undefeated/hosts/undefeated-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/undefeated-hosts.yml
- group: other
  href: https://artifacts.apis.io/undefeated/vendors/undefeated-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/undefeated-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://undefeated.com/blogs/news
- group: auth
  href: https://artifacts.apis.io/undefeated/security/undefeated-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/undefeated-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://undefeated.com/
- group: company
  title: ''
  type: Blog
  url: https://undefeated.com/blogs/featured
- group: operate
  title: ''
  type: Support
  url: https://undefeated.com/pages/contact-us-1
- group: commercial
  title: ''
  type: TermsOfService
  url: https://undefeated.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://undefeated.com/pages/terms-of-use
- group: other
  title: ''
  type: Locations
  url: https://undefeated.com/pages/locations
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/UNDEFEATEDinc
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/undefeatedinc/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/undefeatedinc/
- group: other
  title: ''
  type: X-SecondaryMarketListing
  url: https://www.nasdaqprivatemarket.com/company/undefeated/
coverage:
  checked: '2026-12-24'
  detail: undefeated.com is a retail storefront (sneakers/streetwear) with no developer portal, API docs or published contract; contract discovery on undefeated.com and api.undefeated.com (no DNS answer) found no OpenAPI, AsyncAPI, GraphQL or MCP surface.
  evidence:
  - status: 200
    url: https://undefeated.com/
  - status: 200
    url: https://undefeated.com/blogs/featured
  - status: 200
    url: https://undefeated.com/pages/contact-us-1
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Undefeated (UNDFTD) is a Los Angeles-based sneaker boutique and streetwear apparel brand founded in 2002. It runs retail stores and an online shop at undefeated.com selling its own Undefeated apparel and accessories alongside collaborations and footwear from brands such as Nike, adidas, New Balance and BAPE, plus its UACTP line. The company is privately held and listed on Nasdaq Private Market. It does not publish a public developer API.
image: https://cdn.shopify.com/s/files/1/0282/5850/files/UND-Social-Share-Image.png?v=1758155553
layout: provider
mcp_servers:
- description: Hosted Universal Commerce Protocol (UCP) MCP server for the undefeated.com Shopify storefront, covering catalog search and lookup, product detail, carts, checkout, orders and store Q&A. undefeated.com
  name: Undefeated UCP MCP Server
  slug: undefeated-ucp-mcp-server
modified: '2026-12-24'
name: Undefeated
nav: Providers
network: true
overview: 'Undefeated is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Streetwear, Sneakers, and Apparel.


  Undefeated''s developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 5
score:
  band: minimal
  composite: 10.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 10.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.14
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Undefeated Domain Security
  slug: undefeated-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: undefeated
tags:
- Company
- Retail
- Streetwear
- Sneakers
- Apparel
- E-Commerce
- Fashion
website: https://undefeated.com/
---
