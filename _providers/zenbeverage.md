---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Agent shopping surface advertised by the ZenWTR store''s llms.txt: a Universal Commerce Protocol profile at https://zenwtr.com/.well-known/ucp and an MCP endpoint at https://zenwtr.com/api/ucp/mcp (pro'
  name: ZenWTR Storefront Agent Commerce (UCP / MCP)
  slug: zenwtr-storefront-ucp
artifact_total: 5
common:
- group: build
  href: https://artifacts.apis.io/zenbeverage/integrations/zenbeverage-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/zenbeverage-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/zenbeverage/rate-limits/zenbeverage-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/zenbeverage-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/zenbeverage/conventions/zenbeverage-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zenbeverage-conventions.yml
- group: auth
  href: https://artifacts.apis.io/zenbeverage/authentication/zenbeverage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zenbeverage-authentication.yml
- group: agent
  href: https://artifacts.apis.io/zenbeverage/llms/zenbeverage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zenbeverage-llms.txt
- group: agent
  href: https://artifacts.apis.io/zenbeverage/mcp/zenbeverage-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zenbeverage-mcp.yml
- group: agent
  href: https://artifacts.apis.io/zenbeverage/well-known/zenbeverage-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zenbeverage-well-known.yml
- group: other
  href: https://artifacts.apis.io/zenbeverage/hosts/zenbeverage-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/zenbeverage-hosts.yml
- group: other
  href: https://artifacts.apis.io/zenbeverage/vendors/zenbeverage-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/zenbeverage-vendors.yml
- group: auth
  href: https://artifacts.apis.io/zenbeverage/security/zenbeverage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zenbeverage-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zenwtr.com/
- group: company
  title: ''
  type: Blog
  url: https://zenwtr.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://zenwtr.com/pages/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zenwtr.com/pages/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zenwtr.com/pages/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://zenwtr.com/customer_authentication/redirect?locale=en&region_country=US
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/zenbeverage
coverage:
  checked: '2026-12-22'
  detail: zenwtr.com is a Shopify storefront; its only machine-readable surfaces (the UCP profile at /.well-known/ucp, the MCP endpoint /api/ucp/mcp with 14 Shopify commerce tools, and Shopify's /api/graphql) are Shopify platform products whose schemas live at ucp.dev, and Zen Beverage publishes no OpenAPI, AsyncAPI, GraphQL SDL, proto or WSDL of its own (openapi.json and swagger.json 404).
  evidence:
  - status: 200
    url: https://zenwtr.com/llms.txt
  - status: 200
    url: https://zenwtr.com/.well-known/ucp
  - status: 200
    url: https://zenwtr.com/api/ucp/mcp
  - status: 404
    url: https://zenwtr.com/openapi.json
  - status: 404
    url: https://zenwtr.com/swagger.json
  reason: tenant-only
  state: none
created: '2026-12-02'
description: Zen Beverage, LLC is a beverage company based in Long Beach, California that makes and sells ZenWTR, a 9.5pH vapor distilled bottled water packaged in bottles made from 100% recycled ocean-bound plastic. It sells the water direct-to-consumer through its own Shopify storefront at zenwtr.com and through retail stores, and publishes water quality reports and news about ocean plastic pollution. No public developer API, developer portal or API documentation is published on its website.
image: https://zenwtr.com/cdn/shop/files/ZenWTR_LOGO_20240517_3bc85f8e-22c2-4651-9058-96f07be6c1f3.png?v=1715967896
layout: provider
mcp_servers:
- description: Remote MCP server advertised by the ZenWTR Shopify store's llms.txt and UCP profile (https://zenwtr.com/.well-known/ucp). It is Shopify's Universal Commerce Protocol server (serverInfo universal-comme
  name: Zen Beverage (ZenWTR) Storefront UCP MCP Server
  slug: zen-beverage-zenwtr-storefront-ucp-mcp-server
modified: '2026-12-22'
name: Zen Beverage
nav: Providers
network: true
overview: 'Zen Beverage is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beverages, Bottled Water, Consumer Goods, and Sustainability.


  Zen Beverage''s developer surface includes authentication, engineering blog, support, and 14 more developer resources.'
random_paper: 6
rate_limits:
- limit_count: 1
  name: Zen Beverage Rate Limits
  slug: zenbeverage-rate-limits
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 21.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.27
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 19.0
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
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Zen Beverage Authentication
  slug: zenbeverage-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Zen Beverage Domain Security
  slug: zenbeverage-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zenbeverage
tags:
- Company
- Beverages
- Bottled Water
- Consumer Goods
- Sustainability
- E-Commerce
website: https://zenwtr.com/
---
