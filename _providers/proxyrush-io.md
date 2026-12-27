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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
  score: 30.1
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST API for automating a Proxy Rush account with bearer tokens (prefix pfk_) created in the dashboard under Settings -> API. The documentation lists seven operations covering account data and balance
  name: Proxy Rush Token API
  slug: proxyrush-io-token-api
- description: 'Remote MCP server that lets AI agents (Claude, ChatGPT, Codex, VS Code) check the account balance, build and test proxies and buy traffic within a spending limit the customer sets, with OAuth sign-in '
  name: Proxy Rush MCP Server
  slug: proxyrush-io-mcp
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/proxyrush-io/rate-limits/proxyrush-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/proxyrush-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/proxyrush-io/plans/proxyrush-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/proxyrush-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/proxyrush-io/conventions/proxyrush-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/proxyrush-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/proxyrush-io/conventions/proxyrush-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/proxyrush-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/proxyrush-io/authentication/proxyrush-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/proxyrush-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/proxyrush-io/scopes/proxyrush-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/proxyrush-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/proxyrush-io/lifecycle/proxyrush-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/proxyrush-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/proxyrush-io/errors/proxyrush-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/proxyrush-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/proxyrush-io/conformance/proxyrush-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/proxyrush-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/proxyrush-io/llms/proxyrush-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/proxyrush-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/proxyrush-io/mcp/proxyrush-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/proxyrush-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/proxyrush-io/well-known/proxyrush-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/proxyrush-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/proxyrush-io/hosts/proxyrush-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/proxyrush-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/proxyrush-io/integrations/proxyrush-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/proxyrush-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/proxyrush-io/vendors/proxyrush-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/proxyrush-io-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://proxyrush.io/en/blog/mcp-proxy-ai-agent
- group: auth
  href: https://artifacts.apis.io/proxyrush-io/security/proxyrush-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/proxyrush-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://proxyrush.io/
- group: docs
  title: ''
  type: Documentation
  url: https://proxyrush.io/en/docs
- group: company
  title: ''
  type: Blog
  url: https://proxyrush.io/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://proxyrush.io/en/pricing
- group: start
  title: ''
  type: SignUp
  url: https://proxyrush.io/en/sign-up
- group: start
  title: ''
  type: Login
  url: https://proxyrush.io/en/login
- group: operate
  title: ''
  type: Support
  url: https://proxyrush.io/en/contact
- group: operate
  title: ''
  type: StatusPage
  url: https://stats.uptimerobot.com/UXtI5T4qsd
- group: commercial
  title: ''
  type: TermsOfService
  url: https://proxyrush.io/en/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://proxyrush.io/en/legal/privacy
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@proxyrushoficial
created: '2026-12-25'
description: Proxy Rush is a Brazilian-rooted proxy provider selling residential, ISP, datacenter, mobile 4G/5G and IPv6 proxies with country, city and ASN targeting chosen in the proxy username, served over HTTP(S) and SOCKS5 through a single gateway (gate.proxyrush.io:7000). It sells pay-as-you-go GB that does not expire, with Pix payment in BRL and crypto in USD, and supports use cases such as web scraping, AI training data, price and SEO monitoring, ad verification and multi-accounting. It publishes gateway and API documentation and a remote MCP server (https://proxyrush.io/mcp, OAuth sign-in) that lets AI agents check balance, build and test proxies and buy traffic within a set spending limit.
image: https://proxyrush.io/en/og
layout: provider
mcp_servers:
- description: Remote MCP server at proxyrush.io over streamable HTTP requiring OAuth; 24 tools listed.
  name: Proxy Rush MCP Server
  slug: proxyrush
modified: '2026-12-25'
name: Proxy Rush
nav: Providers
network: true
overview: 'Proxy Rush is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Proxies, Residential Proxies, Web Scraping, and Networking.


  Proxy Rush''s developer surface includes authentication, getting-started guide, documentation, engineering blog, pricing, signup flow, support, and 21 more developer resources.'
plans:
- name: Proxy Rush Plans Pricing
  plan_count: 10
  slug: proxyrush-io-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 3
  name: Proxy Rush Rate Limits
  slug: proxyrush-io-rate-limits
scopes:
- name: Proxy Rush Scopes
  scope_count: 4
  slug: proxyrush-io-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 37.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.43
      facet: regulatory
      mean: 15.1
      score: 31.3
      weight: 0.15
    base: 35.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.93
  coverage:
    artifact_dirs: 17
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Proxy Rush Authentication
  slug: proxyrush-io-authentication
  summary_line: 5 schemes
- kind: domain-security
  name: Proxy Rush Domain Security
  slug: proxyrush-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: proxyrush-io
tags:
- Company
- Proxies
- Residential Proxies
- Web Scraping
- Networking
- MCP
- AI Agents
website: https://proxyrush.io/
---
