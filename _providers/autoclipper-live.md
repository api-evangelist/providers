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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 63.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Autoclipper Agentic Access
  operation_count: 39
  slug: autoclipper-live-agentic-access
  summary_line: 39 operations · 16 acting
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server (live.autoclipper/clips) that lets AI assistants read the account, projects, libraries and clips, create and render clips, publish to linked social accounts, schedule
  name: Autoclipper Clips MCP Server
  slug: autoclipper-clips-mcp
- baseURL: https://api.autoclipper.live
  baseurl_source: declared
  description: Manually create clips on existing projects or trigger rendering for curated-but-unrendered clips.
  name: Autoclipper Clips API
  slug: autoclipper-live-clips-api
- baseURL: https://api.autoclipper.live
  baseurl_source: declared
  description: Browse and remix the shared pool of community-curated source videos. Cached downloads mean remixing skips the original yt-dlp/transcription/scene-detection work.
  name: Autoclipper Community Library API
  slug: autoclipper-live-community-library-api
- baseURL: https://api.autoclipper.live
  baseurl_source: declared
  description: The CPM API from Autoclipper, for cpm.
  name: Autoclipper CPM API
  slug: autoclipper-live-cpm-api
- baseURL: https://api.autoclipper.live
  baseurl_source: declared
  description: The Library API from Autoclipper, for library.
  name: Autoclipper Library API
  slug: autoclipper-live-library-api
- baseURL: https://api.autoclipper.live
  baseurl_source: declared
  description: The Link API from Autoclipper, for link.
  name: Autoclipper Link API
  slug: autoclipper-live-link-api
- baseURL: https://api.autoclipper.live
  baseurl_source: declared
  description: 'Partner integration endpoints for Networking Cortes. All routes use dual authentication: `Authorization: Bearer <key_id>` + `X-Signature: sha256=<hmac>` (HMAC-SHA256 of raw body with shared secret). P'
  name: Autoclipper Networking Cortes API
  slug: autoclipper-live-networking-cortes-api
- baseURL: https://api.autoclipper.live
  baseurl_source: declared
  description: Operations related to video projects and clip generation
  name: Autoclipper Projects API
  slug: autoclipper-live-projects-api
- baseURL: https://api.autoclipper.live
  baseurl_source: declared
  description: URL shortener for autoclipper.live links
  name: Autoclipper Short Links API
  slug: autoclipper-live-short-links-api
- baseURL: https://api.autoclipper.live
  baseurl_source: declared
  description: The Templates API from Autoclipper, for templates.
  name: Autoclipper Templates API
  slug: autoclipper-live-templates-api
- baseURL: https://api.autoclipper.live
  baseurl_source: declared
  description: The Usage API from Autoclipper, for usage.
  name: Autoclipper Usage API
  slug: autoclipper-live-usage-api
- baseURL: https://api.autoclipper.live
  baseurl_source: declared
  description: Webhook notifications sent when project processing is complete
  name: Autoclipper Webhooks API
  slug: autoclipper-live-webhooks-api
artifact_total: 31
asyncapis:
- description: ''
  name: Autoclipper Live Webhooks
  slug: autoclipper-live-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/autoclipper-live/agentic-access/autoclipper-live-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/autoclipper-live-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/autoclipper-live/rate-limits/autoclipper-live-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/autoclipper-live-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/autoclipper-live/plans/autoclipper-live-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autoclipper-live-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/autoclipper-live/rules/autoclipper-live-rules.yml
  title: ''
  type: Spectral
  url: rules/autoclipper-live-rules.yml
- group: design
  href: https://artifacts.apis.io/autoclipper-live/json-ld/autoclipper-live-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/autoclipper-live-context.jsonld
- group: design
  href: https://artifacts.apis.io/autoclipper-live/vocabulary/autoclipper-live-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/autoclipper-live-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/autoclipper-live/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/autoclipper-live/asyncapi/autoclipper-live-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/autoclipper-live-webhooks.yml
- group: design
  href: https://artifacts.apis.io/autoclipper-live/data-model/autoclipper-live-data-model.yml
  title: ''
  type: DataModel
  url: data-model/autoclipper-live-data-model.yml
- group: operate
  href: https://artifacts.apis.io/autoclipper-live/changelog/autoclipper-live-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/autoclipper-live-changelog.yml
- group: design
  href: https://artifacts.apis.io/autoclipper-live/conventions/autoclipper-live-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/autoclipper-live-conventions.yml
- group: design
  href: https://artifacts.apis.io/autoclipper-live/conventions/autoclipper-live-conventions.yml
  title: ''
  type: Conventions
  url: conventions/autoclipper-live-conventions.yml
- group: auth
  href: https://artifacts.apis.io/autoclipper-live/scopes/autoclipper-live-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/autoclipper-live-scopes.yml
- group: design
  href: https://artifacts.apis.io/autoclipper-live/lifecycle/autoclipper-live-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/autoclipper-live-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/autoclipper-live/errors/autoclipper-live-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/autoclipper-live-error-codes.yml
- group: design
  href: https://artifacts.apis.io/autoclipper-live/errors/autoclipper-live-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/autoclipper-live-problem-types.yml
- group: design
  href: https://artifacts.apis.io/autoclipper-live/conformance/autoclipper-live-conformance.yml
  title: ''
  type: Conformance
  url: conformance/autoclipper-live-conformance.yml
- group: agent
  href: https://artifacts.apis.io/autoclipper-live/llms/autoclipper-live-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autoclipper-live-llms.txt
