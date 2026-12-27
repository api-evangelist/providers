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
- description: The SOSNA Gems online store, built on Shopify, advertises in its llms.txt a Universal Commerce Protocol (UCP) profile at /.well-known/ucp and an MCP endpoint at https://sosnagems.com/api/ucp/mcp for a
  name: SOSNA Gems Storefront Agent Commerce (Shopify UCP MCP)
  slug: sosna-gems-storefront-agent-commerce-shopify-ucp-mcp
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/sosnagemsinvestmentsinc/rate-limits/sosnagemsinvestmentsinc-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sosnagemsinvestmentsinc-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/sosnagemsinvestmentsinc/authentication/sosnagemsinvestmentsinc-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sosnagemsinvestmentsinc-authentication.yml
- group: agent
  href: https://artifacts.apis.io/sosnagemsinvestmentsinc/llms/sosnagemsinvestmentsinc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sosnagemsinvestmentsinc-llms.txt
- group: agent
  href: https://artifacts.apis.io/sosnagemsinvestmentsinc/mcp/sosnagemsinvestmentsinc-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sosnagemsinvestmentsinc-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sosnagemsinvestmentsinc/well-known/sosnagemsinvestmentsinc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sosnagemsinvestmentsinc-well-known.yml
- group: other
  href: https://artifacts.apis.io/sosnagemsinvestmentsinc/hosts/sosnagemsinvestmentsinc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sosnagemsinvestmentsinc-hosts.yml
- group: build
  href: https://artifacts.apis.io/sosnagemsinvestmentsinc/integrations/sosnagemsinvestmentsinc-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sosnagemsinvestmentsinc-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sosnagemsinvestmentsinc/vendors/sosnagemsinvestmentsinc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sosnagemsinvestmentsinc-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sosnagemsinvestmentsinc/security/sosnagemsinvestmentsinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sosnagemsinvestmentsinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sosnagems.com
- group: company
  title: ''
  type: Blog
  url: https://sosnagems.com/blogs/investment-insights
- group: operate
  title: ''
  type: Support
  url: https://sosnagems.com/pages/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sosnagems.com/pages/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sosnagems.com/pages/privacy-policy
created: '2026-12-22'
description: SOSNA Gems Investments Inc. (SOSNA Gems) is a St. Petersburg, Florida-based dealer of certified natural gemstones, investment-grade and fancy color natural diamonds, and fine and bespoke jewelry, selling worldwide through its online store at sosnagems.com. EU customers contract with its European branch, SOSNA Gems Investments a.s., in Prague, Czech Republic. The site publishes gemstone guides and investment insights alongside its sapphire, ruby, emerald, tanzanite and other gemstone collections.
image: https://sosnagems.com/cdn/shop/files/banner-socialni-site.jpg?v=1747918973&width=2048
layout: provider
mcp_servers:
- description: Shopify Universal Commerce Protocol (UCP) MCP server for the SOSNA Gems online store, advertised in https://sosnagems.com/llms.txt and in the /.well-known/ucp profile. The server and its tool contract
  name: SOSNA Gems Storefront MCP (Shopify UCP)
  slug: sosna-gems-storefront-mcp-shopify-ucp
modified: '2026-12-24'
name: SOSNA Gems Investments Inc.
nav: Providers
network: true
overview: 'SOSNA Gems Investments Inc. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gemstones, Diamonds, Jewelry, and E-Commerce.


  SOSNA Gems Investments Inc.''s developer surface includes authentication, engineering blog, support, and 11 more developer resources.'
plans:
- name: SOSNA Gems Investments Inc. Plans Pricing
  plan_count: 0
  slug: sosnagemsinvestmentsinc-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 1
  name: SOSNA Gems Investments Inc. Rate Limits
  slug: sosnagemsinvestmentsinc-rate-limits
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 18.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.97
  coverage:
    artifact_dirs: 12
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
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
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SOSNA Gems Investments Inc. Authentication
  slug: sosnagemsinvestmentsinc-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SOSNA Gems Investments Inc. Domain Security
  slug: sosnagemsinvestmentsinc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sosnagemsinvestmentsinc
tags:
- Company
- Gemstones
- Diamonds
- Jewelry
- E-Commerce
- Investment
- Retail
website: https://sosnagems.com
---
