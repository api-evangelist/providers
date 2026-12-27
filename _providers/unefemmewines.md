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
  href: https://artifacts.apis.io/unefemmewines/llms/unefemmewines-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unefemmewines-llms.txt
- group: agent
  href: https://artifacts.apis.io/unefemmewines/mcp/unefemmewines-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/unefemmewines-mcp.yml
- group: agent
  href: https://artifacts.apis.io/unefemmewines/well-known/unefemmewines-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unefemmewines-well-known.yml
- group: other
  href: https://artifacts.apis.io/unefemmewines/hosts/unefemmewines-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unefemmewines-hosts.yml
- group: other
  href: https://artifacts.apis.io/unefemmewines/vendors/unefemmewines-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/unefemmewines-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://unefemmewines.com/blogs/news
- group: company
  title: ''
  type: Blog
  url: https://unefemmewines.com/blogs/blog
- group: auth
  href: https://artifacts.apis.io/unefemmewines/security/unefemmewines-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unefemmewines-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://unefemmewines.com/
- group: company
  title: ''
  type: About
  url: https://unefemmewines.com/pages/our-story
- group: operate
  title: ''
  type: Support
  url: https://unefemmewines.com/pages/faq
- group: operate
  title: ''
  type: Contact
  url: https://unefemmewines.com/pages/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unefemmewines.com/pages/website-terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unefemmewines.com/pages/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/unefemmewines/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/unefemmewines/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/unefemmewines/
- group: other
  title: ''
  type: Harvest
  url: https://equityzen.com/company/unefemmewines
coverage:
  checked: '2026-12-24'
  detail: unefemmewines.com is a Shopify storefront (/cdn/shop/ asset paths, /account, /pages, /blogs routes); the /api/graphql and /api/mcp endpoints the pre-flight saw answer JSON are Shopify's platform Storefront API and Storefront MCP served on every Shopify store, not documented or advertised by Une Femme, and no OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract of its own was found.
  evidence:
  - status: 200
    url: https://unefemmewines.com/
  - status: 200
    url: https://unefemmewines.com/cdn/shop/files/Copy_of_TDAVIS_UneFemme453_1.jpg?v=1685043067
  - status: 403
    url: https://unefemmewines.com/api/mcp
  reason: tenant-only
  state: none
created: '2026-12-24'
description: Une Femme Wines (Champagne Campaign, Inc. dba Une Femme) is a woman-owned California wine brand selling canned and bottled sparkling brut, sparkling rose, chardonnay and red blend wines direct to consumers through its online shop, a can-case subscription, and wholesale/trade channels. The brand partners with women across the wine industry and directs a portion of proceeds to charitable organizations that benefit women. No public developer API, documentation or developer portal was found on its site.
image: https://unefemmewines.com/cdn/shop/files/Copy_of_TDAVIS_UneFemme453_1.jpg?v=1685043067
layout: provider
mcp_servers:
- description: Universal Commerce Protocol (UCP) MCP server served on Une Femme's Shopify storefront host and advertised by the store's own llms.txt and /.well-known/ucp profile. It is Shopify platform infrastructur
  name: Une Femme Wines storefront UCP MCP server
  slug: une-femme-wines-storefront-ucp-mcp-server
modified: '2026-12-24'
name: Une Femme Wines
nav: Providers
network: true
overview: 'Une Femme Wines is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wine, Beverages, Canned Wine, and E-Commerce.


  Une Femme Wines'' developer surface includes engineering blog, support, and 16 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.98
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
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
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Une Femme Wines Domain Security
  slug: unefemmewines-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: unefemmewines
tags:
- Company
- Wine
- Beverages
- Canned Wine
- E-Commerce
- Direct to Consumer
- Women Owned
website: https://unefemmewines.com/
---
