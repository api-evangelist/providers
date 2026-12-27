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
- description: 'The machine-consumable surface of the Grubbly Farms Shopify storefront: a hosted Storefront MCP server for agentic product discovery and cart/checkout, plus a Customer Account OpenID Connect / OAuth 2'
  name: Grubbly Farms Storefront (Shopify MCP & Customer Account)
  slug: grubbly-farms-storefront-shopify-mcp-customer-account
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://grubblyfarms.com/blogs/the-flyer.atom
- group: company
  title: ''
  type: Website
  url: https://grubblyfarms.com/
- group: operate
  title: ''
  type: Support
  url: https://help.grubblyfarms.com/en-US
- group: company
  title: ''
  type: Blog
  url: https://grubblyfarms.com/blogs/the-flyer
- group: start
  title: ''
  type: SignUp
  url: https://account.grubblyfarms.com/
- group: start
  title: ''
  type: Login
  url: https://account.grubblyfarms.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://grubblyfarms.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://grubblyfarms.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/grubbly-farms/mcp/grubbly-farms-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/grubbly-farms-mcp.yml
- group: agent
  href: https://artifacts.apis.io/grubbly-farms/well-known/grubbly-farms-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/grubbly-farms-well-known.yml
- group: auth
  href: https://artifacts.apis.io/grubbly-farms/authentication/grubbly-farms-authentication.yml
  title: ''
  type: Authentication
  url: authentication/grubbly-farms-authentication.yml
- group: other
  href: https://artifacts.apis.io/grubbly-farms/well-known/grubbly-farms-openid-configuration.json
  title: ''
  type: OpenIDConnect
  url: well-known/grubbly-farms-openid-configuration.json
- group: auth
  href: https://artifacts.apis.io/grubbly-farms/scopes/grubbly-farms-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/grubbly-farms-scopes.yml
- group: design
  href: https://artifacts.apis.io/grubbly-farms/conformance/grubbly-farms-conformance.yml
  title: ''
  type: Conformance
  url: conformance/grubbly-farms-conformance.yml
- group: auth
  href: https://artifacts.apis.io/grubbly-farms/security/grubbly-farms-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/grubbly-farms-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/grubbly-farms/terms/grubbly-farms-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/grubbly-farms-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/grubbly-farms/privacy/grubbly-farms-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/grubbly-farms-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/grubbly-farms/eligibility/grubbly-farms-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/grubbly-farms-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/grubbly-farms/ai-preferences/grubbly-farms-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/grubbly-farms-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/grubbly-farms/data-license/grubbly-farms-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/grubbly-farms-data-license.yml
created: '2026-07-17'
description: 'Grubbly Farms is a direct-to-consumer backyard-poultry brand that sells chicken and duck feed, treats, supplements, and coop supplies made with dried black soldier fly grubs raised on upcycled food surplus as a sustainable protein source. The storefront runs on Shopify and, like other Shopify merchants, exposes a real machine-consumable surface: a hosted Storefront MCP server at /api/mcp (product catalog search, cart management, product detail lookup, and shop-policy/FAQ retrieval) and a Shopify Customer Account identity surface published through OpenID Connect / OAuth 2.0 discovery documents (authorization-code with PKCE), including Shopify''s customer-account-api and customer-account-mcp-api scopes. This profile captures that discoverable agent and identity surface rather than a traditional developer-published REST API.'
image: https://cdn.shopify.com/s/files/1/1407/3744/files/MicrosoftTeams-image_5.png?v=1743713875
layout: provider
mcp_servers:
- description: Remote MCP server at grubblyfarms.com over HTTP; 5 tools listed.
  name: Grubbly Farms MCP Server
  slug: grubbly-farms-storefront
modified: '2026-10-06'
name: Grubbly Farms
nav: Providers
network: true
overview: 'Grubbly Farms is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Retail, Consumer Packaged Goods, and Pet & Animal.


  Grubbly Farms'' developer surface includes support, engineering blog, signup flow, authentication, and 16 more developer resources.'
random_paper: 21
scopes:
- name: Grubbly Farms Scopes
  scope_count: 4
  slug: grubbly-farms-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 21.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.19
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 24.2
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/grubbly-farms/grubbly-farms-2026-08-07T165848.png
security:
- kind: authentication
  name: Grubbly Farms Authentication
  slug: grubbly-farms-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Grubbly Farms Domain Security
  slug: grubbly-farms-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: grubbly-farms
tags:
- Company
- E-Commerce
- Retail
- Consumer Packaged Goods
- Pet & Animal
- Poultry
- Sustainability
- Shopify
- MCP
- Agentic Commerce
website: https://grubblyfarms.com/
---
