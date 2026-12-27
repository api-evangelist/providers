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
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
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
  score: 13.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Universal Commerce Protocol (UCP) shopping service for the Spindrift Market online store, served over MCP at https://drinkspindrift.com/api/ucp/mcp and advertised in the store's own /llms.txt and /.we
  name: Spindrift Market UCP Shopping MCP
  slug: spindrift-market-ucp-mcp
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/spindriftbeverage/rate-limits/spindriftbeverage-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spindriftbeverage-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/spindriftbeverage/conventions/spindriftbeverage-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/spindriftbeverage-conventions.yml
- group: design
  href: https://artifacts.apis.io/spindriftbeverage/conventions/spindriftbeverage-conventions.yml
  title: ''
  type: Conventions
  url: conventions/spindriftbeverage-conventions.yml
- group: auth
  href: https://artifacts.apis.io/spindriftbeverage/authentication/spindriftbeverage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spindriftbeverage-authentication.yml
- group: design
  href: https://artifacts.apis.io/spindriftbeverage/lifecycle/spindriftbeverage-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/spindriftbeverage-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/spindriftbeverage/conformance/spindriftbeverage-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spindriftbeverage-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spindriftbeverage/llms/spindriftbeverage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spindriftbeverage-llms.txt
- group: agent
  href: https://artifacts.apis.io/spindriftbeverage/mcp/spindriftbeverage-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/spindriftbeverage-mcp.yml
- group: agent
  href: https://artifacts.apis.io/spindriftbeverage/well-known/spindriftbeverage-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spindriftbeverage-well-known.yml
- group: other
  href: https://artifacts.apis.io/spindriftbeverage/hosts/spindriftbeverage-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spindriftbeverage-hosts.yml
- group: build
  href: https://artifacts.apis.io/spindriftbeverage/integrations/spindriftbeverage-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/spindriftbeverage-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/spindriftbeverage/vendors/spindriftbeverage-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spindriftbeverage-vendors.yml
- group: auth
  href: https://artifacts.apis.io/spindriftbeverage/security/spindriftbeverage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spindriftbeverage-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://drinkspindrift.com
- group: company
  title: ''
  type: About
  url: https://drinkspindrift.com/pages/about-us
- group: other
  title: ''
  type: Leadership
  url: https://drinkspindrift.com/pages/team
- group: company
  title: ''
  type: Newsroom
  url: https://drinkspindrift.com/pages/press
- group: company
  title: ''
  type: Blog
  url: https://drinkspindrift.com/blogs/the-drift
- group: operate
  title: ''
  type: Support
  url: https://drinkspindrift.com/pages/contact-us
- group: operate
  title: ''
  type: FAQ
  url: https://drinkspindrift.com/pages/faqs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://drinkspindrift.com/pages/privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://drinkspindrift.com/pages/terms-conditions
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/drinkspindrift
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/drinkspindrift/
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@drinkspindrift
created: '2026-12-22'
description: 'Spindrift Beverage Co. (Spindrift) is a Boston-area beverage company, founded in 2010 in Charlestown, Massachusetts, that makes sparkling water, seltzer and soda with real squeezed fruit. It sells through retail partners and its own Shopify-based online store (Spindrift Market) at drinkspindrift.com. The company publishes no public developer API; this profile records its corporate web presence. Originally surfaced via the API Evangelist harvest backlog (source: secondary-market).'
examples:
- key_count: 3
  name: Spindrift Ucp Mcp Tools List
  slug: spindriftbeverage-ucp-mcp-tools-list
- key_count: 1
  name: Spindrift Ucp Profile
  slug: spindriftbeverage-ucp-profile
image: https://drinkspindrift.com/cdn/shop/files/botwebheader.png?v=1733238873
layout: provider
mcp_servers:
- description: Universal Commerce Protocol (UCP) shopping MCP service for the Spindrift Market Shopify store, advertised in the store's own /llms.txt and /.well-known/ucp profile. The service is provided by the Shop
  name: Spindrift Market UCP Shopping MCP
  slug: spindrift-market-ucp-shopping-mcp
modified: '2026-12-24'
name: Spindrift
nav: Providers
network: true
overview: 'Spindrift is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beverages, Sparkling Water, Consumer Goods, and Food and Beverage.


  Spindrift''s developer surface includes authentication, engineering blog, support, FAQ, and 21 more developer resources.'
plans:
- name: Spindrift Plans Pricing
  plan_count: 0
  slug: spindriftbeverage-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 1
  name: Spindrift Rate Limits
  slug: spindriftbeverage-rate-limits
score:
  band: emerging
  composite: 22.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 21.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.48
  coverage:
    artifact_dirs: 15
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 4.5
    contract_quality: 7.8
    developer_ergonomics: 27.9
    discoverability: 78.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Spindrift Authentication
  slug: spindriftbeverage-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Spindrift Domain Security
  slug: spindriftbeverage-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spindriftbeverage
tags:
- Company
- Beverages
- Sparkling Water
- Consumer Goods
- Food and Beverage
- E-Commerce
website: https://drinkspindrift.com
---
