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
  href: https://artifacts.apis.io/plantbaby/llms/plantbaby-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plantbaby-llms.txt
- group: agent
  href: https://artifacts.apis.io/plantbaby/mcp/plantbaby-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/plantbaby-mcp.yml
- group: agent
  href: https://artifacts.apis.io/plantbaby/well-known/plantbaby-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plantbaby-well-known.yml
- group: other
  href: https://artifacts.apis.io/plantbaby/hosts/plantbaby-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/plantbaby-hosts.yml
- group: other
  href: https://artifacts.apis.io/plantbaby/vendors/plantbaby-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/plantbaby-vendors.yml
- group: auth
  href: https://artifacts.apis.io/plantbaby/security/plantbaby-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plantbaby-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plantbaby.co
- group: company
  title: ''
  type: Blog
  url: https://www.kikimilk.com/blogs/new-blog
- group: operate
  title: ''
  type: Support
  url: https://www.kikimilk.com/pages/contact
- group: operate
  title: ''
  type: FAQ
  url: https://www.kikimilk.com/pages/faq
- group: company
  title: ''
  type: About
  url: https://www.kikimilk.com/pages/our-story
- group: company
  title: ''
  type: Newsroom
  url: https://www.kikimilk.com/pages/press
- group: start
  title: ''
  type: Login
  url: https://www.kikimilk.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kikimilk.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kikimilk.com/policies/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: PlantBaby operates no API of its own; the only machine-readable surfaces on www.kikimilk.com are Shopify's platform-wide Storefront GraphQL endpoint (/api/graphql) and Shopify storefront paths, which are Shopify's contract under the store's hostname, and plantbaby.co / kikimilk.com publish no developer docs, OpenAPI or other spec.
  evidence:
  - status: 200
    url: https://www.kikimilk.com/api/graphql
  - status: 404
    url: https://www.kikimilk.com/api/mcp
  - status: 404
    url: https://plantbaby.co/openapi.json
  - status: 200
    url: https://plantbaby.co
  reason: tenant-only
  state: none
created: '2026-12-19'
description: PlantBaby, Inc. is the company behind Kiki Milk, a direct-to-consumer brand of organic, whole-food plant-based milk blends marketed as nutritionally complete for kids and adults, with flavors such as Original, Unsweetened, Chocolate and Mac Nut Protein. It sells through a Shopify storefront at plantbaby.co / kikimilk.com with subscribe-and-save plans, bundles, rewards and kids' accessories, and publishes no public developer API.
image: https://www.kikimilk.com/cdn/shop/files/Untitled_1200_x_628_px.png?v=1731606911
layout: provider
mcp_servers:
- description: Remote MCP server for the Kiki Milk Shopify storefront, implementing Shopify's Universal Commerce Protocol (UCP) for catalog search, carts, checkout and orders. Advertised by the store itself in robot
  name: PlantBaby (Kiki Milk) Storefront UCP MCP Server
  slug: plantbaby-kiki-milk-storefront-ucp-mcp-server
modified: '2026-12-23'
name: PlantBaby
nav: Providers
network: true
overview: 'PlantBaby is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food and Beverage, Plant-Based Milk, Consumer Goods, and E-Commerce.


  PlantBaby''s developer surface includes engineering blog, support, FAQ, and 12 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 12.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.95
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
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
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PlantBaby Domain Security
  slug: plantbaby-domain-security
  summary_line: TLSv1.3 · DMARC
slug: plantbaby
tags:
- Company
- Food and Beverage
- Plant-Based Milk
- Consumer Goods
- E-Commerce
- Direct to Consumer
- Shopify
website: https://plantbaby.co
---
