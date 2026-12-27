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
    markdown_negotiation: true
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
  score: 21.9
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Universal Commerce Protocol (UCP) merchant surface for the Skullcandy Shopify storefront. Agents discover capabilities at /.well-known/ucp and transact against a hosted MCP endpoint (catalog search, c
  name: Skullcandy Agentic Commerce (UCP)
  slug: skullcandy-agentic-commerce-ucp
- description: 'Shopify Customer Account API for the Skullcandy store, secured with OpenID Connect / OAuth 2.0 (authorization code + PKCE). Scopes include customer-account-api:full and customer-account-mcp-api:full. '
  name: Skullcandy Customer Account API (Shopify)
  slug: skullcandy-customer-account-api-shopify
- description: 'Unauthenticated read-only storefront endpoints for browsing catalog data: product JSON (/products/{handle}.json), collection JSON (/collections/{handle}/products.json), search, and sitemap.xml.'
  name: Skullcandy Storefront Data (read-only)
  slug: skullcandy-storefront-data-read-only
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://skullcandy.com
- group: agent
  href: https://artifacts.apis.io/skullcandy/llms/skullcandy-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/skullcandy-llms.txt
- group: agent
  href: https://artifacts.apis.io/skullcandy/well-known/skullcandy-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/skullcandy-well-known.yml
- group: agent
  href: https://artifacts.apis.io/skullcandy/mcp/skullcandy-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/skullcandy-mcp.yml
- group: auth
  href: https://artifacts.apis.io/skullcandy/authentication/skullcandy-authentication.yml
  title: ''
  type: Authentication
  url: authentication/skullcandy-authentication.yml
- group: auth
  href: https://artifacts.apis.io/skullcandy/scopes/skullcandy-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/skullcandy-scopes.yml
- group: design
  href: https://artifacts.apis.io/skullcandy/conventions/skullcandy-conventions.yml
  title: ''
  type: Conventions
  url: conventions/skullcandy-conventions.yml
- group: auth
  href: https://artifacts.apis.io/skullcandy/security/skullcandy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/skullcandy-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://shopify.dev
- group: docs
  title: ''
  type: Documentation
  url: https://ucp.dev/2026-04-08/specification/overview/
- group: operate
  title: ''
  type: Support
  url: https://support.skullcandy.com/hc/en-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/skullcandy
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.skullcandy.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.skullcandy.com/policies/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/skullcandy/terms/skullcandy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/skullcandy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/skullcandy/privacy/skullcandy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/skullcandy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/skullcandy/eligibility/skullcandy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/skullcandy-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/skullcandy/ai-preferences/skullcandy-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/skullcandy-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/skullcandy/data-license/skullcandy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/skullcandy-data-license.yml
created: '2026-07-17'
description: 'Skullcandy is a US consumer-audio brand that designs and sells headphones, wireless earbuds, gaming headsets, and Bluetooth speakers. Its e-commerce storefront at skullcandy.com runs on Shopify, and rather than a traditional developer program the brand exposes a modern agentic-commerce surface: an agent-facing llms.txt / agents.md, a Universal Commerce Protocol (UCP) merchant profile with a hosted Model Context Protocol (MCP) endpoint for catalog search, cart, checkout and fulfillment, a Shopify Customer Account API secured with OpenID Connect / OAuth 2.0 (including a customer-account MCP scope), and read-only storefront JSON endpoints for products and collections. This profile captures that agent- and API-facing surface as discovered on the live site.'
image: https://www.skullcandy.com/cdn/shop/files/new-social.jpg?v=1726116747
layout: provider
mcp_servers:
- description: Hosted Universal Commerce Protocol (UCP) shopping MCP server for the Skullcandy Shopify storefront. Agents call the MCP endpoint to search the catalog, build a cart, and drive a buyer-approved checkou
  name: Skullcandy MCP Server
  slug: skullcandy-ucp-shopping
modified: '2026-09-16'
name: Skullcandy
nav: Providers
network: true
overview: 'Skullcandy is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer Electronics, Audio, Headphones, and E-Commerce.


  Skullcandy''s developer surface includes authentication, documentation, support, and 16 more developer resources.'
random_paper: 2
scopes:
- name: Skullcandy Scopes
  scope_count: 4
  slug: skullcandy-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 20.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.61
  coverage:
    artifact_dirs: 16
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 71.7
    operational_transparency: 4.8
  previous_composite: 21.6
  provenance:
    mcp: platform-generated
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
screenshot: https://apis.io/screenshots/skullcandy/skullcandy-2026-09-02T155747.png
security:
- kind: authentication
  name: Skullcandy Authentication
  slug: skullcandy-authentication
  summary_line: openIdConnect/oauth2 · 1 scheme
- kind: domain-security
  name: Skullcandy Domain Security
  slug: skullcandy-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: skullcandy
tags:
- Company
- Consumer Electronics
- Audio
- Headphones
- E-Commerce
- Retail
- Shopify
- Agentic Commerce
- MCP
- Universal Commerce Protocol
website: https://skullcandy.com
---
