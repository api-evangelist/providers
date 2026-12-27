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
  - rate-limits
  - security
  trial: true
  try_now: true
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
    mcp_registry_listing: hosted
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
  score: 30.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (streamable HTTP) exposing read-only tools over a user's connected US financial accounts -- accounts, balances, transactions and search, spending by category, recurring charges, cash
  name: Ledgerwire MCP Server
  slug: ledgerwire-mcp-server
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/ledgerwire-io/rate-limits/ledgerwire-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ledgerwire-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ledgerwire-io/plans/ledgerwire-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ledgerwire-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ledgerwire-io/conventions/ledgerwire-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ledgerwire-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://ledgerwire.io/support
- group: auth
  href: https://artifacts.apis.io/ledgerwire-io/security/ledgerwire-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ledgerwire-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ledgerwire-io/authentication/ledgerwire-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ledgerwire-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ledgerwire-io/scopes/ledgerwire-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ledgerwire-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/ledgerwire-io/lifecycle/ledgerwire-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ledgerwire-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ledgerwire-io/conformance/ledgerwire-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ledgerwire-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ledgerwire-io/llms/ledgerwire-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ledgerwire-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/ledgerwire-io/mcp/ledgerwire-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ledgerwire-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ledgerwire-io/well-known/ledgerwire-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ledgerwire-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ledgerwire-io/hosts/ledgerwire-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ledgerwire-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ledgerwire-io/integrations/ledgerwire-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ledgerwire-io-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://ledgerwire.io/
- group: docs
  title: ''
  type: Documentation
  url: https://ledgerwire.io/security
- group: start
  title: ''
  type: GettingStarted
  url: https://ledgerwire.io/guides/connect-bank-account-to-claude
- group: operate
  title: ''
  type: FAQ
  url: https://ledgerwire.io/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://ledgerwire.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://ledgerwire.io/support
- group: company
  title: ''
  type: Blog
  url: https://ledgerwire.io/blog/
- group: start
  title: ''
  type: Login
  url: https://ledgerwire.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ledgerwire.io/tos
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ledgerwire.io/privacy
- group: operate
  title: ''
  type: SLA
  url: https://ledgerwire.io/sla
- group: other
  title: ''
  type: Subprocessors
  url: https://ledgerwire.io/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ledgerwire.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://ledgerwire.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://ledgerwire.io/sla
- group: auth
  href: https://artifacts.apis.io/ledgerwire-io/security/ledgerwire-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ledgerwire-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ledgerwire-io/security/ledgerwire-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ledgerwire-io-domain-security.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://ledgerwire.io/mcp
  - status: 200
    url: https://ledgerwire.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: 'Ledgerwire (also written Ledger Wire; operated by Ledgerwire LLC) is a hosted, read-only Model Context Protocol connector that lets Claude and other MCP clients answer questions from a user''s own US bank, credit card, loan and brokerage accounts: balances, transactions, spending by category, recurring charges, cash flow, investment holdings and loan details. Bank connections run through Quiltt and Finicity, financial data is fetched on demand and not stored at rest, and no tool can move money, place trades or change an account.'
image: https://ledgerwire.io/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at ledgerwire.io over streamable HTTP requiring OAuth; 17 tools listed.
  name: Ledgerwire MCP Server
  slug: io-ledgerwire-ledgerwire
modified: '2026-12-25'
name: Ledgerwire
nav: Providers
network: true
overview: 'Ledgerwire is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Banking, Personal Finance, MCP, and Open Banking.


  Ledgerwire''s developer surface includes authentication, documentation, getting-started guide, FAQ, pricing, support, engineering blog, and 24 more developer resources.'
plans:
- name: Ledgerwire Plans Pricing
  plan_count: 3
  slug: ledgerwire-io-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 1
  name: Ledgerwire Rate Limits
  slug: ledgerwire-io-rate-limits
scopes:
- name: Ledgerwire Scopes
  scope_count: 1
  slug: ledgerwire-io-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 39.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.2
      facet: regulatory
      mean: 20.4
      score: 48.4
      weight: 0.15
    base: 34.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.12
  coverage:
    artifact_dirs: 16
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 48.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Ledgerwire Authentication
  slug: ledgerwire-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Ledgerwire Domain Security
  slug: ledgerwire-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Ledgerwire Vulnerability Disclosure
  slug: ledgerwire-io-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Ledgerwire Trust Center
  slug: ledgerwire-io-trust-center
  summary_line: trust center published
slug: ledgerwire-io
tags:
- Company
- Banking
- Personal Finance
- MCP
- Open Banking
- Financial Data
- AI Agents
website: https://ledgerwire.io/
---
