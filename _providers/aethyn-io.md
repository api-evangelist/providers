---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 12.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Forward proxy gateway for the Premium and Elite residential pools. Clients authenticate with HTTP proxy Basic auth (Proxy-Authorization) and pass targeting directives (country, city, ISP/ASN, session,
  name: Aethyn Residential Proxy Gateway
  slug: aethyn-residential-proxy-gateway
- description: Local Model Context Protocol server over stdio, installed with npx -y aethyn-browser-mcp, that launches a Playwright Chromium whose traffic exits through an Aethyn residential proxy. The agent chooses
  name: Aethyn Browser MCP
  slug: aethyn-browser-mcp
artifact_total: 7
common:
- group: operate
  title: ''
  type: Support
  url: https://support.aethyn.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.aethyn.io/
- group: operate
  href: https://artifacts.apis.io/aethyn-io/rate-limits/aethyn-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aethyn-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aethyn-io/plans/aethyn-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aethyn-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aethyn-io/conventions/aethyn-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aethyn-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aethyn-io/authentication/aethyn-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aethyn-io-authentication.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://aethyn-residential-network.instatus.com
- group: design
  href: https://artifacts.apis.io/aethyn-io/lifecycle/aethyn-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/aethyn-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/aethyn-io/errors/aethyn-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/aethyn-io-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/aethyn-io/llms/aethyn-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aethyn-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/aethyn-io/mcp/aethyn-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/aethyn-io-mcp.yml
- group: other
  href: https://artifacts.apis.io/aethyn-io/hosts/aethyn-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aethyn-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/aethyn-io/vendors/aethyn-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aethyn-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/aethyn-io/packages/aethyn-io-packages.yml
  title: ''
  type: Packages
  url: packages/aethyn-io-packages.yml
- group: build
  title: ''
  type: SDKs
  url: https://aethyn.io/sdk
- group: auth
  href: https://artifacts.apis.io/aethyn-io/security/aethyn-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aethyn-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aethyn.io/
- group: docs
  title: ''
  type: Documentation
  url: https://aethyn.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://aethyn.io/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://aethyn.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.aethyn.io/blog/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aethyn-io
- group: commercial
  title: ''
  type: Pricing
  url: https://aethyn.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://aethyn.io/signup
- group: start
  title: ''
  type: Login
  url: https://aethyn.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aethyn.io/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aethyn.io/legal/privacy
- group: commercial
  title: ''
  type: ServiceLevelAgreement
  url: https://www.aethyn.io/legal/sla
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.aethyn.io/legal/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.aethyn.io/legal/privacy
created: '2026-12-24'
description: Aethyn (Aethyn.io, Innovation City Free Zone, Ras Al Khaimah, UAE) operates a residential proxy network for web scraping, data collection and automation. Customers route HTTP, HTTPS and SOCKS5 traffic through one gateway, proxy.aethyn.io, choosing a Premium pool (country targeting) or an Elite pool (city, ISP and ASN targeting) and encoding country, sticky-session id and session lifetime directly in the proxy username. Billing is per-byte from a EUR wallet, with monthly plans or non-expiring pay-as-you-go bandwidth. Aethyn also publishes an official proxy-builder-sdk for Node.js and Python and a local stdio Browser MCP server (aethyn-browser-mcp) that lets an AI agent drive a Playwright Chromium through a residential exit it picks per task.
image: https://www.aethyn.io/og-image.png
layout: provider
mcp_servers:
- description: Local Model Context Protocol server (stdio) that launches a Playwright Chromium on the user's machine whose traffic exits through an Aethyn residential proxy; the agent picks the exit country/city, ti
  name: Aethyn Browser MCP
  slug: aethyn-browser-mcp
modified: '2026-12-24'
name: Aethyn
nav: Providers
network: true
overview: 'Aethyn is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Residential Proxies, Proxies, Web Scraping, Data Collection, and MCP.


  Aethyn''s developer surface includes support, authentication, documentation, getting-started guide, engineering blog, pricing, signup flow, and 23 more developer resources.'
plans:
- name: Aethyn Plans Pricing
  plan_count: 16
  slug: aethyn-io-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 1
  name: Aethyn Rate Limits
  slug: aethyn-io-rate-limits
score:
  band: thin
  composite: 36.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.29
      facet: regulatory
      mean: 15.1
      score: 23.7
      weight: 0.15
    base: 35.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.91
  coverage:
    artifact_dirs: 15
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 55.8
    discoverability: 71.7
    operational_transparency: 38.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Aethyn Authentication
  slug: aethyn-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Aethyn Domain Security
  slug: aethyn-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aethyn-io
tags:
- Residential Proxies
- Proxies
- Web Scraping
- Data Collection
- MCP
- SDK
- Anti-Bot
website: https://aethyn.io/
---
