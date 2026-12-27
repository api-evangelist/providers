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
    agent_card: conformant
    agent_skills: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.4
  scored_at: '2026-12-26'
api_count: 7
apis:
- description: 'Agent-native accounting and books over MCP: double-entry journal, transaction categorization, approvals queue, chart of accounts, profit and loss, balance sheet and cash flow reports, invoicing and re'
  name: Accounting-Ops MCP
  slug: accounting-ops
- description: Projects, tasks, boards, time and approvals exposed to AI agents over MCP.
  name: Project-Ops MCP
  slug: project-ops
- description: Leads, relationships, quotes and the customer 360 view exposed to AI agents over MCP.
  name: Customer-Ops MCP
  slug: customer-ops
- description: 'The shared contact and identity graph: people, organizations and who knows whom, exposed to AI agents over MCP.'
  name: Contact-Ops MCP
  slug: contact-ops
- description: Mailboxes, threads and agent-drafted email that waits for human approval before sending, exposed to AI agents over MCP.
  name: Email-Ops MCP
  slug: email-ops
- description: Meeting transcripts, recaps, decisions and action items exposed to AI agents over MCP.
  name: Meeting-Ops MCP
  slug: meeting-ops
- description: 'Tax planning for CPA firms and advisors over MCP: client book, scenarios, strategies, quarterly estimates and memos.'
  name: Tax-Planning-Ops MCP
  slug: tax-planning-ops
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/unicorncommander-ai/llms/unicorncommander-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/unicorncommander-ai-llms.txt
- group: commercial
  href: https://artifacts.apis.io/unicorncommander-ai/plans/unicorncommander-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/unicorncommander-ai-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://unicorncommander.ai/legal/terms-of-service.html
- group: auth
  href: https://artifacts.apis.io/unicorncommander-ai/security/unicorncommander-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/unicorncommander-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/unicorncommander-ai/authentication/unicorncommander-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/unicorncommander-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/unicorncommander-ai/scopes/unicorncommander-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/unicorncommander-ai-scopes.yml
- group: other
  href: https://artifacts.apis.io/unicorncommander-ai/a2a/unicorncommander-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/unicorncommander-ai-a2a.yml
- group: build
  href: https://artifacts.apis.io/unicorncommander-ai/mcp/unicorncommander-ai-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/unicorncommander-ai-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/unicorncommander-ai/mcp/unicorncommander-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/unicorncommander-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/unicorncommander-ai/well-known/unicorncommander-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/unicorncommander-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/unicorncommander-ai/hosts/unicorncommander-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/unicorncommander-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/unicorncommander-ai/integrations/unicorncommander-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/unicorncommander-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/unicorncommander-ai/vendors/unicorncommander-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/unicorncommander-ai-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://unicorncommander.ai/
- group: auth
  href: https://artifacts.apis.io/unicorncommander-ai/security/unicorncommander-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/unicorncommander-ai-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://unicorncommander.ai/platform/bring-your-own-ai/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Unicorn-Commander
- group: commercial
  title: ''
  type: Pricing
  url: https://unicorncommander.ai/pricing
- group: operate
  title: ''
  type: Roadmap
  url: https://unicorncommander.ai/roadmap
- group: start
  title: ''
  type: Login
  url: https://unicorncommander.ai/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://unicorncommander.ai/legal/terms-of-service.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://unicorncommander.ai/legal/privacy-policy.html
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://unicorncommander.ai/legal/privacy-policy.html
- group: other
  title: ''
  type: DataResidency
  url: https://unicorncommander.ai/legal/privacy-policy.html
- group: other
  title: ''
  type: Subprocessors
  url: https://unicorncommander.ai/legal/privacy-policy.html
- group: other
  title: ''
  type: ExitAssistance
  url: https://unicorncommander.ai/legal/terms-of-service.html
created: '2026-12-24'
description: 'Unicorn Commander is an open-source (Apache-2.0) suite of business applications from Magic Unicorn Unconventional Technology & Stuff Inc of Charleston, South Carolina, built so people and AI agents work in the same places: Project-Ops, Customer-Ops, Contact-Ops, Email-Ops, Meeting-Ops, Accounting-Ops and Tax-Planning-Ops. It is offered hosted (Free, Individual, Team), stood up on a customer''s own servers, or self-hosted from GitHub. Each app exposes its tools to agents through a remote Streamable HTTP MCP server protected by OAuth 2.1 via Keycloak or per-app bearer tokens, listed in the official MCP Registry under the ai.unicorncommander namespace. Accounting-Ops provides an agent-native double-entry ledger, approvals, reports, invoicing and tax work products.'
image: https://unicorncommander.ai/share/home-1200x630.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at accounting-ops.unicorncommander.ai requiring OAuth; 110 tools listed.
  name: Unicorn Commander MCP servers
  slug: unicorn-commander-mcp-servers
modified: '2026-12-24'
name: Unicorn Commander
nav: Providers
network: true
overview: 'Unicorn Commander is listed with 7 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accounting, AI Agents, MCP, and Open Source.


  Unicorn Commander''s developer surface includes authentication, documentation, pricing, and 23 more developer resources.'
plans:
- name: Unicorn Commander Plans Pricing
  plan_count: 7
  slug: unicorncommander-ai-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Unicorn Commander Rate Limits
  slug: unicorncommander-ai-rate-limits
scopes:
- name: Unicorn Commander Scopes
  scope_count: 5
  slug: unicorncommander-ai-scopes
  summary_line: 5 scopes
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 5.13
      facet: regulatory
      mean: 15.1
      score: 49.3
      weight: 0.15
    base: 27.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.12
  coverage:
    artifact_dirs: 14
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 90.0
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 49.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Unicorn Commander Authentication
  slug: unicorncommander-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Unicorn Commander Domain Security
  slug: unicorncommander-ai-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Unicorn Commander Vulnerability Disclosure
  slug: unicorncommander-ai-vulnerability-disclosure
  summary_line: contact published
slug: unicorncommander-ai
tags:
- Company
- Accounting
- AI Agents
- MCP
- Open Source
- Project Management
- CRM
- Email
- Meetings
- Tax
website: https://unicorncommander.ai/
---
