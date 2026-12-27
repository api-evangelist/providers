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
- description: Agent-driven shopping surface for the Urban Revivo global store, declared in the store's UCP merchant profile and llms.txt. Exposes MCP tools for catalog search, cart creation, and checkout (create/up
  name: Urban Revivo UCP Shopping (MCP)
  slug: urban-revivo-ucp-shopping-mcp
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://global.urbanrevivo.com/
- group: company
  title: ''
  type: About
  url: https://global.urbanrevivo.com/pages/about-urban-revivo-hp0036
- group: operate
  title: ''
  type: Support
  url: https://global.urbanrevivo.com/pages/contact-support
- group: operate
  title: ''
  type: FAQ
  url: https://global.urbanrevivo.com/pages/faq
- group: start
  title: ''
  type: Login
  url: https://global.urbanrevivo.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://global.urbanrevivo.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://global.urbanrevivo.com/policies/privacy-policy
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/urbanrevivo/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/urbanrevivo.global
- group: other
  title: ''
  type: TikTok
  url: https://www.tiktok.com/@urbanrevivo_official
- group: agent
  href: https://artifacts.apis.io/urban-revivo/llms/urban-revivo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/urban-revivo-llms.txt
- group: agent
  href: https://artifacts.apis.io/urban-revivo/well-known/urban-revivo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/urban-revivo-well-known.yml
- group: agent
  href: https://artifacts.apis.io/urban-revivo/mcp/urban-revivo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/urban-revivo-mcp.yml
- group: auth
  href: https://artifacts.apis.io/urban-revivo/authentication/urban-revivo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/urban-revivo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/urban-revivo/scopes/urban-revivo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/urban-revivo-scopes.yml
- group: design
  href: https://artifacts.apis.io/urban-revivo/conformance/urban-revivo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/urban-revivo-conformance.yml
- group: auth
  href: https://artifacts.apis.io/urban-revivo/security/urban-revivo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/urban-revivo-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/urban-revivo/terms/urban-revivo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/urban-revivo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/urban-revivo/privacy/urban-revivo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/urban-revivo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/urban-revivo/eligibility/urban-revivo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/urban-revivo-eligibility.yml
created: '2026-07-17'
description: 'Urban Revivo is a fast-fashion retailer founded in 2006 in Guangzhou, selling runway-inspired womenswear, menswear, and accessories through stores across Asia and Europe and a global e-commerce storefront, with design centers in London, Shanghai, and Guangzhou. Its global online store runs on Shopify and exposes an agent-ready commerce surface: a published llms.txt/agents.md agent guide, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, and an MCP shopping endpoint offering catalog search, cart, and buyer-approved checkout tools, with customer identity brokered by Shopify customer accounts over OpenID Connect. Urban Revivo is backed by HongShan (Sequoia China).'
image: https://global.urbanrevivo.com/cdn/shop/files/990_1_441fc199-d6cf-46a2-8360-121151cad8d2_1200x1200.jpg?v=1627871035
layout: provider
mcp_servers:
- description: 'Urban Revivo''s global Shopify storefront publishes an agent-facing commerce surface via the Universal Commerce Protocol (UCP). The store''s /llms.txt (mirrored at /agents.md) documents an MCP shopping '
  name: Urban Revivo MCP Server
  slug: urban-revivo-ucp-shopping
modified: '2026-07-21'
name: Urban Revivo
nav: Providers
network: true
overview: 'Urban Revivo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Fashion, Retail, and E-Commerce.


  Urban Revivo''s developer surface includes support, FAQ, authentication, and 17 more developer resources.'
random_paper: 8
scopes:
- name: Urban Revivo Scopes
  scope_count: 4
  slug: urban-revivo-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 24.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 22.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.73
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 24.7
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
screenshot: https://apis.io/screenshots/urban-revivo/urban-revivo-2026-09-02T165153.png
security:
- kind: authentication
  name: Urban Revivo Authentication
  slug: urban-revivo-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Urban Revivo Domain Security
  slug: urban-revivo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: urban-revivo
tags:
- Company
- Consumer
- Fashion
- Retail
- E-Commerce
- Apparel
- Agentic Commerce
website: https://global.urbanrevivo.com/
---
