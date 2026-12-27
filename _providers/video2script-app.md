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
- description: Remote Model Context Protocol server (Streamable HTTP) that lets an assistant list the scripts made in the Video2Script studio, open one as scenes or as an A/V script, screenplay, shot list or voice-o
  name: Video2Script MCP Server
  slug: video2script-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/video2script-app/rate-limits/video2script-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/video2script-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/video2script-app/plans/video2script-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/video2script-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/video2script-app/conventions/video2script-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/video2script-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/video2script-app/authentication/video2script-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/video2script-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/video2script-app/scopes/video2script-app-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/video2script-app-scopes.yml
- group: agent
  href: https://artifacts.apis.io/video2script-app/llms/video2script-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/video2script-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/video2script-app/mcp/video2script-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/video2script-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/video2script-app/well-known/video2script-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/video2script-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/video2script-app/hosts/video2script-app-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/video2script-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/video2script-app/vendors/video2script-app-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/video2script-app-vendors.yml
- group: auth
  href: https://artifacts.apis.io/video2script-app/security/video2script-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/video2script-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://video2script.app
- group: docs
  title: ''
  type: Documentation
  url: https://video2script.app/llms.txt
- group: start
  title: ''
  type: GettingStarted
  url: https://video2script.app/mcp-server
- group: company
  title: ''
  type: Blog
  url: https://video2script.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://video2script.app/pricing
- group: operate
  title: ''
  type: Support
  url: https://video2script.app/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://video2script.app/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://video2script.app/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://video2script.app/privacy-policy
- group: other
  title: ''
  type: NoticeAndAction
  url: https://video2script.app/acceptable-use
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://video2script.app/mcp
  - status: 200
    url: https://video2script.app
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Video2Script turns an uploaded video (or a link to a public YouTube, TikTok, Instagram, X or Facebook post) into a scene-by-scene script with timing, beat, shot size, camera move, on-screen text, spoken lines and sound notes, readable as scene cards, a two-column A/V script, a screenplay, a shot list or voice-over, and can rewrite a script for a new product on the same structure. Assistants connect through a remote MCP server secured with OAuth to list and read scripts, check credits and prices, and start product rewrites; jobs are billed in credits per minute of video.
image: https://video2script.app/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at video2script.app over streamable HTTP requiring OAuth; 5 tools listed.
  name: Video2Script
  slug: video2script
modified: '2026-12-24'
name: Video2Script
nav: Providers
network: true
overview: 'Video2Script is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Video, Artificial Intelligence, Scripts, and Transcription.


  Video2Script''s developer surface includes authentication, documentation, getting-started guide, engineering blog, pricing, support, and 15 more developer resources.'
plans:
- name: Video2Script Plans Pricing
  plan_count: 10
  slug: video2script-app-plans-pricing
random_paper: 12
rate_limits:
- limit_count: 3
  name: Video2Script Rate Limits
  slug: video2script-app-rate-limits
scopes:
- name: Video2Script Scopes
  scope_count: 4
  slug: video2script-app-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 31.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.34
      facet: regulatory
      mean: 15.1
      score: 30.7
      weight: 0.15
    base: 29.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.68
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
    developer_ergonomics: 39.5
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Video2Script Authentication
  slug: video2script-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Video2Script Domain Security
  slug: video2script-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: video2script-app
tags:
- Company
- Video
- Artificial Intelligence
- Scripts
- Transcription
- MCP
- Content Creation
website: https://video2script.app
---
