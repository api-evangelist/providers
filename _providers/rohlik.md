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
    mcp_server: verified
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Official hosted Model Context Protocol server for Rohlik online grocery. Search the catalog, manage a cart, discover recipes, track and repeat orders, manage shopping lists, and reach customer service
  name: Rohlik MCP Server
  slug: rohlik-mcp-server
artifact_total: 6
common:
- group: company
  title: ''
  type: Website
  url: http://rohlik.cz
- group: start
  title: ''
  type: DeveloperPortal
  url: https://rohlik.cz/mcp-docs
- group: docs
  title: ''
  type: Documentation
  url: https://rohlik.cz/mcp-docs
- group: agent
  href: https://artifacts.apis.io/rohlik/mcp/rohlik-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rohlik-mcp.yml
- group: auth
  href: https://artifacts.apis.io/rohlik/authentication/rohlik-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rohlik-authentication.yml
- group: auth
  href: https://artifacts.apis.io/rohlik/scopes/rohlik-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rohlik-scopes.yml
- group: design
  href: https://artifacts.apis.io/rohlik/conformance/rohlik-conformance.yml
  title: ''
  type: Conformance
  url: conformance/rohlik-conformance.yml
- group: design
  href: https://artifacts.apis.io/rohlik/conventions/rohlik-conventions.yml
  title: ''
  type: Conventions
  url: conventions/rohlik-conventions.yml
- group: design
  href: https://artifacts.apis.io/rohlik/lifecycle/rohlik-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/rohlik-lifecycle.yml
- group: operate
  title: ''
  type: Support
  url: https://www.rohlik.cz/stranka/kontakt
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.rohlik.cz/stranka/caste-dotazy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rohlik.cz/xtra
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rohlik.cz/stranka/vseobecne-obchodni-podminky
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rohlik.cz/stranka/zasady-zpracovani-osobnich-udaju
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rohlikgroup
- group: agent
  href: https://artifacts.apis.io/rohlik/well-known/rohlik-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rohlik-well-known.yml
- group: auth
  href: https://artifacts.apis.io/rohlik/well-known/rohlik-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rohlik-security.txt
- group: auth
  href: https://artifacts.apis.io/rohlik/security/rohlik-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rohlik-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/rohlik/security/rohlik-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/rohlik-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://www.rohlik.cz/.well-known/security.txt
- group: agent
  href: https://artifacts.apis.io/rohlik/llms/rohlik-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rohlik-llms.txt
- group: other
  href: https://artifacts.apis.io/rohlik/eligibility/rohlik-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rohlik-eligibility.yml
created: '2026-07-17'
description: Rohlik (Rohlik Group) is a European online grocery service founded in 2014 by Tomáš Čupr and headquartered in Prague, Czechia. It operates fast, same-day and sub-hour grocery delivery across several markets under local brands — rohlik.cz in Czechia, Knuspr in Germany, Gurkerl in Austria, Kifli in Hungary, and Rohlik in Romania — combining an owned fulfillment/logistics stack with a wide fresh and private-label assortment. On the developer side, Rohlik runs an official hosted Model Context Protocol (MCP) server that lets AI assistants search the catalog, build and manage a cart, discover recipes, track and repeat orders, and manage shopping lists on behalf of a signed-in customer, secured with OAuth 2.0 / OpenID Connect via identity.rohlik.cz. Rohlik is backed by Index Ventures and Partech.
image: https://cdn.rohlik.cz/images/company/rohlik-logo.svg
layout: provider
mcp_servers:
- description: Official hosted Model Context Protocol server for the Rohlik online grocery service. Lets an MCP client search the Rohlik catalog, build and manage a cart, discover recipes, review and repeat past ord
  name: Rohlik MCP Server
  slug: rohlik
modified: '2026-07-21'
name: Rohlik
nav: Providers
network: true
overview: 'Rohlik is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Grocery, E-Commerce, and Delivery.


  Rohlik''s developer surface includes documentation, authentication, support, pricing, and 18 more developer resources.'
random_paper: 9
scopes:
- name: Rohlik Scopes
  scope_count: 3
  slug: rohlik-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    base: 23.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.37
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  previous_composite: 27.4
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rohlik/rohlik-2026-09-02T154054.png
security:
- kind: authentication
  name: Rohlik Authentication
  slug: rohlik-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Rohlik Domain Security
  slug: rohlik-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Rohlik Vulnerability Disclosure
  slug: rohlik-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: rohlik
tags:
- Company
- Retail
- Grocery
- E-Commerce
- Delivery
- Logistics
- MCP
- OAuth
- Europe
- Authentication
website: http://rohlik.cz
---
