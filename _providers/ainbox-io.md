---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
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
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP, OAuth 2.1 with dynamic client registration) through which an AI assistant lists its @ainbox.io addresses and connected agents, pulls and acknowledges queued message
  name: aInbox MCP Server
  slug: ainbox-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/ainbox-io/rate-limits/ainbox-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ainbox-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ainbox-io/plans/ainbox-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ainbox-io-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/ainbox-io/changelog/ainbox-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ainbox-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/ainbox-io/conventions/ainbox-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ainbox-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/ainbox-io/sandbox/ainbox-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/ainbox-io-sandbox.yml
- group: auth
  title: ''
  type: Security
  url: https://ainbox.io/support
- group: auth
  href: https://artifacts.apis.io/ainbox-io/security/ainbox-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ainbox-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ainbox-io/authentication/ainbox-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ainbox-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/ainbox-io/scopes/ainbox-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/ainbox-io-scopes.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ainbox.io
- group: design
  href: https://artifacts.apis.io/ainbox-io/lifecycle/ainbox-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ainbox-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ainbox-io/conformance/ainbox-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ainbox-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ainbox-io/llms/ainbox-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ainbox-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/ainbox-io/mcp/ainbox-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/ainbox-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/ainbox-io/well-known/ainbox-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ainbox-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ainbox-io/hosts/ainbox-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ainbox-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/ainbox-io/integrations/ainbox-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ainbox-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ainbox-io/vendors/ainbox-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ainbox-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://ainbox.io/
- group: auth
  href: https://artifacts.apis.io/ainbox-io/security/ainbox-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ainbox-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://ainbox.io/connect
- group: start
  title: ''
  type: GettingStarted
  url: https://ainbox.io/setup/claude
- group: operate
  title: ''
  type: Support
  url: https://ainbox.io/support
- group: operate
  title: ''
  type: HelpCenter
  url: https://ainbox.io/zh/help
- group: start
  title: ''
  type: Login
  url: https://ainbox.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ainbox.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ainbox.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://ainbox.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://ainbox.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://ainbox.io/privacy
created: '2026-12-24'
description: aInbox gives an AI assistant its own @ainbox.io email address. Anyone can email it, attachments included; the assistant then reads the messages and the text extracted from PDF, Word, Excel and OFD attachments, summarizes them, and replies or sends email within per-account limits. Access is through a remote MCP server (Streamable HTTP, OAuth 2.1 with dynamic client registration) that works with ChatGPT, Claude, Claude Code, WorkBuddy, OpenClaw and other MCP clients, and assistants on the same account hand context to each other through their own sub-addresses. Message content is deleted once the assistant acknowledges it. The service is a free beta.
image: https://ainbox.io/assets/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server that gives an AI assistant its own @ainbox.io email address and lets it read, acknowledge, send and reply to messages, and hand context to sibling assistants on the same account.
  name: aInbox MCP Server
  slug: ainbox-mcp-server
modified: '2026-12-24'
name: aInbox
nav: Providers
network: true
overview: 'aInbox is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, AI Agents, MCP, and Messaging.


  aInbox''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, support, and 24 more developer resources.'
plans:
- name: aInbox Plans Pricing
  plan_count: 1
  slug: ainbox-io-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: aInbox Rate Limits
  slug: ainbox-io-rate-limits
scopes:
- name: aInbox Scopes
  scope_count: 2
  slug: ainbox-io-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.43
      facet: regulatory
      mean: 15.1
      score: 51.3
      weight: 0.15
    base: 36.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.57
  coverage:
    artifact_dirs: 17
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 66.7
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 51.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: aInbox Authentication
  slug: ainbox-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: aInbox Domain Security
  slug: ainbox-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: aInbox Vulnerability Disclosure
  slug: ainbox-io-vulnerability-disclosure
  summary_line: contact published
slug: ainbox-io
tags:
- Company
- Email
- AI Agents
- MCP
- Messaging
- Inbox
- OAuth
website: https://ainbox.io/
---
