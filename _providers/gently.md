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
api_count: 0
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/gently/rate-limits/gently-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gently-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/gently/authentication/gently-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gently-authentication.yml
- group: design
  href: https://artifacts.apis.io/gently/lifecycle/gently-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gently-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gently/conformance/gently-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gently-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gently/llms/gently-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gently-llms.txt
- group: build
  href: https://artifacts.apis.io/gently/mcp/gently-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/gently-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/gently/mcp/gently-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/gently-mcp.yml
- group: agent
  href: https://artifacts.apis.io/gently/well-known/gently-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gently-well-known.yml
- group: other
  href: https://artifacts.apis.io/gently/hosts/gently-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gently-hosts.yml
- group: build
  href: https://artifacts.apis.io/gently/integrations/gently-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/gently-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gently/vendors/gently-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gently-vendors.yml
- group: auth
  href: https://artifacts.apis.io/gently/security/gently-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gently-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gently.co.id/
- group: company
  title: ''
  type: Blog
  url: https://gently.co.id/blogs/news/blog-gently
- group: operate
  title: ''
  type: Support
  url: https://gently.co.id/pages/kontak-kami
- group: operate
  title: ''
  type: FAQ
  url: https://gently.co.id/pages/faqs
- group: company
  title: ''
  type: About
  url: https://gently.co.id/pages/tentang-kami
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gently.co.id/pages/syarat-dan-ketentuan
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gently.co.id/pages/kebijakan-privasi
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/gently_indonesia/
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@gently_indonesia
created: '2026-12-16'
description: Gently is an Indonesian baby, child and mother personal-care brand founded in 2021 by Nyoman Anjani and Ramadhan Satrio Nugroho, selling dermatologically and hypoallergenic tested products such as Gently Baby, Gently Mamacare and Gently Kids toothpaste through its own Shopify storefront at gently.co.id and marketplaces. In 2026 the brand came under Kanara, a house of consumer brands (PT Kanara Distribusi Berkah / PT Kanara Nutrisi Sehat). Backed by Accel and Northstar. No public developer API or documentation is published.
image: https://gently.co.id/cdn/shop/files/logo_38acff78-5c40-4b24-ab72-b2e9273a0b2a.png?width=300
layout: provider
mcp_servers:
- description: Remote MCP server for the Gently (gently.co.id) Shopify storefront, implementing the Universal Commerce Protocol (UCP) for catalog search, carts, checkout and orders. Advertised by the store in /llms.
  name: Gently UCP MCP Server
  slug: gently-ucp-mcp-server
modified: '2026-12-16'
name: Gently
nav: Providers
network: true
overview: 'Gently is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Baby Care, Personal Care, Consumer Goods, and E-Commerce.


  Gently''s developer surface includes authentication, engineering blog, support, FAQ, and 17 more developer resources.'
plans:
- name: Gently Plans Pricing
  plan_count: 0
  slug: gently-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 1
  name: Gently Rate Limits
  slug: gently-rate-limits
score:
  band: emerging
  composite: 18.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.79
      facet: regulatory
      mean: 15.1
      score: 20.4
      weight: 0.15
    base: 17.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.4
  coverage:
    artifact_dirs: 15
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.7
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.3
    operational_transparency: 19.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - indonesia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - southeast-asia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.7
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Gently Authentication
  slug: gently-authentication
  summary_line: web-bot-auth · 1 scheme
- kind: domain-security
  name: Gently Domain Security
  slug: gently-domain-security
  summary_line: TLSv1.3 · HSTS
slug: gently
tags:
- Company
- Baby Care
- Personal Care
- Consumer Goods
- E-Commerce
- Indonesia
website: https://gently.co.id/
---
