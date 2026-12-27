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
- description: 'Remote Model Context Protocol server (Streamable HTTP) that lets an assistant generate a new score from a brief, edit, transpose, read, save and share scores in a Sonato.net account. Authorisation is '
  name: Sonato.net MCP Server
  slug: sonato-net-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/sonato-net/rate-limits/sonato-net-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sonato-net-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sonato-net/plans/sonato-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sonato-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sonato-net/conventions/sonato-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sonato-net-conventions.yml
- group: auth
  href: https://artifacts.apis.io/sonato-net/authentication/sonato-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sonato-net-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sonato-net/scopes/sonato-net-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/sonato-net-scopes.yml
- group: design
  href: https://artifacts.apis.io/sonato-net/conformance/sonato-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sonato-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sonato-net/llms/sonato-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sonato-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/sonato-net/mcp/sonato-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sonato-net-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sonato-net/well-known/sonato-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sonato-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/sonato-net/hosts/sonato-net-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sonato-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/sonato-net/vendors/sonato-net-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sonato-net-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://sonato.net
- group: docs
  title: ''
  type: Documentation
  url: https://sonato.net/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://sonato.net/pricing
- group: operate
  title: ''
  type: Support
  url: https://sonato.net/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sonato.net/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sonato.net/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://sonato.net/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://sonato.net/acceptable-use
- group: auth
  href: https://artifacts.apis.io/sonato-net/security/sonato-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sonato-net-domain-security.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://sonato.net/mcp
  - status: 200
    url: https://sonato.net
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'Sonato.net is a browser-based sheet music maker: users write notes by palette or typed letter names over ABC notation, hear playback, transpose by semitones or for B-flat, E-flat and F instruments, import ABC, MusicXML and MIDI, and export PDF, MIDI, MusicXML and ABC free without watermark. With credits, an AI (Gemini models) writes a new editable score from a short brief or edits the open one, with every score checked for bar lengths, voices and instrument ranges and refunded if it fails. Developers and AI assistants reach it through a remote MCP server at https://sonato.net/mcp secured with OAuth (PKCE, dynamic client registration); API keys are not offered.'
image: https://sonato.net/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at sonato.net over streamable HTTP requiring OAuth; 6 tools listed.
  name: Sonato.net MCP server
  slug: sonato-net
modified: '2026-12-24'
name: Sonato.net
nav: Providers
network: true
overview: 'Sonato.net is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Music, Sheet Music, Music Notation, and Generative AI.


  Sonato.net''s developer surface includes authentication, documentation, pricing, support, and 16 more developer resources.'
plans:
- name: Sonato.net Plans Pricing
  plan_count: 10
  slug: sonato-net-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 4
  name: Sonato.net Rate Limits
  slug: sonato-net-rate-limits
scopes:
- name: Sonato.net Scopes
  scope_count: 4
  slug: sonato-net-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.42
      facet: regulatory
      mean: 17.9
      score: 34.0
      weight: 0.15
    base: 28.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.16
  coverage:
    artifact_dirs: 14
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 34.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Sonato.net Authentication
  slug: sonato-net-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Sonato.net Domain Security
  slug: sonato-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sonato-net
tags:
- Company
- Music
- Sheet Music
- Music Notation
- Generative AI
- MCP
- OAuth
website: https://sonato.net
---
