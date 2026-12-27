---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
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
api_count: 1
apis:
- description: Agent-driven commerce surface for the Revibe Shopify store implemented via the Universal Commerce Protocol (UCP). A hosted MCP endpoint exposes catalog search, cart, checkout, and fulfillment tools; c
  name: Revibe UCP Shopping (MCP)
  slug: revibe-ucp-shopping-mcp
artifact_total: 4
common:
- group: company
  title: ''
  type: Website
  url: https://revibe.me/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.revibe.me/
- group: company
  title: ''
  type: Blog
  url: https://revibe.me/blogs/news
- group: start
  title: ''
  type: SignUp
  url: https://revibe.me/account
- group: commercial
  title: ''
  type: TermsOfService
  url: https://revibe.me/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://revibe.me/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/revibe/mcp/revibe-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/revibe-mcp.yml
- group: auth
  href: https://artifacts.apis.io/revibe/authentication/revibe-authentication.yml
  title: ''
  type: Authentication
  url: authentication/revibe-authentication.yml
- group: agent
  href: https://artifacts.apis.io/revibe/llms/revibe-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/revibe-llms.txt
- group: agent
  href: https://artifacts.apis.io/revibe/well-known/revibe-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/revibe-well-known.yml
- group: auth
  href: https://artifacts.apis.io/revibe/security/revibe-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revibe-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/revibe/terms/revibe-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/revibe-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/revibe/privacy/revibe-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/revibe-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/revibe/eligibility/revibe-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/revibe-eligibility.yml
created: '2026-07-17'
description: Revibe (Revibe Technology FZ-LLC) is a UAE-based e-commerce marketplace for certified refurbished and renewed electronics — iPhones, Samsung phones, MacBooks, laptops, iPads, TVs, and accessories — sold with a 12-month warranty, a 10-day return window, free UAE delivery, and buy-now-pay-later options (Tabby, Tamara, Split). Every device passes a 50-point quality check and the company reports accepting only one in four supplier lots. Revibe operates in the UAE (revibe.me), Saudi Arabia (sa.revibe.me), and South Africa (revibe.co.za), and runs a trade-in program (sell.revibe.me). The storefront is built on Shopify and natively implements the Universal Commerce Protocol (UCP, ucp.dev), exposing a hosted MCP endpoint for agent-driven catalog search, cart, and human-approved checkout, plus a published /llms.txt and Shopify Customer Account OpenID Connect discovery. Backed by Partech.
image: https://revibe.me/cdn/shop/files/revibe-logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at revibe.me over HTTP; 5 tools listed.
  name: Revibe MCP Server
  slug: revibe-ucp-shopping
modified: '2026-07-20'
name: Revibe
nav: Providers
network: true
overview: 'Revibe is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, E-Commerce, Refurbished Electronics, and Consumer Electronics.


  Revibe''s developer surface includes engineering blog, signup flow, authentication, and 11 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 18.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.9
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 18.9
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/revibe/revibe-2026-09-02T153722.png
security:
- kind: authentication
  name: Revibe Authentication
  slug: revibe-authentication
  summary_line: openIdConnect/oauth2 · 2 schemes
- kind: domain-security
  name: Revibe Domain Security
  slug: revibe-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: revibe
tags:
- Company
- Marketplace
- E-Commerce
- Refurbished Electronics
- Consumer Electronics
- Retail
- United Arab Emirates
- Agentic Commerce
website: https://revibe.me/
---
