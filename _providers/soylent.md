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
- description: 'Agent-facing commerce surface for the Soylent storefront implementing the Universal Commerce Protocol over MCP: catalog search, cart, checkout, and fulfillment with a buyer-approval invariant on payme'
  name: Soylent Agent Commerce (UCP / MCP)
  slug: soylent-agent-commerce-ucp-mcp
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/soylent/mcp/soylent-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/soylent-mcp.yml
- group: agent
  href: https://artifacts.apis.io/soylent/llms/soylent-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soylent-llms.txt
- group: agent
  href: https://artifacts.apis.io/soylent/well-known/soylent-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/soylent-well-known.yml
- group: auth
  href: https://artifacts.apis.io/soylent/authentication/soylent-authentication.yml
  title: ''
  type: Authentication
  url: authentication/soylent-authentication.yml
- group: auth
  href: https://artifacts.apis.io/soylent/scopes/soylent-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/soylent-scopes.yml
- group: design
  href: https://artifacts.apis.io/soylent/conformance/soylent-conformance.yml
  title: ''
  type: Conformance
  url: conformance/soylent-conformance.yml
- group: design
  href: https://artifacts.apis.io/soylent/conventions/soylent-conventions.yml
  title: ''
  type: Conventions
  url: conventions/soylent-conventions.yml
- group: auth
  href: https://artifacts.apis.io/soylent/security/soylent-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soylent-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://ucp.dev/2026-04-08/specification/overview/
- group: company
  title: ''
  type: Blog
  url: https://soylent.com/blogs/news
- group: operate
  title: ''
  type: Support
  url: https://soylent.com/pages/contact
- group: start
  title: ''
  type: SignUp
  url: https://soylent.com/account/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soylent.com/policies/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://soylent.com/policies/terms-of-service
- group: company
  title: ''
  type: Website
  url: https://soylent.com
created: '2026-07-17'
description: 'Soylent is a nutrition company known for its plant-based, complete-nutrition meal-replacement drinks, powders, and bars, sold direct-to-consumer through its Shopify-powered online store at soylent.com. It reached the API Evangelist network as a portfolio company of a16z and GV. Soylent publishes no traditional developer program, but its storefront is agent-native: it implements the Universal Commerce Protocol (UCP) with a live MCP endpoint for agent-driven catalog search, cart, and buyer-approved checkout; publishes /llms.txt and /agents.md agent instructions; and exposes Shopify Customer Account OAuth 2.0 / OpenID Connect authentication with a discoverable authorization server. This profile captures that agent-commerce and authentication surface.'
image: https://soylent.com/cdn/shop/files/soylent_logo-01.png
layout: provider
mcp_servers:
- description: Remote MCP server at soylent.com over HTTP; 5 tools listed.
  name: Soylent MCP Server
  slug: soylent
modified: '2026-07-21'
name: Soylent
nav: Providers
network: true
overview: 'Soylent is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Nutrition, Food and Beverage, and Meal Replacement.


  Soylent''s developer surface includes authentication, documentation, engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 22
scopes:
- name: Soylent Scopes
  scope_count: 4
  slug: soylent-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 20.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.9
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
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 22.9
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
screenshot: https://apis.io/screenshots/soylent/soylent-2026-09-02T160303.png
security:
- kind: authentication
  name: Soylent Authentication
  slug: soylent-authentication
  summary_line: oauth2/openIdConnect · 1 scheme
- kind: domain-security
  name: Soylent Domain Security
  slug: soylent-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: soylent
tags:
- Company
- Consumer
- Nutrition
- Food and Beverage
- Meal Replacement
- E-Commerce
- Retail
- Direct to Consumer
- Agentic Commerce
- Universal Commerce Protocol
- Shopify
- MCP
website: https://soylent.com
---
