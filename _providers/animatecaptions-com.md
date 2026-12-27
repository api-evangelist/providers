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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
  score: 26.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://animatecaptions.com/api/v1
  baseurl_source: declared
  description: 'Bearer-key REST API for creating caption jobs from a public video URL or a presigned upload, starting processing, polling job status, downloading the captioned MP4, listing and deleting jobs, reading '
  name: AnimateCaptions REST API
  slug: animatecaptions-rest-api
- description: Hosted Streamable HTTP Model Context Protocol server that lets AI agents list caption styles, create and start caption jobs, wait for completion, download the captioned video, list and delete jobs, an
  name: AnimateCaptions MCP Server
  slug: animatecaptions-mcp-server
artifact_total: 16
common:
- group: build
  href: https://artifacts.apis.io/animatecaptions-com/mcp/animatecaptions-com-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/animatecaptions-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/animatecaptions-com/mcp/animatecaptions-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/animatecaptions-com-mcp.yml
- group: operate
  href: https://artifacts.apis.io/animatecaptions-com/rate-limits/animatecaptions-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/animatecaptions-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/animatecaptions-com/plans/animatecaptions-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/animatecaptions-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/animatecaptions-com/rules/animatecaptions-com-rules.yml
  title: ''
  type: Spectral
  url: rules/animatecaptions-com-rules.yml
- group: design
  href: https://artifacts.apis.io/animatecaptions-com/json-ld/animatecaptions-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/animatecaptions-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/animatecaptions-com/vocabulary/animatecaptions-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/animatecaptions-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/animatecaptions-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/animatecaptions-com/data-model/animatecaptions-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/animatecaptions-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/animatecaptions-com/conventions/animatecaptions-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/animatecaptions-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/animatecaptions-com/authentication/animatecaptions-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/animatecaptions-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/animatecaptions-com/conformance/animatecaptions-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/animatecaptions-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/animatecaptions-com/llms/animatecaptions-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/animatecaptions-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/animatecaptions-com/well-known/animatecaptions-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/animatecaptions-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/animatecaptions-com/hosts/animatecaptions-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/animatecaptions-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/animatecaptions-com/vendors/animatecaptions-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/animatecaptions-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/animatecaptions-com/security/animatecaptions-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/animatecaptions-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://animatecaptions.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://animatecaptions.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://animatecaptions.com/developers
- group: company
  title: ''
  type: Blog
  url: https://animatecaptions.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://animatecaptions.com/pricing
- group: start
  title: ''
  type: Login
  url: https://animatecaptions.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://animatecaptions.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://animatecaptions.com/privacy
- group: build
  title: ''
  type: GitHubRepository
  url: https://github.com/garrywilliamss/animatecaptions-mcp-server
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://animatecaptions.com/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://animatecaptions.com/privacy
created: '2026-12-24'
description: AnimateCaptions is an AI video caption generator that transcribes the speech in an MP4 or MOV clip with word-level timing and burns animated, word-by-word captions into a new MP4 in TikTok, Reels and Shorts styles. Developers and AI agents can drive it through a bearer-key REST API at animatecaptions.com/api/v1 (create a caption job from a URL or presigned upload, poll status, download the result, list styles) and through a hosted Streamable HTTP MCP server listed in the official MCP Registry as com.animatecaptions/mcp. API jobs draw on the account's monthly plan allowance; a free plan is available.
image: https://animatecaptions.com/animatecaptions-og.png
json_schemas:
- name: GetApiV1JobsIdDownloadResponse
  property_count: 1
  slug: animatecaptions-com-get-api-v1-jobs-id-download-response
- name: GetApiV1JobsIdResponse
  property_count: 3
  slug: animatecaptions-com-get-api-v1-jobs-id-response
- name: GetApiV1StylesResponse
  property_count: 1
  slug: animatecaptions-com-get-api-v1-styles-response
- name: PostApiV1JobsIdStartResponse
  property_count: 1
  slug: animatecaptions-com-post-api-v1-jobs-id-start-response
- name: PostApiV1JobsRequest
  property_count: 7
  slug: animatecaptions-com-post-api-v1-jobs-request
- name: PostApiV1JobsResponse
  property_count: 3
  slug: animatecaptions-com-post-api-v1-jobs-response
jsonld:
- class_count: 6
  name: Animatecaptions Com Context
  property_count: 12
  slug: animatecaptions-com-context
layout: provider
mcp_servers:
- description: Hosted Streamable HTTP MCP server for creating animated word-by-word caption jobs on videos and downloading the captioned MP4.
  name: AnimateCaptions MCP Server
  slug: animatecaptions-mcp-server
modified: '2026-12-24'
name: AnimateCaptions
nav: Providers
network: true
overview: 'AnimateCaptions is listed with 2 APIs on the [APIs.io](https://apis.io/) network, including REST API, and 1 more. Tagged areas include Company, Video, Captions, Subtitles, and Transcription.


  The AnimateCaptions catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AnimateCaptions'' developer surface includes authentication, documentation, engineering blog, pricing, and 24 more developer resources.'
plans:
- name: AnimateCaptions Plans Pricing
  plan_count: 3
  slug: animatecaptions-com-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 4
  name: AnimateCaptions Rate Limits
  slug: animatecaptions-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: AnimateCaptions API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: animatecaptions-com-rules
score:
  band: developing
  composite: 42.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.69
      facet: regulatory
      mean: 15.1
      score: 26.4
      weight: 0.15
    base: 40.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.59
  coverage:
    artifact_dirs: 22
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 34.3
    discoverability: 75.0
    operational_transparency: 33.3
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
    score: 26.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AnimateCaptions Authentication
  slug: animatecaptions-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: AnimateCaptions Domain Security
  slug: animatecaptions-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
skill_count: 1
skills:
- name: caption-a-video
  slug: animatecaptions-com-caption-a-video
  url: https://artifacts.apis.io/animatecaptions-com/skills/animatecaptions-com-caption-a-video.md
slug: animatecaptions-com
tags:
- Company
- Video
- Captions
- Subtitles
- Transcription
- Artificial Intelligence
- MCP
- Creator Tools
website: https://animatecaptions.com/
---
