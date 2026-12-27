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
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/thesleepcompany/llms/thesleepcompany-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thesleepcompany-llms.txt
- group: agent
  href: https://artifacts.apis.io/thesleepcompany/mcp/thesleepcompany-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/thesleepcompany-mcp.yml
- group: agent
  href: https://artifacts.apis.io/thesleepcompany/well-known/thesleepcompany-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/thesleepcompany-well-known.yml
- group: other
  href: https://artifacts.apis.io/thesleepcompany/hosts/thesleepcompany-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/thesleepcompany-hosts.yml
- group: other
  href: https://artifacts.apis.io/thesleepcompany/vendors/thesleepcompany-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/thesleepcompany-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://thesleepcompany.in/account/login
- group: auth
  href: https://artifacts.apis.io/thesleepcompany/security/thesleepcompany-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thesleepcompany-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thesleepcompany.in
- group: company
  title: ''
  type: About
  url: https://thesleepcompany.in/pages/about-us
- group: company
  title: ''
  type: Blog
  url: https://thesleepcompany.in/blogs/blog
- group: company
  title: ''
  type: Newsroom
  url: https://thesleepcompany.in/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://thesleepcompany.in/pages/faqs
- group: company
  title: ''
  type: Careers
  url: https://thesleepcompany.in/pages/career-opportunities
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thesleepcompany.in/pages/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thesleepcompany.in/pages/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-sleep-company-official/
- group: other
  title: ''
  type: X
  url: https://x.com/TheSleepCo_
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@TheSleepCompany
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/thesleepcompany_official/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/thsleepco/
coverage:
  checked: '2026-12-24'
  detail: thesleepcompany.in is a Shopify-hosted consumer storefront (powered-by Shopify header) with no API docs, developer portal or published contract; the /api/graphql and /api/mcp paths it answers are Shopify's generic storefront platform endpoints, not a Sleep Company API, and api.thesleepcompany.in answers 403 with no documentation.
  evidence:
  - status: 200
    url: https://thesleepcompany.in
  - status: 200
    url: https://thesleepcompany.in/api/graphql
  - status: 403
    url: https://api.thesleepcompany.in/mcp
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: The Sleep Company (Comfort Grid Technologies Pvt Ltd, Mumbai) is an Indian comfort-tech and direct-to-consumer brand selling mattresses, pillows, cushions, beds and ergonomic chairs built on its patented Japanese SmartGRID technology, online at thesleepcompany.in and through retail stores across Indian cities. It publishes no public developer API, portal or API documentation; its web presence is a consumer e-commerce storefront.
image: https://thesleepcompany.in/cdn/shop/files/MicrosoftTeams-image_82.jpg?v=1682078838
layout: provider
mcp_servers:
- description: 'The Sleep Company''s Shopify storefront advertises, in its own llms.txt and in its UCP profile at /.well-known/ucp, a remote MCP endpoint implementing the Universal Commerce Protocol (dev.ucp.shopping '
  name: The Sleep Company MCP (Shopify Universal Commerce Protocol storefront server)
  slug: the-sleep-company-mcp-shopify-universal-commerce-protocol-storefront-server
modified: '2026-12-24'
name: The Sleep Company
nav: Providers
network: true
overview: 'The Sleep Company is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mattresses, Sleep, Consumer Goods, and E-Commerce.


  The Sleep Company''s developer surface includes engineering blog, support, YouTube channel, and 17 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.28
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 60.0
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
  name: The Sleep Company Domain Security
  slug: thesleepcompany-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thesleepcompany
tags:
- Company
- Mattresses
- Sleep
- Consumer Goods
- E-Commerce
- Direct to Consumer
- Furniture
- India
website: https://thesleepcompany.in
---
