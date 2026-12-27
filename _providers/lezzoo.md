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
- description: Official remote Model Context Protocol server (streamable HTTP) that lets AI assistants search Lezzoo merchants and menus, build a cart and, after OAuth sign-in by phone number, view the customer's pr
  name: Lezzoo MCP Server
  slug: lezzoo-mcp-server
artifact_total: 8
common:
- group: design
  href: https://artifacts.apis.io/lezzoo/conventions/lezzoo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/lezzoo-conventions.yml
- group: auth
  href: https://artifacts.apis.io/lezzoo/authentication/lezzoo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lezzoo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lezzoo/scopes/lezzoo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/lezzoo-scopes.yml
- group: design
  href: https://artifacts.apis.io/lezzoo/conformance/lezzoo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lezzoo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/lezzoo/llms/lezzoo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lezzoo-llms.txt
- group: agent
  href: https://artifacts.apis.io/lezzoo/well-known/lezzoo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/lezzoo-well-known.yml
- group: other
  href: https://artifacts.apis.io/lezzoo/hosts/lezzoo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/lezzoo-hosts.yml
- group: build
  href: https://artifacts.apis.io/lezzoo/integrations/lezzoo-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/lezzoo-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/lezzoo/security/lezzoo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lezzoo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lezzoo.com
- group: docs
  title: ''
  type: Documentation
  url: https://mcp.lezzoo.com/docs/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://mcp.lezzoo.com/
- group: agent
  title: ''
  type: MCPServer
  url: https://www.lezzoo.com/mcp
- group: agent
  title: ''
  type: LLMsTxt
  url: https://www.lezzoo.com/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lezzoo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lezzoo.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lezzoo.com/privacy
- group: company
  title: ''
  type: Careers
  url: https://www.lezzoo.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lezzoo
- group: company
  title: ''
  type: Twitter
  url: https://x.com/lezzooeats
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UChqtzdGHQBALqg6s7iYG5PQ
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/lezzooeats/
created: '2026-12-23'
description: Lezzoo (Lezzoo Inc., also known as Lezzoo Eats) is a super app based in Erbil that serves Kurdistan and Iraq. Founded in 2018, it handles on-demand delivery of food, groceries and pharmacy items from local merchants, along with payments and other services, in English, Arabic and Kurdish (Sorani). It is backed by Y Combinator and runs an official remote Model Context Protocol (MCP) server at mcp.lezzoo.com. With it, AI assistants such as Claude and ChatGPT can search merchants, read live menus and IQD prices, and place delivery orders. Browsing is anonymous; ordering uses OAuth sign-in by phone number.
image: https://www.lezzoo.com/og.png
layout: provider
mcp_servers:
- description: ''
  name: Lezzoo MCP Server
  slug: mcp
- description: 'Official remote MCP server published and maintained by Lezzoo: search merchants and menus, build a cart anonymously, and after OAuth sign-in by phone number view profile, addresses and orders, track d'
  name: Lezzoo MCP Server
  slug: lezzoo-mcp
modified: '2026-12-23'
name: Lezzoo
nav: Providers
network: true
overview: 'Lezzoo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Delivery, Grocery Delivery, Super App, and Iraq.


  Lezzoo''s developer surface includes authentication, documentation, getting-started guide, YouTube channel, and 18 more developer resources.'
plans:
- name: Lezzoo Plans Pricing
  plan_count: 0
  slug: lezzoo-plans-pricing
random_paper: 35
rate_limits:
- limit_count: 0
  name: Lezzoo Rate Limits
  slug: lezzoo-rate-limits
scopes:
- name: Lezzoo Scopes
  scope_count: 1
  slug: lezzoo-scopes
  summary_line: 1 scope
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 20.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.16
  coverage:
    artifact_dirs: 15
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Lezzoo Authentication
  slug: lezzoo-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Lezzoo Domain Security
  slug: lezzoo-domain-security
  summary_line: TLSv1.2 · DMARC
slug: lezzoo
tags:
- Company
- Food Delivery
- Grocery Delivery
- Super App
- Iraq
- Kurdistan
- MCP
- Commerce
website: https://www.lezzoo.com
---
