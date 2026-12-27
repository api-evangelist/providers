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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Vivideo Agentic Access
  operation_count: 25
  slug: vivideo-ai-agentic-access
  summary_line: 25 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.vivideo.ai
  baseurl_source: declared
  description: The Account API from Vivideo — 2 operation(s) for account.
  name: Vivideo Account API
  slug: vivideo-ai-account-api
- baseURL: https://api.vivideo.ai
  baseurl_source: declared
  description: The Assets API from Vivideo — 4 operation(s) for assets.
  name: Vivideo Assets API
  slug: vivideo-ai-assets-api
- baseURL: https://api.vivideo.ai
  baseurl_source: declared
  description: The Avatars API from Vivideo — 2 operation(s) for avatars.
  name: Vivideo Avatars API
  slug: vivideo-ai-avatars-api
- baseURL: https://api.vivideo.ai
  baseurl_source: declared
  description: The Brand kits API from Vivideo — 3 operation(s) for brand kits.
  name: Vivideo Brand kits API
  slug: vivideo-ai-brand-kits-api
- baseURL: https://api.vivideo.ai
  baseurl_source: declared
  description: The Folders API from Vivideo — 1 operation(s) for folders.
  name: Vivideo Folders API
  slug: vivideo-ai-folders-api
- baseURL: https://api.vivideo.ai
  baseurl_source: declared
  description: The Videos API from Vivideo — 4 operation(s) for videos.
  name: Vivideo Videos API
  slug: vivideo-ai-videos-api
- baseURL: https://api.vivideo.ai
  baseurl_source: declared
  description: The Voices API from Vivideo — 2 operation(s) for voices.
  name: Vivideo Voices API
  slug: vivideo-ai-voices-api
- baseURL: https://api.vivideo.ai
  baseurl_source: declared
  description: The Webhooks API from Vivideo — 2 operation(s) for webhooks.
  name: Vivideo Webhooks API
  slug: vivideo-ai-webhooks-api
artifact_total: 28
asyncapis:
- description: ''
  name: Vivideo Ai Webhooks
  slug: vivideo-ai-webhooks
common:
- group: other
  href: https://artifacts.apis.io/vivideo-ai/capabilities/vivideo-ai-capability-edges.yml
  title: Vivideo Business Capability Map
  type: CapabilityMap
  url: capabilities/vivideo-ai-capability-edges.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vivideo.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vivideo.ai/privacy-policy
- group: agent
  href: https://artifacts.apis.io/vivideo-ai/agentic-access/vivideo-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vivideo-ai-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/vivideo-ai/rate-limits/vivideo-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vivideo-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vivideo-ai/plans/vivideo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vivideo-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/vivideo-ai/rules/vivideo-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/vivideo-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/vivideo-ai/json-ld/vivideo-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vivideo-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/vivideo-ai/vocabulary/vivideo-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vivideo-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/vivideo-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/vivideo-ai/asyncapi/vivideo-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vivideo-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vivideo-ai/data-model/vivideo-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vivideo-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/vivideo-ai/cli/vivideo-ai-cli.yml
  title: ''
  type: CLI
  url: cli/vivideo-ai-cli.yml
- group: design
  href: https://artifacts.apis.io/vivideo-ai/conventions/vivideo-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vivideo-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/vivideo-ai/conventions/vivideo-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vivideo-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/vivideo-ai/authentication/vivideo-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vivideo-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/vivideo-ai/errors/vivideo-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vivideo-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vivideo-ai/conformance/vivideo-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vivideo-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vivideo-ai/llms/vivideo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vivideo-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/vivideo-ai/mcp/vivideo-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vivideo-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/vivideo-ai/well-known/vivideo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vivideo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/vivideo-ai/hosts/vivideo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vivideo-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/vivideo-ai/vendors/vivideo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vivideo-ai-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://vivideo.ai/help
