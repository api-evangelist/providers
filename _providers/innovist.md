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
api_count: 0
artifact_total: 4
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://innovist.com/blogs/all.atom
- group: company
  title: ''
  type: Website
  url: https://innovist.com/
- group: company
  title: ''
  type: Blog
  url: https://innovist.com/blogs/all
- group: operate
  title: ''
  type: Support
  url: https://innovist.com/pages/contact-us
- group: start
  title: ''
  type: Login
  url: https://innovist.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://innovist.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://innovist.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/innovist/mcp/innovist-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/innovist-mcp.yml
- group: agent
  href: https://artifacts.apis.io/innovist/llms/innovist-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/innovist-llms.txt
- group: agent
  href: https://artifacts.apis.io/innovist/well-known/innovist-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/innovist-well-known.yml
- group: auth
  href: https://artifacts.apis.io/innovist/authentication/innovist-authentication.yml
  title: ''
  type: Authentication
  url: authentication/innovist-authentication.yml
- group: auth
  href: https://artifacts.apis.io/innovist/scopes/innovist-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/innovist-scopes.yml
- group: auth
  href: https://artifacts.apis.io/innovist/security/innovist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/innovist-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/innovist/terms/innovist-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/innovist-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/innovist/privacy/innovist-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/innovist-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/innovist/eligibility/innovist-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/innovist-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/innovist/ai-preferences/innovist-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/innovist-ai-preferences.yml
created: '2026-07-17'
description: 'Innovist is an Accel-backed, science-backed direct-to-consumer personal care house based in India, building and operating a portfolio of skincare, haircare and suncare brands including Chemist At Play, Bare Anatomy and Sunscoop. It sells direct to consumers through a Shopify-powered online store at innovist.com, offering free delivery and category-wide discounts across skin, hair and sun care. While Innovist does not publish a traditional developer API program, its storefront natively implements agent-facing commerce surfaces: a customer-account OpenID Connect identity layer, a published llms.txt / agents.md for AI shopping assistants, and a Universal Commerce Protocol (UCP) MCP endpoint that lets approved agents search the catalog, build carts and complete buyer-approved checkouts.'
image: https://innovist.com/cdn/shop/files/1200_628.png?v=1724222722
layout: provider
mcp_servers:
- description: Remote MCP server at innovist.com over HTTP; 5 tools listed.
  name: Innovist MCP Server
  slug: innovist-ucp-shopping
modified: '2026-10-06'
name: Innovist
nav: Providers
network: true
overview: 'Innovist is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Personal Care, Skincare, and Hair Care.


  Innovist''s developer surface includes engineering blog, support, authentication, and 14 more developer resources.'
random_paper: 10
scopes:
- name: Innovist Scopes
  scope_count: 4
  slug: innovist-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    base: 17.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.86
  coverage:
    artifact_dirs: 15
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
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 18.9
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/innovist/innovist-2026-08-07T170712.png
security:
- kind: authentication
  name: Innovist Authentication
  slug: innovist-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Innovist Domain Security
  slug: innovist-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: innovist
tags:
- Company
- Consumer
- Personal Care
- Skincare
- Hair Care
- Suncare
- Direct to Consumer
- E-Commerce
- Shopify
- Agentic Commerce
website: https://innovist.com/
---
