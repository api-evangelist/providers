---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/poweredbypeople/plans/poweredbypeople-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/poweredbypeople-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/poweredbypeople/llms/poweredbypeople-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/poweredbypeople-llms.txt
- group: agent
  href: https://artifacts.apis.io/poweredbypeople/mcp/poweredbypeople-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/poweredbypeople-mcp.yml
- group: agent
  href: https://artifacts.apis.io/poweredbypeople/well-known/poweredbypeople-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/poweredbypeople-well-known.yml
- group: build
  href: https://artifacts.apis.io/poweredbypeople/integrations/poweredbypeople-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/poweredbypeople-integration-edges.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.poweredbypeople.com/
- group: other
  href: https://artifacts.apis.io/poweredbypeople/hosts/poweredbypeople-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/poweredbypeople-hosts.yml
- group: other
  href: https://artifacts.apis.io/poweredbypeople/vendors/poweredbypeople-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/poweredbypeople-vendors.yml
- group: auth
  href: https://artifacts.apis.io/poweredbypeople/security/poweredbypeople-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/poweredbypeople-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://poweredbypeople.com
- group: company
  title: ''
  type: Blog
  url: https://poweredbypeople.com/blogs/crafted
- group: company
  title: ''
  type: Newsroom
  url: https://poweredbypeople.com/pages/news
- group: company
  title: ''
  type: About
  url: https://poweredbypeople.com/pages/about-pbp
- group: operate
  title: ''
  type: Support
  url: https://poweredbypeople.com/pages/contact-us
- group: commercial
  title: ''
  type: Pricing
  url: https://poweredbypeople.com/pages/pricing
- group: start
  title: ''
  type: SignUp
  url: https://poweredbypeople.com/pages/sign-up
- group: commercial
  title: ''
  type: TermsOfService
  url: https://poweredbypeople.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://poweredbypeople.com/policies/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/powered-by-people-pbp
coverage:
  checked: '2026-12-24'
  detail: poweredbypeople.com is a Shopify storefront whose homepage, CatalogAgent, Verified and pricing pages never mention an API or developer docs; the /api/graphql that answers is Shopify's platform Storefront API, not a PBP contract, and portal.poweredbypeople.com is a maker-portal notice.
  evidence:
  - status: 200
    url: https://poweredbypeople.com/
  - status: 200
    url: https://poweredbypeople.com/api/graphql
  - status: 404
    url: https://poweredbypeople.com/api/mcp
  - status: 200
    url: https://portal.poweredbypeople.com/
  - status: 200
    url: https://poweredbypeople.com/pages/pbp-catalogagent
  reason: no-developer-program
  state: none
created: '2026-12-19'
description: Powered by People (PBP) is a B Corp certified technology platform that gives retailers access to responsibly made products from a global community of independent brands and makers. Its products are PBP Dropship (a sustainable dropship catalogue connecting brands to retailer and platform integrations, with PBP acting as vendor of record), PBP CatalogAgent (product data optimization for listings and AI search) and PBP Verified (verified claims, certifications and a performance score for AI agents and shoppers).
image: https://poweredbypeople.com/cdn/shop/files/Untitled_design_4_copy_3.png?v=1760971475
layout: provider
mcp_servers:
- description: Remote MCP endpoint for the Powered by People online store, implementing the Universal Commerce Protocol (UCP) shopping service (catalog search/lookup, carts, checkout, orders, store Q&A). It is adver
  name: Powered by People UCP Shopping MCP Server
  slug: powered-by-people-ucp-shopping-mcp-server
modified: '2026-12-24'
name: Powered by People
nav: Providers
network: true
overview: 'Powered by People is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Dropshipping, E-Commerce, Retail, and Sustainability.


  Powered by People''s developer surface includes engineering blog, support, pricing, signup flow, and 15 more developer resources.'
plans:
- name: Powered by People Plans Pricing
  plan_count: 1
  slug: poweredbypeople-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: Powered by People Rate Limits
  slug: poweredbypeople-rate-limits
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 19.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.08
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 18.4
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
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
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Powered by People Domain Security
  slug: poweredbypeople-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: poweredbypeople
tags:
- Company
- Dropshipping
- E-Commerce
- Retail
- Sustainability
- Product Catalog
- B Corp
website: https://poweredbypeople.com
---
