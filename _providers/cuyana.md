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
api_count: 0
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/cuyana/security/cuyana-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cuyana-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cuyana.com/
- group: operate
  title: ''
  type: Support
  url: https://support.cuyana.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://cuyana.com/blogs/news
- group: start
  title: ''
  type: Login
  url: https://account.cuyana.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cuyana.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cuyana.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/cuyana/well-known/cuyana-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cuyana-well-known.yml
- group: agent
  href: https://artifacts.apis.io/cuyana/mcp/cuyana-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cuyana-mcp.yml
- group: auth
  href: https://artifacts.apis.io/cuyana/authentication/cuyana-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cuyana-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cuyana/scopes/cuyana-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cuyana-scopes.yml
- group: commercial
  href: https://artifacts.apis.io/cuyana/terms/cuyana-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cuyana-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cuyana/privacy/cuyana-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cuyana-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cuyana/eligibility/cuyana-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cuyana-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/cuyana/data-license/cuyana-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cuyana-data-license.yml
created: '2026-07-17'
description: 'Cuyana is a San Francisco-based direct-to-consumer women''s fashion brand founded in 2011 by Karla Gallardo and Shilpa Shah, built on a "Fewer, Better Things" philosophy of timeless, high-quality essentials — leather totes and handbags, small leather goods, and apparel — crafted from sustainable, Leather Working Group (LWG) certified materials through ethical manufacturing partnerships. The brand runs an omnichannel direct-to-consumer business across its e-commerce store and a growing fleet of retail locations. Cuyana''s storefront runs on Shopify, which exposes agent-facing surfaces on the cuyana.com domain: a live hosted Storefront MCP server at /api/mcp for AI shopping agents (search_catalog, get_cart, update_cart, get_product_details, search_shop_policies_and_faqs), and Shopify Customer Account OAuth/OIDC discovery documents under /.well-known/. Cuyana is backed by Canaan Partners.'
image: https://cdn.shopify.com/s/files/1/0712/5054/2907/files/BagsPLP_3.webp?v=1715724617
layout: provider
mcp_servers:
- description: Remote MCP server at www.cuyana.com over HTTP; 5 tools listed.
  name: Cuyana MCP Server
  slug: storefront-renderer
modified: '2026-07-18'
name: Cuyana
nav: Providers
network: true
overview: 'Cuyana is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fashion, Retail, E-Commerce, and Direct to Consumer.


  Cuyana''s developer surface includes support, engineering blog, authentication, and 12 more developer resources.'
random_paper: 1
scopes:
- name: Cuyana Scopes
  scope_count: 4
  slug: cuyana-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 19.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 17.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.21
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 19.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cuyana/cuyana-2026-08-07T164003.png
security:
- kind: authentication
  name: Cuyana Authentication
  slug: cuyana-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Cuyana Domain Security
  slug: cuyana-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cuyana
tags:
- Company
- Fashion
- Retail
- E-Commerce
- Direct to Consumer
- Apparel
- Leather Goods
- Sustainable Fashion
- Shopify
website: https://www.cuyana.com/
---
