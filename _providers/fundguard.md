---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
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
api_count: 1
apis:
- description: A Model Context Protocol server served from FundGuard's own corporate web host via the WordPress MCP adapter, advertised through RFC 8414 OAuth authorization-server metadata and RFC 9728 protected-res
  name: FundGuard Website MCP Server
  slug: fundguard-website-mcp-server
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/fundguard/security/fundguard-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fundguard-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fundguard.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.fundguard.com/product/
- group: operate
  title: ''
  type: Support
  url: https://www.fundguard.com/contact-us/
- group: operate
  title: ''
  type: HelpCenter
  url: https://kb.fundguard.com/knowledge
- group: company
  title: ''
  type: Blog
  url: https://www.fundguard.com/news/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.fundguard.com/feed/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FundGuard
- group: start
  title: ''
  type: SignUp
  url: https://www.fundguard.com/request-a-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fundguard.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fundguard.com/privacy/
- group: other
  title: ''
  type: CookiePolicy
  url: https://www.fundguard.com/cookie-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://www.fundguard.com/digital-operational-resilience-act/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/fundguard/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/FundGuard
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@FundGuardInsights
- group: company
  title: ''
  type: Careers
  url: https://www.fundguard.com/careers/
- group: other
  title: ''
  type: MediaKit
  url: https://www.fundguard.com/media-kit/
- group: agent
  href: https://artifacts.apis.io/fundguard/well-known/fundguard-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fundguard-well-known.yml
- group: agent
  href: https://artifacts.apis.io/fundguard/mcp/fundguard-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/fundguard-mcp.yml
- group: auth
  href: https://artifacts.apis.io/fundguard/authentication/fundguard-authentication.yml
  title: ''
  type: Authentication
  url: authentication/fundguard-authentication.yml
- group: auth
  href: https://artifacts.apis.io/fundguard/scopes/fundguard-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/fundguard-scopes.yml
- group: design
  href: https://artifacts.apis.io/fundguard/conformance/fundguard-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fundguard-conformance.yml
- group: design
  href: https://artifacts.apis.io/fundguard/lifecycle/fundguard-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/fundguard-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/fundguard/llms/fundguard-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fundguard-llms.txt
created: '2026-08-01'
description: FundGuard is an AI-powered, cloud-native investment accounting operating system for asset managers, asset owners, custodian banks and fund administrators. A single real-time accounting engine acts as the core system of record across Fund Accounting/ABOR, Investment Accounting/IBOR and Private Markets portfolio accounting, supporting mutual funds, ETFs, hedge funds, insurance products and pension funds with multi-book views (ABOR, IBOR, GAAP, tax, performance, currency and custom), shadow and contingent NAV, reconciliation, Report Studio and AI-driven anomaly detection with suggested resolutions. Founded 2018, headquartered in New York with offices in Dedham MA, Tel Aviv and London; backed by Citi, State Street, Key1 Capital, Blumberg Capital, Euclidean Capital, Hamilton Lane, LionBird and Team8, and running on AWS and Microsoft Azure. The platform is marketed as API-first for front- and middle-office integration with portfolio management systems, custodians, administrators and
  data providers, but as of this pass FundGuard publishes no public developer portal, API reference or machine-readable API contract — the customer knowledge base at kb.fundguard.com is behind a login and the product runs on per-tenant hosts.
image: https://www.fundguard.com/wp-content/uploads/2020/08/fundguard-logo-cropped.svg
layout: provider
mcp_servers:
- description: Remote MCP server at www.fundguard.com over HTTP.
  name: FundGuard MCP Server
  slug: fundguard
modified: '2026-08-01'
name: FundGuard
nav: Providers
network: true
overview: 'FundGuard is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Investment Accounting, Fund Accounting, ibor, Abor, and NAV.


  FundGuard''s developer surface includes documentation, support, engineering blog, signup flow, YouTube channel, authentication, and 19 more developer resources.'
random_paper: 0
scopes:
- name: FundGuard Scopes
  scope_count: 1
  slug: fundguard-scopes
  summary_line: 1 scope · authorizationCode
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 15.1
      score: 32.4
      weight: 0.15
    base: 22.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.28
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 25.3
  provenance:
    conformance: first-party
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fundguard/fundguard-2026-08-07T165522.png
security:
- kind: authentication
  name: FundGuard Authentication
  slug: fundguard-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: FundGuard Domain Security
  slug: fundguard-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fundguard
tags:
- Investment Accounting
- Fund Accounting
- ibor
- Abor
- NAV
- Asset Management
- Portfolio Accounting
- Private Markets
- Financial Services
- Fintech
- Software-as-a-Service
- Artificial Intelligence
- MCP
website: https://www.fundguard.com/
---
