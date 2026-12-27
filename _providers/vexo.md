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
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
  score: 32.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted Model Context Protocol server (Streamable HTTP, stateless) that gives an AI agent person-approved, read-only access to a Vexo wearer''s memory: context for a question, search across conversation'
  name: Vexo MCP Server
  slug: vexo-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/vexo/rate-limits/vexo-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vexo-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vexo/plans/vexo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vexo-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vexo/conventions/vexo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vexo-conventions.yml
- group: auth
  href: https://artifacts.apis.io/vexo/authentication/vexo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vexo-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vexo/scopes/vexo-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/vexo-scopes.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.vexoai.com/docs
- group: design
  href: https://artifacts.apis.io/vexo/lifecycle/vexo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/vexo-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/vexo/errors/vexo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vexo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vexo/conformance/vexo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vexo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vexo/llms/vexo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vexo-llms.txt
- group: agent
  href: https://artifacts.apis.io/vexo/mcp/vexo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vexo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vexo/well-known/vexo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vexo-well-known.yml
- group: other
  href: https://artifacts.apis.io/vexo/hosts/vexo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vexo-hosts.yml
- group: build
  href: https://artifacts.apis.io/vexo/integrations/vexo-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/vexo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/vexo/vendors/vexo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vexo-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.vexoai.com/
- group: auth
  href: https://artifacts.apis.io/vexo/security/vexo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vexo-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.vexoai.com/docs
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vexoai.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.vexoai.com/terms
- group: commercial
  title: ''
  type: Pricing
  url: https://www.vexoai.com/checkout
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/tryvexoai/
- group: other
  title: ''
  type: X
  url: https://x.com/tryvexoai
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://www.vexoai.com/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.vexoai.com/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://www.vexoai.com/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.vexoai.com/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.vexoai.com/mcp
  - status: 401
    url: https://api.vexoai.com/v1/graphql
  - status: 200
    url: https://www.vexoai.com/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Vexo (VexoAI, Inc., backed by Y Combinator) makes Vexo Band, an always-listening AI bracelet that captures the wearer's conversations and turns them into a private, searchable memory, and acts on it across connected apps such as Gmail, Google Calendar, Slack, Notion and DoorDash. Developers reach that memory through the Vexo MCP server, a hosted, read-only Model Context Protocol endpoint secured with person-approved OAuth 2.1 and PKCE, which lets Claude, ChatGPT and other MCP clients answer questions grounded in what the person actually said, with cited sources. Vexo also ships a Mac app for following and approving Claude and Codex sessions.
image: https://www.vexoai.com/images/band/vexo-band-social-card.png
layout: provider
mcp_servers:
- description: 'Vexo''s hosted MCP server gives an AI agent person-approved, read-only access to a Vexo wearer''s memory: conversations, transcripts, people, commitments, notes and reminders, with cited sources.'
  name: Vexo MCP server
  slug: vexo-mcp-server
modified: '2026-12-24'
name: Vexo
nav: Providers
network: true
overview: 'Vexo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wearables, AI Assistant, Memory, and MCP.


  Vexo''s developer surface includes authentication, documentation, pricing, and 24 more developer resources.'
plans:
- name: Vexo Plans Pricing
  plan_count: 1
  slug: vexo-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 1
  name: Vexo Rate Limits
  slug: vexo-rate-limits
scopes:
- name: Vexo Scopes
  scope_count: 2
  slug: vexo-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.07
      facet: regulatory
      mean: 17.9
      score: 45.0
      weight: 0.15
    base: 25.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.86
  coverage:
    artifact_dirs: 16
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 26.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 45.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Vexo Authentication
  slug: vexo-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Vexo Domain Security
  slug: vexo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vexo
tags:
- Company
- Wearables
- AI Assistant
- Memory
- MCP
- Conversation Intelligence
- OAuth
website: https://www.vexoai.com/
---
