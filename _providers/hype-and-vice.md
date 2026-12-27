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
  - sandbox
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
- description: Universal Commerce Protocol (UCP) service for product discovery, carts, checkout and orders at the Hype and Vice store, advertised in the store's llms.txt/agents.md and /.well-known/ucp profile (UCP v
  name: Hype and Vice UCP Shopping MCP
  slug: hype-and-vice-ucp-shopping-mcp
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/hype-and-vice/rate-limits/hype-and-vice-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/hype-and-vice-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/hype-and-vice/conventions/hype-and-vice-conventions.yml
  title: ''
  type: Conventions
  url: conventions/hype-and-vice-conventions.yml
- group: start
  href: https://artifacts.apis.io/hype-and-vice/sandbox/hype-and-vice-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/hype-and-vice-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/hype-and-vice/authentication/hype-and-vice-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hype-and-vice-authentication.yml
- group: design
  href: https://artifacts.apis.io/hype-and-vice/conformance/hype-and-vice-conformance.yml
  title: ''
  type: Conformance
  url: conformance/hype-and-vice-conformance.yml
- group: agent
  href: https://artifacts.apis.io/hype-and-vice/llms/hype-and-vice-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hype-and-vice-llms.txt
- group: agent
  href: https://artifacts.apis.io/hype-and-vice/mcp/hype-and-vice-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/hype-and-vice-mcp.yml
- group: agent
  href: https://artifacts.apis.io/hype-and-vice/well-known/hype-and-vice-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hype-and-vice-well-known.yml
- group: other
  href: https://artifacts.apis.io/hype-and-vice/hosts/hype-and-vice-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hype-and-vice-hosts.yml
- group: build
  href: https://artifacts.apis.io/hype-and-vice/integrations/hype-and-vice-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hype-and-vice-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hype-and-vice/vendors/hype-and-vice-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hype-and-vice-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hype-and-vice/security/hype-and-vice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hype-and-vice-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hypeandvice.com/
- group: operate
  title: ''
  type: Support
  url: https://www.hypeandvice.com/pages/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.hypeandvice.com/pages/faq
- group: company
  title: ''
  type: Blog
  url: https://www.hypeandvice.com/blogs/for-the-fans-who-get-it
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hypeandvice.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hypeandvice.com/policies/privacy-policy
created: '2026-12-16'
description: Hype and Vice is a Y Combinator-backed women's sports apparel brand that combines on-trend fashion with officially licensed college, NBA, MLS, NHL and WNBA team branding to create game day styles, college gear and sports apparel "by women, for all". It sells direct to consumers through its own Shopify-powered online store at hypeandvice.com and also offers wholesale partnerships, Greek custom orders and gift cards. It publishes no developer portal or REST contract, but its storefront advertises an agent-commerce surface (a Universal Commerce Protocol MCP endpoint) in its robots.txt, llms.txt and /.well-known/ucp profile, served by the Shopify platform on its own domain.
image: https://www.hypeandvice.com/cdn/shop/files/logo_450x_446c31ae-73be-4d04-904d-13dc4c143501.jpg?v=1776369246
layout: provider
mcp_servers:
- description: Universal Commerce Protocol (UCP) MCP server for the Hype and Vice Shopify storefront, advertised in the store's own llms.txt, agents.md and /.well-known/ucp profile. Operated by Shopify (serverInfo u
  name: Hype and Vice UCP Shopping MCP
  slug: hype-and-vice-ucp-shopping-mcp
modified: '2026-12-16'
name: Hype and Vice
nav: Providers
network: true
overview: 'Hype and Vice is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Apparel, Fashion, Sports, and Licensed Merchandise.


  Hype and Vice''s developer surface includes sandbox, authentication, support, engineering blog, and 14 more developer resources.'
plans:
- name: Hype and Vice Plans Pricing
  plan_count: 0
  slug: hype-and-vice-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 1
  name: Hype and Vice Rate Limits
  slug: hype-and-vice-rate-limits
score:
  band: emerging
  composite: 22.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 18.4
      score: 20.4
      weight: 0.15
    base: 22.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.83
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.2
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.6
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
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
  name: Hype and Vice Authentication
  slug: hype-and-vice-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Hype and Vice Domain Security
  slug: hype-and-vice-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hype-and-vice
tags:
- Company
- Apparel
- Fashion
- Sports
- Licensed Merchandise
- E-Commerce
- Retail
- College Sports
website: https://www.hypeandvice.com/
---
