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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    idempotency: documented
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
  score: 36.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol server (Streamable HTTP, stateless) that lets AI agents upload, transcribe, edit, style and export captioned videos and SRT/VTT subtitle files. The docs list 14 tools (ge
  name: CaptionPro MCP Server
  slug: captionpro-mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/captionpro-io/rate-limits/captionpro-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/captionpro-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/captionpro-io/plans/captionpro-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/captionpro-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/captionpro-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/captionpro-io/conventions/captionpro-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/captionpro-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/captionpro-io/conventions/captionpro-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/captionpro-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/captionpro-io/authentication/captionpro-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/captionpro-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/captionpro-io/scopes/captionpro-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/captionpro-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/captionpro-io/errors/captionpro-io-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/captionpro-io-error-codes.yml
- group: design
  href: https://artifacts.apis.io/captionpro-io/conformance/captionpro-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/captionpro-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/captionpro-io/llms/captionpro-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/captionpro-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/captionpro-io/mcp/captionpro-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/captionpro-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/captionpro-io/well-known/captionpro-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/captionpro-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/captionpro-io/hosts/captionpro-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/captionpro-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/captionpro-io/vendors/captionpro-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/captionpro-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/captionpro-io/security/captionpro-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/captionpro-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://captionpro.io/
- group: docs
  title: ''
  type: Documentation
  url: https://captionpro.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://captionpro.io/docs/connect
- group: docs
  title: ''
  type: APIReference
  url: https://captionpro.io/docs/tools
- group: commercial
  title: ''
  type: Pricing
  url: https://captionpro.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://captionpro.io/support
- group: start
  title: ''
  type: Login
  url: https://captionpro.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://captionpro.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://captionpro.io/privacy
created: '2026-12-24'
description: CaptionPro is a web app and MCP service that adds automatic captions and subtitles to short videos, timing every word to the hundredth of a second. Users and AI agents (Claude, ChatGPT, Cursor and other MCP clients) can upload a video, transcribe it with speech-to-text, edit any word or its timing, pick one of several burned-in caption styles, and export an MP4 for TikTok, Reels, Shorts and X or an SRT/VTT subtitle file. Agent access runs through the CaptionPro MCP server at https://captionpro.io/api/mcp, and a free plan is available with no card required.
image: https://captionpro.io/opengraph-image.png
layout: provider
mcp_servers:
- description: Official remote MCP server (Streamable HTTP, stateless) for uploading, transcribing, editing, styling and exporting captioned videos and SRT/VTT files.
  name: CaptionPro MCP Server
  slug: captionpro-mcp-server
modified: '2026-12-24'
name: CaptionPro
nav: Providers
network: true
overview: 'CaptionPro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Captions, Subtitles, Video, and Speech-to-Text.


  CaptionPro''s developer surface includes authentication, documentation, getting-started guide, API reference, pricing, support, and 18 more developer resources.'
plans:
- name: CaptionPro Plans Pricing
  plan_count: 3
  slug: captionpro-io-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 12
  name: CaptionPro Rate Limits
  slug: captionpro-io-rate-limits
scopes:
- name: CaptionPro Scopes
  scope_count: 3
  slug: captionpro-io-scopes
  summary_line: 3 scopes
score:
  band: thin
  composite: 38.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 35.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.08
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
    developer_ergonomics: 51.2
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
    skills: first-party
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
  name: CaptionPro Authentication
  slug: captionpro-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CaptionPro Domain Security
  slug: captionpro-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: captionpro
  slug: captionpro-io-captionpro
  url: https://artifacts.apis.io/captionpro-io/skills/captionpro-io-captionpro.md
slug: captionpro-io
tags:
- Company
- Captions
- Subtitles
- Video
- Speech-to-Text
- Transcription
- MCP
- AI Agents
website: https://captionpro.io/
---
