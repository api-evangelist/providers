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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote Model Context Protocol server that lets an AI assistant read a user's Astor accounts, holdings, activity, research and updates, ask Astor questions, and create or update manually tracked accoun
  name: Astor MCP Server
  slug: astor-mcp
- description: 'Unauthenticated JSON and Markdown renderings of Astor''s free investing tools and research pages: SEC registration lookup, ETF overlap checker, portfolio diversification checker, rebalancing calculator'
  name: Astor Research and Tools Data
  slug: astor-tools-data
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/astor/rate-limits/astor-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/astor-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/astor/plans/astor-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/astor-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/astor/conventions/astor-conventions.yml
  title: ''
  type: Conventions
  url: conventions/astor-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.astor.app/
- group: auth
  href: https://artifacts.apis.io/astor/security/astor-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/astor-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://trust.astor.app/?tab=vulnerabilityDisclosure
- group: auth
  href: https://artifacts.apis.io/astor/security/astor-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/astor-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/astor/authentication/astor-authentication.yml
  title: ''
  type: Authentication
  url: authentication/astor-authentication.yml
- group: auth
  href: https://artifacts.apis.io/astor/scopes/astor-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/astor-scopes.yml
- group: design
  href: https://artifacts.apis.io/astor/errors/astor-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/astor-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/astor/llms/astor-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/astor-llms.txt
- group: agent
  href: https://artifacts.apis.io/astor/mcp/astor-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/astor-mcp.yml
- group: agent
  href: https://artifacts.apis.io/astor/well-known/astor-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/astor-well-known.yml
- group: other
  href: https://artifacts.apis.io/astor/hosts/astor-hosts.yml
  title: ''
  type: Hosts
  url: hosts/astor-hosts.yml
- group: build
  href: https://artifacts.apis.io/astor/integrations/astor-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/astor-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/astor/vendors/astor-vendors.yml
  title: ''
  type: Vendors
  url: vendors/astor-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.astor.app/
- group: auth
  href: https://artifacts.apis.io/astor/security/astor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/astor-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.astor.app/blog
- group: docs
  title: ''
  type: Documentation
  url: https://www.astor.app/docs/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://www.astor.app/pricing
- group: start
  title: ''
  type: SignUp
  url: https://dashboard.astor.app/signup
- group: start
  title: ''
  type: Login
  url: https://dashboard.astor.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.astor.app/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.astor.app/legal/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.astor.app/contact
created: '2026-12-09'
description: 'Astor (Gaus, Inc. DBA Astor, an SEC-registered investment adviser, CRD #338424) is a Y Combinator-backed personal investing agent on iPhone and in iMessage. It connects to the brokerage, retirement and crypto accounts people already hold (through Plaid), watches the market for what matters to their holdings, and texts what happened and why. Developers and AI assistants reach it through a remote, OAuth-protected MCP server at mcp.astor.app, and the website publishes free research and calculator tools as Markdown and JSON.'
image: https://www.astor.app/og/astor.jpg
layout: provider
mcp_servers:
- description: Astor's official remote MCP server. It lets an AI assistant see the user's Astor portfolio, ask Astor questions, and update manually tracked accounts, with the user's permission. It cannot place trade
  name: Astor MCP Server
  slug: astor-mcp-server
modified: '2026-12-09'
name: Astor
nav: Providers
network: true
overview: 'Astor is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Investing, Personal Finance, Wealth Management, and AI Agents.


  Astor''s developer surface includes authentication, engineering blog, documentation, pricing, signup flow, support, and 20 more developer resources.'
plans:
- name: Astor Plans Pricing
  plan_count: 3
  slug: astor-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 2
  name: Astor Rate Limits
  slug: astor-rate-limits
scopes:
- name: Astor Scopes
  scope_count: 4
  slug: astor-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 35.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    base: 31.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.46
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 28.6
  previous_composite: 35.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Astor Authentication
  slug: astor-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Astor Domain Security
  slug: astor-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Astor Vulnerability Disclosure
  slug: astor-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Astor Trust Center
  slug: astor-trust-center
  summary_line: SOC 2 Type 2
slug: astor
tags:
- Company
- Investing
- Personal Finance
- Wealth Management
- AI Agents
- MCP
- Portfolio Analytics
- Fintech
website: https://www.astor.app/
---
