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
api_count: 1
apis:
- description: 'Shopify-provided Universal Commerce Protocol MCP endpoint for the SockSoho store: catalog search and product lookup, carts, checkout and order lookup for buyer-authorized agent shopping. Operated by S'
  name: SockSoho Storefront Agent Commerce (UCP MCP)
  slug: storefront-ucp-mcp
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/socksoho/llms/socksoho-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/socksoho-llms.txt
- group: agent
  href: https://artifacts.apis.io/socksoho/well-known/socksoho-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/socksoho-well-known.yml
- group: other
  href: https://artifacts.apis.io/socksoho/hosts/socksoho-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/socksoho-hosts.yml
- group: other
  href: https://artifacts.apis.io/socksoho/vendors/socksoho-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/socksoho-vendors.yml
- group: auth
  href: https://artifacts.apis.io/socksoho/security/socksoho-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/socksoho-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://socksoho.com
- group: company
  title: ''
  type: Blog
  url: https://socksoho.com/blogs/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://socksoho.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://socksoho.com/policies/terms-of-service
- group: company
  title: ''
  type: Partners
  url: https://partners.socksoho.com
coverage:
  checked: '2026-12-23'
  detail: SockSoho is a Shopify store selling socks; its only machine-readable surfaces (the /.well-known/ucp profile, the UCP MCP server at /api/ucp/mcp, the storefront /api/mcp and /api/graphql, and llms.txt) are Shopify platform features served under socksoho.com, and it publishes no API or developer documentation of its own.
  evidence:
  - status: 200
    url: https://socksoho.com/llms.txt
  - status: 200
    url: https://socksoho.com/.well-known/ucp
  - status: 200
    url: https://socksoho.com/api/ucp/mcp
  - status: 404
    url: https://socksoho.com/pages/faqs
  reason: tenant-only
  state: none
created: '2026-12-23'
description: SockSoho is an Indian direct-to-consumer brand selling premium designer socks for men and women, made with Scottish lisle cotton, including no-show, ankle, athletic and regular-length socks, solids, stripes, argyles and gift boxes, plus an influencer affiliate programme. Its online store runs on Shopify, so its only machine-readable surfaces are the platform-provided Universal Commerce Protocol (UCP) profile, a storefront MCP server and an agent llms.txt. Backed by Y Combinator.
image: http://socksoho.com/cdn/shop/files/Untitled_design_4_7ddf81cc-5acb-45c4-a8b7-1e8719ecbdef.jpg?v=1757543922
layout: provider
mcp_servers:
- description: Remote MCP server at socksoho.com; 14 tools listed.
  name: SockSoho storefront MCP (Shopify UCP)
  slug: socksoho-storefront-mcp-shopify-ucp
modified: '2026-12-23'
name: SockSoho
nav: Providers
network: true
overview: 'SockSoho is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Apparel, Direct to Consumer, and Retail.


  SockSoho''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.4
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 0.0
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
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SockSoho Domain Security
  slug: socksoho-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: socksoho
tags:
- Company
- E-Commerce
- Apparel
- Direct to Consumer
- Retail
- Shopify
- India
website: https://socksoho.com
---
