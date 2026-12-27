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
- group: company
  title: ''
  type: Website
  url: https://lordandtaylor.com
- group: agent
  href: https://artifacts.apis.io/lordandtaylor/mcp/lordandtaylor-mcp.yml
  title: Lord & Taylor Shopify MCP servers (Storefront + Customer Account)
  type: MCPServer
  url: mcp/lordandtaylor-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lordandtaylor/well-known/lordandtaylor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lordandtaylor-well-known.yml
- group: auth
  href: https://artifacts.apis.io/lordandtaylor/authentication/lordandtaylor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lordandtaylor-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lordandtaylor/scopes/lordandtaylor-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lordandtaylor-scopes.yml
- group: other
  title: ''
  type: OpenIDConnect
  url: https://www.lordandtaylor.com/.well-known/openid-configuration
- group: design
  href: https://artifacts.apis.io/lordandtaylor/conformance/lordandtaylor-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lordandtaylor-conformance.yml
- group: auth
  href: https://artifacts.apis.io/lordandtaylor/security/lordandtaylor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lordandtaylor-domain-security.yml
- group: start
  title: ''
  type: Login
  url: https://account.lordandtaylor.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lordandtaylor.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lordandtaylor.com/policies/terms-of-service
- group: commercial
  href: https://artifacts.apis.io/lordandtaylor/terms/lordandtaylor-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lordandtaylor-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lordandtaylor/privacy/lordandtaylor-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lordandtaylor-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lordandtaylor/eligibility/lordandtaylor-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lordandtaylor-eligibility.yml
created: '2026-07-17'
description: 'Lord & Taylor is one of the oldest American department-store apparel and home-goods retail brands, now operating as a direct-to-consumer online store at lordandtaylor.com. The storefront runs on the Shopify commerce platform, so its public, agent-accessible API surface is the Shopify commerce stack: OAuth 2.0 / OpenID Connect customer authentication (issued via Shopify Customer Accounts) plus two hosted Model Context Protocol (MCP) servers — an unauthenticated Storefront MCP exposing product search, cart, product-detail and store-policy tools, and an OAuth-protected Customer Account MCP exposing order-status, return-request and store-credit tools. Surfaced into the API Evangelist network as a portfolio-lead stub and enriched from live discovery documents and MCP tool listings.'
image: https://www.lordandtaylor.com/cdn/shop/files/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.lordandtaylor.com.
  name: Lord & Taylor Shopify MCP servers (Storefront + Customer Account)
  slug: lord-taylor-shopify-mcp-servers-storefront-customer-account
modified: '2026-07-20'
name: Lord & Taylor
nav: Providers
network: true
overview: 'Lord & Taylor is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Apparel, and Shopping.


  Lord & Taylor''s developer surface includes authentication and 13 more developer resources.'
random_paper: 7
scopes:
- name: Lord & Taylor Scopes
  scope_count: 4
  slug: lordandtaylor-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 20.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.43
      facet: regulatory
      mean: 15.1
      score: 31.3
      weight: 0.15
    base: 17.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.42
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 20.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lordandtaylor/lordandtaylor-2026-08-07T171807.png
security:
- kind: authentication
  name: Lord & Taylor Authentication
  slug: lordandtaylor-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Lord & Taylor Domain Security
  slug: lordandtaylor-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: lordandtaylor
tags:
- Company
- Retail
- E-Commerce
- Apparel
- Shopping
- Department Store
- Agentic Commerce
- MCP
website: https://lordandtaylor.com
---