- group: build
  href: https://artifacts.apis.io/autoclipper-live/mcp/autoclipper-live-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/autoclipper-live-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/autoclipper-live/mcp/autoclipper-live-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/autoclipper-live-mcp.yml
- group: agent
  href: https://artifacts.apis.io/autoclipper-live/well-known/autoclipper-live-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autoclipper-live-well-known.yml
- group: other
  href: https://artifacts.apis.io/autoclipper-live/hosts/autoclipper-live-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/autoclipper-live-hosts.yml
- group: build
  href: https://artifacts.apis.io/autoclipper-live/integrations/autoclipper-live-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/autoclipper-live-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/autoclipper-live/vendors/autoclipper-live-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/autoclipper-live-vendors.yml
- group: auth
  href: https://artifacts.apis.io/autoclipper-live/authentication/autoclipper-live-authentication.yml
  title: ''
  type: Authentication
  url: authentication/autoclipper-live-authentication.yml
- group: auth
  href: https://artifacts.apis.io/autoclipper-live/security/autoclipper-live-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autoclipper-live-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://autoclipper.live/en
- group: docs
  title: ''
  type: Documentation
  url: https://www.postman.com/autoclipper/autoclipper-api/overview
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/autoclipper/autoclipper-api/overview
- group: company
  title: ''
  type: Blog
  url: https://autoclipper.live/en/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://autoclipper.live/en/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.autoclipper.live/privacy?lng=en
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.autoclipper.live/terms?lng=en
- group: operate
  title: ''
  type: ChangeLog
  url: https://autoclipper.live/en/updates
- group: agent
  title: ''
  type: LLMsTxt
  url: https://autoclipper.live/llms.txt
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://app.autoclipper.live/privacy?lng=en
- group: company
  title: ''
  type: About
  url: https://autoclipper.live/en/about
created: '2026-12-24'
description: 'Autoclipper is a Brazilian AI video clipping platform that turns one long video (podcast, livestream, interview, webinar) into ready-to-post vertical clips for TikTok, Instagram Reels and YouTube Shorts, with animated captions, AI reframing and a virality score. It also runs a clipper marketplace: a shared community library and paid-per-view (CPM) clipping campaigns. Developers get a REST API (projects, clips, renders, community library, CPM campaigns, short links) and a remote OAuth-protected MCP server listed in the official MCP Registry.'
image: https://autoclipper.live/images/og-eco-en-v2.png
json_schemas:
- name: CommunityLibrary
  property_count: 16
  slug: autoclipper-live-community-library
- name: CreateProjectRequest
  property_count: 13
  slug: autoclipper-live-create-project-request
- name: NcEventEnvelope
  property_count: 6
  slug: autoclipper-live-nc-event-envelope
- name: Project
  property_count: 13
  slug: autoclipper-live-project
- name: RemixCommunityLibraryRequest
  property_count: 11
  slug: autoclipper-live-remix-community-library-request
- name: SubtitleConfig
  property_count: 15
  slug: autoclipper-live-subtitle-config
jsonld:
- class_count: 16
  name: Autoclipper Live Context
  property_count: 72
  slug: autoclipper-live-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.autoclipper.live over streamable HTTP requiring OAuth; 52 tools listed.
  name: Autoclipper MCP Server
  slug: live-autoclipper-clips
modified: '2026-12-24'
name: Autoclipper
nav: Providers
network: true
overview: 'Autoclipper publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Clips API, Community Library API, CPM API, and 9 more. Tagged areas include Company, Video, Artificial Intelligence, Video Editing, and Short-Form Video.


  The Autoclipper catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Autoclipper''s developer surface includes changelog, authentication, documentation, engineering blog, pricing, and 32 more developer resources.'
plans:
- name: Autoclipper Plans Pricing
  plan_count: 4
  slug: autoclipper-live-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 2
  name: Autoclipper Rate Limits
  slug: autoclipper-live-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: Autoclipper API Rules
  rule_count: 63
  severity_counts:
    error: 53
    hint: 0
    info: 4
    warn: 6
  slug: autoclipper-live-rules
scopes:
- name: Autoclipper Scopes
  scope_count: 8
  slug: autoclipper-live-scopes
  summary_line: 8 scopes
score:
  band: developing
  composite: 52.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.31
      facet: regulatory
      mean: 15.1
      score: 30.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.44
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 77.1
    developer_ergonomics: 29.7
    discoverability: 75.0
    operational_transparency: 40.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 90.9
      total: 11
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Autoclipper Authentication
  slug: autoclipper-live-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Autoclipper Domain Security
  slug: autoclipper-live-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: autoclipper-live-create-clips-from-video
  slug: autoclipper-live-create-clips-from-video
  url: https://artifacts.apis.io/autoclipper-live/skills/autoclipper-live-create-clips-from-video.md
- name: autoclipper-live-remix-community-library
  slug: autoclipper-live-remix-community-library
  url: https://artifacts.apis.io/autoclipper-live/skills/autoclipper-live-remix-community-library.md
- name: autoclipper-live-submit-to-cpm-campaign
  slug: autoclipper-live-submit-to-cpm-campaign
  url: https://artifacts.apis.io/autoclipper-live/skills/autoclipper-live-submit-to-cpm-campaign.md
slug: autoclipper-live
tags:
- Company
- Video
- Artificial Intelligence
- Video Editing
- Short-Form Video
- Content Creation
- Social Media
- MCP
website: https://autoclipper.live/en
---
