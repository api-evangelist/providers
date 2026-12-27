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
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted remote MCP server (streamable HTTP) that lets Claude, ChatGPT, Claude Code, Cursor, VS Code, Codex and other MCP clients manage a Roblox game in ClipClip: read each game''s checklist and Roblox '
  name: ClipClip MCP Server
  slug: clipclip-mcp
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/clipclip-io/plans/clipclip-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/clipclip-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/clipclip-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/clipclip-io/conventions/clipclip-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/clipclip-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/clipclip-io/authentication/clipclip-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/clipclip-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/clipclip-io/scopes/clipclip-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/clipclip-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/clipclip-io/conformance/clipclip-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/clipclip-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/clipclip-io/llms/clipclip-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/clipclip-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/clipclip-io/mcp/clipclip-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/clipclip-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/clipclip-io/well-known/clipclip-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/clipclip-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/clipclip-io/hosts/clipclip-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/clipclip-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/clipclip-io/integrations/clipclip-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/clipclip-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/clipclip-io/vendors/clipclip-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/clipclip-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/clipclip-io/security/clipclip-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/clipclip-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://clipclip.io/
- group: docs
  title: ''
  type: Documentation
  url: https://clipclip.io/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://clipclip.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://clipclip.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://clipclip.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://clipclip.io/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/clipclip-io
- group: start
  title: ''
  type: Login
  url: https://app.clipclip.io/signin
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@ClipClipOff
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://clipclip.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://clipclip.io/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://clipclip.io/privacy
created: '2026-12-24'
description: ClipClip (ClipClip for Roblox) is a Paris, France based tool for people who make Roblox games and want players for them. Its AI, Snip, turns real gameplay into TikTok, Reels and Shorts clips, thumbnails, icons and the game page video, and runs and tests Roblox ads. Developers and AI agents reach it through a hosted, OAuth-secured MCP server at mcp.clipclip.io (listed in the Official MCP Registry as io.clipclip/mcp) that reads game status and numbers, makes media for credits, publishes names, descriptions and icons to Roblox, runs ads and posts clips. ClipClip is not affiliated with Roblox Corporation.
image: https://clipclip.io/share/clipclip.jpg?v=cc72740544
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.clipclip.io over streamable HTTP requiring OAuth; 27 tools listed.
  name: ClipClip MCP
  slug: io-clipclip-mcp
modified: '2026-12-24'
name: ClipClip
nav: Providers
network: true
overview: 'ClipClip is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Roblox, Game Marketing, Video, and Advertising.


  ClipClip''s developer surface includes authentication, documentation, pricing, support, YouTube channel, and 20 more developer resources.'
plans:
- name: ClipClip Plans Pricing
  plan_count: 3
  slug: clipclip-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: ClipClip Rate Limits
  slug: clipclip-io-rate-limits
scopes:
- name: ClipClip Scopes
  scope_count: 2
  slug: clipclip-io-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.34
      facet: regulatory
      mean: 15.1
      score: 37.4
      weight: 0.15
    base: 29.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.51
  coverage:
    artifact_dirs: 15
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 75.0
    operational_transparency: 4.8
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 37.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ClipClip Authentication
  slug: clipclip-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ClipClip Domain Security
  slug: clipclip-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: launch-roblox-game
  slug: clipclip-io-launch-roblox-game
  url: https://artifacts.apis.io/clipclip-io/skills/clipclip-io-launch-roblox-game.md
slug: clipclip-io
tags:
- Company
- Roblox
- Game Marketing
- Video
- Advertising
- MCP
- Artificial Intelligence
- Social Media
website: https://clipclip.io/
---
