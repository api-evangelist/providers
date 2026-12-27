---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: true
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 25.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server at https://app.evenworth.io/mcp, free on every plan, secured with OAuth (protected-resource document names app.evenworth.io as authorization server, scope mcp). It lets Claude, Curso
  name: Evenworth MCP Server
  slug: evenworth-mcp-server
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/evenworth-io/plans/evenworth-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/evenworth-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/evenworth-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/evenworth-io/conventions/evenworth-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/evenworth-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/evenworth-io/authentication/evenworth-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/evenworth-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/evenworth-io/scopes/evenworth-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/evenworth-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/evenworth-io/conformance/evenworth-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/evenworth-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/evenworth-io/llms/evenworth-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/evenworth-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/evenworth-io/mcp/evenworth-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/evenworth-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/evenworth-io/well-known/evenworth-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/evenworth-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/evenworth-io/hosts/evenworth-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/evenworth-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/evenworth-io/integrations/evenworth-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/evenworth-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/evenworth-io/vendors/evenworth-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/evenworth-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/evenworth-io/packages/evenworth-io-packages.yml
  title: ''
  type: SDKs
  url: packages/evenworth-io-packages.yml
- group: build
  href: https://artifacts.apis.io/evenworth-io/packages/evenworth-io-packages.yml
  title: ''
  type: Packages
  url: packages/evenworth-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/evenworth-io/security/evenworth-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/evenworth-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://evenworth.io/
- group: docs
  title: MCP server for AI agents
  type: Documentation
  url: https://evenworth.io/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://evenworth.io/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.evenworth.io/signup
- group: start
  title: ''
  type: Login
  url: https://app.evenworth.io
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/evenworth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://evenworth.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://evenworth.io/privacy
created: '2026-12-25'
description: Evenworth (evenworth.io), operated by Mindware Ventures LLC, a Wyoming limited liability company, is a read-only net-worth tracker for freelancers, business owners and solo founders. It connects Interactive Brokers and crypto wallets for free, and US bank accounts through Plaid on its Pro plan, combining business and personal money into one number measured against a target, with cash runway in months. Evenworth also ships a remote MCP server at app.evenworth.io/mcp, secured with OAuth, that lets AI agents such as Claude and Cursor read balances, transactions, cash flow and brokerage positions and edit only Evenworth's own records; no tool can move money.
image: https://evenworth.io/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.evenworth.io requiring OAuth; 41 tools listed.
  name: Evenworth MCP Server
  slug: evenworth-mcp-server
modified: '2026-12-25'
name: Evenworth
nav: Providers
network: true
overview: 'Evenworth is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Personal Finance, Net Worth, Wealth Tracking, and Fintech.


  Evenworth''s developer surface includes authentication, documentation, pricing, signup flow, and 19 more developer resources.'
plans:
- name: Evenworth Plans Pricing
  plan_count: 3
  slug: evenworth-io-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 0
  name: Evenworth Rate Limits
  slug: evenworth-io-rate-limits
scopes:
- name: Evenworth Scopes
  scope_count: 1
  slug: evenworth-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 31.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 29.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.56
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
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
  name: Evenworth Authentication
  slug: evenworth-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Evenworth Domain Security
  slug: evenworth-io-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 4
skills:
- name: evenworth-add-event
  slug: evenworth-io-add-event
  url: https://artifacts.apis.io/evenworth-io/skills/evenworth-io-add-event.md
- name: evenworth-add-preference
  slug: evenworth-io-add-preference
  url: https://artifacts.apis.io/evenworth-io/skills/evenworth-io-add-preference.md
- name: evenworth-review-transactions
  slug: evenworth-io-review-transactions
  url: https://artifacts.apis.io/evenworth-io/skills/evenworth-io-review-transactions.md
- name: evenworth-sync-context
  slug: evenworth-io-sync-context
  url: https://artifacts.apis.io/evenworth-io/skills/evenworth-io-sync-context.md
slug: evenworth-io
tags:
- Company
- Personal Finance
- Net Worth
- Wealth Tracking
- Fintech
- MCP
- AI Agents
- Read Only
website: https://evenworth.io/
---
