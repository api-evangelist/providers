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
- description: Universal Commerce Protocol (UCP) MCP endpoint advertised by the Sauz Shopify storefront's llms.txt for agent-driven product discovery, carts and checkout. It is the Shopify platform's native storefro
  name: Sauz Storefront UCP MCP Server
  slug: sauz-storefront-ucp-mcp
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/sauz/authentication/sauz-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sauz-authentication.yml
- group: agent
  href: https://artifacts.apis.io/sauz/llms/sauz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sauz-llms.txt
- group: agent
  href: https://artifacts.apis.io/sauz/mcp/sauz-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sauz-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sauz/well-known/sauz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sauz-well-known.yml
- group: other
  href: https://artifacts.apis.io/sauz/hosts/sauz-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sauz-hosts.yml
- group: build
  href: https://artifacts.apis.io/sauz/integrations/sauz-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sauz-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sauz/vendors/sauz-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sauz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sauz/security/sauz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sauz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getsauz.com
- group: company
  title: ''
  type: Blog
  url: https://getsauz.com/blogs/recipes
- group: operate
  title: ''
  type: Support
  url: https://getsauz.com/pages/contact
- group: operate
  title: ''
  type: FAQ
  url: https://getsauz.com/pages/faqs
- group: start
  title: ''
  type: Login
  url: https://getsauz.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getsauz.com/pages/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getsauz.com/pages/privacy-policy
created: '2026-12-21'
description: Sauz is a US food brand founded by childhood friends Troy Bonde and Winston Alfieri that makes small-batch, all-natural, gluten-free and non-GMO pasta sauces - marinaras, vodka sauces, alfredos, pestos and bone broth marinaras - sold direct-to-consumer from its Shopify storefront at getsauz.com, through retailers such as Whole Foods, and via wholesale and food-service channels. It is a consumer packaged goods company and publishes no public developer API, documentation or developer portal.
image: https://getsauz.com/cdn/shop/files/SDG_SAUZ_0168.jpg?v=1759846999
layout: provider
mcp_servers:
- description: Universal Commerce Protocol (UCP) MCP endpoint advertised in the Sauz Shopify storefront llms.txt for product discovery, carts and checkout. It is the Shopify platform native storefront server (server
  name: Sauz Storefront UCP MCP Server
  slug: sauz-storefront-ucp-mcp-server
modified: '2026-12-24'
name: Sauz
nav: Providers
network: true
overview: 'Sauz is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food and Beverage, Consumer Packaged Goods, Pasta Sauce, and E-Commerce.


  Sauz''s developer surface includes authentication, engineering blog, support, FAQ, and 11 more developer resources.'
plans:
- name: Sauz Plans Pricing
  plan_count: 0
  slug: sauz-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Sauz Rate Limits
  slug: sauz-rate-limits
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 18.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.47
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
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
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sauz Authentication
  slug: sauz-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Sauz Domain Security
  slug: sauz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sauz
tags:
- Company
- Food and Beverage
- Consumer Packaged Goods
- Pasta Sauce
- E-Commerce
- Direct to Consumer
- Wholesale
website: https://getsauz.com
---
