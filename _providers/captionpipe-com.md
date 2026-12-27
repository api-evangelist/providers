---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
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
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'REST API for burned-in video captioning, documented at captionpipe.com/docs with base https://api.captionpipe.com/v1: POST /v1/create_upload, POST /v1/caption_video, GET /v1/jobs, GET /v1/jobs/{id} an'
  name: CaptionPipe REST API
  slug: captionpipe-rest-api
- description: 'Remote MCP server (streamable HTTP) at https://api.captionpipe.com/mcp exposing the same captioning tools as the REST API (create_upload, caption_video, job lookup, history, render_captions). Sign-in '
  name: CaptionPipe MCP Server
  slug: captionpipe-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/captionpipe-com/rate-limits/captionpipe-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/captionpipe-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/captionpipe-com/plans/captionpipe-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/captionpipe-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/captionpipe-com/conventions/captionpipe-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/captionpipe-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/captionpipe-com/conventions/captionpipe-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/captionpipe-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/captionpipe-com/authentication/captionpipe-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/captionpipe-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/captionpipe-com/errors/captionpipe-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/captionpipe-com-error-codes.yml
- group: agent
  href: https://artifacts.apis.io/captionpipe-com/llms/captionpipe-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/captionpipe-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/captionpipe-com/mcp/captionpipe-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/captionpipe-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/captionpipe-com/well-known/captionpipe-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/captionpipe-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/captionpipe-com/hosts/captionpipe-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/captionpipe-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/captionpipe-com/integrations/captionpipe-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/captionpipe-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/captionpipe-com/vendors/captionpipe-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/captionpipe-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/captionpipe-com/security/captionpipe-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/captionpipe-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://captionpipe.com/
- group: docs
  title: ''
  type: Documentation
  url: https://captionpipe.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://captionpipe.com/pricing
- group: start
  title: ''
  type: Login
  url: https://app.captionpipe.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://captionpipe.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://captionpipe.com/privacy
- group: commercial
  href: https://artifacts.apis.io/captionpipe-com/terms/captionpipe-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/captionpipe-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/captionpipe-com/privacy/captionpipe-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/captionpipe-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/captionpipe-com/eligibility/captionpipe-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/captionpipe-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/captionpipe-com/ai-preferences/captionpipe-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/captionpipe-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/captionpipe-com/data-license/captionpipe-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/captionpipe-com-data-license.yml
created: '2026-11-03'
description: CaptionPipe is a video captioning API and MCP server operated by Mobile Tech Media, LLC (a Wyoming, USA limited liability company). Pass a video URL or upload a file and get back a burned-in captioned MP4 plus SRT, VTT, ASS subtitle files and per-word timings in one call. It is exposed as a remote MCP server (https://api.captionpipe.com/mcp) and a REST API (https://api.captionpipe.com/v1), built for agents (Claude Code, Codex, Cursor, VS Code) and automation tools such as n8n, Zapier and Make, with caption presets, custom dictionaries and per-second metered billing.
image: https://captionpipe.com/icon1.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.captionpipe.com over streamable HTTP requiring OAuth; 5 tools listed.
  name: CaptionPipe MCP Server
  slug: captionpipe-mcp-server
modified: '2026-11-03'
name: CaptionPipe
nav: Providers
network: true
overview: 'CaptionPipe is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, Captions, Subtitles, and Transcription.


  CaptionPipe''s developer surface includes authentication, documentation, pricing, and 21 more developer resources.'
plans:
- name: CaptionPipe Plans Pricing
  plan_count: 2
  slug: captionpipe-com-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 2
  name: CaptionPipe Rate Limits
  slug: captionpipe-com-rate-limits
score:
  band: thin
  composite: 27.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 27.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.79
  coverage:
    artifact_dirs: 20
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/captionpipe-com/captionpipe-com-2026-12-08T195346.png
security:
- kind: authentication
  name: CaptionPipe Authentication
  slug: captionpipe-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: CaptionPipe Domain Security
  slug: captionpipe-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: captionpipe-com
tags:
- Company
- Video
- Captions
- Subtitles
- Transcription
- MCP
- Automation
- AI Agents
website: https://captionpipe.com/
---