- group: operate
  title: ''
  type: StatusPage
  url: https://status.vivideo.ai/
- group: company
  title: ''
  type: Blog
  url: https://vivideo.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.vivideo.ai/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developers.vivideo.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.vivideo.ai</code
- group: docs
  title: ''
  type: APIReference
  url: https://developers.vivideo.ai/reference
- group: auth
  href: https://artifacts.apis.io/vivideo-ai/security/vivideo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vivideo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vivideo.ai/
- group: commercial
  title: ''
  type: Pricing
  url: https://vivideo.ai/pricing
created: '2026-11-28'
description: Vivideo is a free AI video generation platform that lets users create text‑to‑video and image‑to‑video content using a wide range of AI models. It offers a free tier with no credit‑card requirement, providing AI avatars, voice‑overs, templates, and 4K exports. Paid plans add premium models, longer runtimes, and higher resolutions. The service targets creators, marketers, and developers looking to automate video production without traditional filming resources.
image: https://vivideo.ai/og-image.png
json_schemas:
- name: Asset
  property_count: 10
  slug: vivideo-ai-asset
- name: BrandKit
  property_count: 13
  slug: vivideo-ai-brand-kit
- name: CreateVideoAuto
  property_count: 11
  slug: vivideo-ai-create-video-auto
- name: CreateVideoManual
  property_count: 21
  slug: vivideo-ai-create-video-manual
- name: Model
  property_count: 20
  slug: vivideo-ai-model
- name: Video
  property_count: 18
  slug: vivideo-ai-video
jsonld:
- class_count: 14
  name: Vivideo Ai Context
  property_count: 97
  slug: vivideo-ai-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.vivideo.ai.
  name: Vivideo MCP Server
  slug: vivideo-ai-mcp-yml
modified: '2026-11-28'
name: Vivideo
nav: Providers
network: true
overview: 'Vivideo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Account API, Assets API, Avatars API, and 5 more. Tagged areas include Artificial Intelligence, Video, Generation, Free Tier, and Platform.


  The Vivideo catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Vivideo''s developer surface includes CLI, authentication, support, engineering blog, getting-started guide, documentation, API reference, and 26 more developer resources.'
plans:
- name: Vivideo Plans Pricing
  plan_count: 2
  slug: vivideo-ai-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 6
  name: Vivideo Rate Limits
  slug: vivideo-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Vivideo API Rules
  rule_count: 56
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 3
  slug: vivideo-ai-rules
score:
  band: strong
  composite: 55.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.86
  coverage:
    artifact_dirs: 27
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 70.5
    developer_ergonomics: 62.2
    discoverability: 85.0
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Vivideo Authentication
  slug: vivideo-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Vivideo Domain Security
  slug: vivideo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 5
skills:
- name: vivideo-ai-create-and-list-brand-kits
  slug: vivideo-ai-create-and-list-brand-kits
  url: https://artifacts.apis.io/vivideo-ai/skills/vivideo-ai-create-and-list-brand-kits.md
- name: vivideo-ai-create-and-render-video
  slug: vivideo-ai-create-and-render-video
  url: https://artifacts.apis.io/vivideo-ai/skills/vivideo-ai-create-and-render-video.md
- name: vivideo-ai-create-avatar
  slug: vivideo-ai-create-avatar
  url: https://artifacts.apis.io/vivideo-ai/skills/vivideo-ai-create-avatar.md
- name: vivideo-ai-upload-asset
  slug: vivideo-ai-upload-asset
  url: https://artifacts.apis.io/vivideo-ai/skills/vivideo-ai-upload-asset.md
- name: vivideo-ai-voice-generation
  slug: vivideo-ai-voice-generation
  url: https://artifacts.apis.io/vivideo-ai/skills/vivideo-ai-voice-generation.md
slug: vivideo-ai
tags:
- Artificial Intelligence
- Video
- Generation
- Free Tier
- Platform
website: https://vivideo.ai/
---
