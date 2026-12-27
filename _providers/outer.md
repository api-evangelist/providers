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
    agent_skills: documented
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
  score: 22.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Universal Commerce Protocol shopping service Outer's storefront exposes over MCP, advertised in the merchant profile at https://liveouter.com/.well-known/ucp. It carries the dev.ucp.shopping servi
  name: Outer UCP Shopping (MCP)
  slug: ucp-shopping
artifact_total: 5
common:
- group: company
  title: ''
  type: Website
  url: https://liveouter.com/
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/outer_stock/
- group: company
  title: ''
  type: Blog
  url: https://liveouter.com/blogs/outdoor-furniture
- group: operate
  title: ''
  type: Support
  url: https://liveouter.com/pages/helpful-faqs
- group: start
  title: ''
  type: SignUp
  url: https://liveouter.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://liveouter.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://liveouter.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/outer/llms/outer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/outer-llms.txt
- group: agent
  href: https://artifacts.apis.io/outer/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/outer/mcp/outer-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/outer-mcp.yml
- group: agent
  href: https://artifacts.apis.io/outer/well-known/outer-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/outer-well-known.yml
- group: auth
  href: https://artifacts.apis.io/outer/authentication/outer-authentication.yml
  title: ''
  type: Authentication
  url: authentication/outer-authentication.yml
- group: auth
  href: https://artifacts.apis.io/outer/scopes/outer-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/outer-scopes.yml
- group: design
  href: https://artifacts.apis.io/outer/conventions/outer-conventions.yml
  title: ''
  type: Conventions
  url: conventions/outer-conventions.yml
- group: design
  href: https://artifacts.apis.io/outer/conformance/outer-conformance.yml
  title: ''
  type: Conformance
  url: conformance/outer-conformance.yml
- group: design
  href: https://artifacts.apis.io/outer/lifecycle/outer-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/outer-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/outer/security/outer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/outer-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/outer/terms/outer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/outer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/outer/privacy/outer-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/outer-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/outer/eligibility/outer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/outer-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/outer/data-license/outer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/outer-data-license.yml
created: '2026-08-04'
description: 'Outer is a direct-to-consumer outdoor furniture brand founded in 2017 by Jiake Liu and Terry Lin and headquartered in Santa Monica, California, known for its OuterShell built-in cushion cover, OuterWeave wicker and OuterCloud cushions, and for the Neighborhood Showroom program that turns customer backyards into showrooms. Outer publishes no traditional developer program and no OpenAPI, but its Shopify-hosted storefront at liveouter.com serves a real machine-readable agent surface: an /llms.txt and /agents.md agent instruction document, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp advertising catalog search, cart, checkout, fulfillment, discount and order capabilities, a UCP MCP endpoint at /api/ucp/mcp, and OAuth 2.0 / OpenID Connect discovery documents for the Shopify Customer Account API.'
image: https://liveouter.com/cdn/shop/files/outer-hero-banner-aluminum_513ea457-357e-47e1-9e01-8e84b8b4fd29.png?v=1769763708&width=2048
layout: provider
mcp_servers:
- description: Remote MCP server at liveouter.com over HTTP; 5 tools listed.
  name: Outer MCP Server
  slug: outer-ucp-shopping
modified: '2026-08-04'
name: Outer
nav: Providers
network: true
overview: 'Outer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Consumer Goods, and Furniture.


  Outer''s developer surface includes engineering blog, support, signup flow, authentication, and 17 more developer resources.'
random_paper: 39
scopes:
- name: Outer Scopes
  scope_count: 4
  slug: outer-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 22.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.98
  coverage:
    artifact_dirs: 19
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 25.0
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: first-party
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
screenshot: https://apis.io/screenshots/outer/outer-2026-08-07T191054.png
security:
- kind: authentication
  name: Outer Authentication
  slug: outer-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Outer Domain Security
  slug: outer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: outer
tags:
- Company
- Retail
- E-Commerce
- Consumer Goods
- Furniture
- Homes
- Direct to Consumer
- Agentic Commerce
- Shopify
- Universal Commerce Protocol
website: https://liveouter.com/
---
