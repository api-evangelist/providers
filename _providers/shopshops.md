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
- description: The store's Universal Commerce Protocol surface — a live MCP endpoint for agent-driven catalog search, cart, checkout, and fulfillment, gated by an agent profile URI and buyer payment approval, plus r
  name: ShopShops Agent Commerce API (UCP)
  slug: shopshops-agent-commerce-api-ucp
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://shopshopslive.com
- group: operate
  title: ''
  type: Support
  url: https://www.shopshopslive.com/pages/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shopshopslive.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shopshopslive.com/policies/terms-of-service
- group: agent
  href: https://artifacts.apis.io/shopshops/mcp/shopshops-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shopshops-mcp.yml
- group: agent
  href: https://artifacts.apis.io/shopshops/llms/shopshops-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shopshops-llms.txt
- group: agent
  href: https://artifacts.apis.io/shopshops/well-known/shopshops-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shopshops-well-known.yml
- group: auth
  href: https://artifacts.apis.io/shopshops/authentication/shopshops-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shopshops-authentication.yml
- group: auth
  href: https://artifacts.apis.io/shopshops/scopes/shopshops-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/shopshops-scopes.yml
- group: design
  href: https://artifacts.apis.io/shopshops/conventions/shopshops-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shopshops-conventions.yml
- group: auth
  href: https://artifacts.apis.io/shopshops/security/shopshops-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shopshops-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/shopshops/terms/shopshops-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shopshops-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shopshops/privacy/shopshops-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shopshops-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shopshops/eligibility/shopshops-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shopshops-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/shopshops/data-license/shopshops-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/shopshops-data-license.yml
created: '2026-07-17'
description: 'ShopShops is a livestream commerce marketplace for authenticated pre-owned luxury and designer goods — handbags, jewelry, watches, accessories, and shoes sold through live shopping events and an online store. Buyers shop curated secondhand inventory with authentication (via Entrupy), buy-now-pay-later (Afterpay / Shop Pay), and return assurance (Seel). The storefront runs on Shopify and publishes a live agent-commerce surface: a Universal Commerce Protocol (UCP) merchant profile, an MCP endpoint for agent-driven catalog search and buyer-approved checkout, an OIDC/OAuth2 Customer Account API, and an llms.txt describing how AI shopping agents may transact with the store.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shopshops.png
layout: provider
mcp_servers:
- description: Remote MCP server at shopshopslogistics.myshopify.com over HTTP; 5 tools listed.
  name: ShopShops MCP Server
  slug: shopshops-ucp-shopping
modified: '2026-07-21'
name: ShopShops
nav: Providers
network: true
overview: 'ShopShops is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commerce, E-Commerce, Marketplace, and Live Shopping.


  ShopShops'' developer surface includes support, authentication, and 13 more developer resources.'
random_paper: 39
scopes:
- name: ShopShops Scopes
  scope_count: 4
  slug: shopshops-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 16.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.12
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 18.1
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
screenshot: https://apis.io/screenshots/shopshops/shopshops-2026-09-02T155307.png
security:
- kind: authentication
  name: ShopShops Authentication
  slug: shopshops-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: ShopShops Domain Security
  slug: shopshops-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shopshops
tags:
- Company
- Commerce
- E-Commerce
- Marketplace
- Live Shopping
- Luxury Resale
- Agentic Commerce
- Shopify
website: https://shopshopslive.com
---
