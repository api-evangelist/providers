---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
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
- description: 'Read-only remote MCP server (streamable HTTP) that lets an AI client read the signed-in customer''s Paasa account: net worth, portfolios, holdings and watchlist. Access is granted through Paasa''s OAuth'
  name: Paasa MCP Server
  slug: paasa-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/paasa/rate-limits/paasa-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/paasa-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/paasa/plans/paasa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paasa-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/paasa/conventions/paasa-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paasa-conventions.yml
- group: auth
  href: https://artifacts.apis.io/paasa/authentication/paasa-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paasa-authentication.yml
- group: auth
  href: https://artifacts.apis.io/paasa/scopes/paasa-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/paasa-scopes.yml
- group: design
  href: https://artifacts.apis.io/paasa/conformance/paasa-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paasa-conformance.yml
- group: agent
  href: https://artifacts.apis.io/paasa/llms/paasa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paasa-llms.txt
- group: agent
  href: https://artifacts.apis.io/paasa/mcp/paasa-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/paasa-mcp.yml
- group: agent
  href: https://artifacts.apis.io/paasa/well-known/paasa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paasa-well-known.yml
- group: other
  href: https://artifacts.apis.io/paasa/hosts/paasa-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/paasa-hosts.yml
- group: build
  href: https://artifacts.apis.io/paasa/integrations/paasa-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/paasa-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/paasa/vendors/paasa-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/paasa-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://paasa.com/help-center/security
- group: auth
  href: https://artifacts.apis.io/paasa/security/paasa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paasa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paasa.com
- group: docs
  title: ''
  type: Documentation
  url: https://paasa.com/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://paasa.com/help-center/getting-started
- group: operate
  title: ''
  type: Support
  url: https://paasa.com/help-center
- group: company
  title: ''
  type: Blog
  url: https://paasa.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://paasa.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paasa.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://paasa.com/terms-of-service
- group: company
  title: ''
  type: Newsroom
  url: https://paasa.com/media
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://paasa.com/privacy-policy
created: '2026-12-23'
description: Paasa is a global investing platform for Indian residents, operated by Arc Spire Advisory Private Limited, a SEBI-registered Investment Adviser, and backed by Y Combinator. Customers fund accounts under the Liberalised Remittance Scheme and invest in US, UK, Japanese, Singapore, Irish/UCITS and Chinese stocks and ETFs, either self-directed (Access) or through advisor-managed portfolios (Apex), with assets custodied in their own name at Interactive Brokers. Paasa runs a read-only, OAuth-protected remote MCP server at https://mcp.paasa.com that lets AI agents such as Claude, ChatGPT, Cursor and Codex read a customer's net worth, portfolios, holdings and watchlist; it cannot place trades or move money.
image: https://paasa.com/favicon.ico
layout: provider
mcp_servers:
- description: Read-only MCP server that lets an AI client (Claude, ChatGPT, Cursor, Codex) read the signed-in customer's Paasa portfolio after OAuth consent. It cannot place trades or move money.
  name: Paasa MCP server
  slug: paasa-mcp-server
modified: '2026-12-23'
name: Paasa
nav: Providers
network: true
overview: 'Paasa is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Global Investing, Indian Residents, Stocks, and ETFs.


  Paasa''s developer surface includes authentication, documentation, getting-started guide, support, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: Paasa Plans Pricing
  plan_count: 2
  slug: paasa-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: Paasa Rate Limits
  slug: paasa-rate-limits
scopes:
- name: Paasa Scopes
  scope_count: 1
  slug: paasa-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.3
      facet: regulatory
      mean: 20.6
      score: 42.6
      weight: 0.15
    base: 29.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.29
  coverage:
    artifact_dirs: 14
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 76.7
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 42.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Paasa Authentication
  slug: paasa-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Paasa Domain Security
  slug: paasa-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: paasa
tags:
- Company
- Global Investing
- Indian Residents
- Stocks
- ETFs
- UCITS
- Brokerage
- Wealth Management
- MCP
- Fintech
website: https://paasa.com
---
