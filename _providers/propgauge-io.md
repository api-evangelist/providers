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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote streamable-HTTP MCP server that lets an AI assistant read a workspace's properties, portfolios, loans, leases, transactions, contacts, repairs and reports, and (on the Investor plan) propose ne
  name: PropGauge MCP Server
  slug: propgauge-mcp-server
- description: 'REST API under /api/agent/v1 for agents that cannot complete an interactive sign-in. It is authenticated with an agent key created in Settings, AI / Agent, and exposes the same reads and proposals as '
  name: PropGauge Agent REST API
  slug: propgauge-agent-rest-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/propgauge-io/plans/propgauge-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/propgauge-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/propgauge-io/conventions/propgauge-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/propgauge-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/propgauge-io/authentication/propgauge-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/propgauge-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/propgauge-io/scopes/propgauge-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/propgauge-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/propgauge-io/conformance/propgauge-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/propgauge-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/propgauge-io/llms/propgauge-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/propgauge-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/propgauge-io/mcp/propgauge-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/propgauge-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/propgauge-io/well-known/propgauge-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/propgauge-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/propgauge-io/hosts/propgauge-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/propgauge-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/propgauge-io/vendors/propgauge-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/propgauge-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/propgauge-io/security/propgauge-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/propgauge-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://propgauge.io/
- group: docs
  title: ''
  type: Documentation
  url: https://propgauge.io/docs
- group: company
  title: ''
  type: Blog
  url: https://propgauge.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://propgauge.io/pricing
- group: start
  title: ''
  type: Login
  url: https://propgauge.io/login
- group: start
  title: ''
  type: SignUp
  url: https://propgauge.io/register
- group: commercial
  title: ''
  type: TermsOfService
  url: https://propgauge.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://propgauge.io/privacy
- group: operate
  title: ''
  type: Contact
  url: https://propgauge.io/contact
- group: company
  title: ''
  type: About
  url: https://propgauge.io/about
- group: other
  title: ''
  type: Features
  url: https://propgauge.io/features
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://propgauge.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://propgauge.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://propgauge.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://propgauge.io/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://propgauge.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://propgauge.io/mcp
  - status: 401
    url: https://propgauge.io/api/graphql
  - status: 200
    url: https://propgauge.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: PropGauge is rental property analytics and a shared knowledge base for owner-operators and their AI assistants, operated by Myers Capital Ventures, LLC. It records what each property earns and costs, rolls cash flow, cap rate, cash-on-cash, IRR, NOI, equity and LTV up across properties and nested portfolios, and keeps loans, leases, contacts, repairs and documents in one place. AI assistants reach the same records through a remote MCP server (OAuth sign-in, listed in the MCP Registry as io.propgauge/propgauge) or a REST agent API authenticated with an agent key.
image: https://propgauge.io/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at propgauge.io over streamable HTTP requiring OAuth; 15 tools listed.
  name: PropGauge MCP Server
  slug: propgauge-mcp-server
modified: '2026-12-25'
name: PropGauge
nav: Providers
network: true
overview: 'PropGauge is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Real Estate, Property Management, Rental Property, and Portfolio Analytics.


  PropGauge''s developer surface includes authentication, documentation, engineering blog, pricing, signup flow, and 22 more developer resources.'
plans:
- name: PropGauge Plans Pricing
  plan_count: 2
  slug: propgauge-io-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: PropGauge Rate Limits
  slug: propgauge-io-rate-limits
scopes:
- name: PropGauge Scopes
  scope_count: 17
  slug: propgauge-io-scopes
  summary_line: 17 scopes
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.88
      facet: regulatory
      mean: 15.1
      score: 47.6
      weight: 0.15
    base: 24.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.86
  coverage:
    artifact_dirs: 14
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 47.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PropGauge Authentication
  slug: propgauge-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: PropGauge Domain Security
  slug: propgauge-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: propgauge-io
tags:
- Company
- Real Estate
- Property Management
- Rental Property
- Portfolio Analytics
- MCP
- AI Agents
website: https://propgauge.io/
---
