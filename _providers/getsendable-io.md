---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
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
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 28.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP) that lets an AI assistant work on one Sendable team at a time with the user's own permissions - create, launch, pause and delete buying signals a
  name: Sendable MCP Server
  slug: sendable-mcp-server
artifact_total: 7
common:
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ThomasBnf
- group: commercial
  href: https://artifacts.apis.io/getsendable-io/plans/getsendable-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getsendable-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getsendable-io/conventions/getsendable-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getsendable-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/getsendable-io/authentication/getsendable-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/getsendable-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/getsendable-io/scopes/getsendable-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/getsendable-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/getsendable-io/conformance/getsendable-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getsendable-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getsendable-io/llms/getsendable-io-website-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getsendable-io-website-llms.txt
- group: agent
  href: https://artifacts.apis.io/getsendable-io/llms/getsendable-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getsendable-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/getsendable-io/mcp/getsendable-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/getsendable-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/getsendable-io/well-known/getsendable-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getsendable-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/getsendable-io/hosts/getsendable-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/getsendable-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/getsendable-io/integrations/getsendable-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/getsendable-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/getsendable-io/vendors/getsendable-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/getsendable-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getsendable-io/security/getsendable-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getsendable-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getsendable.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getsendable.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getsendable.io/sign-up
- group: commercial
  title: ''
  type: Pricing
  url: https://getsendable.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://getsendable.io/resources
- group: start
  title: ''
  type: SignUp
  url: https://app.getsendable.io/signup-free
- group: start
  title: ''
  type: Login
  url: https://app.getsendable.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getsendable.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getsendable.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://getsendable.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://getsendable.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.getsendable.io/api/mcp
  - status: 200
    url: https://getsendable.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: Sendable (getsendable.io) is French LinkedIn prospecting software that finds people on LinkedIn already showing buying intent (profile viewers, post engagers, company followers, job changes, hiring companies and more), keeps those who match an ideal customer profile described in plain language, and runs LinkedIn outreach sequences and a shared inbox for them. It has no public REST API; AI assistants such as Claude, ChatGPT, Claude Code and Cursor connect to its remote MCP server with the user's own Sendable login over OAuth 2.1 to manage signals, campaigns, leads and the inbox. Operated by Sendable (SIREN 938740768, Bignoux, France).
image: https://app.getsendable.io/logo.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.getsendable.io over streamable HTTP requiring OAuth.
  name: Sendable MCP Server
  slug: io-getsendable-sendable
modified: '2026-12-25'
name: Sendable
nav: Providers
network: true
overview: 'Sendable is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, LinkedIn, Sales Prospecting, Lead Generation, and Sales Automation.


  Sendable''s developer surface includes authentication, documentation, getting-started guide, pricing, engineering blog, signup flow, and 19 more developer resources.'
plans:
- name: Sendable Plans Pricing
  plan_count: 3
  slug: getsendable-io-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 0
  name: Sendable Rate Limits
  slug: getsendable-io-rate-limits
scopes:
- name: Sendable Scopes
  scope_count: 4
  slug: getsendable-io-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.38
      facet: regulatory
      mean: 15.1
      score: 37.6
      weight: 0.15
    base: 30.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.0
  coverage:
    artifact_dirs: 14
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
    discoverability: 85.0
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sendable Authentication
  slug: getsendable-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Sendable Domain Security
  slug: getsendable-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getsendable-io
tags:
- Company
- LinkedIn
- Sales Prospecting
- Lead Generation
- Sales Automation
- Buying Signals
- MCP
- Outreach
website: https://getsendable.io/
---
