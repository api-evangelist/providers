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
    error_semantics: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Streamable-HTTP Model Context Protocol server that lets a signed-in user's AI assistant send a video's audio track to an OpenCut.im account and receive timed captions (SRT, VTT or text), translate cap
  name: OpenCut.im MCP API
  slug: opencutim-mcp-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/opencut-im/plans/opencut-im-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/opencut-im-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/opencut-im/conventions/opencut-im-conventions.yml
  title: ''
  type: Conventions
  url: conventions/opencut-im-conventions.yml
- group: auth
  href: https://artifacts.apis.io/opencut-im/authentication/opencut-im-authentication.yml
  title: ''
  type: Authentication
  url: authentication/opencut-im-authentication.yml
- group: auth
  href: https://artifacts.apis.io/opencut-im/scopes/opencut-im-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/opencut-im-scopes.yml
- group: operate
  href: https://artifacts.apis.io/opencut-im/lifecycle/opencut-im-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/opencut-im-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/opencut-im/lifecycle/opencut-im-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/opencut-im-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/opencut-im/conformance/opencut-im-conformance.yml
  title: ''
  type: Conformance
  url: conformance/opencut-im-conformance.yml
- group: agent
  href: https://artifacts.apis.io/opencut-im/llms/opencut-im-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/opencut-im-llms.txt
- group: agent
  href: https://artifacts.apis.io/opencut-im/mcp/opencut-im-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/opencut-im-mcp.yml
- group: agent
  href: https://artifacts.apis.io/opencut-im/well-known/opencut-im-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/opencut-im-well-known.yml
- group: other
  href: https://artifacts.apis.io/opencut-im/hosts/opencut-im-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/opencut-im-hosts.yml
- group: build
  href: https://artifacts.apis.io/opencut-im/integrations/opencut-im-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/opencut-im-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/opencut-im/vendors/opencut-im-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/opencut-im-vendors.yml
- group: auth
  href: https://artifacts.apis.io/opencut-im/security/opencut-im-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/opencut-im-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://opencut.im
- group: docs
  title: ''
  type: Documentation
  url: https://opencut.im/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://opencut.im/pricing
- group: operate
  title: ''
  type: Support
  url: https://opencut.im/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://opencut.im/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://opencut.im/privacy-policy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://opencut.im/mcp
  - status: 200
    url: https://opencut.im
  reason: partner-login
  state: gated
created: '2026-12-24'
description: OpenCut.im is an independent browser-based timeline video editor that lets creators cut, trim, split and reorder clips across video, overlay and audio tracks, add titles and music, remove silent stretches and export MP4 files rendered on the device. Optional AI add-ons for auto captions, caption translation and text-to-speech voiceovers run against a credit balance, and the company publishes an MCP server so the editor can be driven from agents such as Claude or ChatGPT. The product is not affiliated with the OpenCut open-source editor.
image: https://opencut.im/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at opencut.im over streamable HTTP requiring OAuth; 10 tools listed.
  name: OpenCut.im MCP
  slug: opencut-im-mcp
modified: '2026-12-24'
name: OpenCut.im
nav: Providers
network: true
overview: 'OpenCut.im is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Video Editing, Browser-based Video Editor, Timeline Editor, AI Captions, and Caption Translation.


  OpenCut.im''s developer surface includes authentication, documentation, pricing, support, and 16 more developer resources.'
plans:
- name: OpenCut.im Plans Pricing
  plan_count: 10
  slug: opencut-im-plans-pricing
random_paper: 25
rate_limits:
- limit_count: 0
  name: OpenCut.im Rate Limits
  slug: opencut-im-rate-limits
scopes:
- name: OpenCut.im Scopes
  scope_count: 4
  slug: opencut-im-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 25.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.05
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
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 7.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OpenCut.im Authentication
  slug: opencut-im-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: OpenCut.im Domain Security
  slug: opencut-im-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: opencut-im
tags:
- Video Editing
- Browser-based Video Editor
- Timeline Editor
- AI Captions
- Caption Translation
- Text-to-Speech Voiceover
- MP4 Export
- Silence Remover
- MCP Server
website: https://opencut.im
---
