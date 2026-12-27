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
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 13.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote MCP server that lets an MCP-capable AI client sign in as an EdgeBook user and read and write that user''s trading journal: trades, setups, strategies, scans, trading rules, research candidates, '
  name: EdgeBook MCP Server
  slug: edgebook-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/edgebook-io/rate-limits/edgebook-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/edgebook-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/edgebook-io/plans/edgebook-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/edgebook-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/edgebook-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/edgebook-io/conventions/edgebook-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/edgebook-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/edgebook-io/authentication/edgebook-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/edgebook-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/edgebook-io/scopes/edgebook-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/edgebook-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/edgebook-io/conformance/edgebook-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/edgebook-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/edgebook-io/llms/edgebook-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/edgebook-io-llms.txt
- group: other
  href: https://artifacts.apis.io/edgebook-io/a2a/edgebook-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/edgebook-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/edgebook-io/mcp/edgebook-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/edgebook-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/edgebook-io/well-known/edgebook-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/edgebook-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/edgebook-io/hosts/edgebook-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/edgebook-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/edgebook-io/integrations/edgebook-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/edgebook-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/edgebook-io/vendors/edgebook-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/edgebook-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/edgebook-io/security/edgebook-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/edgebook-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.edgebook.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.edgebook.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.edgebook.io/getting-started/quickstart
- group: commercial
  title: ''
  type: Pricing
  url: https://www.edgebook.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.edgebook.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.edgebook.io/terms
- group: start
  title: ''
  type: Login
  url: https://app.edgebook.io
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.edgebook.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.edgebook.io/privacy
created: '2026-12-24'
description: 'EdgeBook is a chart-first trading journal from Archipelago Ventures, LLC: traders keep chart screenshots with each trade, tag them by setup, grade execution, and link them to a playbook of strategies and setups, with a review board, saved views and trade sharing. EdgeBook runs a remote MCP server (Streamable HTTP, OAuth 2.1 with dynamic client registration) so MCP-capable AI clients such as Claude, ChatGPT and Cursor can read and write a user''s journal; there is no separate REST API or API key.'
image: https://www.edgebook.io/assets/images/og-image.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at edgebook-mcp.alexdubelko.workers.dev over streamable HTTP requiring OAuth; 39 tools listed.
  name: EdgeBook MCP server
  slug: edgebook-mcp-server
modified: '2026-12-25'
name: EdgeBook
nav: Providers
network: true
overview: 'EdgeBook is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Trading Journal, Trading, Fintech, and MCP.


  EdgeBook''s developer surface includes authentication, documentation, getting-started guide, pricing, and 20 more developer resources.'
plans:
- name: EdgeBook Plans Pricing
  plan_count: 2
  slug: edgebook-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 1
  name: EdgeBook Rate Limits
  slug: edgebook-io-rate-limits
scopes:
- name: EdgeBook Scopes
  scope_count: 4
  slug: edgebook-io-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 33.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.73
      facet: regulatory
      mean: 20.6
      score: 38.8
      weight: 0.15
    base: 30.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.42
  coverage:
    artifact_dirs: 16
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 38.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: EdgeBook Authentication
  slug: edgebook-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: EdgeBook Domain Security
  slug: edgebook-io-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: edgebook
  slug: edgebook-io-edgebook
  url: https://artifacts.apis.io/edgebook-io/skills/edgebook-io-edgebook.md
slug: edgebook-io
tags:
- Company
- Trading Journal
- Trading
- Fintech
- MCP
- AI Agents
- OAuth
website: https://www.edgebook.io/
---
