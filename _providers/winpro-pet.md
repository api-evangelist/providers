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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Agent commerce interface for the winpropet.com store, advertised in the store's own llms.txt and /.well-known/ucp profile. It implements Shopify's Universal Commerce Protocol (UCP) over MCP for produc
  name: WINPRO Pet Storefront Agent Commerce (Shopify UCP)
  slug: winpro-pet-storefront-agent-commerce-shopify-ucp
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/winpro-pet/llms/winpro-pet-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/winpro-pet-llms.txt
- group: agent
  href: https://artifacts.apis.io/winpro-pet/mcp/winpro-pet-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/winpro-pet-mcp.yml
- group: agent
  href: https://artifacts.apis.io/winpro-pet/well-known/winpro-pet-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/winpro-pet-well-known.yml
- group: other
  href: https://artifacts.apis.io/winpro-pet/hosts/winpro-pet-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/winpro-pet-hosts.yml
- group: other
  href: https://artifacts.apis.io/winpro-pet/vendors/winpro-pet-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/winpro-pet-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://winpropet.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://winpropet.com/account/login
- group: other
  title: ''
  type: Leadership
  url: https://winpropet.com/blogs/team
- group: auth
  href: https://artifacts.apis.io/winpro-pet/security/winpro-pet-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/winpro-pet-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://winpropet.com/
- group: company
  title: ''
  type: About
  url: https://winpropet.com/pages/our-story
- group: operate
  title: ''
  type: Support
  url: https://winpropet.com/pages/faq
- group: operate
  title: ''
  type: Contact
  url: https://winpropet.com/pages/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://winpropet.com/pages/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://winpropet.com/pages/privacy-policy
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/winpropet/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/winpropet/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@winpropet
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@winpropet
- group: other
  title: ''
  type: Listing
  url: https://www.nasdaqprivatemarket.com/
coverage:
  checked: '2026-12-25'
  detail: winpropet.com is a Shopify storefront whose only machine-readable surfaces are Shopify platform products under its hostname - the UCP profile at /.well-known/ucp, the UCP MCP endpoint /api/ucp/mcp advertised in its llms.txt (tools/list returned 200 with Shopify checkout/catalog tools) and the Shopify Storefront GraphQL at /api/graphql - and WINPRO Pet publishes no OpenAPI, AsyncAPI, GraphQL schema or developer documentation of its own.
  evidence:
  - status: 200
    url: https://winpropet.com/llms.txt
  - status: 200
    url: https://winpropet.com/.well-known/ucp
  - status: 200
    url: https://winpropet.com/api/ucp/mcp
  - status: 200
    url: https://winpropet.com/api/graphql
  - status: 404
    url: https://winpropet.com/api/mcp
  reason: tenant-only
  state: none
created: '2026-12-25'
description: 'WINPRO Pet is a US pet health company, founded in 2016, that makes plasma-powered supplements for dogs and cats. Its products use spray-dried porcine plasma proteins (marketed as K-Thrive) to support allergy relief, gut health, hip and joint mobility, calming, recovery and dental health, and are sold direct-to-consumer through its Shopify storefront at winpropet.com, through retail dealers and a store locator, and through veterinarians via vet-exclusive products. WINPRO Pet was surfaced via the API Evangelist harvest backlog (source: Nasdaq Private Market secondary-market listing); it publishes no public developer API or documentation.'
image: https://winpropet.com/cdn/shop/files/WinPro_Horz_Positive_Yellow_3.png?v=1655753281
layout: provider
mcp_servers:
- description: Shopify-hosted Universal Commerce Protocol (UCP) MCP server for the winpropet.com storefront, advertised in the store llms.txt and /.well-known/ucp profile. It is a Shopify platform surface served und
  name: WINPRO Pet Storefront UCP MCP Server
  slug: winpro-pet-storefront-ucp-mcp-server
modified: '2026-12-25'
name: WINPRO Pet
nav: Providers
network: true
overview: 'WINPRO Pet is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pet Health, Pet Supplements, Dogs, and Cats.


  WINPRO Pet''s developer surface includes support, YouTube channel, and 18 more developer resources.'
plans:
- name: WINPRO Pet Plans Pricing
  plan_count: 0
  slug: winpro-pet-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: WINPRO Pet Rate Limits
  slug: winpro-pet-rate-limits
score:
  band: emerging
  composite: 15.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 16.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.53
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 78.3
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
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WINPRO Pet Domain Security
  slug: winpro-pet-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: winpro-pet
tags:
- Company
- Pet Health
- Pet Supplements
- Dogs
- Cats
- Consumer Products
- E-Commerce
- Veterinary
website: https://winpropet.com/
---
