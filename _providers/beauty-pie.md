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
api_count: 1
apis:
- description: 'Agent-facing commerce surface for the Beauty Pie Shopify storefront: read-only product and collection JSON, a Universal Commerce Protocol (UCP) MCP endpoint for catalog search, cart, checkout and fulf'
  name: Beauty Pie Agent Commerce (UCP)
  slug: beauty-pie-agent-commerce-ucp
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.beautypie.com/blogs/articles.atom
- group: company
  title: ''
  type: Website
  url: https://www.beautypie.com
- group: agent
  href: https://artifacts.apis.io/beauty-pie/mcp/beauty-pie-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/beauty-pie-mcp.yml
- group: agent
  href: https://artifacts.apis.io/beauty-pie/llms/beauty-pie-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beauty-pie-llms.txt
- group: agent
  href: https://artifacts.apis.io/beauty-pie/well-known/beauty-pie-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/beauty-pie-well-known.yml
- group: auth
  href: https://artifacts.apis.io/beauty-pie/authentication/beauty-pie-authentication.yml
  title: ''
  type: Authentication
  url: authentication/beauty-pie-authentication.yml
- group: auth
  href: https://artifacts.apis.io/beauty-pie/scopes/beauty-pie-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/beauty-pie-scopes.yml
- group: auth
  href: https://artifacts.apis.io/beauty-pie/security/beauty-pie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beauty-pie-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.beautypie.com/blogs/articles
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.beautypie.com/en-US
- group: start
  title: ''
  type: SignUp
  url: https://www.beautypie.com/pages/join-beauty-pie
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.beautypie.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.beautypie.com/policies/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.beautypie.com/pages/contact
- group: start
  title: ''
  type: Login
  url: https://www.beautypie.com/account/login
- group: commercial
  href: https://artifacts.apis.io/beauty-pie/terms/beauty-pie-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/beauty-pie-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/beauty-pie/privacy/beauty-pie-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beauty-pie-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/beauty-pie/eligibility/beauty-pie-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/beauty-pie-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/beauty-pie/ai-preferences/beauty-pie-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/beauty-pie-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/beauty-pie/data-license/beauty-pie-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/beauty-pie-data-license.yml
created: '2026-07-17'
description: 'Beauty Pie is a members'' beauty club that sells premium skincare, makeup, hair and bodycare, fragrance and supplements direct from the world''s top labs at close to factory cost, passing the savings to members rather than paying traditional retail markups. Founded by Marcia Kilgour, it operates a direct-to-consumer online store in the UK and US. The storefront is built on Shopify and exposes a modern agent-native commerce surface: a published /llms.txt (agents.md) instruction file, Shopify Customer Accounts OpenID Connect for authentication, and a Universal Commerce Protocol (UCP) MCP endpoint that lets buyer-approved AI shopping agents search the catalog, build carts and complete checkout via Shop Pay. This profile was enriched from those public agent surfaces.'
image: https://cdn.shopify.com/s/files/1/0732/6475/8967/files/beauty_pie_7fab5e86-48c8-4083-81b5-deacc00fe2d7.jpg?v=1782305542
layout: provider
mcp_servers:
- description: Remote MCP server at www.beautypie.com over HTTP; 5 tools listed.
  name: Beauty Pie MCP Server
  slug: beauty-pie
modified: '2026-10-06'
name: Beauty Pie
nav: Providers
network: true
overview: 'Beauty Pie is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Beauty, Cosmetics, and Skincare.


  Beauty Pie''s developer surface includes authentication, engineering blog, signup flow, support, and 16 more developer resources.'
random_paper: 13
scopes:
- name: Beauty Pie Scopes
  scope_count: 4
  slug: beauty-pie-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 18.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.49
  coverage:
    artifact_dirs: 16
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 66.7
    operational_transparency: 0.0
  previous_composite: 20.5
  provenance:
    mcp: platform-generated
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
screenshot: https://apis.io/screenshots/beauty-pie/beauty-pie-2026-08-07T162246.png
security:
- kind: authentication
  name: Beauty Pie Authentication
  slug: beauty-pie-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: Beauty Pie Domain Security
  slug: beauty-pie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: beauty-pie
tags:
- Company
- Consumer
- Beauty
- Cosmetics
- Skincare
- Retail
- E-Commerce
- Shopify
- Agentic Commerce
website: https://www.beautypie.com
---
