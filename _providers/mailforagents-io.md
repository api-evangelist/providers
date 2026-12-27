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
  - rate-limits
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
    error_semantics: documented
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
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted remote MCP server (Streamable HTTP, OAuth 2.1) that lets an AI agent list, search, read, reply to, send, forward, draft and bulk send email, manage labels and mailbox settings, and read, upload
  name: mailforagents MCP Server
  slug: mailforagents-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/mailforagents-io/rate-limits/mailforagents-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/mailforagents-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/mailforagents-io/plans/mailforagents-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mailforagents-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mailforagents-io/conventions/mailforagents-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mailforagents-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/mailforagents-io/authentication/mailforagents-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mailforagents-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mailforagents-io/scopes/mailforagents-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/mailforagents-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/mailforagents-io/errors/mailforagents-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/mailforagents-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/mailforagents-io/conformance/mailforagents-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mailforagents-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mailforagents-io/llms/mailforagents-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mailforagents-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/mailforagents-io/mcp/mailforagents-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mailforagents-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/mailforagents-io/well-known/mailforagents-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mailforagents-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mailforagents-io/hosts/mailforagents-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mailforagents-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/mailforagents-io/integrations/mailforagents-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/mailforagents-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/mailforagents-io/vendors/mailforagents-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mailforagents-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mailforagents-io/security/mailforagents-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mailforagents-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mailforagents.io/
- group: start
  title: ''
  type: SignUp
  url: https://app.mailforagents.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://mailforagents.io/#pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://mailforagents.io/blog/connect-inbox-to-chatgpt-or-claude/
- group: company
  title: ''
  type: Blog
  url: https://mailforagents.io/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mailforagents.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mailforagents.io/privacy/
- group: agent
  title: ''
  type: LLMsTxt
  url: https://mailforagents.io/llms.txt
coverage:
  checked: '2026-12-25'
  detail: The homepage and llms.txt describe a REST API with organization API keys and a remote MCP server at api.mailforagents.io/mcp, but the footer Docs link is a placeholder (href="#"), no API reference or OpenAPI/AsyncAPI is published, contract paths on api.mailforagents.io return 404, and the MCP endpoint answers 401 (OAuth 2.1) so its tool schemas are not anonymously readable.
  evidence:
  - status: 200
    url: https://mailforagents.io/
  - status: 200
    url: https://mailforagents.io/llms.txt
  - status: 404
    url: https://api.mailforagents.io/openapi.json
  - status: 404
    url: https://mailforagents.io/openapi.json
  - status: 401
    url: https://api.mailforagents.io/mcp
  - status: 200
    url: https://api.mailforagents.io/.well-known/oauth-protected-resource
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-25'
description: mailforagents gives every AI agent its own email inbox, operated by Sensei Technologies Inc., a Delaware corporation. Agents read, search, reply to, draft, forward and bulk send email, and read and share attachments, through a hosted remote MCP server (Streamable HTTP, OAuth 2.1 with PKCE and dynamic client registration) or a REST API authenticated with organization API keys. It supports per-token scopes, a human approval mode that holds outgoing mail as drafts, mailing lists, sender access lists, custom domains and signed HMAC-SHA256 webhooks such as message.received.
image: https://mailforagents.io/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.mailforagents.io over streamable HTTP requiring OAuth; 19 tools listed.
  name: mailforagents MCP Server
  slug: io-mailforagents-mailforagents
modified: '2026-12-25'
name: mailforagents
nav: Providers
network: true
overview: 'mailforagents is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Email, AI Agents, MCP, and Inbox.


  mailforagents'' developer surface includes authentication, signup flow, pricing, getting-started guide, engineering blog, and 17 more developer resources.'
plans:
- name: mailforagents Plans Pricing
  plan_count: 4
  slug: mailforagents-io-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 3
  name: mailforagents Rate Limits
  slug: mailforagents-io-rate-limits
scopes:
- name: mailforagents Scopes
  scope_count: 3
  slug: mailforagents-io-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    base: 30.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.8
  coverage:
    artifact_dirs: 18
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 28.6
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
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: mailforagents Authentication
  slug: mailforagents-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: mailforagents Domain Security
  slug: mailforagents-io-domain-security
  summary_line: TLSv1.3
slug: mailforagents-io
tags:
- Company
- Email
- AI Agents
- MCP
- Inbox
- Webhook
- Bulk Email
website: https://mailforagents.io/
---
