---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - scopes
  - security
  - sandbox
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
- description: Streamable-HTTP MCP server that lets an assistant (Claude, Claude Code, ChatGPT, Codex, Cursor, VS Code, Windsurf) run the LiveStreamPusher.com post-stream VOD tools against the user's own account. Th
  name: LiveStreamPusher.com MCP server
  slug: livestreampushercom-mcp-server
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/livestreampusher-com/plans/livestreampusher-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/livestreampusher-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/livestreampusher-com/conventions/livestreampusher-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/livestreampusher-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/livestreampusher-com/sandbox/livestreampusher-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/livestreampusher-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/livestreampusher-com/authentication/livestreampusher-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/livestreampusher-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/livestreampusher-com/scopes/livestreampusher-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/livestreampusher-com-scopes.yml
- group: operate
  href: https://artifacts.apis.io/livestreampusher-com/lifecycle/livestreampusher-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/livestreampusher-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/livestreampusher-com/lifecycle/livestreampusher-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/livestreampusher-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/livestreampusher-com/conformance/livestreampusher-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/livestreampusher-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/livestreampusher-com/llms/livestreampusher-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/livestreampusher-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/livestreampusher-com/mcp/livestreampusher-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/livestreampusher-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/livestreampusher-com/well-known/livestreampusher-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/livestreampusher-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/livestreampusher-com/hosts/livestreampusher-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/livestreampusher-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/livestreampusher-com/integrations/livestreampusher-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/livestreampusher-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/livestreampusher-com/vendors/livestreampusher-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/livestreampusher-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/livestreampusher-com/security/livestreampusher-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/livestreampusher-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://livestreampusher.com
- group: docs
  title: ''
  type: Documentation
  url: https://livestreampusher.com/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://livestreampusher.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://livestreampusher.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://livestreampusher.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://livestreampusher.com/privacy-policy
created: '2026-12-24'
description: LiveStreamPusher.com is a browser-based multistream planner and post-stream AI toolkit for live streamers using OBS. Free in-browser tools pick target platforms (YouTube, Twitch, Kick, Facebook, LinkedIn or a custom RTMP server), generate OBS setup steps for a multiple-output plugin, calculate the upload bandwidth needed and check bitrate, keyframe interval, resolution and codec against each platform's published guidance, with no account or stream key stored on the service. Paid credit-based VOD tools run on the streamer's own recording and produce captions (SRT, VTT or text), highlight clips with per-clip subtitle files, title and description sets per platform, thumbnails and matching channel panel sets. A hosted MCP server lets Claude, ChatGPT, Codex, Cursor, VS Code and Windsurf run those VOD jobs from chat using the user's own credits.
image: https://livestreampusher.com/og.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at livestreampusher.com over streamable HTTP requiring OAuth; 9 tools listed.
  name: LiveStreamPusher.com MCP server
  slug: livestreampusher-com-mcp-server
modified: '2026-12-24'
name: LiveStreamPusher.com
nav: Providers
network: true
overview: 'LiveStreamPusher.com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Live Streaming, OBS, Multistream, RTMP, and Simulcasting.


  LiveStreamPusher.com''s developer surface includes sandbox, authentication, documentation, pricing, support, and 16 more developer resources.'
plans:
- name: LiveStreamPusher.com Plans Pricing
  plan_count: 10
  slug: livestreampusher-com-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 0
  name: LiveStreamPusher.com Rate Limits
  slug: livestreampusher-com-rate-limits
scopes:
- name: LiveStreamPusher.com Scopes
  scope_count: 4
  slug: livestreampusher-com-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 29.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 27.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.45
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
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
  name: LiveStreamPusher.com Authentication
  slug: livestreampusher-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: LiveStreamPusher.com Domain Security
  slug: livestreampusher-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: livestreampusher-com
tags:
- Live Streaming
- OBS
- Multistream
- RTMP
- Simulcasting
- AI Captions
- Video
- Clips
- VOD
- MCP
website: https://livestreampusher.com
---
