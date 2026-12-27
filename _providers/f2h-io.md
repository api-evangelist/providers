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
  score: 30.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (streamable HTTP) that lets AI apps such as Claude, ChatGPT, Gemini, Grok and Cursor upload files and return share links, list and search a person's files and fold
  name: File2Host MCP Server
  slug: f2h-mcp-server
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/f2h-io/plans/f2h-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/f2h-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/f2h-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/f2h-io/conventions/f2h-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/f2h-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/f2h-io/authentication/f2h-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/f2h-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/f2h-io/scopes/f2h-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/f2h-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/f2h-io/conformance/f2h-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/f2h-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/f2h-io/llms/f2h-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/f2h-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/f2h-io/llms/f2h-io-developers-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/f2h-io-developers-llms.txt
- group: agent
  href: https://artifacts.apis.io/f2h-io/mcp/f2h-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/f2h-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/f2h-io/well-known/f2h-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/f2h-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/f2h-io/hosts/f2h-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/f2h-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/f2h-io/integrations/f2h-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/f2h-io-integration-edges.yml
- group: company
  title: ''
  type: Website
  url: https://f2h.io/
- group: auth
  href: https://artifacts.apis.io/f2h-io/security/f2h-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/f2h-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://f2h.io/agents
- group: commercial
  title: ''
  type: Pricing
  url: https://f2h.io/pages/upgrade
- group: commercial
  title: ''
  type: TermsOfService
  url: https://f2h.io/pages/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://f2h.io/pages/privacy
- group: operate
  title: ''
  type: Support
  url: https://f2h.io/pages/contact
- group: design
  title: ''
  type: AccessibilityConformance
  url: https://f2h.io/pages/accessibility
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://f2h.io/pages/privacy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://f2h.io/pages/report
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://api.f2h.io/mcp
  - status: 200
    url: https://f2h.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: 'File2Host (F2H, f2h.io) is a free file sharing service online since 2006: upload a file or a whole folder, get a link, and anyone with the link can download it without an account. Free accounts add storage, folders and receive links; paid Plus, Studio and 7-day pass plans add storage, larger files and downloads without a wait. For AI agents, F2H runs a remote MCP server (io.f2h/files in the official MCP Registry) at https://api.f2h.io/mcp that acts on the signed-in person''s own account through OAuth 2.1 with PKCE, with tools to upload, list, organize, share, delete, receive and download files. There are no API keys and no public REST API.'
image: https://f2h.io/img/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.f2h.io over streamable HTTP requiring OAuth; 9 tools listed.
  name: File2Host MCP Server
  slug: io-f2h-files
modified: '2026-12-25'
name: File2Host
nav: Providers
network: true
overview: 'File2Host is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, File Sharing, File Hosting, Cloud Storage, and MCP.


  File2Host''s developer surface includes authentication, documentation, pricing, support, and 18 more developer resources.'
plans:
- name: File2Host Plans Pricing
  plan_count: 6
  slug: f2h-io-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: File2Host Rate Limits
  slug: f2h-io-rate-limits
scopes:
- name: File2Host Scopes
  scope_count: 3
  slug: f2h-io-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.77
      facet: regulatory
      mean: 15.1
      score: 40.2
      weight: 0.15
    base: 27.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.19
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 85.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 40.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: File2Host Authentication
  slug: f2h-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: File2Host Domain Security
  slug: f2h-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: f2h
  slug: f2h-io-f2h
  url: https://artifacts.apis.io/f2h-io/skills/f2h-io-f2h.md
slug: f2h-io
tags:
- Company
- File Sharing
- File Hosting
- Cloud Storage
- MCP
- OAuth
- AI Agents
website: https://f2h.io/
---
