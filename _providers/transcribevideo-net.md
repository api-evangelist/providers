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
    error_semantics: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server that lets Claude, ChatGPT, Cursor, VS Code, Codex or Windsurf send a video or audio file to a Transcribe Video account and read back a transcript with speakers and ti
  name: Transcribe Video MCP Server
  slug: transcribe-video-mcp
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/transcribevideo-net/authentication/transcribevideo-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/transcribevideo-net-authentication.yml
- group: auth
  href: https://artifacts.apis.io/transcribevideo-net/scopes/transcribevideo-net-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/transcribevideo-net-scopes.yml
- group: agent
  href: https://artifacts.apis.io/transcribevideo-net/mcp/transcribevideo-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/transcribevideo-net-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/transcribevideo-net/plans/transcribevideo-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/transcribevideo-net-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/transcribevideo-net/llms/transcribevideo-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transcribevideo-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/transcribevideo-net/well-known/transcribevideo-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/transcribevideo-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/transcribevideo-net/hosts/transcribevideo-net-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/transcribevideo-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/transcribevideo-net/vendors/transcribevideo-net-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/transcribevideo-net-vendors.yml
- group: auth
  href: https://artifacts.apis.io/transcribevideo-net/security/transcribevideo-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transcribevideo-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://transcribevideo.net
- group: docs
  title: ''
  type: Documentation
  url: https://transcribevideo.net/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://transcribevideo.net/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://transcribevideo.net/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://transcribevideo.net/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://transcribevideo.net/support
- group: company
  title: ''
  type: Blog
  url: https://transcribevideo.net/blog
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://transcribevideo.net/mcp
  - status: 200
    url: https://transcribevideo.net
  reason: partner-login
  state: gated
created: '2026-12-13'
description: TranscribeVideo.net offers an online video and audio transcription service that runs in the browser. Users can upload audio up to 60 minutes or video up to 10 minutes, receive timed transcripts with speaker labels, and export to TXT, DOCX, SRT, VTT or Markdown. Optional translation into 31 languages and AI‑generated summaries are available. The platform provides free credits for a trial and paid plans based on minutes transcribed, with private storage and automatic refunds for failed jobs.
image: https://transcribevideo.net/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at transcribevideo.net over streamable HTTP requiring OAuth; 7 tools listed.
  name: Transcribe Video MCP Server
  slug: transcribe-video-mcp-server
modified: '2026-12-21'
name: Transcribe Video
nav: Providers
network: true
overview: 'Transcribe Video is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Transcription, Video, Audio, and Speech-to-Text.


  Transcribe Video''s developer surface includes authentication, documentation, pricing, support, engineering blog, and 11 more developer resources.'
plans:
- name: Transcribe Video Plans Pricing
  plan_count: 2
  slug: transcribevideo-net-plans-pricing
random_paper: 16
scopes:
- name: Transcribe Video Scopes
  scope_count: 4
  slug: transcribevideo-net-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 23.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.58
      facet: regulatory
      mean: 15.1
      score: 25.6
      weight: 0.15
    base: 21.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.18
  coverage:
    artifact_dirs: 12
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.6
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Transcribe Video Authentication
  slug: transcribevideo-net-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Transcribe Video Domain Security
  slug: transcribevideo-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: transcribevideo-net
tags:
- Company
- Transcription
- Video
- Audio
- Speech-to-Text
- Software-as-a-Service
website: https://transcribevideo.net
---
