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
- description: Remote MCP server (Streamable HTTP, stateless) at https://convert.express/mcp that lets AI assistants such as Claude, ChatGPT, Codex and Cursor transcribe audio and video files or links, with no accou
  name: convert.express MCP Server
  slug: convert-express-mcp
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/convert-express/vendors/convert-express-vendors.yml
  title: ''
  type: Vendors
  url: vendors/convert-express-vendors.yml
- group: operate
  href: https://artifacts.apis.io/convert-express/rate-limits/convert-express-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/convert-express-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/convert-express/plans/convert-express-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/convert-express-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/convert-express/conventions/convert-express-conventions.yml
  title: ''
  type: Conventions
  url: conventions/convert-express-conventions.yml
- group: auth
  href: https://artifacts.apis.io/convert-express/authentication/convert-express-authentication.yml
  title: ''
  type: Authentication
  url: authentication/convert-express-authentication.yml
- group: agent
  href: https://artifacts.apis.io/convert-express/llms/convert-express-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/convert-express-llms.txt
- group: agent
  href: https://artifacts.apis.io/convert-express/mcp/convert-express-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/convert-express-mcp.yml
- group: agent
  href: https://artifacts.apis.io/convert-express/well-known/convert-express-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/convert-express-well-known.yml
- group: other
  href: https://artifacts.apis.io/convert-express/hosts/convert-express-hosts.yml
  title: ''
  type: Hosts
  url: hosts/convert-express-hosts.yml
- group: build
  href: https://artifacts.apis.io/convert-express/integrations/convert-express-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/convert-express-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/convert-express/security/convert-express-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/convert-express-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://convert.express/
- group: docs
  title: ''
  type: Documentation
  url: https://convert.express/agents
- group: start
  title: ''
  type: GettingStarted
  url: https://convert.express/learn/connect-ai-assistant-mcp
- group: operate
  title: ''
  type: Support
  url: https://convert.express/support
- group: operate
  title: ''
  type: FAQ
  url: https://convert.express/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://convert.express/pay-as-you-go
- group: commercial
  title: ''
  type: TermsOfService
  url: https://convert.express/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://convert.express/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/droozhok
- group: other
  title: ''
  type: Logo
  url: https://convert.express/logo-mark.svg
- group: commercial
  href: https://artifacts.apis.io/convert-express/terms/convert-express-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/convert-express-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/convert-express/privacy/convert-express-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/convert-express-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/convert-express/eligibility/convert-express-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/convert-express-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/convert-express/data-license/convert-express-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/convert-express-data-license.yml
created: '2026-11-04'
description: convert.express is a pay-as-you-go AI audio and video transcription service built by founder Alexey Babkin. It transcribes MP3, WAV, M4A, FLAC, MP4, MOV and other files (up to 2 GB) or pasted links such as YouTube, Dropbox and Google Drive in 65 languages using Microsoft MAI-Transcribe 2, OpenAI Whisper or Google Gemini 3.5 Transcribe, with speaker diarization, subtitles, summaries, action items and translation. It offers 10 free minutes daily and EUR 0.02 per minute after, with no subscription, and runs a remote MCP server at https://convert.express/mcp so AI assistants such as Claude, ChatGPT, Codex and Cursor can transcribe on a user's behalf. Files auto-delete after 24 hours and are not used for AI training.
image: https://convert.express/api/og
layout: provider
mcp_servers:
- description: Official remote MCP server for convert.express audio/video transcription. Tool list captured verbatim from a live tools/list call on 2026-11-04 (JSON-RPC initialize + tools/list only).
  name: convert.express MCP Server
  slug: convert-express-mcp-server
modified: '2026-11-04'
name: convert.express
nav: Providers
network: true
overview: 'convert.express is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Transcription, Speech-to-Text, Audio, and Video.


  convert.express'' developer surface includes authentication, documentation, getting-started guide, support, FAQ, pricing, and 19 more developer resources.'
plans:
- name: convert.express Plans Pricing
  plan_count: 2
  slug: convert-express-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 2
  name: convert.express Rate Limits
  slug: convert-express-rate-limits
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 29.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.94
  coverage:
    artifact_dirs: 19
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.9
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: convert.express Authentication
  slug: convert-express-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: convert.express Domain Security
  slug: convert-express-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: convert-express
tags:
- Company
- Transcription
- Speech-to-Text
- Audio
- Video
- Subtitles
- Artificial Intelligence
- MCP
website: https://convert.express/
---
