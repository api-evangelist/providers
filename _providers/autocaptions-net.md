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
  - sandbox
  trial: false
  try_now: true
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
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 47.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://autocaptions.net
  baseurl_source: declared
  description: Auto Captions API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: Auto Captions API
  slug: autocaptions-net-api
artifact_total: 14
common:
- group: operate
  href: https://artifacts.apis.io/autocaptions-net/rate-limits/autocaptions-net-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/autocaptions-net-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/autocaptions-net/plans/autocaptions-net-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/autocaptions-net-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/autocaptions-net/rules/autocaptions-net-rules.yml
  title: ''
  type: Spectral
  url: rules/autocaptions-net-rules.yml
- group: design
  href: https://artifacts.apis.io/autocaptions-net/json-ld/autocaptions-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/autocaptions-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/autocaptions-net/vocabulary/autocaptions-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/autocaptions-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/autocaptions-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/autocaptions-net/data-model/autocaptions-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/autocaptions-net-data-model.yml
- group: design
  href: https://artifacts.apis.io/autocaptions-net/conventions/autocaptions-net-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/autocaptions-net-conventions.yml
- group: design
  href: https://artifacts.apis.io/autocaptions-net/conventions/autocaptions-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/autocaptions-net-conventions.yml
- group: start
  href: https://artifacts.apis.io/autocaptions-net/sandbox/autocaptions-net-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/autocaptions-net-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/autocaptions-net/authentication/autocaptions-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/autocaptions-net-authentication.yml
- group: auth
  href: https://artifacts.apis.io/autocaptions-net/scopes/autocaptions-net-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/autocaptions-net-scopes.yml
- group: design
  href: https://artifacts.apis.io/autocaptions-net/lifecycle/autocaptions-net-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/autocaptions-net-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/autocaptions-net/errors/autocaptions-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/autocaptions-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/autocaptions-net/conformance/autocaptions-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/autocaptions-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/autocaptions-net/llms/autocaptions-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autocaptions-net-llms.txt
- group: build
  href: https://artifacts.apis.io/autocaptions-net/mcp/autocaptions-net-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/autocaptions-net-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/autocaptions-net/mcp/autocaptions-net-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/autocaptions-net-mcp.yml
- group: agent
  href: https://artifacts.apis.io/autocaptions-net/well-known/autocaptions-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autocaptions-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/autocaptions-net/hosts/autocaptions-net-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/autocaptions-net-hosts.yml
- group: build
  href: https://artifacts.apis.io/autocaptions-net/integrations/autocaptions-net-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/autocaptions-net-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/autocaptions-net/vendors/autocaptions-net-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/autocaptions-net-vendors.yml
- group: auth
  href: https://artifacts.apis.io/autocaptions-net/security/autocaptions-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autocaptions-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://autocaptions.net
- group: docs
  title: ''
  type: Documentation
  url: https://autocaptions.net/llms.txt
- group: docs
  title: ''
  type: APIReference
  url: https://autocaptions.net/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://autocaptions.net/pricing
- group: company
  title: ''
  type: Blog
  url: https://autocaptions.net/blog
- group: operate
  title: ''
  type: Support
  url: https://autocaptions.net/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://autocaptions.net/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://autocaptions.net/privacy-policy
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://autocaptions.net/mcp
  - status: 200
    url: https://autocaptions.net
  reason: partner-login
  state: gated
created: '2026-12-24'
description: Auto Captions is an online video captioning service that transcribes speech and burns word-by-word captions into short-form videos such as TikToks, Reels and talking-head clips. Users upload an MP4 or MOV up to ten minutes, pick a caption style, position and size, and receive a captioned MP4 along with SRT and VTT subtitle files. Jobs are priced from the measured video length, words can be corrected and a finished video can be re-rendered in another look without re-transcribing. The service exposes a studio UI, a documented HTTP API and an MCP server.
image: https://autocaptions.net/og.jpg
json_schemas:
- name: PostApiCaptionsJobsJobIdRestyleRequest
  property_count: 2
  slug: autocaptions-net-post-api-captions-jobs-job-id-restyle-request
- name: PostApiCaptionsJobsRequest
  property_count: 2
  slug: autocaptions-net-post-api-captions-jobs-request
- name: PostApiCaptionsSourcesRequest
  property_count: 2
  slug: autocaptions-net-post-api-captions-sources-request
jsonld:
- class_count: 3
  name: Autocaptions Net Context
  property_count: 5
  slug: autocaptions-net-context
layout: provider
mcp_servers:
- description: 'Remote MCP server (Streamable HTTP) that exposes the Auto Captions caption-job surface to MCP clients. OAuth sign-in from a browser-based client, or a Settings-generated API key as a Bearer token for '
  name: Auto Captions MCP Server
  slug: auto-captions-mcp-server
modified: '2026-12-24'
name: Auto Captions
nav: Providers
network: true
overview: 'Auto Captions is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Video, Captions, Subtitles, Transcription, and Speech-to-Text.


  The Auto Captions catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Auto Captions'' developer surface includes sandbox, authentication, documentation, API reference, pricing, engineering blog, support, and 24 more developer resources.'
plans:
- name: Auto Captions Plans Pricing
  plan_count: 14
  slug: autocaptions-net-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 3
  name: Auto Captions Rate Limits
  slug: autocaptions-net-rate-limits
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Auto Captions API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: autocaptions-net-rules
scopes:
- name: Auto Captions Scopes
  scope_count: 4
  slug: autocaptions-net-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 40.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.67
  coverage:
    artifact_dirs: 28
    catalog_earned: 80.8
    catalog_earned_first_party: 24.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 35.6
    contract_quality: 23.9
    developer_ergonomics: 43.6
    discoverability: 75.0
    operational_transparency: 28.6
  provenance:
    conformance: first-party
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
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Auto Captions Authentication
  slug: autocaptions-net-authentication
  summary_line: http/oauth2 · 2 schemes
- kind: domain-security
  name: Auto Captions Domain Security
  slug: autocaptions-net-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: caption-video
  slug: autocaptions-net-caption-video
  url: https://artifacts.apis.io/autocaptions-net/skills/autocaptions-net-caption-video.md
- name: restyle-video
  slug: autocaptions-net-restyle-video
  url: https://artifacts.apis.io/autocaptions-net/skills/autocaptions-net-restyle-video.md
slug: autocaptions-net
tags:
- Video
- Captions
- Subtitles
- Transcription
- Speech-to-Text
- SRT
- Video Editing
- MCP
website: https://autocaptions.net
---
