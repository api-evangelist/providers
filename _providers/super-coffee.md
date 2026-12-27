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
    idempotency: documented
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
  score: 24.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Universal Commerce Protocol (UCP) shopping service that Super Coffee's storefront implements over MCP transport. An anonymous tools/list returns 13 tools covering catalog search and lookup, produc
  name: Super Coffee UCP Commerce MCP
  slug: super-coffee-ucp-mcp
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/super-coffee/security/super-coffee-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/super-coffee-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.drinksupercoffee.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.drinksupercoffee.com/agents.md
- group: operate
  title: ''
  type: Support
  url: https://help.drinksupercoffee.com/
- group: company
  title: ''
  type: Blog
  url: https://www.drinksupercoffee.com/blogs/news
- group: commercial
  title: ''
  type: Pricing
  url: https://www.drinksupercoffee.com/collections/all
- group: start
  title: ''
  type: SignUp
  url: https://www.drinksupercoffee.com/account/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.drinksupercoffee.com/policies/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.drinksupercoffee.com/policies/privacy-policy
- group: agent
  href: https://artifacts.apis.io/super-coffee/llms/super-coffee-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/super-coffee-llms.txt
- group: agent
  href: https://artifacts.apis.io/super-coffee/mcp/super-coffee-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/super-coffee-mcp.yml
- group: agent
  href: https://artifacts.apis.io/super-coffee/well-known/super-coffee-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/super-coffee-well-known.yml
- group: auth
  href: https://artifacts.apis.io/super-coffee/authentication/super-coffee-authentication.yml
  title: ''
  type: Authentication
  url: authentication/super-coffee-authentication.yml
- group: auth
  href: https://artifacts.apis.io/super-coffee/scopes/super-coffee-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/super-coffee-scopes.yml
- group: design
  href: https://artifacts.apis.io/super-coffee/conformance/super-coffee-conformance.yml
  title: ''
  type: Conformance
  url: conformance/super-coffee-conformance.yml
- group: design
  href: https://artifacts.apis.io/super-coffee/conventions/super-coffee-conventions.yml
  title: ''
  type: Conventions
  url: conventions/super-coffee-conventions.yml
- group: design
  href: https://artifacts.apis.io/super-coffee/conventions/super-coffee-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/super-coffee-conventions.yml
- group: design
  href: https://artifacts.apis.io/super-coffee/lifecycle/super-coffee-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/super-coffee-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/super-coffee/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/super-coffee/terms/super-coffee-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/super-coffee-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/super-coffee/privacy/super-coffee-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/super-coffee-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/super-coffee/eligibility/super-coffee-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/super-coffee-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/super-coffee/ai-preferences/super-coffee-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/super-coffee-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/super-coffee/data-license/super-coffee-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/super-coffee-data-license.yml
created: '2026-08-05'
description: 'Super Coffee is the ready-to-drink coffee brand operated by Kitu Life, Inc., founded in 2015 by brothers Jordan, Jake and Jim DeCicco and distributed across tens of thousands of US retail locations alongside a direct-to-consumer online store at drinksupercoffee.com. The company is not a software vendor and publishes no developer program, but its Shopify-hosted storefront exposes a real, anonymous, machine-readable agent commerce surface: an /llms.txt and /agents.md agent instruction set, a Universal Commerce Protocol (UCP) merchant profile at /.well-known/ucp, a live MCP endpoint at /api/ucp/mcp serving 13 catalog, cart, checkout and order tools with full JSON Schema inputs, and OAuth 2.0 / OpenID Connect discovery documents for Shopify customer accounts. Checkout is explicitly gated on contemporaneous human approval.'
image: https://www.drinksupercoffee.com/cdn/shop/files/super_coffee_logo_49f6a156-94a1-46e2-9440-f09c07a4bf74.jpg?v=1623443564&width=2048
layout: provider
mcp_servers:
- description: Remote MCP server at www.drinksupercoffee.com over HTTP; 13 tools listed.
  name: Super Coffee MCP Server
  slug: super-coffee-ucp
modified: '2026-08-05'
name: Super Coffee
nav: Providers
network: true
overview: 'Super Coffee is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food and Beverage, Consumer Packaged Goods, Retail, and E-Commerce.


  Super Coffee''s developer surface includes documentation, support, engineering blog, pricing, signup flow, authentication, and 18 more developer resources.'
random_paper: 20
scopes:
- name: Super Coffee Scopes
  scope_count: 4
  slug: super-coffee-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 25.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.46
  coverage:
    artifact_dirs: 20
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 27.5
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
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
screenshot: https://apis.io/screenshots/super-coffee/super-coffee-2026-09-02T161200.png
security:
- kind: authentication
  name: Super Coffee Authentication
  slug: super-coffee-authentication
  summary_line: oauth2/openIdConnect/none · 3 schemes
- kind: domain-security
  name: Super Coffee Domain Security
  slug: super-coffee-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Buy Super Coffee products as an agent via UCP/MCP
  slug: super-coffee-agentic-purchase
  url: https://artifacts.apis.io/super-coffee/skills/super-coffee-agentic-purchase.md
- name: Read the Super Coffee catalog without transacting
  slug: super-coffee-catalog-research
  url: https://artifacts.apis.io/super-coffee/skills/super-coffee-catalog-research.md
slug: super-coffee
tags:
- Company
- Food and Beverage
- Consumer Packaged Goods
- Retail
- E-Commerce
- Agentic Commerce
- Universal Commerce Protocol
- MCP
- Shopify
website: https://www.drinksupercoffee.com/
---
