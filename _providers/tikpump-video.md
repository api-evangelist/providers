---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: TikPump Live Launch Feed Agentic Access
  operation_count: 6
  slug: tikpump-video-agentic-access
  summary_line: 6 operations · 2 acting
api_count: 1
apis:
- description: Streamable HTTP MCP server exposing the live TikPump feed, trend velocity rankings, clip card synthesis and Solana Blink actions as tools for agents.
  name: TikPump MCP Server
  slug: tikpump-mcp-server
- description: A2A v1.0 and v0.3 JSON-RPC agent endpoint for the TikPump feed, advertised by the agent card served from tikpump.video.
  name: TikPump A2A Agent
  slug: tikpump-a2a-agent
- baseURL: https://tikpump.video
  baseurl_source: declared
  description: The Actions API from TikPump Live Launch Feed, for actions.
  name: TikPump Live Launch Feed Actions API
  slug: tikpump-video-actions-api
- baseURL: https://tikpump.video
  baseurl_source: declared
  description: The Feed API from TikPump Live Launch Feed, for feed.
  name: TikPump Live Launch Feed Feed API
  slug: tikpump-video-feed-api
- baseURL: https://tikpump.video
  baseurl_source: declared
  description: The Health API from TikPump Live Launch Feed, for health.
  name: TikPump Live Launch Feed Health API
  slug: tikpump-video-health-api
- baseURL: https://tikpump.video
  baseurl_source: declared
  description: The X402 API from TikPump Live Launch Feed, for x402.
  name: TikPump Live Launch Feed X402 API
  slug: tikpump-video-x402-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/tikpump-video/agentic-access/tikpump-video-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tikpump-video-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/tikpump-video/rate-limits/tikpump-video-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/tikpump-video-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/tikpump-video/plans/tikpump-video-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/tikpump-video-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/tikpump-video/rules/tikpump-video-rules.yml
  title: ''
  type: Spectral
  url: rules/tikpump-video-rules.yml
- group: agent
  href: https://artifacts.apis.io/tikpump-video/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/tikpump-video/conventions/tikpump-video-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tikpump-video-conventions.yml
- group: auth
  href: https://artifacts.apis.io/tikpump-video/authentication/tikpump-video-authentication.yml
  title: ''
  type: Authentication
  url: authentication/tikpump-video-authentication.yml
- group: design
  href: https://artifacts.apis.io/tikpump-video/errors/tikpump-video-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tikpump-video-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tikpump-video/conformance/tikpump-video-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tikpump-video-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tikpump-video/llms/tikpump-video-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tikpump-video-llms.txt
- group: other
  href: https://artifacts.apis.io/tikpump-video/a2a/tikpump-video-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/tikpump-video-a2a.yml
- group: build
  href: https://artifacts.apis.io/tikpump-video/mcp/tikpump-video-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/tikpump-video-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/tikpump-video/well-known/tikpump-video-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tikpump-video-well-known.yml
- group: other
  href: https://artifacts.apis.io/tikpump-video/hosts/tikpump-video-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tikpump-video-hosts.yml
- group: other
  href: https://artifacts.apis.io/tikpump-video/vendors/tikpump-video-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tikpump-video-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tikpump-video/security/tikpump-video-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tikpump-video-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tikpump.video/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tikpump.video/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://tikpump.video/llms.txt
- group: commercial
  title: ''
  type: Pricing
  url: https://tikpump.video/.well-known/x402.json
created: '2026-12-24'
description: TikPump (tikpump.video) is a TikTok-style vertical 9:16 live feed of Solana token launches, Crystal Plum R2 AI trend clips and Holosol Pulse telemetry, operated as part of the Holosol fleet (holosol.xyz). It exposes a free JSON feed, Solana Actions v2.4 Blinks that return unsigned transactions, paid x402 v2 analytics endpoints settled in USDC on Solana, Base and X Layer, a Streamable HTTP MCP server and an A2A JSON-RPC agent endpoint.
image: https://tikpump.video/og.svg
layout: provider
mcp_servers:
- description: Streamable HTTP MCP server exposing live TikPump 9:16 Solana launches, Crystal Plum R2 AI trend clips, velocity derivatives, and Solana Blink actions.
  name: TikPump Live Launch Feed MCP Server
  slug: tikpump-video-mcp
modified: '2026-12-24'
name: TikPump Live Launch Feed
nav: Providers
network: true
overview: 'TikPump Live Launch Feed publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Actions API, Feed API, Health API, and 3 more. Tagged areas include Company, Solana, Cryptocurrency, Video, and MCP.


  The TikPump Live Launch Feed catalog on APIs.io includes 1 Spectral governance ruleset.


  TikPump Live Launch Feed''s developer surface includes authentication, documentation, pricing, and 17 more developer resources.'
plans:
- name: TikPump Live Launch Feed Plans Pricing
  plan_count: 3
  slug: tikpump-video-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 1
  name: TikPump Live Launch Feed Rate Limits
  slug: tikpump-video-rate-limits
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: TikPump Live Launch Feed API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: tikpump-video-rules
score:
  band: thin
  composite: 38.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 15.1
      score: 13.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 39.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.65
  coverage:
    artifact_dirs: 20
    catalog_earned: 61.5
    catalog_earned_first_party: 20.0
    catalog_gap: 53.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 22.7
    discoverability: 85.0
    operational_transparency: 19.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: TikPump Live Launch Feed Authentication
  slug: tikpump-video-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: TikPump Live Launch Feed Domain Security
  slug: tikpump-video-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: tikpump-build-launch-blink
  slug: tikpump-video-build-launch-blink
  url: https://artifacts.apis.io/tikpump-video/skills/tikpump-video-build-launch-blink.md
- name: tikpump-read-live-feed-and-velocity
  slug: tikpump-video-read-live-feed-and-velocity
  url: https://artifacts.apis.io/tikpump-video/skills/tikpump-video-read-live-feed-and-velocity.md
slug: tikpump-video
tags:
- Company
- Solana
- Cryptocurrency
- Video
- MCP
- x402
- A2A
- Blinks
- Trends
website: https://tikpump.video/
---
