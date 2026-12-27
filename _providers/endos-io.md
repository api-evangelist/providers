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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: documented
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
  score: 30.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Hosted remote MCP server (Streamable HTTP) that routes an AI agent's tool calls through Endos checks before they reach the owner's connected tools, and exposes read-only endos_* tools for inspecting p
  name: Endos MCP
  slug: endos-mcp
artifact_total: 13
common:
- group: commercial
  href: https://artifacts.apis.io/endos-io/plans/endos-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/endos-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/endos-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/endos-io/changelog/endos-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/endos-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/endos-io/conventions/endos-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/endos-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/Endos-io/endos-mcp/security/policy
- group: auth
  href: https://artifacts.apis.io/endos-io/authentication/endos-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/endos-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/endos-io/scopes/endos-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/endos-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/endos-io/lifecycle/endos-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/endos-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/endos-io/errors/endos-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/endos-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/endos-io/conformance/endos-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/endos-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/endos-io/llms/endos-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/endos-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/endos-io/mcp/endos-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/endos-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/endos-io/well-known/endos-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/endos-io-security.txt
- group: agent
  href: https://artifacts.apis.io/endos-io/well-known/endos-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/endos-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/endos-io/hosts/endos-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/endos-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/endos-io/integrations/endos-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/endos-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/endos-io/vendors/endos-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/endos-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/endos-io/packages/endos-io-packages.yml
  title: ''
  type: SDKs
  url: packages/endos-io-packages.yml
- group: build
  href: https://artifacts.apis.io/endos-io/packages/endos-io-packages.yml
  title: ''
  type: Packages
  url: packages/endos-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://endos.io/
- group: auth
  href: https://artifacts.apis.io/endos-io/security/endos-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/endos-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/endos-io/security/endos-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/endos-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/Endos-io/endos-mcp
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Endos-io
- group: start
  title: ''
  type: GettingStarted
  url: https://endos.io/install
- group: commercial
  title: ''
  type: Pricing
  url: https://endos.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.endos.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://endos.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://endos.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://endos.io/privacy
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://endos.io/privacy
created: '2026-12-24'
description: Endos (endos.io) makes Endos MCP, a governance checkpoint that sits between AI agents and the online MCP tools they call. It is offered as a hosted remote MCP server at https://app.endos.io/mcp (Streamable HTTP, OAuth with PKCE S256) and as a Local helper that governs local stdio MCP programs in Claude Desktop, Claude Code, Cursor, ChatGPT desktop and Codex. On the Standard plan it checks outgoing calls for secrets, personal data and risky links, cleans tool answers of hidden instructions, holds changed tools and unapproved destinations for owner approval, injects the owner's sealed tool logins, and in the Local helper checks x402 payments against a daily cap. Agents get read-only endos_* tools to inspect status, holds, refusals and connections.
image: https://endos.io/brand/logo-dark.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.endos.io over streamable HTTP requiring OAuth; 7 tools listed.
  name: Endos MCP
  slug: endos-online
modified: '2026-12-25'
name: Endos
nav: Providers
network: true
overview: 'Endos is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, MCP, AI Agents, Agent Security, and Governance.


  Endos'' developer surface includes changelog, authentication, documentation, getting-started guide, pricing, and 26 more developer resources.'
plans:
- name: Endos Plans Pricing
  plan_count: 3
  slug: endos-io-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Endos Rate Limits
  slug: endos-io-rate-limits
scopes:
- name: Endos Scopes
  scope_count: 2
  slug: endos-io-scopes
  summary_line: 2 scopes
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.88
      facet: regulatory
      mean: 15.1
      score: 47.6
      weight: 0.15
    base: 36.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.92
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 85.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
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
  name: Endos Authentication
  slug: endos-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Endos Domain Security
  slug: endos-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Endos Vulnerability Disclosure
  slug: endos-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 5
skills:
- name: checking-text-before-sending
  slug: endos-io-checking-text-before-sending
  url: https://artifacts.apis.io/endos-io/skills/endos-io-checking-text-before-sending.md
- name: connecting-endos-mcp
  slug: endos-io-connecting-endos-mcp
  url: https://artifacts.apis.io/endos-io/skills/endos-io-connecting-endos-mcp.md
- name: handling-an-endos-refusal
  slug: endos-io-handling-an-endos-refusal
  url: https://artifacts.apis.io/endos-io/skills/endos-io-handling-an-endos-refusal.md
- name: held-items-and-changed-tools
  slug: endos-io-held-items-and-changed-tools
  url: https://artifacts.apis.io/endos-io/skills/endos-io-held-items-and-changed-tools.md
- name: missing-tools-or-cleaned-answers
  slug: endos-io-missing-tools-or-cleaned-answers
  url: https://artifacts.apis.io/endos-io/skills/endos-io-missing-tools-or-cleaned-answers.md
slug: endos-io
tags:
- Company
- MCP
- AI Agents
- Agent Security
- Governance
- OAuth
- x402
- Data Loss Prevention
website: https://endos.io/
---
