---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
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
    consent_identity: signal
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
  score: 26.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote streamable-HTTP MCP server for Freedom Track accounts. Agents read FI number, FI score, projections, what-ifs and spending, and on paid plans add and update records, categorize transactions and
  name: Freedom Track MCP Server
  slug: freedomtrack-io-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/freedomtrack-io/plans/freedomtrack-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/freedomtrack-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/freedomtrack-io/changelog/freedomtrack-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/freedomtrack-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/freedomtrack-io/conventions/freedomtrack-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/freedomtrack-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/freedomtrack-io/authentication/freedomtrack-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/freedomtrack-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/freedomtrack-io/scopes/freedomtrack-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/freedomtrack-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/freedomtrack-io/lifecycle/freedomtrack-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/freedomtrack-io-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/freedomtrack-io/mcp/freedomtrack-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/freedomtrack-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/freedomtrack-io/well-known/freedomtrack-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freedomtrack-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/freedomtrack-io/hosts/freedomtrack-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/freedomtrack-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/freedomtrack-io/integrations/freedomtrack-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/freedomtrack-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/freedomtrack-io/vendors/freedomtrack-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/freedomtrack-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/freedomtrack-io/security/freedomtrack-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freedomtrack-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freedomtrack.io/
- group: docs
  title: ''
  type: Documentation
  url: https://freedomtrack.io/ai-agent
- group: operate
  title: ''
  type: ChangeLog
  url: https://freedomtrack.io/whats-new
- group: commercial
  title: ''
  type: Pricing
  url: https://freedomtrack.io/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.freedomtrack.io/?source=pricing
- group: start
  title: ''
  type: Login
  url: https://app.freedomtrack.io/?source=header
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freedomtrack.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://freedomtrack.io/terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://freedomtrack.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://freedomtrack.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://freedomtrack.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.freedomtrack.io/mcp
  - status: 200
    url: https://freedomtrack.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Freedom Track, operated by Idea Flow Solutions LLC, is a personal financial independence (FI) tracker that turns linked bank and brokerage accounts (via Plaid) and spending into an FI number, FI score and projected FI date, with what-if scenarios and spending insights. It publishes a remote MCP server, listed in the official MCP Registry, that lets Claude, ChatGPT, Gemini or any MCP client read the account (all plans) and add or update records (paid plans) after an OAuth sign-in; there is no API key and no public REST API.
image: https://freedomtrack.io/apple-touch-icon-180x180.png
layout: provider
mcp_servers:
- description: 'Financial independence tracker: FI number, FI date, what-if scenarios and spending insights.'
  name: Freedom Track MCP Server
  slug: io-freedomtrack-freedomtrack
modified: '2026-12-25'
name: Freedom Track
nav: Providers
network: true
overview: 'Freedom Track is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Personal Finance, Financial Independence, Budgeting, and MCP.


  Freedom Track''s developer surface includes changelog, authentication, documentation, pricing, signup flow, and 18 more developer resources.'
plans:
- name: Freedom Track Plans Pricing
  plan_count: 3
  slug: freedomtrack-io-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 0
  name: Freedom Track Rate Limits
  slug: freedomtrack-io-rate-limits
scopes:
- name: Freedom Track Scopes
  scope_count: 2
  slug: freedomtrack-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    base: 25.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.28
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 68.3
    operational_transparency: 14.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Freedom Track Authentication
  slug: freedomtrack-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Freedom Track Domain Security
  slug: freedomtrack-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: freedomtrack-io
tags:
- Company
- Personal Finance
- Financial Independence
- Budgeting
- MCP
- Fintech
- AI Agents
website: https://freedomtrack.io/
---
