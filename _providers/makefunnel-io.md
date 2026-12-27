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
- description: Native remote MCP server (JSON-RPC over HTTP) that lets AI assistants such as ChatGPT and Claude create, edit and publish landing pages, forms, menus and footers in a MakeFunnel account. Auth is OAuth
  name: MakeFunnel MCP Server
  slug: makefunnel-mcp-server
artifact_total: 7
common:
- group: build
  href: https://artifacts.apis.io/makefunnel-io/integrations/makefunnel-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/makefunnel-io-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/makefunnel-io/plans/makefunnel-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/makefunnel-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/makefunnel-io/conventions/makefunnel-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/makefunnel-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/makefunnel-io/authentication/makefunnel-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/makefunnel-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/makefunnel-io/scopes/makefunnel-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/makefunnel-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/makefunnel-io/llms/makefunnel-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/makefunnel-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/makefunnel-io/mcp/makefunnel-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/makefunnel-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/makefunnel-io/well-known/makefunnel-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/makefunnel-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/makefunnel-io/hosts/makefunnel-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/makefunnel-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/makefunnel-io/vendors/makefunnel-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/makefunnel-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/makefunnel-io/security/makefunnel-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/makefunnel-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.makefunnel.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.makefunnel.io/mcp
- group: operate
  title: ''
  type: Support
  url: https://www.makefunnel.io/help
- group: company
  title: ''
  type: Blog
  url: https://www.makefunnel.io/ratgeber
- group: commercial
  title: ''
  type: Pricing
  url: https://www.makefunnel.io/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.makefunnel.io/register
- group: start
  title: ''
  type: Login
  url: https://app.makefunnel.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.makefunnel.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.makefunnel.io/privacy-policy
- group: commercial
  title: ''
  type: LegalNotice
  url: https://www.makefunnel.io/legal-notice
created: '2026-12-25'
description: MakeFunnel is a German AI funnel and landing-page builder operated by Loucom HLD GmbH (Brandenburg an der Havel). Users create and host sales funnels and landing pages with a visual editor, built-in AI, or by connecting ChatGPT or Claude through MakeFunnel's MCP integration, with an included CRM, webhooks, A/B testing and heatmaps; the first funnel is free.
image: https://app.makefunnel.io/favicon.svg?v=3
layout: provider
mcp_servers:
- description: Native remote MCP server (Streamable HTTP / JSON-RPC over HTTP) that lets ChatGPT, Claude and other MCP clients list projects and create, edit, save as draft or publish landing pages, forms, menus/foo
  name: MakeFunnel MCP Server
  slug: makefunnel-mcp-server
modified: '2026-12-25'
name: MakeFunnel
nav: Providers
network: true
overview: 'MakeFunnel is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Funnel Builder, Landing Pages, Marketing, and CRM.


  MakeFunnel''s developer surface includes authentication, getting-started guide, support, engineering blog, pricing, signup flow, and 15 more developer resources.'
plans:
- name: MakeFunnel Plans Pricing
  plan_count: 2
  slug: makefunnel-io-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: MakeFunnel Rate Limits
  slug: makefunnel-io-rate-limits
scopes:
- name: MakeFunnel Scopes
  scope_count: 1
  slug: makefunnel-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.99
      facet: regulatory
      mean: 15.1
      score: 21.7
      weight: 0.15
    base: 26.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.03
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: MakeFunnel Authentication
  slug: makefunnel-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: MakeFunnel Domain Security
  slug: makefunnel-io-domain-security
  summary_line: TLSv1.3
slug: makefunnel-io
tags:
- Company
- Funnel Builder
- Landing Pages
- Marketing
- CRM
- A/B Testing
- Webhook
- MCP
- Artificial Intelligence
website: https://www.makefunnel.io/
---
