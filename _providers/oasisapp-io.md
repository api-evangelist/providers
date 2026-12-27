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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The official Oasis remote MCP server (registry ID io.oasisapp/oasis), giving Claude, ChatGPT, Cursor, Claude Code and other Streamable HTTP MCP clients 34 read-only tools and interactive Oasis Charts '
  name: Oasis MCP Server
  slug: oasis-mcp
artifact_total: 8
common:
- group: auth
  title: ''
  type: Security
  url: https://oasisapp.io/terms
- group: commercial
  href: https://artifacts.apis.io/oasisapp-io/plans/oasisapp-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oasisapp-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/oasisapp-io/conventions/oasisapp-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/oasisapp-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/oasisapp-io/authentication/oasisapp-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/oasisapp-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/oasisapp-io/scopes/oasisapp-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/oasisapp-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/oasisapp-io/conformance/oasisapp-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oasisapp-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oasisapp-io/llms/oasisapp-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oasisapp-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/oasisapp-io/mcp/oasisapp-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/oasisapp-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/oasisapp-io/well-known/oasisapp-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oasisapp-io-security.txt
- group: auth
  href: https://artifacts.apis.io/oasisapp-io/well-known/oasisapp-io-dashboard-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/oasisapp-io-dashboard-security.txt
- group: agent
  href: https://artifacts.apis.io/oasisapp-io/well-known/oasisapp-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/oasisapp-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/oasisapp-io/hosts/oasisapp-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/oasisapp-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/oasisapp-io/integrations/oasisapp-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/oasisapp-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/oasisapp-io/vendors/oasisapp-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/oasisapp-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://oasisapp.io/
- group: docs
  title: ''
  type: Documentation
  url: https://oasisapp.io/ai
- group: commercial
  title: ''
  type: Pricing
  url: https://oasisapp.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oasisapp.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://dashboard.oasisapp.io/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Highgagemedia
- group: auth
  href: https://artifacts.apis.io/oasisapp-io/security/oasisapp-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oasisapp-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oasisapp-io/security/oasisapp-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oasisapp-io-domain-security.yml
created: '2026-12-25'
description: Oasis is an ecommerce analytics app for Shopify brands, made by Highgage Media LLC (Wyoming, United States). It connects a store with Meta, Google, TikTok, Klaviyo, Omnisend, Loop and Seal to show live net profit after every cost, multi-model order attribution, ad creative performance, inventory runway and subscription reporting in the browser and on phones. Oasis also publishes an official remote MCP server (registry ID io.oasisapp/oasis) at dashboard.oasisapp.io/mcp, giving AI assistants such as Claude, ChatGPT and Cursor read-only, OAuth 2.1 access to a brand's Oasis figures and interactive charts.
image: https://oasisapp.io/assets/img/og.b12ac03568.png
layout: provider
mcp_servers:
- description: Oasis's official remote MCP server (Official MCP Registry ID io.oasisapp/oasis). It gives MCP clients 34 read-only tools and interactive Oasis Charts covering a Shopify brand's profit, attribution, ad
  name: Oasis MCP Server
  slug: oasis-mcp-server
modified: '2026-12-25'
name: Oasis
nav: Providers
network: true
overview: 'Oasis is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Analytics, Shopify, and Marketing Attribution.


  Oasis'' developer surface includes authentication, documentation, pricing, and 19 more developer resources.'
plans:
- name: Oasis Plans Pricing
  plan_count: 2
  slug: oasisapp-io-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Oasis Rate Limits
  slug: oasisapp-io-rate-limits
scopes:
- name: Oasis Scopes
  scope_count: 4
  slug: oasisapp-io-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 29.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    base: 25.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.17
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 85.0
    operational_transparency: 14.3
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
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Oasis Authentication
  slug: oasisapp-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Oasis Domain Security
  slug: oasisapp-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Oasis Vulnerability Disclosure
  slug: oasisapp-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: oasisapp-io
tags:
- Company
- E-Commerce
- Analytics
- Shopify
- Marketing Attribution
- Advertising
- MCP
website: https://oasisapp.io/
---
