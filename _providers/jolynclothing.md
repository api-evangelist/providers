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
- description: Shopify-served Universal Commerce Protocol MCP endpoint for the JOLYN store, enabling buyer-approved agent-driven catalog search, cart, and checkout. Advertised in /.well-known/ucp and documented in /
  name: JOLYN UCP Agent Commerce (Shopify)
  slug: jolyn-ucp-agent-commerce-shopify
artifact_total: 5
common:
- group: company
  title: ''
  type: Blog
  url: https://jolyn.com/blogs/jolyn-clothing
- group: company
  title: ''
  type: BlogRSS
  url: https://jolyn.com/blogs/jolyn-clothing.atom
- group: auth
  href: https://artifacts.apis.io/jolynclothing/security/jolynclothing-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jolynclothing-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jolyn.com
- group: agent
  href: https://artifacts.apis.io/jolynclothing/llms/jolynclothing-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jolynclothing-llms.txt
- group: agent
  href: https://artifacts.apis.io/jolynclothing/well-known/jolynclothing-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jolynclothing-well-known.yml
- group: agent
  href: https://artifacts.apis.io/jolynclothing/mcp/jolynclothing-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/jolynclothing-mcp.yml
- group: auth
  href: https://artifacts.apis.io/jolynclothing/authentication/jolynclothing-authentication.yml
  title: ''
  type: Authentication
  url: authentication/jolynclothing-authentication.yml
- group: auth
  href: https://artifacts.apis.io/jolynclothing/scopes/jolynclothing-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/jolynclothing-scopes.yml
- group: design
  href: https://artifacts.apis.io/jolynclothing/conventions/jolynclothing-conventions.yml
  title: ''
  type: Conventions
  url: conventions/jolynclothing-conventions.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://jolyn.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://jolyn.com/policies/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/jolynclothing/terms/jolynclothing-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jolynclothing-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jolynclothing/eligibility/jolynclothing-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jolynclothing-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/jolynclothing/ai-preferences/jolynclothing-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/jolynclothing-ai-preferences.yml
- group: other
  href: https://artifacts.apis.io/jolynclothing/privacy/jolynclothing-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jolynclothing-privacy-policy.yml
created: '2026-07-17'
description: 'JOLYN is an athletic swimwear and apparel brand for competitive and team swimming, water polo, and aquatics, known for durable, functional practice and racing suits, team uniforms, and active lifestyle apparel. Surfaced as a portfolio company of Norwest Venture Partners and added to the API Evangelist network, JOLYN publishes no first-party developer API — its direct-to-consumer storefront at jolyn.com (jolynclothing.com redirects here) is Shopify-hosted. That platform exposes a genuine agent-native commerce surface: a published /llms.txt with agent instructions, OpenID Connect discovery for the Shopify Customer Account API, and a live Universal Commerce Protocol (UCP) MCP endpoint for buyer-approved, agent-driven shopping and checkout.'
image: https://cdn.shopify.com/s/files/1/0703/0099/files/JOLYN-LOGO-Black.png?height=628&pad_color=ffffff&v=1708450946&width=1200
layout: provider
mcp_servers:
- description: Remote MCP server at jolyn.com over HTTP; 5 tools listed.
  name: JOLYN MCP Server
  slug: jolyn-ucp-shopping
modified: '2026-10-06'
name: JOLYN
nav: Providers
network: true
overview: 'JOLYN is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Apparel, and Swimwear.


  JOLYN''s developer surface includes engineering blog, authentication, and 14 more developer resources.'
random_paper: 12
scopes:
- name: JOLYN Scopes
  scope_count: 4
  slug: jolynclothing-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 17.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 16.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.84
  coverage:
    artifact_dirs: 16
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 17.8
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
screenshot: https://apis.io/screenshots/jolynclothing/jolynclothing-2026-08-07T171017.png
security:
- kind: authentication
  name: JOLYN Authentication
  slug: jolynclothing-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: JOLYN Domain Security
  slug: jolynclothing-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: jolynclothing
tags:
- Company
- Retail
- E-Commerce
- Apparel
- Swimwear
- Direct to Consumer
- Shopify
- Agentic Commerce
website: https://jolyn.com
---
