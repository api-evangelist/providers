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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP) for splitting a script into chapters and scenes and rendering it as a narrated video with music, captions and chapter cards, then fetching the MP4, chapters, SRT an
  name: Script to Video MCP Server
  slug: script-to-video-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/scripttovideo-ai/rate-limits/scripttovideo-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/scripttovideo-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/scripttovideo-ai/plans/scripttovideo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/scripttovideo-ai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/scripttovideo-ai/authentication/scripttovideo-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/scripttovideo-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/scripttovideo-ai/scopes/scripttovideo-ai-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/scripttovideo-ai-scopes.yml
- group: agent
  href: https://artifacts.apis.io/scripttovideo-ai/llms/scripttovideo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/scripttovideo-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/scripttovideo-ai/well-known/scripttovideo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/scripttovideo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/scripttovideo-ai/hosts/scripttovideo-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/scripttovideo-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/scripttovideo-ai/vendors/scripttovideo-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/scripttovideo-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/scripttovideo-ai/security/scripttovideo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scripttovideo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://scripttovideo.ai
- group: docs
  title: ''
  type: Documentation
  url: https://scripttovideo.ai/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://scripttovideo.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://scripttovideo.ai/blog
- group: operate
  title: ''
  type: Support
  url: https://scripttovideo.ai/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://scripttovideo.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://scripttovideo.ai/privacy-policy
- group: other
  title: ''
  type: AcceptableUsePolicy
  url: https://scripttovideo.ai/acceptable-use
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://scripttovideo.ai/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://scripttovideo.ai/acceptable-use
- group: other
  title: ''
  type: AITransparency
  url: https://scripttovideo.ai/acceptable-use
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://scripttovideo.ai/mcp
  - status: 200
    url: https://scripttovideo.ai
  reason: partner-login
  state: gated
created: '2026-12-24'
description: 'Script to Video (scripttovideo.ai) is a browser-based script-to-video AI service: a user pastes a finished script, it is split word for word into chapters and scenes, each scene gets an AI picture or a generated motion clip, an AI narrator reads the script, and an AI music bed, chapter cards and captions are added to produce an MP4 with SRT captions, YouTube chapter times and a thumbnail. It exposes a remote MCP server (Streamable HTTP, OAuth with PKCE) that lets Claude, ChatGPT, Cursor and other assistants split scripts, render videos and fetch results on the user''s own credits.'
image: https://scripttovideo.ai/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at scripttovideo.ai over streamable HTTP requiring OAuth; 7 tools listed.
  name: Script to Video MCP server
  slug: script-to-video
modified: '2026-12-24'
name: Script to Video
nav: Providers
network: true
overview: 'Script to Video is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video Generation, Artificial Intelligence, Narration, and MCP.


  Script to Video''s developer surface includes authentication, documentation, pricing, engineering blog, support, and 15 more developer resources.'
plans:
- name: Script to Video Plans Pricing
  plan_count: 14
  slug: scripttovideo-ai-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 4
  name: Script to Video Rate Limits
  slug: scripttovideo-ai-rate-limits
scopes:
- name: Script to Video Scopes
  scope_count: 4
  slug: scripttovideo-ai-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.28
      facet: regulatory
      mean: 17.9
      score: 33.1
      weight: 0.15
    base: 27.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.3
  coverage:
    artifact_dirs: 12
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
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
  name: Script to Video Authentication
  slug: scripttovideo-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Script to Video Domain Security
  slug: scripttovideo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: scripttovideo-ai
tags:
- Company
- Video Generation
- Artificial Intelligence
- Narration
- MCP
- Captions
website: https://scripttovideo.ai
---
