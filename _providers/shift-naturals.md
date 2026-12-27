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
- description: 'The enjoyshift.com llms.txt advertises a Universal Commerce Protocol (UCP) MCP endpoint for agent-driven product discovery, carts and checkout, plus browser WebMCP tools on its pages. This surface is '
  name: Enjoy Shift Storefront Agent Commerce (Shopify UCP MCP)
  slug: enjoy-shift-storefront-ucp
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/shift-naturals/llms/shift-naturals-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shift-naturals-llms.txt
- group: agent
  href: https://artifacts.apis.io/shift-naturals/mcp/shift-naturals-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shift-naturals-mcp.yml
- group: agent
  href: https://artifacts.apis.io/shift-naturals/well-known/shift-naturals-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shift-naturals-well-known.yml
- group: other
  href: https://artifacts.apis.io/shift-naturals/hosts/shift-naturals-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shift-naturals-hosts.yml
- group: other
  href: https://artifacts.apis.io/shift-naturals/vendors/shift-naturals-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/shift-naturals-vendors.yml
- group: auth
  href: https://artifacts.apis.io/shift-naturals/security/shift-naturals-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shift-naturals-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enjoyshift.com
- group: company
  title: ''
  type: About
  url: https://enjoyshift.com/pages/about-us
- group: operate
  title: ''
  type: Support
  url: https://enjoyshift.com/pages/contact
- group: operate
  title: ''
  type: FAQ
  url: https://enjoyshift.com/pages/faq
- group: company
  title: ''
  type: Newsroom
  url: https://enjoyshift.com/blogs/press
- group: commercial
  title: ''
  type: TermsOfService
  url: https://enjoyshift.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://enjoyshift.com/policies/privacy-policy
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/enjoyshift/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@EnjoyShift
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@enjoyshift
coverage:
  checked: '2026-12-24'
  detail: Shift Naturals runs a Shopify storefront at enjoyshift.com whose only machine-readable surfaces (the llms.txt-advertised UCP MCP endpoint /api/ucp/mcp, the /.well-known/ucp profile pointing at ucp.dev OpenRPC contracts, the Storefront GraphQL at /api/graphql, and an OAuth protected-resource document naming shopify.com as authorization server) are Shopify platform features, and the company publishes no API or contract of its own.
  evidence:
  - status: 200
    url: https://enjoyshift.com/llms.txt
  - status: 200
    url: https://enjoyshift.com/.well-known/ucp
  - status: 200
    url: https://enjoyshift.com/.well-known/oauth-protected-resource
  reason: tenant-only
  state: none
created: '2026-12-21'
description: Shift Naturals (trading as Enjoy Shift, enjoyshift.com) is a US consumer brand making functional, alcohol-free beverages and edibles built on plant-based terpenes and hemp-derived compounds, including DownShift Sparkling Water, DownShift Gummies and Shift Cocktails, sold direct-to-consumer through a Shopify storefront with a Shift Society subscription, plus wholesale and retail distribution. Its hemp-derived THC products are for adults 21+. The company publishes no public developer API or developer documentation.
image: https://enjoyshift.com/cdn/shop/files/1_1_Square_4.png?v=1768364649
layout: provider
mcp_servers:
- description: 'Remote MCP endpoint advertised by the enjoyshift.com llms.txt and /.well-known/ucp profile for Universal Commerce Protocol (UCP) agent shopping: catalog search, carts, checkout and orders. It is provi'
  name: Enjoy Shift Storefront UCP MCP Server
  slug: enjoy-shift-storefront-ucp-mcp-server
modified: '2026-12-24'
name: Shift Naturals
nav: Providers
network: true
overview: 'Shift Naturals is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Beverages, Consumer Goods, Hemp, and Functional Beverages.


  Shift Naturals'' developer surface includes support, FAQ, YouTube channel, and 13 more developer resources.'
plans:
- name: Shift Naturals Plans Pricing
  plan_count: 0
  slug: shift-naturals-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Shift Naturals Rate Limits
  slug: shift-naturals-rate-limits
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.21
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 76.7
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
  name: Shift Naturals Domain Security
  slug: shift-naturals-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: shift-naturals
tags:
- Company
- Beverages
- Consumer Goods
- Hemp
- Functional Beverages
- Wellness
- E-Commerce
website: https://enjoyshift.com
---
