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
  href: https://artifacts.apis.io/uncle-arnie-s/llms/uncle-arnie-s-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uncle-arnie-s-llms.txt
- group: agent
  href: https://artifacts.apis.io/uncle-arnie-s/mcp/uncle-arnie-s-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/uncle-arnie-s-mcp.yml
- group: agent
  href: https://artifacts.apis.io/uncle-arnie-s/well-known/uncle-arnie-s-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uncle-arnie-s-well-known.yml
- group: other
  href: https://artifacts.apis.io/uncle-arnie-s/hosts/uncle-arnie-s-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/uncle-arnie-s-hosts.yml
- group: other
  href: https://artifacts.apis.io/uncle-arnie-s/vendors/uncle-arnie-s-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/uncle-arnie-s-vendors.yml
- group: auth
  href: https://artifacts.apis.io/uncle-arnie-s/security/uncle-arnie-s-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uncle-arnie-s-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unclearnies.com/
- group: company
  title: ''
  type: Blog
  url: https://unclearnies.com/blogs/articles
- group: operate
  title: ''
  type: Support
  url: https://unclearnies.com/pages/contact
- group: operate
  title: ''
  type: FAQ
  url: https://unclearnies.com/pages/faqs
- group: company
  title: ''
  type: About
  url: https://unclearnies.com/pages/about-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unclearnies.com/pages/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unclearnies.com/pages/privacy-and-cookie-policy
coverage:
  checked: '2026-12-24'
  detail: Uncle Arnie's runs a Shopify storefront at unclearnies.com that no longer takes orders; the only machine-readable surfaces on its host are Shopify's platform-standard /api/graphql (Storefront API) and /api/mcp (Shopify storefront MCP) endpoints, which the company neither documents nor operates, and it publishes no developer docs, OpenAPI, AsyncAPI, GraphQL schema, proto or WSDL of its own.
  evidence:
  - status: 200
    url: https://unclearnies.com/
  - status: 403
    url: https://unclearnies.com/api/graphql
  - status: 403
    url: https://unclearnies.com/api/mcp
  reason: tenant-only
  state: none
created: '2026-12-24'
description: Uncle Arnie's (SS Beverages 1 Inc, DBA Uncle Arnie's) is a US maker of THC-infused beverages, launched in May 2020, selling fast-acting, vegan and gluten-free infused teas, drinks and functional shots. Its cannabis products are sold only through licensed dispensaries in California, Arizona, Nevada and New York to adults 21 and over; its unclearnies.com Shopify storefront no longer takes orders and offers a dispensary locator, blog and FAQs. The company publishes no public developer API or documentation.
image: https://unclearnies.com/cdn/shop/files/Arnies_Logos_Primary_09272f05-4cb7-43a8-98c2-2e59cad57f19.png?v=1727105415
layout: provider
mcp_servers:
- description: The MCP endpoint that the unclearnies.com llms.txt advertises. Shopify serves it on every Shopify store as part of its Universal Commerce Protocol (UCP) support. Uncle Arnie's does not build or docume
  name: Uncle Arnie's Storefront MCP Server (Shopify UCP)
  slug: uncle-arnie-s-storefront-mcp-server-shopify-ucp
modified: '2026-12-24'
name: Uncle Arnie's
nav: Providers
network: true
overview: 'Uncle Arnie''s is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beverages, Cannabis, Consumer Goods, and THC Drinks.


  Uncle Arnie''s'' developer surface includes engineering blog, support, FAQ, and 10 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.81
  coverage:
    artifact_dirs: 8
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
    discoverability: 58.3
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
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Uncle Arnie's Domain Security
  slug: uncle-arnie-s-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: uncle-arnie-s
tags:
- Company
- Beverages
- Cannabis
- Consumer Goods
- THC Drinks
- Food and Beverage
website: https://unclearnies.com/
---
