---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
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
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server that connects a trii investment account to an AI assistant. After the customer signs in to trii and grants scopes, the assistant can query cash, stock and fund bal
  name: trii MCP Server
  slug: trii-mcp-server
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/trii/mcp/trii-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trii-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/trii/plans/trii-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/trii-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/trii/conventions/trii-conventions.yml
  title: ''
  type: Conventions
  url: conventions/trii-conventions.yml
- group: auth
  href: https://artifacts.apis.io/trii/authentication/trii-authentication.yml
  title: ''
  type: Authentication
  url: authentication/trii-authentication.yml
- group: auth
  href: https://artifacts.apis.io/trii/scopes/trii-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/trii-scopes.yml
- group: design
  href: https://artifacts.apis.io/trii/conformance/trii-conformance.yml
  title: ''
  type: Conformance
  url: conformance/trii-conformance.yml
- group: agent
  href: https://artifacts.apis.io/trii/well-known/trii-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trii-well-known.yml
- group: other
  href: https://artifacts.apis.io/trii/hosts/trii-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/trii-hosts.yml
- group: build
  href: https://artifacts.apis.io/trii/integrations/trii-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/trii-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/trii/vendors/trii-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/trii-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://trii.co/static/docs/codigo_de_buen_gobierno_V3.pdf?v=5f19b76183ce
- group: company
  title: ''
  type: Website
  url: https://trii.co
- group: auth
  href: https://artifacts.apis.io/trii/security/trii-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trii-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://trii.co/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trii.co/politica-de-privacidad
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trii.co/terms
- group: operate
  title: ''
  type: Support
  url: https://trii.co/contact
- group: operate
  title: ''
  type: HelpCenter
  url: https://trii.co/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://trii.co/triipro
- group: start
  title: ''
  type: Login
  url: https://web.trii.co/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/somostrii/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/somostrii
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/c/SomosTrii
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://trii.co/politica-de-privacidad
created: '2026-12-24'
description: trii is a Colombian fintech, backed by Y Combinator and Grupo Bancolombia, whose mobile app lets retail investors buy and sell Colombian and US stocks and ETFs, invest in collective investment funds and open CDTs, operating in Colombia, Chile and Peru with products provided in alliance with the broker Acciones & Valores S.A. SCB. Its developer-facing surface is a remote MCP server at mcp.trii.ws that lets Claude, ChatGPT, Gemini or any MCP client read a customer's balances, portfolio, returns, movements and market prices and simulate, place or cancel stock orders, authorized per customer through OAuth 2.0 with granular scopes.
image: https://trii.co/static/images/deposita-y-retira.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.trii.ws over streamable HTTP requiring OAuth.
  name: trii MCP Server
  slug: trii-mcp-server
modified: '2026-12-24'
name: trii
nav: Providers
network: true
overview: 'trii is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Investing, Brokerage, and Stocks.


  trii''s developer surface includes authentication, documentation, engineering blog, support, pricing, YouTube channel, and 18 more developer resources.'
plans:
- name: trii Plans Pricing
  plan_count: 2
  slug: trii-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: trii Rate Limits
  slug: trii-rate-limits
scopes:
- name: trii Scopes
  scope_count: 8
  slug: trii-scopes
  summary_line: 8 scopes
score:
  band: thin
  composite: 27.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.2
      facet: regulatory
      mean: 20.6
      score: 35.3
      weight: 0.15
    base: 25.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.44
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 68.3
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 35.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: trii Authentication
  slug: trii-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: trii Domain Security
  slug: trii-domain-security
  summary_line: TLSv1.3 · DMARC
slug: trii
tags:
- Company
- Fintech
- Investing
- Brokerage
- Stocks
- MCP
- OAuth
- Colombia
website: https://trii.co
---
