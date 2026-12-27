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
- description: 'Agent-driven commerce surface for the TO THE MARKET store, implementing the Universal Commerce Protocol over a hosted MCP endpoint. Agents can search the catalog, create carts, and run buyer-approved '
  name: TO THE MARKET Agent Commerce (UCP / MCP)
  slug: to-the-market-agent-commerce-ucp-mcp
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/to-the-market/mcp/to-the-market-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/to-the-market-mcp.yml
- group: agent
  href: https://artifacts.apis.io/to-the-market/well-known/to-the-market-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/to-the-market-well-known.yml
- group: agent
  href: https://artifacts.apis.io/to-the-market/llms/to-the-market-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/to-the-market-llms.txt
- group: auth
  href: https://artifacts.apis.io/to-the-market/authentication/to-the-market-authentication.yml
  title: ''
  type: Authentication
  url: authentication/to-the-market-authentication.yml
- group: auth
  href: https://artifacts.apis.io/to-the-market/scopes/to-the-market-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/to-the-market-scopes.yml
- group: design
  href: https://artifacts.apis.io/to-the-market/conventions/to-the-market-conventions.yml
  title: ''
  type: Conventions
  url: conventions/to-the-market-conventions.yml
- group: design
  href: https://artifacts.apis.io/to-the-market/conformance/to-the-market-conformance.yml
  title: ''
  type: Conformance
  url: conformance/to-the-market-conformance.yml
- group: auth
  href: https://artifacts.apis.io/to-the-market/security/to-the-market-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/to-the-market-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tothemarket.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tothemarket.com/policies/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://tothemarket.com/pages/wholesale-account-sign-up
- group: start
  title: ''
  type: Login
  url: https://tothemarket.com/account/login
- group: operate
  title: ''
  type: Support
  url: https://tothemarket.com/pages/contact-us
- group: company
  title: ''
  type: Website
  url: https://tothemarket.com/
- group: commercial
  href: https://artifacts.apis.io/to-the-market/terms/to-the-market-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/to-the-market-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/to-the-market/privacy/to-the-market-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/to-the-market-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/to-the-market/eligibility/to-the-market-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/to-the-market-eligibility.yml
created: '2026-07-17'
description: 'TO THE MARKET is a mission-driven commerce company that combines TRACERA supply-chain software with a curated catalog of "Global Good" sustainable, ethically sourced products, delivering verified impact, compliance, and transparency to buyers and enterprise sourcing teams. Its Shopify-powered storefront at tothemarket.com exposes a native agent-commerce surface: a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp and a hosted Model Context Protocol (MCP) endpoint, letting AI shopping agents discover the catalog, build carts, and run buyer-approved checkout. Buyer and customer actions authenticate through the Shopify Customer Account API over OAuth2/OpenID Connect.'
image: https://tothemarket.com/cdn/shop/files/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at tothemarket.com over HTTP; 5 tools listed.
  name: TO THE MARKET MCP Server
  slug: to-the-market-ucp
modified: '2026-07-21'
name: TO THE MARKET
nav: Providers
network: true
overview: 'TO THE MARKET is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commerce, E-Commerce, Sustainability, and Supply Chain.


  TO THE MARKET''s developer surface includes authentication, signup flow, support, and 14 more developer resources.'
random_paper: 2
scopes:
- name: TO THE MARKET Scopes
  scope_count: 4
  slug: to-the-market-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 20.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.7
  coverage:
    artifact_dirs: 14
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
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 22.7
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/to-the-market/to-the-market-2026-09-02T163835.png
security:
- kind: authentication
  name: TO THE MARKET Authentication
  slug: to-the-market-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: TO THE MARKET Domain Security
  slug: to-the-market-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: to-the-market
tags:
- Company
- Commerce
- E-Commerce
- Sustainability
- Supply Chain
- Agentic Commerce
- Shopify
- MCP
website: https://tothemarket.com/
---
