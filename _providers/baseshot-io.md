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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Remote streamable-HTTP MCP server (io.baseshot/baseshot) that lets Claude, ChatGPT and other MCP clients read share links, transcripts and comments, search the library, post comments, rename and move '
  name: BaseShot MCP Server
  slug: baseshot-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/baseshot-io/plans/baseshot-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/baseshot-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/baseshot-io/conventions/baseshot-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/baseshot-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/baseshot-io/authentication/baseshot-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/baseshot-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/baseshot-io/scopes/baseshot-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/baseshot-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/baseshot-io/llms/baseshot-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/baseshot-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/baseshot-io/mcp/baseshot-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/baseshot-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/baseshot-io/well-known/baseshot-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/baseshot-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/baseshot-io/hosts/baseshot-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/baseshot-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/baseshot-io/integrations/baseshot-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/baseshot-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/baseshot-io/vendors/baseshot-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/baseshot-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/baseshot-io/security/baseshot-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/baseshot-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://baseshot.io/
- group: docs
  title: ''
  type: Documentation
  url: https://baseshot.io/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://baseshot.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://baseshot.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://baseshot.io/terms
- group: start
  title: ''
  type: GettingStarted
  url: https://baseshot.io/agents
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://baseshot.io/privacy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://baseshot.io/mcp
  - status: 200
    url: https://baseshot.io/
  reason: partner-login
  state: gated
created: '2026-12-24'
description: BaseShot is a free screenshot and screen recording app for Windows and Mac, with scrolling capture, annotation and redaction, OCR, automatic zoom, local captions and MP4/GIF export, plus an optional BaseShot Cloud plan for share links, comments, viewer analytics, AI summaries and team workspaces. It ships a remote MCP server, listed in the official MCP registry and Claude's connectors directory, that lets AI assistants read, search, comment on and manage shared screenshots and recordings, and a local MCP server in the desktop app for coding agents.
image: https://baseshot.io/marketing/social-preview.png
layout: provider
mcp_servers:
- description: Read, search, comment on and manage BaseShot screenshots and screen recordings shared as links.
  name: BaseShot MCP Server
  slug: io-baseshot-baseshot
modified: '2026-12-24'
name: BaseShot
nav: Providers
network: true
overview: 'BaseShot is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Screenshots, Screen Recording, Video Sharing, Collaboration, and MCP.


  BaseShot''s developer surface includes authentication, documentation, pricing, getting-started guide, and 14 more developer resources.'
plans:
- name: BaseShot Plans Pricing
  plan_count: 2
  slug: baseshot-io-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: BaseShot Rate Limits
  slug: baseshot-io-rate-limits
scopes:
- name: BaseShot Scopes
  scope_count: 6
  slug: baseshot-io-scopes
  summary_line: 6 scopes
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 15.1
      score: 28.1
      weight: 0.15
    base: 22.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.49
  coverage:
    artifact_dirs: 13
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BaseShot Authentication
  slug: baseshot-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: BaseShot Domain Security
  slug: baseshot-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: baseshot-io
tags:
- Screenshots
- Screen Recording
- Video Sharing
- Collaboration
- MCP
- AI Agents
- Productivity
website: https://baseshot.io/
---
