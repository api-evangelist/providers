---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Plain HTTPS + JSON API behind cvforge apps, serving options chains, screener, SQL queries, historical bars and FMP fundamentals data; authenticated with a cv_live_ data API key sent as a Bearer token.
  name: cvforge Data API
  slug: cvforge-data-api
- description: 'Streamable HTTP MCP server (JSON-RPC 2.0, one POST per request, protocol version 2024-11-05) on the cvforge data backend, exposing 8 documented tools such as get_chain and screen; requires a cv_live_ '
  name: cvforge MCP Server
  slug: cvforge-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/convexvalue-com/rate-limits/convexvalue-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/convexvalue-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/convexvalue-com/plans/convexvalue-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/convexvalue-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/convexvalue-com/conventions/convexvalue-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/convexvalue-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/convexvalue-com/authentication/convexvalue-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/convexvalue-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/convexvalue-com/errors/convexvalue-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/convexvalue-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/convexvalue-com/conformance/convexvalue-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/convexvalue-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/convexvalue-com/llms/convexvalue-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/convexvalue-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/convexvalue-com/mcp/convexvalue-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/convexvalue-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/convexvalue-com/hosts/convexvalue-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/convexvalue-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/convexvalue-com/integrations/convexvalue-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/convexvalue-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/convexvalue-com/vendors/convexvalue-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/convexvalue-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/convexvalue-com/packages/convexvalue-com-packages.yml
  title: ''
  type: SDKs
  url: packages/convexvalue-com-packages.yml
- group: build
  href: https://artifacts.apis.io/convexvalue-com/packages/convexvalue-com-packages.yml
  title: ''
  type: Packages
  url: packages/convexvalue-com-packages.yml
- group: other
  title: ''
  type: Leadership
  url: https://convexvalue.com/earnings/TEAM
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.convexvalue.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/convexvalue
- group: auth
  href: https://artifacts.apis.io/convexvalue-com/security/convexvalue-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/convexvalue-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://convexvalue.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cvforge.convexvalue.com/docs
- group: docs
  title: ConvexValue Terminal docs
  type: Documentation
  url: https://convexvalue.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://cvforge.convexvalue.com/docs/api
- group: start
  title: ''
  type: GettingStarted
  url: https://cvforge.convexvalue.com/docs/getting-started
- group: start
  title: ConvexValue Terminal getting started
  type: GettingStarted
  url: https://convexvalue.com/docs/start
- group: commercial
  title: ''
  type: Pricing
  url: https://cvforge.convexvalue.com/pricing
- group: start
  title: ''
  type: Login
  url: https://convexvalue.com/login
- group: operate
  title: ''
  type: Support
  url: https://convexvalue.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://cvforge.convexvalue.com/docs/faq
- group: commercial
  title: ''
  type: TermsOfService
  url: https://convexvalue.com/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cvforge.convexvalue.com/privacy
- group: other
  title: ''
  type: X
  url: https://x.com/ConvexValue
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@convexvalue
- group: commercial
  href: https://artifacts.apis.io/convexvalue-com/terms/convexvalue-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/convexvalue-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/convexvalue-com/privacy/convexvalue-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/convexvalue-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/convexvalue-com/eligibility/convexvalue-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/convexvalue-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/convexvalue-com/data-license/convexvalue-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/convexvalue-com-data-license.yml
created: '2026-11-04'
description: ConvexValue (operated by ADOM Inc., per its Terms of Service) builds market and options analytics software. Its ConvexValue Terminal is a desktop app for macOS, Windows and Linux with live split-pane dashboards for options flow, volatility, implied probabilities and SPX hedging across 5,000+ stocks ($99.99/month). Its cvforge product gives AI coding agents live market data through a documented HTTPS + JSON data API (Bearer cv_live_ API keys) and a Streamable HTTP MCP server, with Free, Go and Research plans.
image: https://convexvalue.com/site-assets/og.png
layout: provider
mcp_servers:
- description: 'Official remote MCP server on ConvexValue''s cvforge data backend. Streamable HTTP (JSON-RPC 2.0, one POST per request, no sessions, no SSE), protocol version 2024-11-05, authenticated with a cv_live_ '
  name: cvforge MCP Server
  slug: cvforge-mcp-server
modified: '2026-11-04'
name: ConvexValue
nav: Providers
network: true
overview: 'ConvexValue is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Data, Options Analytics, Market Data, and Stocks.


  ConvexValue''s developer surface includes authentication, documentation, API reference, getting-started guide, pricing, support, FAQ, and 28 more developer resources.'
plans:
- name: ConvexValue Plans Pricing
  plan_count: 3
  slug: convexvalue-com-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 3
  name: ConvexValue Rate Limits
  slug: convexvalue-com-rate-limits
score:
  band: developing
  composite: 41.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.13
      facet: regulatory
      mean: 20.6
      score: 21.5
      weight: 0.15
    base: 41.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.32
  coverage:
    artifact_dirs: 20
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 60.5
    discoverability: 76.7
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 21.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ConvexValue Authentication
  slug: convexvalue-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: ConvexValue Domain Security
  slug: convexvalue-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: convexvalue-com
tags:
- Company
- Financial Data
- Options Analytics
- Market Data
- Stocks
- Trading
- MCP
- Artificial Intelligence
website: https://convexvalue.com/
---
