---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
    idempotency: false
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://prod.dashboard.nexlev.io
  baseurl_source: declared
  description: 'REST API for YouTube channel and video intelligence: channel metadata, analytics, geography and revenue estimates, videos, shorts, playlists and outliers, video details, comments, transcripts, subtitl'
  name: NexLev API
  slug: nexlev-io-api
- description: Remote Model Context Protocol server exposing NexLev's YouTube research tools (channel analytics, niche finder search, similar channels and videos, transcripts, monetization checks, CMS networks, swip
  name: NexLev MCP
  slug: nexlev-mcp
artifact_total: 18
common:
- group: build
  href: https://artifacts.apis.io/nexlev-io/integrations/nexlev-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/nexlev-io-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/nexlev-io/rate-limits/nexlev-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nexlev-io-rate-limits.yml
- group: operate
  href: https://artifacts.apis.io/nexlev-io/rate-limits/nexlev-io-mcp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/nexlev-io-mcp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/nexlev-io/plans/nexlev-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/nexlev-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/nexlev-io/rules/nexlev-io-rules.yml
  title: ''
  type: Spectral
  url: rules/nexlev-io-rules.yml
- group: design
  href: https://artifacts.apis.io/nexlev-io/json-ld/nexlev-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/nexlev-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/nexlev-io/vocabulary/nexlev-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/nexlev-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/nexlev-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/nexlev-io/data-model/nexlev-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/nexlev-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/nexlev-io/conventions/nexlev-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/nexlev-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/nexlev-io/authentication/nexlev-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/nexlev-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/nexlev-io/errors/nexlev-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/nexlev-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/nexlev-io/conformance/nexlev-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/nexlev-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/nexlev-io/llms/nexlev-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nexlev-io-llms.txt
- group: build
  href: https://artifacts.apis.io/nexlev-io/mcp/nexlev-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/nexlev-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/nexlev-io/mcp/nexlev-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/nexlev-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/nexlev-io/well-known/nexlev-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/nexlev-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/nexlev-io/hosts/nexlev-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/nexlev-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/nexlev-io/vendors/nexlev-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/nexlev-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/nexlev-io/packages/nexlev-io-packages.yml
  title: ''
  type: SDKs
  url: packages/nexlev-io-packages.yml
- group: build
  href: https://artifacts.apis.io/nexlev-io/packages/nexlev-io-packages.yml
  title: ''
  type: Packages
  url: packages/nexlev-io-packages.yml
- group: company
  title: ''
  type: Website
  url: https://www.nexlev.io/
- group: auth
  href: https://artifacts.apis.io/nexlev-io/security/nexlev-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexlev-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.nexlev.io/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.nexlev.io/docs/api/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.nexlev.io/docs/api/quickstart
- group: operate
  title: ''
  type: Support
  url: https://docs.nexlev.io/docs/troubleshooting/overview
- group: company
  title: ''
  type: Blog
  url: https://blog.nexlev.io/
- group: company
  title: ''
  type: Blog
  url: https://www.nexlev.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nexlev.io/pricing
- group: start
  title: ''
  type: Login
  url: https://dashboard.nexlev.io/auth
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nexlev.io/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nexlev.io/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.nexlev.io/privacy-policy
created: '2026-12-25'
description: 'NexLev (Nexlev Analytics LLP, registered in the United Kingdom) builds YouTube research and analytics tools for creators, with a focus on faceless channels: a Niche Finder, a Chrome extension, Video Lab, CMS network directory and channel analytics built on public YouTube data. Developers and agents reach it three ways: the NexLev API (Bearer API key, quota-metered REST endpoints for channel, video, transcript, similar-channel and YouTube search data), a remote NexLev MCP server over Streamable HTTP with OAuth or API-key auth for Claude, ChatGPT, Codex and other MCP clients, and an official n8n community node.'
image: https://docs.nexlev.io/opengraph-image
json_schemas:
- name: GetApiExternalChannelsOutliersResponse
  property_count: 5
  slug: nexlev-io-get-api-external-channels-outliers-response
- name: GetApiExternalChannelsPlaylistsResponse
  property_count: 4
  slug: nexlev-io-get-api-external-channels-playlists-response
- name: GetApiExternalChannelsShortsResponse
  property_count: 4
  slug: nexlev-io-get-api-external-channels-shorts-response
- name: GetApiExternalChannelsVideosResponse
  property_count: 4
  slug: nexlev-io-get-api-external-channels-videos-response
- name: GetApiExternalShortsDetailsResponse
  property_count: 21
  slug: nexlev-io-get-api-external-shorts-details-response
- name: PostApiExternalSimilarThumbnailsSearchResponse
  property_count: 12
  slug: nexlev-io-post-api-external-similar-thumbnails-search-response
jsonld:
- class_count: 32
  name: Nexlev Io Context
  property_count: 108
  slug: nexlev-io-context
layout: provider
mcp_servers:
- description: Remote MCP server at prod.dashboard.nexlev.io over streamable HTTP requiring OAuth; 78 tools listed.
  name: NexLev MCP
  slug: nexlev-mcp
modified: '2026-12-25'
name: NexLev
nav: Providers
network: true
overview: 'NexLev is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include YouTube, Creator Tools, Analytics, Video, and Niche Research.


  The NexLev catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  NexLev''s developer surface includes authentication, documentation, getting-started guide, API reference, support, engineering blog, pricing, and 27 more developer resources.'
plans:
- name: NexLev Plans Pricing
  plan_count: 6
  slug: nexlev-io-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 210
  name: NexLev Mcp Rate Limits
  slug: nexlev-io-mcp-rate-limits
- limit_count: 3
  name: NexLev Rate Limits
  slug: nexlev-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: NexLev API Rules
  rule_count: 47
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 3
  slug: nexlev-io-rules
score:
  band: developing
  composite: 45.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 15.1
      score: 21.3
      weight: 0.15
    base: 44.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.69
  coverage:
    artifact_dirs: 23
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 55.2
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: NexLev Authentication
  slug: nexlev-io-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: NexLev Domain Security
  slug: nexlev-io-domain-security
  summary_line: TLSv1.3
skill_count: 2
skills:
- name: find-competitor-channels
  slug: nexlev-io-find-competitor-channels
  url: https://artifacts.apis.io/nexlev-io/skills/nexlev-io-find-competitor-channels.md
- name: research-youtube-channel
  slug: nexlev-io-research-youtube-channel
  url: https://artifacts.apis.io/nexlev-io/skills/nexlev-io-research-youtube-channel.md
slug: nexlev-io
tags:
- YouTube
- Creator Tools
- Analytics
- Video
- Niche Research
- MCP
- AI Agents
- n8n
website: https://www.nexlev.io/
---
