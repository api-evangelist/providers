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
- description: Remote MCP server (Streamable HTTP) that lets AI assistants such as Claude, ChatGPT, Codex, Cursor, VS Code and Windsurf list prices and voices, design and save voices, voice scripts and dialogue, re-
  name: VoiceTTS.com MCP Server
  slug: voicetts-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/voicetts-com/rate-limits/voicetts-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/voicetts-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/voicetts-com/plans/voicetts-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/voicetts-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/voicetts-com/conventions/voicetts-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/voicetts-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/voicetts-com/authentication/voicetts-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/voicetts-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/voicetts-com/scopes/voicetts-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/voicetts-com-scopes.yml
- group: agent
  href: https://artifacts.apis.io/voicetts-com/llms/voicetts-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voicetts-com-llms.txt
- group: build
  href: https://artifacts.apis.io/voicetts-com/mcp/voicetts-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/voicetts-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/voicetts-com/mcp/voicetts-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/voicetts-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/voicetts-com/well-known/voicetts-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/voicetts-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/voicetts-com/hosts/voicetts-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/voicetts-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/voicetts-com/integrations/voicetts-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/voicetts-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/voicetts-com/vendors/voicetts-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/voicetts-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/voicetts-com/security/voicetts-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voicetts-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://voicetts.com
- group: docs
  title: ''
  type: Documentation
  url: https://voicetts.com/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://voicetts.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://voicetts.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://voicetts.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voicetts.com/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://voicetts.com/mcp-server
- group: other
  title: ''
  type: AITransparency
  url: https://voicetts.com/ai-narrator
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://voicetts.com/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://voicetts.com/terms-of-service
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://voicetts.com/mcp
  - status: 200
    url: https://voicetts.com
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'VoiceTTS.com is an independent text-to-voice service built around voice design: users describe a voice in words (age, accent, timbre, pace, mood), hear preview takes, keep one as a named voice, and turn text or documents into MP3 speech with chapter marks and SRT subtitles in English, Chinese, Spanish, Japanese and other languages, running on Qwen3-TTS and MiniMax Speech 2.6 HD models. Its programmatic surface is a remote MCP server at https://voicetts.com/mcp, authorized with OAuth 2.1 (PKCE and dynamic client registration), that lets AI assistants design voices, voice scripts and check credits on the user''s own account.'
image: https://voicetts.com/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at voicetts.com requiring OAuth; 8 tools listed.
  name: VoiceTTS.com MCP server
  slug: com-voicetts-mcp
modified: '2026-12-24'
name: VoiceTTS.com
nav: Providers
network: true
overview: 'VoiceTTS.com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Text-to-Speech, Voice, Artificial Intelligence, and MCP.


  VoiceTTS.com''s developer surface includes authentication, documentation, pricing, support, getting-started guide, and 18 more developer resources.'
plans:
- name: VoiceTTS.com Plans Pricing
  plan_count: 10
  slug: voicetts-com-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 4
  name: VoiceTTS.com Rate Limits
  slug: voicetts-com-rate-limits
scopes:
- name: VoiceTTS.com Scopes
  scope_count: 4
  slug: voicetts-com-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 31.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 17.9
      score: 33.1
      weight: 0.15
    base: 28.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.16
  coverage:
    artifact_dirs: 13
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: VoiceTTS.com Authentication
  slug: voicetts-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: VoiceTTS.com Domain Security
  slug: voicetts-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: voicetts-com
tags:
- Company
- Text-to-Speech
- Voice
- Artificial Intelligence
- MCP
- Audio
- Speech Synthesis
website: https://voicetts.com
---
