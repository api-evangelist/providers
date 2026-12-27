---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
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
  score: 20.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The live machine surface on the flybyjing.com domain: a Shopify Storefront MCP server for agentic product search and cart/checkout, plus a Shopify Customer Account API secured with OAuth 2.0 / OpenID '
  name: Fly By Jing Storefront (Shopify)
  slug: fly-by-jing-storefront-shopify
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://flybyjing.com/blogs/news.atom
- group: company
  title: ''
  type: Website
  url: https://flybyjing.com/
- group: company
  title: ''
  type: About
  url: https://flybyjing.com/pages/about
- group: company
  title: ''
  type: Blog
  url: https://flybyjing.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://flybyjing.com/pages/faq
- group: operate
  title: ''
  type: Contact
  url: https://flybyjing.com/pages/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://flybyjing.com/collections/shop
- group: start
  title: ''
  type: Login
  url: https://account.flybyjing.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://flybyjing.com/pages/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://flybyjing.com/pages/privacy-policy
- group: company
  title: ''
  type: Instagram
  url: https://instagram.com/flybyjing
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@flybyjing
- group: agent
  href: https://artifacts.apis.io/fly-by-jing/mcp/fly-by-jing-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fly-by-jing-mcp.yml
- group: auth
  href: https://artifacts.apis.io/fly-by-jing/authentication/fly-by-jing-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fly-by-jing-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fly-by-jing/scopes/fly-by-jing-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fly-by-jing-scopes.yml
- group: agent
  href: https://artifacts.apis.io/fly-by-jing/well-known/fly-by-jing-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fly-by-jing-well-known.yml
- group: auth
  href: https://artifacts.apis.io/fly-by-jing/security/fly-by-jing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fly-by-jing-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/fly-by-jing/terms/fly-by-jing-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fly-by-jing-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fly-by-jing/privacy/fly-by-jing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fly-by-jing-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fly-by-jing/eligibility/fly-by-jing-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fly-by-jing-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fly-by-jing/ai-preferences/fly-by-jing-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fly-by-jing-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fly-by-jing/data-license/fly-by-jing-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fly-by-jing-data-license.yml
created: '2026-07-17'
description: 'Fly By Jing is a premium Chinese food brand founded by James Beard Award-winning chef and entrepreneur Jing Gao in 2018, best known for its small-batch Sichuan Chili Crisp made in Chengdu without preservatives or added sugar. The company sells its signature sauces, noodles, gift sets, and pantry staples direct-to-consumer through a Shopify-powered storefront at flybyjing.com. From an API Evangelist perspective, the storefront exposes a real, live machine surface: a Shopify Storefront MCP server at /api/mcp (search_catalog, get_cart, update_cart, get_product_details, search_shop_policies_and_faqs) and a Shopify Customer Account API secured with OAuth 2.0 / OpenID Connect, discoverable via the domain''s /.well-known/openid-configuration document. Surfaced originally as a Techstars portfolio lead and enriched here from live discovery probes of the store domain.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/fly-by-jing.png
layout: provider
mcp_servers:
- description: Remote MCP server at flybyjing.com over HTTP; 5 tools listed.
  name: Fly By Jing MCP Server
  slug: storefront-renderer
modified: '2026-10-06'
name: Fly By Jing
nav: Providers
network: true
overview: 'Fly By Jing is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food and Beverage, Consumer Packaged Goods, E-Commerce, and Shopify.


  Fly By Jing''s developer surface includes engineering blog, support, pricing, authentication, and 18 more developer resources.'
random_paper: 24
scopes:
- name: Fly By Jing Scopes
  scope_count: 4
  slug: fly-by-jing-scopes
  summary_line: 4 scopes · authorization_code
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 20.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.01
  coverage:
    artifact_dirs: 15
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 22.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fly-by-jing/fly-by-jing-2026-08-07T165356.png
security:
- kind: authentication
  name: Fly By Jing Authentication
  slug: fly-by-jing-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Fly By Jing Domain Security
  slug: fly-by-jing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fly-by-jing
tags:
- Company
- Food and Beverage
- Consumer Packaged Goods
- E-Commerce
- Shopify
- Direct to Consumer
- MCP
- Agentic Commerce
website: https://flybyjing.com/
---
