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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 21.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.arka.com/blogs/news.atom
- group: company
  title: ''
  type: Website
  url: https://arka.com
- group: company
  title: ''
  type: Blog
  url: https://www.arka.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://www.arka.com/pages/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.arka.com/pages/faq
- group: start
  title: ''
  type: SignUp
  url: https://www.arka.com/account/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.arka.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.arka.com/policies/terms-of-service
- group: agent
  href: https://artifacts.apis.io/arka/llms/arka-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/arka-llms.txt
- group: agent
  href: https://artifacts.apis.io/arka/well-known/arka-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/arka-well-known.yml
- group: agent
  href: https://artifacts.apis.io/arka/mcp/arka-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/arka-mcp.yml
- group: design
  href: https://artifacts.apis.io/arka/conformance/arka-conformance.yml
  title: ''
  type: Conformance
  url: conformance/arka-conformance.yml
- group: auth
  href: https://artifacts.apis.io/arka/security/arka-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arka-domain-security.yml
created: '2026-07-17'
description: Arka is a custom packaging company that lets ecommerce brands design, order, and ship eco-friendly custom boxes, mailers, and sustainable packaging online. Arka offers low minimums, fast turnaround, and plug-in integrations with commerce platforms including Shopify, BigCommerce, and Square so merchants can reorder packaging alongside their fulfillment workflow. Arka's storefront runs on Shopify and exposes a modern agent-commerce surface — a published /llms.txt, an agentic-discovery sitemap, OIDC/OAuth 2.0 discovery for the Shopify Customer Account API, and a Universal Commerce Protocol (UCP) MCP endpoint that lets AI shopping agents search the catalog, build carts, and complete buyer-approved checkouts. Surfaced as a 500 Global portfolio company and profiled here as part of the API Evangelist network.
image: https://www.arka.com/cdn/shop/files/Meta-Image_8d5f53a4-fc6a-4675-aea9-a25b6f96e578.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.arka.com over HTTP; 5 tools listed.
  name: Arka MCP Server
  slug: arka-ucp-shopping
modified: '2026-10-06'
name: Arka
nav: Providers
network: true
overview: 'Arka is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Packaging, Custom Packaging, E-Commerce, and Sustainability.


  Arka''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 15.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 14.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.82
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 15.8
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/arka/arka-2026-08-07T161724.png
security:
- kind: domain-security
  name: Arka Domain Security
  slug: arka-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: arka
tags:
- Company
- Packaging
- Custom Packaging
- E-Commerce
- Sustainability
- Commerce
- Agentic Commerce
- Shopify
website: https://arka.com
---
